"""Voice service interface.

Handles speech-to-text (STT) transcription and text-to-speech (TTS) synthesis.
"""

from __future__ import annotations

from abc import abstractmethod
from pathlib import Path
from app.core.interfaces.base import BaseService


class VoiceService(BaseService):
    """Abstract interface for speech transcription and synthesis."""

    @abstractmethod
    async def transcribe(self, audio_path: str | Path) -> str:
        """Transcribe an audio file into text asynchronously."""
        pass

    @abstractmethod
    async def synthesize(self, text: str) -> str | None:
        """Synthesize text into a speech audio file and return the filename asynchronously."""
        pass
