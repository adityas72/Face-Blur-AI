from core.pipeline import Pipeline
from processing.anonymizer import anonymize


class FakeDetection:
    def __init__(self, x, y, w, h, confidence=0.9):
        self.x = x
        self.y = y
        self.w = w
        self.h = h
        self.confidence = confidence

    def as_xywh(self):
        return self.x, self.y, self.w, self.h


class StubDetector:
    def detect(self, frame):
        return [FakeDetection(1, 1, 3, 3)]


class StubTracker:
    def update(self, detections, frame=None):
        return [(1, 1, 3, 3, 42)]


def test_pipeline_returns_metrics_and_tracks():
    frame = [[[255, 255, 255] for _ in range(8)] for _ in range(8)]

    class StubFrame:
        def __init__(self, data):
            import numpy as np

            self.data = np.array(data, dtype="uint8")

        def __array__(self, dtype=None):
            return self.data

    frame = StubFrame(frame).data
    pipeline = Pipeline(detector=StubDetector(), tracker=StubTracker(), annotate=False)

    result = pipeline.process(frame, mode="black")

    assert len(result.detections) == 1
    assert len(result.tracks) == 1
    assert result.metrics()["tracks"] == 1
    assert pipeline.runtime_metrics()["frames_processed"] == 1


def test_anonymize_clips_boxes_at_frame_edge():
    import numpy as np

    frame = np.full((40, 40, 3), 255, dtype="uint8")

    output = anonymize(frame, x=28, y=30, w=20, h=20, mode="black")

    assert output.shape == (40, 40, 3)
    assert (output[30:40, 28:40] == 0).all()
