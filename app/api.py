from __future__ import annotations

import cv2
import numpy as np
from fastapi import FastAPI, File, HTTPException, Query, UploadFile
from fastapi.responses import JSONResponse, Response

from runtime_settings import settings
from core.pipeline import Pipeline
from vision.recognition import FaceRecognition


app = FastAPI(
    title="Privacy Protection AI API",
    version="2.0.0",
    description="Industry-style API for real-time face anonymization and privacy analytics.",
)

recognizer = FaceRecognition() if settings.recognition_enabled else None
pipeline = Pipeline(recognizer=recognizer)


@app.get("/health")
def health():
    return {
        "status": "running",
        "service": app.title,
        "version": app.version,
        "backend": settings.detection_backend,
    }


@app.get("/config")
def get_config():
    return settings.as_dict()


@app.get("/metrics")
def metrics():
    return pipeline.runtime_metrics()


@app.post("/anonymize")
async def anonymize_image(
    file: UploadFile = File(...),
    mode: str = Query(default="blur", pattern="^(blur|pixel|black)$"),
):
    content = await file.read()
    image = cv2.imdecode(np.frombuffer(content, np.uint8), cv2.IMREAD_COLOR)
    if image is None:
        raise HTTPException(status_code=400, detail="Unable to decode uploaded image")

    result = pipeline.process(image, mode)
    success, encoded = cv2.imencode(".jpg", result.frame)
    if not success:
        raise HTTPException(status_code=500, detail="Unable to encode processed image")

    return Response(
        content=encoded.tobytes(),
        media_type="image/jpeg",
        headers={f"x-{key}": str(value) for key, value in result.metrics().items()},
    )


@app.post("/anonymize/metadata")
async def anonymize_metadata(
    file: UploadFile = File(...),
    mode: str = Query(default="blur", pattern="^(blur|pixel|black)$"),
):
    content = await file.read()
    image = cv2.imdecode(np.frombuffer(content, np.uint8), cv2.IMREAD_COLOR)
    if image is None:
        raise HTTPException(status_code=400, detail="Unable to decode uploaded image")

    result = pipeline.process(image, mode)
    payload = {
        "metrics": result.metrics(),
        "track_ids": [track[-1] for track in result.tracks],
        "recognized_names": result.names,
    }
    return JSONResponse(payload)
