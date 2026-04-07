from __future__ import annotations

import os

from runtime_settings import settings
from utils.logger import get_logger


logger = get_logger(__name__)


class FaceRecognition:
    def __init__(self, known_faces_dir: str | None = None):
        try:
            import face_recognition as face_recognition_lib
        except ImportError:
            face_recognition_lib = None

        self.face_recognition = face_recognition_lib
        self.known_faces_dir = known_faces_dir or settings.known_faces_dir
        self.encodings = []
        self.names = []
        if self.face_recognition is None:
            logger.warning("face_recognition dependency is not installed; recognition disabled")
        else:
            self._load_known_faces()

    def _load_known_faces(self) -> None:
        if self.face_recognition is None:
            return
        if not os.path.isdir(self.known_faces_dir):
            logger.info("Known faces directory not found at %s", self.known_faces_dir)
            return

        for file_name in os.listdir(self.known_faces_dir):
            image_path = os.path.join(self.known_faces_dir, file_name)
            image = self.face_recognition.load_image_file(image_path)
            encodings = self.face_recognition.face_encodings(image)
            if not encodings:
                continue

            self.encodings.append(encodings[0])
            self.names.append(os.path.splitext(file_name)[0])

        logger.info("Loaded %s known face embeddings", len(self.encodings))

    def recognize(self, frame, tracks):
        if self.face_recognition is None or not self.encodings:
            return {}

        rgb_frame = frame[:, :, ::-1]
        locations = []
        valid_tracks = []
        for x, y, w, h, track_id in tracks:
            locations.append((y, x + w, y + h, x))
            valid_tracks.append(track_id)

        if not locations:
            return {}

        encodings = self.face_recognition.face_encodings(rgb_frame, locations)
        results = {}
        for track_id, encoding in zip(valid_tracks, encodings):
            matches = self.face_recognition.compare_faces(self.encodings, encoding)
            label = "Unknown"
            if True in matches:
                label = self.names[matches.index(True)]
            results[track_id] = label
        return results
