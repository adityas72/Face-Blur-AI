from __future__ import annotations

import argparse
import json
import statistics
import sys
import time
from pathlib import Path

import cv2
import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from core.pipeline import Pipeline


class SyntheticDetection:
    def __init__(self, x: int, y: int, w: int, h: int, confidence: float = 0.95):
        self.x = x
        self.y = y
        self.w = w
        self.h = h
        self.confidence = confidence

    def as_xywh(self):
        return self.x, self.y, self.w, self.h


class SyntheticDetector:
    def __init__(self, width: int, height: int):
        self.width = width
        self.height = height

    def detect(self, frame):
        frame_index = int(frame[0, 0, 0])
        x = 40 + (frame_index * 5) % max(120, self.width // 3)
        y = 60 + (frame_index * 3) % max(100, self.height // 3)
        return [
            SyntheticDetection(x, y, 96, 96),
            SyntheticDetection(min(self.width - 120, x + 140), min(self.height - 120, y + 70), 88, 88),
        ]


class SyntheticTracker:
    def update(self, detections):
        tracks = []
        for index, det in enumerate(detections, start=1):
            tracks.append((det.x, det.y, det.w, det.h, index))
        return tracks


def generate_frame(width: int, height: int, frame_index: int):
    frame = np.zeros((height, width, 3), dtype=np.uint8)
    frame[:] = (20, 24, 32)
    cv2.rectangle(frame, (20, 20), (width - 20, height - 20), (60, 100, 180), 2)
    cv2.putText(
        frame,
        f"synthetic-frame-{frame_index}",
        (24, height // 2),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 255, 255),
        2,
    )
    frame[0, 0, 0] = frame_index % 255
    return frame


def benchmark_mode(mode: str, frames: int, width: int, height: int):
    pipeline = Pipeline(
        detector=SyntheticDetector(width=width, height=height),
        tracker=SyntheticTracker(),
        annotate=False,
    )
    latencies = []
    for index in range(frames):
        frame = generate_frame(width, height, index)
        started_at = time.perf_counter()
        pipeline.process(frame, mode=mode)
        latencies.append((time.perf_counter() - started_at) * 1000)

    average_latency = statistics.mean(latencies)
    throughput_fps = 1000 / average_latency if average_latency else 0.0
    percentile_95 = np.percentile(latencies, 95)
    return {
        "mode": mode,
        "frames": frames,
        "average_latency_ms": round(average_latency, 3),
        "p95_latency_ms": round(float(percentile_95), 3),
        "max_latency_ms": round(max(latencies), 3),
        "throughput_fps": round(float(throughput_fps), 2),
    }


def build_markdown_report(results, width: int, height: int) -> str:
    lines = [
        "# Benchmark Report",
        "",
        f"- Resolution: `{width}x{height}`",
        f"- Modes tested: `{', '.join(result['mode'] for result in results)}`",
        "",
        "| Mode | Avg Latency (ms) | P95 Latency (ms) | Max Latency (ms) | Throughput (FPS) |",
        "| --- | ---: | ---: | ---: | ---: |",
    ]
    for result in results:
        lines.append(
            f"| {result['mode']} | {result['average_latency_ms']} | {result['p95_latency_ms']} | {result['max_latency_ms']} | {result['throughput_fps']} |"
        )
    lines.extend(
        [
            "",
            "## Interpretation",
            "",
            "- Lower latency indicates faster per-frame anonymization overhead.",
            "- This synthetic benchmark isolates pipeline behavior and is useful for regression tracking in CI.",
            "- For model-level benchmarking, extend this script to run SSD and YOLO on recorded sample videos.",
        ]
    )
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Benchmark privacy pipeline modes and export reports.")
    parser.add_argument("--frames", type=int, default=120)
    parser.add_argument("--width", type=int, default=1280)
    parser.add_argument("--height", type=int, default=720)
    parser.add_argument("--output-dir", type=str, default="reports/latest")
    args = parser.parse_args()

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    results = [
        benchmark_mode(mode=mode, frames=args.frames, width=args.width, height=args.height)
        for mode in ("blur", "pixel", "black")
    ]

    json_path = output_dir / "benchmark.json"
    md_path = output_dir / "benchmark.md"
    summary = {
        "generated_at_epoch": int(time.time()),
        "resolution": {"width": args.width, "height": args.height},
        "results": results,
    }
    json_path.write_text(json.dumps(summary, indent=2))
    md_path.write_text(build_markdown_report(results, args.width, args.height))

    print(f"Wrote JSON benchmark report to {json_path}")
    print(f"Wrote Markdown benchmark report to {md_path}")


if __name__ == "__main__":
    main()
