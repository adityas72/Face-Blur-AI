from __future__ import annotations

import time
from dataclasses import dataclass, field


@dataclass(slots=True)
class Profiler:
    started_at: float = field(default_factory=time.perf_counter)
    frames_processed: int = 0
    total_latency_ms: float = 0.0

    def record_frame(self, latency_ms: float) -> None:
        self.frames_processed += 1
        self.total_latency_ms += latency_ms

    def runtime_seconds(self) -> float:
        return round(time.perf_counter() - self.started_at, 2)

    def average_latency_ms(self) -> float:
        if self.frames_processed == 0:
            return 0.0
        return round(self.total_latency_ms / self.frames_processed, 2)

    def snapshot(self) -> dict[str, float | int]:
        return {
            "runtime_seconds": self.runtime_seconds(),
            "frames_processed": self.frames_processed,
            "average_latency_ms": self.average_latency_ms(),
        }
