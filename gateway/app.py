"""Public Model Gateway: allowlisted routes to private CPU/GPU model services.

Deploy on a CPU web host with HTTPS. Never send MODEL_API_KEY to the browser.
This starter has an in-process concurrency cap; use provider WAF/Redis for real quotas.
"""
import asyncio
import os
import time
from collections import deque
from urllib.parse import urlparse

import httpx
from fastapi import FastAPI, File, HTTPException, Request, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

MAX_UPLOAD_BYTES = 5 * 1024 * 1024
MAX_RESPONSE_BYTES = 9 * 1024 * 1024
MAX_CONCURRENT = 2
TIMEOUT_SECONDS = 75.0

app = FastAPI(title="Cosmic Portfolio — Public Model Gateway", version="1.0.0")
origins = [x.strip() for x in os.getenv("ALLOWED_ORIGINS", "http://localhost:3000").split(",") if x.strip()]
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_credentials=False,
                   allow_methods=["GET", "POST"], allow_headers=["Content-Type"])
limiter = asyncio.Semaphore(MAX_CONCURRENT)
_budget_lock = asyncio.Lock()
_recent_by_client: dict[str, deque[float]] = {}
_daily_window: deque[float] = deque()


async def check_demo_budget(request: Request) -> None:
    """Small single-worker safeguard; provider WAF/Redis required at production scale."""
    now = time.monotonic()
    ip = request.client.host if request.client else "unknown"
    per_minute = int(os.getenv("DEMO_REQUESTS_PER_MINUTE", "6"))
    daily_global = int(os.getenv("DEMO_REQUESTS_PER_DAY", "150"))
    async with _budget_lock:
        stamps = _recent_by_client.setdefault(ip, deque())
        while stamps and stamps[0] <= now - 60:
            stamps.popleft()
        while _daily_window and _daily_window[0] <= now - 86400:
            _daily_window.popleft()
        if len(stamps) >= per_minute or len(_daily_window) >= daily_global:
            raise HTTPException(status_code=429, detail="Public demo quota reached; please try again later")
        stamps.append(now)
        _daily_window.append(now)
        if len(_recent_by_client) > 10000:
            _recent_by_client.clear()


SERVICES = {
    "search": ("SEARCH_MODEL_URL", "/api/search"),
    "segmentation": ("SEGMENT_MODEL_URL", "/api/segment"),
    "food": ("FOOD_MODEL_URL", "/api/classify"),
}


def get_service_url(capability: str) -> str | None:
    variable, _ = SERVICES[capability]
    raw = os.getenv(variable, "").strip().rstrip("/")
    if not raw:
        return None
    parsed = urlparse(raw)
    if parsed.username or parsed.password or parsed.query or parsed.fragment or parsed.path not in ("", "/"):
        return None
    if parsed.scheme == "https" and parsed.hostname:
        return raw
    if parsed.scheme == "http" and parsed.hostname in ("127.0.0.1", "localhost"):
        return raw
    return None


def private_token() -> str:
    token = os.getenv("MODEL_API_KEY", "").strip()
    if not token:
        raise HTTPException(status_code=503, detail="Gateway model authentication not configured")
    return token


@app.get("/ping")
async def ping():
    return {"ok": True}


@app.get("/health")
async def health():
    """Report only capabilities that are *currently reachable and loadable by path*.

    Health on the GPU host checks configured artifacts but does not load all weights.
    """
    available = []
    token = os.getenv("MODEL_API_KEY", "").strip()
    if token:
        async with httpx.AsyncClient(timeout=5.0, follow_redirects=False) as client:
            async def one(cap):
                url = get_service_url(cap)
                if not url:
                    return False
                try:
                    r = await client.get(f"{url}/health", headers={"X-Portfolio-Model-Key": token})
                    return r.status_code == 200 and cap in r.json().get("available", [])
                except (httpx.RequestError, ValueError, TypeError):
                    return False
            results = await asyncio.gather(*(one(cap) for cap in SERVICES))
            available = [cap for cap, ok in zip(SERVICES, results) if ok]
    return {"ok": True, "available": available, "message": "Capabilities based on recent upstream health; inference readiness still requires a real request."}


async def forward(capability: str, *, data: bytes, content_type: str) -> JSONResponse:
    url = get_service_url(capability)
    if url is None:
        raise HTTPException(status_code=503, detail=f"{capability} model server is not configured")
    secret = private_token()
    headers = {"X-Portfolio-Model-Key": secret, "Content-Type": content_type}
    try:
        async with limiter:
            async with httpx.AsyncClient(timeout=TIMEOUT_SECONDS, follow_redirects=False) as client:
                async with client.stream("POST", f"{url}{SERVICES[capability][1]}",
                                         content=data, headers=headers) as r:
                    chunks = []
                    size = 0
                    async for chunk in r.aiter_bytes():
                        size += len(chunk)
                        if size > MAX_RESPONSE_BYTES:
                            raise HTTPException(status_code=502, detail="Model response exceeds gateway limit")
                        chunks.append(chunk)
                    body = b"".join(chunks)
                    if r.status_code >= 500:
                        raise HTTPException(status_code=502, detail="Model upstream failed")
                    if r.status_code >= 400:
                        raise HTTPException(status_code=r.status_code, detail="Model request rejected by worker")
                    try:
                        import json
                        parsed = json.loads(body)
                    except (ValueError, UnicodeError):
                        raise HTTPException(status_code=502, detail="Model returned invalid JSON")
                    return JSONResponse(content=parsed)
    except httpx.TimeoutException:
        raise HTTPException(status_code=504, detail="Model timed out; retry later")
    except httpx.RequestError:
        raise HTTPException(status_code=502, detail="Model server could not be reached")


class SearchBody(BaseModel):
    query: str = Field(min_length=2, max_length=240)


@app.post("/api/search")
async def search(body: SearchBody, request: Request):
    await check_demo_budget(request)
    return await forward("search", data=body.model_dump_json().encode(), content_type="application/json")


async def forward_image(capability: str, file: UploadFile):
    if file.content_type not in ("image/jpeg", "image/png", "image/webp"):
        raise HTTPException(status_code=415, detail="Only JPEG, PNG and WebP supported")
    raw = await file.read(MAX_UPLOAD_BYTES+1)
    if len(raw) > MAX_UPLOAD_BYTES:
        raise HTTPException(status_code=413, detail="Image exceeds 5 MB")
    from uuid import uuid4
    boundary = f"portfolio_{uuid4().hex}"
    safe_type = file.content_type
    # Trusted constant fieldname, fixed filename, bytes not interpolated into string.
    data = (f"--{boundary}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"upload\"\r\nContent-Type: {safe_type}\r\n\r\n".encode()
            + raw + f"\r\n--{boundary}--\r\n".encode())
    return await forward(capability, data=data, content_type=f"multipart/form-data; boundary={boundary}")


@app.post("/api/segment")
async def segment(request: Request, file: UploadFile = File(...)):
    await check_demo_budget(request)
    return await forward_image("segmentation", file)


@app.post("/api/classify")
async def classify(request: Request, file: UploadFile = File(...)):
    await check_demo_budget(request)
    return await forward_image("food", file)
