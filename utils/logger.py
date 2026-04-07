from __future__ import annotations

import logging
from pathlib import Path

from runtime_settings import settings


def get_logger(name: str = "privacy_ai") -> logging.Logger:
    settings.ensure_runtime_dirs()

    logger = logging.getLogger(name)
    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)
    logger.propagate = False

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )
    file_handler = logging.FileHandler(Path(settings.logs_dir) / "system.log")
    stream_handler = logging.StreamHandler()

    file_handler.setFormatter(formatter)
    stream_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(stream_handler)
    return logger
