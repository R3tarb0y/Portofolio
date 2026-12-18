# CPU model-service image: suitable for TF-IDF. Choose FOOD for Keras, YOLO for CPU-only segmentation.
# Heavy GPU inference uses Dockerfile.gpu instead. Models are mounted/provisioned separately.
FROM python:3.11-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PORT=8000
WORKDIR /srv
RUN apt-get update && apt-get install -y --no-install-recommends libgl1 libglib2.0-0 && rm -rf /var/lib/apt/lists/*
COPY requirements-*.txt ./
ARG MODEL_FLAVOR=search
RUN pip install --no-cache-dir -r requirements-core.txt && \
    if [ "$MODEL_FLAVOR" = "search" ]; then pip install --no-cache-dir -r requirements-search.txt; \
    elif [ "$MODEL_FLAVOR" = "food" ]; then pip install --no-cache-dir -r requirements-food.txt; \
    elif [ "$MODEL_FLAVOR" = "yolo" ]; then pip install --no-cache-dir -r requirements-yolo.txt; \
    else echo 'Unknown MODEL_FLAVOR' >&2; exit 1; fi
COPY app.py ./app.py
RUN useradd -u 10001 -m modeluser && mkdir -p /models && chown -R modeluser:modeluser /srv /models
USER modeluser
EXPOSE 8000
CMD ["uvicorn","app:app","--host","0.0.0.0","--port","8000","--workers","1"]
