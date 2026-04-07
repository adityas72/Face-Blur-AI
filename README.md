# Privacy Protection AI Platform

![Privacy Protection AI Banner](/Users/ishu/Desktop/privacy-protection-ai/assets/banner.svg)

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-green)
![FastAPI](https://img.shields.io/badge/FastAPI-Inference%20API-teal)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-orange)
![YOLO](https://img.shields.io/badge/YOLOv8-Optional-red)
![DeepSORT](https://img.shields.io/badge/Tracking-DeepSORT-purple)

Real-time privacy-preserving computer vision system for face detection, tracking, anonymization, and service-level observability.

This project is designed to showcase more than model usage. It demonstrates how to package a computer vision pipeline as a modular application with configurable backends, runtime metrics, API endpoints, UI controls, and deployment-ready structure.

Project showcase summary: [`PROJECT_HIGHLIGHTS.md`](/Users/ishu/Desktop/privacy-protection-ai/PROJECT_HIGHLIGHTS.md)
Resume-ready bullet bank: [`RESUME_BULLETS.md`](/Users/ishu/Desktop/privacy-protection-ai/RESUME_BULLETS.md)

## Why this project stands out

- Dual detector architecture with `SSD` as the default face backend and optional `YOLO` support.
- Real-time pipeline with tracking-aware anonymization, low-latency frame processing, and rolling FPS measurement.
- Production-style API surface with health, config, metrics, and image anonymization endpoints.
- Dashboard layer for live inference monitoring, runtime analytics, snapshot capture, and session recording.
- Config-driven runtime behavior for backend selection, thresholds, recording paths, and recognition toggles.
- Extensible code structure that cleanly separates `app`, `core`, `vision`, `processing`, `utils`, and `config`.

## System design

```text
Camera / Uploaded Image
        |
        v
 Face Detector (SSD / YOLO)
        |
        v
   DeepSORT Tracker
        |
        v
 Privacy Anonymizer
        |
        +--> Runtime Metrics / Logging
        |
        +--> Streamlit Dashboard
        |
        +--> FastAPI Inference Service
```

## Project structure

```text
privacy-protection-ai/
├── app/
│   ├── api.py
│   ├── main.py
│   └── streamlit_app.py
├── core/
│   ├── async_processor.py
│   ├── pipeline.py
│   ├── recorder.py
│   └── video_capture.py
├── processing/
│   └── anonymizer.py
├── tests/
│   └── test_pipeline.py
├── utils/
│   ├── drawing.py
│   ├── fps.py
│   ├── gpu.py
│   ├── logger.py
│   └── profiler.py
├── vision/
│   ├── detector.py
│   ├── recognition.py
│   └── tracker.py
├── models/
├── runtime_settings.py
├── requirements.txt
└── README.md
```

## Technical highlights

### 1. Configurable CV backends

The detector layer supports backend switching through configuration rather than code edits. That makes the project easier to benchmark, deploy, and extend.

### 2. Structured pipeline output

The core pipeline returns frame-level results with:

- detection count
- active tracks
- recognition labels
- anonymization mode
- per-frame latency

This is useful for observability, testing, and downstream integrations.

### 3. Service-level observability

The system tracks:

- rolling FPS
- total frames processed
- average latency in milliseconds
- runtime duration
- live detection and tracking counts

These metrics are exposed in both the dashboard and the API layer.

### 4. Resume-ready API layer

FastAPI endpoints include:

- `GET /health`
- `GET /config`
- `GET /metrics`
- `POST /anonymize`
- `POST /anonymize/metadata`

This makes the project feel like an ML service, not just a notebook or webcam script.

## Installation

```bash
git clone https://github.com/adityas72/privacy-protection-ai
cd privacy-protection-ai
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run the applications

### Launch the dashboard

```bash
streamlit run app/streamlit_app.py
```

### Run the API

```bash
uvicorn app.api:app --reload
```

### Run the OpenCV desktop app

```bash
python3 app/main.py
```

## Docker

### Build the API container

```bash
docker build -t privacy-protection-ai:latest .
```

### Run with Docker Compose

```bash
docker compose up --build
```

The container is optimized for the API service and uses the SSD backend by default so it stays lightweight and easier to deploy.

## Example API usage

### Process an image

```bash
curl -X POST "http://127.0.0.1:8000/anonymize?mode=pixel" \
  -H "accept: image/jpeg" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@sample.jpg" \
  --output anonymized.jpg
```

### Fetch runtime metrics

```bash
curl http://127.0.0.1:8000/metrics
```

## Benchmarking and reporting

Run the synthetic benchmark to generate a reproducible latency report:

```bash
python3 scripts/benchmark_pipeline.py --frames 120 --output-dir reports/local
```

This creates:

- [`reports/local/benchmark.json`](/Users/ishu/Desktop/privacy-protection-ai/reports/local/benchmark.json) for structured metrics
- [`reports/local/benchmark.md`](/Users/ishu/Desktop/privacy-protection-ai/reports/local/benchmark.md) for a resume-friendly summary table

The benchmark is intentionally synthetic so it is stable in CI and useful for regression tracking. It measures anonymization pipeline overhead across `blur`, `pixel`, and `black` modes.

## CI/CD

GitHub Actions workflow:

- installs lightweight CI dependencies
- compiles project modules
- runs unit tests
- generates benchmark artifacts for every push and pull request

Workflow file: [`.github/workflows/ci.yml`](/Users/ishu/Desktop/privacy-protection-ai/.github/workflows/ci.yml)

## Configuration

The runtime is controlled from environment variables handled in [`runtime_settings.py`](/Users/ishu/Desktop/privacy-protection-ai/runtime_settings.py):

- `DETECTION_BACKEND`
- `CONFIDENCE_THRESHOLD`
- `TRACKING_ENABLED`
- `RECOGNITION_ENABLED`
- `CAMERA_INDEX`
- `TARGET_FPS`
- `YOLO_MODEL_PATH`
- `SSD_PROTOTXT_PATH`
- `SSD_WEIGHTS_PATH`

## Best resume talking points

If you put this on your resume, describe it like this:

- Built a modular real-time computer vision platform for privacy-preserving face anonymization using OpenCV, FastAPI, Streamlit, and DeepSORT.
- Designed a configurable inference pipeline with dual detector support, runtime metrics, and tracking-aware anonymization.
- Exposed the ML pipeline through production-style REST endpoints and an interactive monitoring dashboard.
- Improved maintainability by separating core pipeline logic, application interfaces, configuration, and utilities into clean modules.

## Next upgrades if you want to go even further

- Add Docker and `docker-compose` for one-command deployment.
- Add model benchmarking scripts for SSD vs YOLO latency/accuracy comparison.
- Add persisted event logs and privacy audit reports.
- Add WebRTC or RTSP support for network camera streams.

## Verification

- `python3 -m compileall app core vision processing utils config tests runtime_settings.py`

`pytest` is included in `requirements.txt`, but it was not available in the current environment at the time of verification.
