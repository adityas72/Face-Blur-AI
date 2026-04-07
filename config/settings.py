from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent


@dataclass(slots=True)
class AppSettings:
    detection_backend: str = field(
        default_factory=lambda: os.getenv("DETECTION_BACKEND", "ssd").lower()
    )
    confidence_threshold: float = field(
        default_factory=lambda: float(os.getenv("CONFIDENCE_THRESHOLD", "0.55"))
    )
    recognition_enabled: bool = field(
        default_factory=lambda: os.getenv("RECOGNITION_ENABLED", "false").lower()
        == "true"
    )
    tracking_enabled: bool = field(
        default_factory=lambda: os.getenv("TRACKING_ENABLED", "true").lower() == "true"
    )
    camera_index: int = field(default_factory=lambda: int(os.getenv("CAMERA_INDEX", "0")))
    target_fps: int = field(default_factory=lambda: int(os.getenv("TARGET_FPS", "30")))
    max_queue_size: int = field(default_factory=lambda: int(os.getenv("MAX_QUEUE_SIZE", "4")))
    yolo_model_path: str = field(
        default_factory=lambda: os.getenv("YOLO_MODEL_PATH", str(BASE_DIR / "yolov8n.pt"))
    )
    ssd_prototxt_path: str = field(
        default_factory=lambda: os.getenv(
            "SSD_PROTOTXT_PATH", str(BASE_DIR / "models" / "deploy.prototxt")
        )
    )
    ssd_weights_path: str = field(
        default_factory=lambda: os.getenv(
            "SSD_WEIGHTS_PATH",
            str(BASE_DIR / "models" / "res10_300x300_ssd_iter_140000.caffemodel"),
        )
    )
    known_faces_dir: str = field(
        default_factory=lambda: os.getenv(
            "KNOWN_FACES_DIR", str(BASE_DIR / "data" / "known_faces")
        )
    )
    snapshots_dir: str = field(
        default_factory=lambda: os.getenv("SNAPSHOTS_DIR", str(BASE_DIR / "snapshots"))
    )
    recordings_dir: str = field(
        default_factory=lambda: os.getenv("RECORDINGS_DIR", str(BASE_DIR / "recordings"))
    )
    logs_dir: str = field(
        default_factory=lambda: os.getenv("LOGS_DIR", str(BASE_DIR / "logs"))
    )

    def ensure_runtime_dirs(self) -> None:
        for path in (self.snapshots_dir, self.recordings_dir, self.logs_dir):
            Path(path).mkdir(parents=True, exist_ok=True)

    def as_dict(self) -> dict[str, object]:
        return {
            "detection_backend": self.detection_backend,
            "confidence_threshold": self.confidence_threshold,
            "recognition_enabled": self.recognition_enabled,
            "tracking_enabled": self.tracking_enabled,
            "camera_index": self.camera_index,
            "target_fps": self.target_fps,
            "max_queue_size": self.max_queue_size,
            "yolo_model_path": self.yolo_model_path,
            "ssd_prototxt_path": self.ssd_prototxt_path,
            "ssd_weights_path": self.ssd_weights_path,
            "known_faces_dir": self.known_faces_dir,
            "snapshots_dir": self.snapshots_dir,
            "recordings_dir": self.recordings_dir,
            "logs_dir": self.logs_dir,
        }


settings = AppSettings()
