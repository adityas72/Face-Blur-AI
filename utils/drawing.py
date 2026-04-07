from __future__ import annotations

import cv2


def draw_track_annotations(frame, tracks, names=None):
    names = names or {}
    for track in tracks:
        x, y, w, h, track_id = track
        label = f"ID {track_id}"
        if track_id in names and names[track_id] != "Unknown":
            label = f"{label} | {names[track_id]}"

        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 200, 255), 2)
        cv2.putText(
            frame,
            label,
            (x, max(20, y - 10)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (255, 255, 255),
            2,
        )
    return frame
