from __future__ import annotations

import time
from collections import deque


class FPS:
    def __init__(self, window_size: int = 30):
        self.timestamps = deque(maxlen=window_size)

    def tick(self) -> float:
        now = time.perf_counter()
        self.timestamps.append(now)
        if len(self.timestamps) < 2:
            return 0.0

        elapsed = self.timestamps[-1] - self.timestamps[0]
        if elapsed <= 0:
            return 0.0

        return round((len(self.timestamps) - 1) / elapsed, 2)
