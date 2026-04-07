from __future__ import annotations

import time
from dataclasses import dataclass

from runtime_settings import settings
from processing.anonymizer import SUPPORTED_MODES, anonymize
from utils.drawing import draw_track_annotations
from utils.logger import get_logger
from utils.profiler import Profiler
from vision.detector import FaceDetector
from vision.recognition import FaceRecognition
from vision.tracker import Tracker


logger = get_logger(__name__)


@dataclass(slots=True)
class FrameResult:
    frame: object
    detections: list
    tracks: list
    names: dict
    mode: str
    latency_ms: float

    def metrics(self) -> dict[str, object]:
        return {
            "mode": self.mode,
            "latency_ms": round(self.latency_ms, 2),
            "detections": len(self.detections),
            "tracks": len(self.tracks),
            "recognized_faces": sum(1 for name in self.names.values() if name != "Unknown"),
        }


class Pipeline:
    def __init__(
        self,
        detector: FaceDetector | None = None,
        tracker: Tracker | None = None,
        anonymizer_fn=anonymize,
        recognizer: FaceRecognition | None = None,
        annotate: bool = True,
    ):
        self.detector = detector or FaceDetector()
        self.tracker = tracker or Tracker()
        self.anonymizer = anonymizer_fn
        self.recognizer = recognizer
        self.annotate = annotate
        self.profiler = Profiler()
        self.latest_metrics = {
            "frames_processed": 0,
            "average_latency_ms": 0.0,
            "runtime_seconds": 0.0,
            "detections": 0,
            "tracks": 0,
            "recognized_faces": 0,
        }

    def process(self, frame, mode: str = "blur") -> FrameResult:
        if mode not in SUPPORTED_MODES:
            raise ValueError(f"Mode must be one of {sorted(SUPPORTED_MODES)}")

        started_at = time.perf_counter()
        detections = self.detector.detect(frame)
        tracks = self.tracker.update(detections, frame=frame) if settings.tracking_enabled else [
            (*det.as_xywh(), index + 1) for index, det in enumerate(detections)
        ]

        for x, y, w, h, _ in tracks:
            self.anonymizer(frame, x, y, w, h, mode)

        names = {}
        if self.recognizer and settings.recognition_enabled:
            names = self.recognizer.recognize(frame, tracks)

        if self.annotate:
            draw_track_annotations(frame, tracks, names)

        latency_ms = (time.perf_counter() - started_at) * 1000
        self.profiler.record_frame(latency_ms)

        result = FrameResult(
            frame=frame,
            detections=detections,
            tracks=tracks,
            names=names,
            mode=mode,
            latency_ms=latency_ms,
        )
        self.latest_metrics = {**self.profiler.snapshot(), **result.metrics()}
        return result

    def runtime_metrics(self) -> dict[str, object]:
        return self.latest_metrics
