"""Optional inference API for Cosmic Portfolio.

No model is enabled without REAL artifacts configured via environment variables.
Run separately from Vercel's static portfolio. See backend/README.md.
"""
import base64
import io
import json
import os
import hmac
from functools import lru_cache
from pathlib import Path

from fastapi import FastAPI, File, HTTPException, UploadFile, Header, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from PIL import Image, UnidentifiedImageError

MAX_UPLOAD_BYTES = 5 * 1024 * 1024
Image.MAX_IMAGE_PIXELS = 17_000_000

app = FastAPI(title="Cosmic Portfolio — Real Model API", version="1.0.0")
origins = [o.strip() for o in os.getenv("ALLOWED_ORIGINS", "http://localhost:3000").split(",") if o.strip()]
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_credentials=False, allow_methods=["GET", "POST"], allow_headers=["Content-Type"])


def verify_model_token(x_portfolio_model_key: str | None = Header(default=None)) -> None:
    """Fail closed: public traffic must use the gateway; never publish this key in frontend code."""
    expected = os.getenv("MODEL_API_KEY", "").strip()
    if not expected:
        raise HTTPException(503, detail="Model API not configured securely (MODEL_API_KEY missing)")
    if not x_portfolio_model_key or not hmac.compare_digest(x_portfolio_model_key, expected):
        raise HTTPException(401, detail="Unauthorized")


@app.get("/ping")
def ping():
    """Public liveness check for managed container hosts (no capabilities or secrets)."""
    return {"ok": True}


def artifact(key: str) -> bool:
    value = os.getenv(key, "").strip()
    return bool(value) and Path(value).is_file()


def capabilities() -> list[str]:
    found = []
    if all(artifact(k) for k in ("SEARCH_VECTORIZER", "SEARCH_MATRIX", "SEARCH_DOCUMENTS")):
        found.append("search")
    if artifact("YOLO_WEIGHTS"):
        found.append("segmentation")
    if artifact("FOOD_MODEL") and artifact("FOOD_LABELS"):
        found.append("food")
    return found


@app.get("/health", dependencies=[Depends(verify_model_token)])
def health():
    return {"ok": True, "available": capabilities(), "message": "Availability means artifact paths are set, not that model inference has already succeeded."}


def require_capability(name: str) -> None:
    if name not in capabilities():
        raise HTTPException(503, detail=f"{name} model artifacts not configured on the server")


def decoded_image(file: UploadFile) -> Image.Image:
    if file.content_type not in ("image/jpeg", "image/png", "image/webp"):
        raise HTTPException(415, detail="Only JPEG, PNG and WebP images are supported")
    data = file.file.read(MAX_UPLOAD_BYTES + 1)
    if len(data) > MAX_UPLOAD_BYTES:
        raise HTTPException(413, detail="Image exceeds 5 MB upload limit")
    try:
        im = Image.open(io.BytesIO(data))
        im.verify()
        verified = Image.open(io.BytesIO(data))
        if verified.width * verified.height > 17_000_000:
            raise HTTPException(413, detail="Image exceeds 17 megapixels")
        return verified.convert("RGB")
    except (UnidentifiedImageError, OSError, ValueError, Image.DecompressionBombError):
        raise HTTPException(400, detail="Invalid or unsupported image")


class SearchRequest(BaseModel):
    query: str = Field(min_length=2, max_length=240)


@lru_cache(maxsize=1)
def load_search():
    import joblib
    vectorizer = joblib.load(os.environ["SEARCH_VECTORIZER"])
    matrix = joblib.load(os.environ["SEARCH_MATRIX"])
    documents = json.loads(Path(os.environ["SEARCH_DOCUMENTS"]).read_text(encoding="utf-8"))
    if len(documents) != matrix.shape[0]:
        raise ValueError("Number of search documents must match matrix rows")
    return vectorizer, matrix, documents


@app.post("/api/search", dependencies=[Depends(verify_model_token)])
def search(request: SearchRequest):
    require_capability("search")
    try:
        from sklearn.metrics.pairwise import cosine_similarity
        vectorizer, matrix, documents = load_search()
        scores = cosine_similarity(vectorizer.transform([request.query]), matrix).ravel()
        indexes = scores.argsort()[::-1][:5]
        results = [{"reference": str(documents[int(i)].get("reference", "")),
                    "title": str(documents[int(i)].get("title", "Document"))[:160],
                    "text": str(documents[int(i)].get("text", ""))[:550],
                    "score": float(scores[i])} for i in indexes if scores[i] > 0]
        return {"method": "configured TF-IDF model", "results": results}
    except Exception:
        raise HTTPException(500, detail="Search inference failed; check server logs and model preprocessing compatibility")


@lru_cache(maxsize=1)
def load_yolo():
    from ultralytics import YOLO
    return YOLO(os.environ["YOLO_WEIGHTS"])


@app.post("/api/segment", dependencies=[Depends(verify_model_token)])
def segment(file: UploadFile = File(...)):
    require_capability("segmentation")
    image = decoded_image(file)
    try:
        from PIL import Image as PILImage
        import numpy as np
        result = load_yolo().predict(source=image, imgsz=640, conf=0.25, verbose=False)[0]
        plotted = result.plot()  # OpenCV / BGR
        overlay = PILImage.fromarray(np.asarray(plotted)[:, :, ::-1])
        overlay.thumbnail((840, 840))
        buff = io.BytesIO()
        overlay.save(buff, format="PNG", optimize=True)
        det = []
        if result.boxes is not None:
            for box in result.boxes[:40]:
                idx = int(box.cls.item())
                det.append({"label": str(result.names.get(idx, idx)), "confidence": round(float(box.conf.item()), 4)})
        return {"detections": det, "preview_data_url": "data:image/png;base64," + base64.b64encode(buff.getvalue()).decode("ascii")}
    except Exception:
        raise HTTPException(500, detail="YOLO inference failed; verify the actual fine-tuned weights and server dependencies")


@lru_cache(maxsize=1)
def load_food():
    from tensorflow.keras.models import load_model
    model = load_model(os.environ["FOOD_MODEL"], compile=False)
    labels = json.loads(Path(os.environ["FOOD_LABELS"]).read_text(encoding="utf-8"))
    if not isinstance(labels, list) or not labels or not all(isinstance(x, str) for x in labels):
        raise ValueError("FOOD_LABELS must be a JSON array of class names in training order")
    return model, labels


@app.post("/api/classify", dependencies=[Depends(verify_model_token)])
def classify(file: UploadFile = File(...)):
    require_capability("food")
    img = decoded_image(file)
    try:
        import numpy as np
        model, labels = load_food()
        shape = model.input_shape
        height, width = (int(shape[1] or 224), int(shape[2] or 224))
        x = np.asarray(img.resize((width, height)), dtype=np.float32)
        mode = os.getenv("FOOD_PREPROCESS", "rescale_0_1")
        if mode == "rescale_0_1":
            x /= 255.0
        elif mode == "vgg16":
            from tensorflow.keras.applications.vgg16 import preprocess_input
            x = preprocess_input(x)
        elif mode != "raw_0_255":
            raise ValueError("Unknown FOOD_PREPROCESS mode")
        outputs = np.asarray(model.predict(x[None], verbose=0)[0]).reshape(-1)
        if len(outputs) != len(labels):
            raise ValueError("Model output count does not match FOOD_LABELS")
        if np.any(outputs < 0) or abs(float(outputs.sum()) - 1) > 0.05:
            exp = np.exp(outputs - outputs.max())
            outputs = exp / exp.sum()
        top = np.argsort(outputs)[::-1][:min(5, len(labels))]
        return {"predictions": [{"label": labels[int(i)], "confidence": round(float(outputs[i]), 5)} for i in top]}
    except Exception:
        raise HTTPException(500, detail="Keras classification failed; verify class labels and training-time preprocessing")
