from __future__ import annotations

import os
import sys
import time
from pathlib import Path

import cv2
import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from runtime_settings import settings
from core.pipeline import Pipeline
from core.recorder import Recorder
from core.video_capture import VideoCapture
from utils.fps import FPS
from vision.recognition import FaceRecognition


st.set_page_config(page_title="Privacy Protection AI Platform", layout="wide")
st.title("Privacy Protection AI Platform")
st.caption(
    "Real-time privacy-preserving computer vision system with configurable detection, tracking, and observability."
)

if "run" not in st.session_state:
    st.session_state.run = False

mode = st.sidebar.selectbox("Privacy Mode", ["blur", "pixel", "black"])
record = st.sidebar.checkbox("Record session")
snapshot = st.sidebar.button("Capture snapshot")
start = st.sidebar.button("Start")
stop = st.sidebar.button("Stop")

if start:
    st.session_state.run = True
if stop:
    st.session_state.run = False

frame_slot = st.empty()
col1, col2, col3, col4, col5 = st.columns(5)
fps_ui = col1.empty()
faces_ui = col2.empty()
track_ui = col3.empty()
runtime_ui = col4.empty()
latency_ui = col5.empty()

recognizer = FaceRecognition() if settings.recognition_enabled else None
pipeline = Pipeline(recognizer=recognizer)
cap = VideoCapture(settings.camera_index)
recorder = Recorder()
fps_counter = FPS()

if st.session_state.run:
    while st.session_state.run:
        ret, frame = cap.read()
        if not ret or frame is None:
            continue

        result = pipeline.process(frame, mode)
        fps = fps_counter.tick()

        if record:
            if recorder.writer is None:
                recorder.start(result.frame, fps=max(fps, 1.0))
            recorder.write(result.frame)
        elif recorder.writer is not None:
            recorder.stop()

        if snapshot:
            os.makedirs(settings.snapshots_dir, exist_ok=True)
            snapshot_path = os.path.join(settings.snapshots_dir, f"{int(time.time())}.jpg")
            cv2.imwrite(snapshot_path, result.frame)

        rgb_frame = cv2.cvtColor(result.frame, cv2.COLOR_BGR2RGB)
        frame_slot.image(rgb_frame, channels="RGB", use_container_width=True)

        metrics = pipeline.runtime_metrics()
        fps_ui.metric("FPS", fps)
        faces_ui.metric("Faces", metrics["detections"])
        track_ui.metric("Tracks", metrics["tracks"])
        runtime_ui.metric("Runtime (s)", metrics["runtime_seconds"])
        latency_ui.metric("Avg latency (ms)", metrics["average_latency_ms"])

cap.release()
recorder.stop()
