FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    RECOGNITION_ENABLED=false \
    DETECTION_BACKEND=ssd

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    libglib2.0-0 \
    libgl1 \
    && rm -rf /var/lib/apt/lists/*

COPY requirements-api.txt .
RUN pip install --no-cache-dir --upgrade pip && pip install --no-cache-dir -r requirements-api.txt

COPY app ./app
COPY core ./core
COPY processing ./processing
COPY utils ./utils
COPY vision ./vision
COPY models ./models
COPY runtime_settings.py ./

EXPOSE 8000

CMD ["uvicorn", "app.api:app", "--host", "0.0.0.0", "--port", "8000"]
