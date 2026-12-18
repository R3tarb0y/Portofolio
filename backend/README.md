# Optional trained-model backend (NOT included in the Vercel static deployment)

This is a real, but **unconfigured**, inference API. No weights, training labels, TF-IDF corpus, or saved models are shipped in this portfolio. No training or accuracy claims should be made until the correct trained artifacts have been added and their preprocessing verified.

## Windows local setup

```powershell
cd backend
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements-core.txt
# Add ONLY dependencies needed for the specific hosted model:
pip install -r requirements-yolo.txt
# or: pip install -r requirements-search.txt
# or: pip install -r requirements-food.txt
```

Set environment variables in PowerShell (the example `.env.example` is **not automatically loaded** by this server):

```powershell
$env:ALLOWED_ORIGINS="http://localhost:3000,https://your-real-portfolio.vercel.app"
$env:YOLO_WEIGHTS="C:\my-models\best.pt"
uvicorn app:app --host 127.0.0.1 --port 8000
```

In the website's `/playground/` page enter `http://127.0.0.1:8000` and click **CHECK API STATUS**. `/health` advertises available endpoints based on actual artifact paths. Model loading itself is attempted on the first request. Browser demo remains usable if the API is offline.

## Supported integration contracts

- `GET /health` → `{ "ok": true, "available": ["segmentation", "search", "food"] }`, only for paths configured on server.
- `POST /api/segment` with `multipart/form-data` field `file` → `{ "detections": [...], "preview_data_url": "data:image/png;base64,..." }`; requires actual Ultralytics YOLO weights. Do not claim U-Net inference is implemented: U-Net requires a separate adapter.
- `POST /api/search` with JSON `{ "query": "..." }` → `{ "method": "configured TF-IDF model", "results": [{ "reference": "...", "title": "...", "text": "...", "score": 0.42 }] }`. Requires TF-IDF vectorizer, precomputed sparse document matrix (joblib), and document metadata JSON matching matrix row order. **IndoBERT inference is not included in this adapter**.
- `POST /api/classify` with image file → `{ "predictions": [{ "label": "...", "confidence": 0.85 }] }`. Requires Keras `.keras` model, JSON label list in training order, and preprocessing configured correctly.

### Food model training compatibility

`FOOD_PREPROCESS`: `rescale_0_1`, `raw_0_255`, or `vgg16`. Confirm the original notebook preprocessing and class-index mapping before enabling public inference. A mismatch can produce wrong classifications despite a successful API response.

### Hosting considerations

1. Deploy public **portfolio** to Vercel, which serves only `public/`; no weights or internal data are exposed.
2. Deploy the **backend** separately on a controlled VPS/GPU host or other Python hosting with enough RAM/CPU/GPU; secure with HTTPS, access controls, rate limiting, request-size caps and logging policy. This code is an integration starter, not a hardened public multi-tenant inference service.
3. Set `ALLOWED_ORIGINS` to your actual Vercel origin. Do not expose your own laptop or private database directly to the Internet.
4. Open the portfolio playground, enter the API base URL, and click CHECK API STATUS. Do not paste API keys or credentials into the browser.
5. For real production, put authentication at a reverse proxy, implement request quotas, and verify privacy and rights to process uploaded user photos.

If only the frontend is online, the browser-based demos still work worldwide; **trained-model API buttons stay disabled**.
