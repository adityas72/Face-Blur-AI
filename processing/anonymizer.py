from __future__ import annotations

import cv2


SUPPORTED_MODES = {"blur", "pixel", "black"}


def anonymize(frame, x: int, y: int, w: int, h: int, mode: str):
    frame_height, frame_width = frame.shape[:2]
    x1 = max(0, x)
    y1 = max(0, y)
    x2 = min(frame_width, x1 + max(1, w))
    y2 = min(frame_height, y1 + max(1, h))

    if x1 >= x2 or y1 >= y2:
        return frame

    face = frame[y1:y2, x1:x2]
    if face.size == 0:
        return frame

    roi_height, roi_width = face.shape[:2]

    if mode == "blur":
        face = cv2.GaussianBlur(face, (99, 99), 30)
    elif mode == "pixel":
        small = cv2.resize(face, (16, 16), interpolation=cv2.INTER_LINEAR)
        face = cv2.resize(
            small,
            (roi_width, roi_height),
            interpolation=cv2.INTER_NEAREST,
        )
    elif mode == "black":
        face[:] = 0
    else:
        raise ValueError(f"Unsupported anonymization mode: {mode}")

    frame[y1:y2, x1:x2] = face
    return frame
