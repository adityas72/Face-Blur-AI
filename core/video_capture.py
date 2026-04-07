from __future__ import annotations

import threading

import cv2


class VideoCapture:
    def __init__(self, index: int = 0):
        self.cap = cv2.VideoCapture(index)
        self.ret = False
        self.frame = None
        self.running = True
        self.lock = threading.Lock()
        self.thread = threading.Thread(target=self.update, daemon=True)
        self.thread.start()

    def update(self):
        while self.running:
            ret, frame = self.cap.read()
            with self.lock:
                self.ret = ret
                self.frame = None if frame is None else frame.copy()

    def read(self):
        with self.lock:
            frame = None if self.frame is None else self.frame.copy()
            return self.ret, frame

    def release(self):
        self.running = False
        if self.thread.is_alive():
            self.thread.join(timeout=1.0)
        self.cap.release()
