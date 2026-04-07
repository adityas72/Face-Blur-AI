from __future__ import annotations

import cv2
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from runtime_settings import settings
from core.pipeline import Pipeline
from core.video_capture import VideoCapture
from utils.fps import FPS
from vision.recognition import FaceRecognition


def main():
    recognizer = FaceRecognition() if settings.recognition_enabled else None
    pipeline = Pipeline(recognizer=recognizer)
    fps_counter = FPS()
    cap = VideoCapture(settings.camera_index)
    mode = "blur"

    try:
        while True:
            ret, frame = cap.read()
            if not ret or frame is None:
                continue

            result = pipeline.process(frame, mode)
            fps = fps_counter.tick()

            cv2.putText(
                result.frame,
                f"FPS: {fps}",
                (20, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2,
            )
            cv2.putText(
                result.frame,
                f"Latency: {result.metrics()['latency_ms']} ms",
                (20, 60),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 255),
                2,
            )
            cv2.imshow("Privacy AI", result.frame)

            key = cv2.waitKey(1)
            if key == ord("q"):
                break
            if key == ord("b"):
                mode = "blur"
            if key == ord("p"):
                mode = "pixel"
            if key == ord("k"):
                mode = "black"
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
