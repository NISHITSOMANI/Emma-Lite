"""Text-to-speech service using pyttsx3.

Uses an executor thread to run the synchronous pyttsx3 speech engine calls
without blocking the main event loop.
"""

from __future__ import annotations

import asyncio
import logging
import threading
import uuid
from pathlib import Path
from typing import Any

logger = logging.getLogger(__name__)


class TTSService:
    """Non-blocking pyttsx3 text-to-speech service."""

    def __init__(self, output_dir: str | Path, voice_rate: int = 175, enabled: bool = True) -> None:
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.voice_rate = voice_rate
        self.enabled = enabled
        self._lock = threading.Lock()
        self._engine = None
        self._available = self._probe()

    @property
    def status(self) -> str:
        if not self.enabled:
            return "disabled"
        return "online" if self._available else "unavailable"

    def health_check(self) -> dict[str, Any]:
        return {
            "status": self.status,
            "details": {
                "voice_rate": self.voice_rate,
                "enabled": self.enabled,
                "available": self._available,
            },
        }

    def _probe(self) -> bool:
        try:
            import pyttsx3  # noqa: F401

            return True
        except Exception as exc:
            logger.warning("pyttsx3 unavailable, TTS disabled: %s", exc)
            return False

    def _build_engine(self) -> Any:
        import pyttsx3

        engine = pyttsx3.init()
        engine.setProperty("rate", self.voice_rate)
        try:
            for v in engine.getProperty("voices"):
                name = (getattr(v, "name", "") or "").lower()
                if any(k in name for k in ("zira", "samantha", "female", "victoria")):
                    engine.setProperty("voice", v.id)
                    break
        except Exception:
            pass
        return engine

    async def synthesize(self, text: str) -> str | None:
        """Render text to WAV asynchronously by offloading to an executor."""
        loop = asyncio.get_running_loop()
        return await loop.run_in_executor(None, self._synthesize_blocking, text)

    def _synthesize_blocking(self, text: str) -> str | None:
        if not self.enabled or not self._available or not text or not text.strip():
            return None

        filename = f"emma_{uuid.uuid4().hex}.wav"
        out_path = self.output_dir / filename
        # pyttsx3 is not thread-safe; serialize calls.
        with self._lock:
            try:
                engine = self._build_engine()
                engine.save_to_file(text, str(out_path))
                engine.runAndWait()
                try:
                    engine.stop()
                except Exception:
                    pass
            except Exception as exc:
                logger.warning("TTS synthesis failed: %s", exc)
                return None

        if not out_path.exists() or out_path.stat().st_size == 0:
            return None
        return filename
