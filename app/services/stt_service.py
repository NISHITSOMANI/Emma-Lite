"""Speech-to-text service powered by OpenAI Whisper (local).

Uses a background thread executor to prevent local CPU model inference
from blocking the main asyncio event loop.
"""

from __future__ import annotations

import asyncio
import logging
import threading
from pathlib import Path
from typing import Any

logger = logging.getLogger(__name__)


class STTService:
    """Non-blocking Whisper speech-to-text service."""

    def __init__(self, model_size: str = "base") -> None:
        self.model_size = model_size
        self._model = None
        self._lock = threading.Lock()

    @property
    def status(self) -> str:
        return "online" if self._model is not None else "ready"

    def health_check(self) -> dict[str, Any]:
        return {
            "status": self.status,
            "details": {
                "model_size": self.model_size,
                "loaded": self._model is not None,
            },
        }

    def _ensure_loaded(self) -> Any:
        if self._model is not None:
            return self._model
        with self._lock:
            if self._model is None:
                import whisper

                logger.info("Loading Whisper model: %s", self.model_size)
                self._model = whisper.load_model(self.model_size)
                logger.info("Whisper model loaded.")
        return self._model

    async def transcribe(self, audio_path: str | Path) -> str:
        """Transcribe audio asynchronously by offloading to an executor."""
        loop = asyncio.get_running_loop()
        return await loop.run_in_executor(None, self._transcribe_blocking, audio_path)

    def _transcribe_blocking(self, audio_path: str | Path) -> str:
        model = self._ensure_loaded()
        audio_path = str(audio_path)
        # fp16 disabled to keep CPU paths happy; language hint helps stability.
        result = model.transcribe(audio_path, fp16=False)
        text = (result.get("text") or "").strip()
        return text
