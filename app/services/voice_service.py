"""Voice Service Implementation.

Combines STT and TTS sub-services behind a unified VoiceService interface.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any
from app.core.interfaces.voice import VoiceService as IVoiceService
from app.services.stt_service import STTService
from app.services.tts_service import TTSService


class VoiceServiceImpl(IVoiceService):
    """Unified implementation of the VoiceService contract."""

    def __init__(self, stt_service: STTService, tts_service: TTSService) -> None:
        self.stt_service = stt_service
        self.tts_service = tts_service

    @property
    def status(self) -> str:
        stt_status = self.stt_service.status
        tts_status = self.tts_service.status
        if stt_status in ("online", "ready") and tts_status in ("online", "ready"):
            return "online"
        if stt_status == "offline" or tts_status == "offline":
            return "offline"
        return "degraded"

    def health_check(self) -> dict[str, Any]:
        return {
            "status": self.status,
            "details": {
                "stt": self.stt_service.health_check(),
                "tts": self.tts_service.health_check(),
            },
        }

    async def transcribe(self, audio_path: str | Path) -> str:
        """Delegate audio transcription asynchronously."""
        return await self.stt_service.transcribe(audio_path)

    async def synthesize(self, text: str) -> str | None:
        """Delegate speech synthesis asynchronously."""
        return await self.tts_service.synthesize(text)
