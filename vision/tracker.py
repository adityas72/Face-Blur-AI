from __future__ import annotations

class Tracker:
    def __init__(self, max_age: int = 30):
        from deep_sort_realtime.deepsort_tracker import DeepSort

        self.tracker = DeepSort(max_age=max_age)

    def update(self, detections, frame=None):
        tracker_inputs = [
            ([det.x, det.y, det.w, det.h], det.confidence, "face") for det in detections
        ]
        tracks = self.tracker.update_tracks(tracker_inputs, frame=frame)

        results = []
        for track in tracks:
            if not track.is_confirmed():
                continue

            left, top, right, bottom = track.to_ltrb()
            results.append(
                (
                    int(left),
                    int(top),
                    int(right - left),
                    int(bottom - top),
                    int(track.track_id),
                )
            )
        return results
