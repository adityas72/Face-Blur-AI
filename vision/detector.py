from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import cv2

from runtime_settings import settings
from utils.logger import get_logger


logger = get_logger(__name__)


@dataclass(slots=True)
class Detection:
    x: int
    y: int
    w: int
    h: int
    confidence: float

    def as_xywh(self) -> tuple[int, int, int, int]:
        return self.x, self.y, self.w, self.h


class FaceDetector:
    def __init__(
        self,
        model: str | None = None,
        confidence_threshold: float | None = None,
    ):
        self.model_type = (model or settings.detection_backend).lower()
        self.confidence_threshold = confidence_threshold or settings.confidence_threshold
        self.model = None

        if self.model_type == "yolo":
            from ultralytics import YOLO

            self.model = YOLO(settings.yolo_model_path)
            logger.info("Initialized YOLO detector with %s", settings.yolo_model_path)
        else:
            proto = Path(settings.ssd_prototxt_path)
            weights = Path(settings.ssd_weights_path)
            self.model = cv2.dnn.readNetFromCaffe(str(proto), str(weights))
            self.model_type = "ssd"
            logger.info("Initialized SSD detector with %s", weights.name)

    def detect(self, frame) -> list[Detection]:
        if self.model_type == "yolo":
            return self._detect_yolo(frame)
        return self._detect_ssd(frame)

    def _detect_ssd(self, frame) -> list[Detection]:
        height, width = frame.shape[:2]
        blob = cv2.dnn.blobFromImage(
            cv2.resize(frame, (300, 300)),
            1.0,
            (300, 300),
            (104.0, 177.0, 123.0),
        )
        self.model.setInput(blob)
        detections = self.model.forward()
        faces: list[Detection] = []

        for i in range(detections.shape[2]):
            confidence = float(detections[0, 0, i, 2])
            if confidence < self.confidence_threshold:
                continue

            box = detections[0, 0, i, 3:7] * [width, height, width, height]
            x1, y1, x2, y2 = box.astype("int")
            x1 = max(0, x1)
            y1 = max(0, y1)
            x2 = min(width, x2)
            y2 = min(height, y2)
            if x2 <= x1 or y2 <= y1:
                continue

            faces.append(Detection(x1, y1, x2 - x1, y2 - y1, round(confidence, 3)))

        return faces

    def _detect_yolo(self, frame) -> list[Detection]:
        results = self.model(frame, verbose=False)
        faces: list[Detection] = []

        for result in results:
            for box in result.boxes:
                confidence = float(box.conf[0]) if box.conf is not None else 0.0
                if confidence < self.confidence_threshold:
                    continue

                x1, y1, x2, y2 = [int(value) for value in box.xyxy[0].tolist()]
                if x2 <= x1 or y2 <= y1:
                    continue

                faces.append(Detection(x1, y1, x2 - x1, y2 - y1, round(confidence, 3)))

        return faces
