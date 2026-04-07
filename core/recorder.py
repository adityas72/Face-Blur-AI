from __future__ import annotations

import time
from pathlib import Path

import cv2

from runtime_settings import settings


class Recorder:
    def __init__(self, output_dir: str | None = None):
        self.output_dir = Path(output_dir or settings.recordings_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.writer = None

    def start(self, frame, fps: float = 20.0):
        height, width = frame.shape[:2]
        name = self.output_dir / f"{int(time.time())}.avi"
        self.writer = cv2.VideoWriter(
            str(name),
            cv2.VideoWriter_fourcc(*"XVID"),
            fps,
            (width, height),
        )

    def write(self, frame):
        if self.writer:
            self.writer.write(frame)

    def stop(self):
        if self.writer:
            self.writer.release()
            self.writer = None
