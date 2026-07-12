"""Text-to-speech service using pyttsx3.

pyttsx3 drives the local OS speech engine (SAPI on Windows, NSSpeech on
macOS, eSpeak on Linux). We render each utterance to a WAV file on disk
and return the path so the browser can play it back over `<audio>`.
"""

from __future__ import annotations

import logging
import threading
import uuid
from pathlib import Path
from typing import Any

logger = logging.getLogger(__name__)


class TTSService:
    def __init__(self, output_dir: str | Path, voice_rate: int = 175, enabled: bool = True) -> None:
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.voice_rate = voice_rate
        self.enabled = enabled
        self._lock = threading.Lock()
        self._engine = None
        self._available = self._probe()

    def _probe(self) -> bool:
        try:
            import pyttsx3  # noqa: F401

            return True
        except Exception as exc:  # pragma: no cover
            logger.warning("pyttsx3 unavailable, TTS disabled: %s", exc)
            return False

    def _build_engine(self) -> Any:
        import pyttsx3

        engine = pyttsx3.init()
        engine.setProperty("rate", self.voice_rate)
        # Prefer a softer / female voice when available — closer to a receptionist tone.
        try:
            for v in engine.getProperty("voices"):
                name = (getattr(v, "name", "") or "").lower()
                if any(k in name for k in ("zira", "samantha", "female", "victoria")):
                    engine.setProperty("voice", v.id)
                    break
        except Exception:
            pass
        return engine

    def synthesize(self, text: str) -> str | None:
        """Render `text` to a WAV file and return its filename (or None on failure)."""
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
