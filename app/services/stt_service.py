"""Speech-to-text service powered by OpenAI Whisper (local).

The Whisper model is loaded lazily on first use so the Flask app starts
quickly; once loaded it is cached in-process for the lifetime of the server.
"""

from __future__ import annotations

import logging
import threading
from pathlib import Path
from typing import Any

logger = logging.getLogger(__name__)


class STTService:
    def __init__(self, model_size: str = "base") -> None:
        self.model_size = model_size
        self._model = None
        self._lock = threading.Lock()

    def _ensure_loaded(self) -> Any:
        if self._model is not None:
            return self._model
        with self._lock:
            if self._model is None:
                import whisper  # local import keeps startup fast

                logger.info("Loading Whisper model: %s", self.model_size)
                self._model = whisper.load_model(self.model_size)
                logger.info("Whisper model loaded.")
        return self._model

    def transcribe(self, audio_path: str | Path) -> str:
        model = self._ensure_loaded()
        audio_path = str(audio_path)
        # fp16 disabled to keep CPU paths happy; language hint helps stability.
        result = model.transcribe(audio_path, fp16=False)
        text = (result.get("text") or "").strip()
        return text
