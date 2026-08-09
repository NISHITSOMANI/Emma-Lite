"""Session-scoped conversational memory.

Tracks dialogue turns and extracts lightweight semantic slots
(symptoms, appointment preferences) so the LLM can refer back to
them naturally on future turns.
"""

from __future__ import annotations

import re
import threading
from collections import defaultdict
from typing import Any

from app.core.interfaces.memory import MemoryService as IMemoryService
from app.core.interfaces.memory import SessionMemory, Turn

# Patterns for lightweight slot extraction.
_SYMPTOM_VOCAB = [
    "fever",
    "cough",
    "headache",
    "sore throat",
    "runny nose",
    "nausea",
    "vomiting",
    "diarrhea",
    "rash",
    "dizziness",
    "fatigue",
    "chest pain",
    "back pain",
    "stomach pain",
    "abdominal pain",
    "shortness of breath",
    "chills",
    "body ache",
    "joint pain",
    "ear pain",
    "earache",
]

_SYMPTOM_ALIASES = {
    "sore throat": [
        r"\b(?:my|mine'?s|the)?\s*throat\s+(?:is\s+)?(?:sore|hurts|painful)\b",
        r"\b(?:pain|soreness)\s+in\s+(?:my\s+)?throat\b",
    ],
}

_TIME_PATTERNS = [
    r"\btomorrow\b",
    r"\btoday\b",
    r"\bnext week\b",
    r"\bthis (morning|afternoon|evening)\b",
    r"\bon (monday|tuesday|wednesday|thursday|friday|saturday|sunday)\b",
    r"\bat (\d{1,2})(:\d{2})?\s*(am|pm)\b",
]


class MemoryService(IMemoryService):
    """Thread-safe in-memory store keyed by session_id."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._sessions: dict[str, SessionMemory] = defaultdict(lambda: SessionMemory(session_id=""))

    @property
    def status(self) -> str:
        return "online"

    def health_check(self) -> dict[str, Any]:
        with self._lock:
            sessions_count = len(self._sessions)
        return {
            "status": self.status,
            "details": {
                "active_sessions": sessions_count
            }
        }

    def get(self, session_id: str) -> SessionMemory:
        with self._lock:
            if session_id not in self._sessions:
                self._sessions[session_id] = SessionMemory(session_id=session_id)
            return self._sessions[session_id]

    def reset(self, session_id: str) -> None:
        with self._lock:
            self._sessions[session_id] = SessionMemory(session_id=session_id)

    def record_user(self, session_id: str, content: str, intent: str | None) -> SessionMemory:
        session = self.get(session_id)
        session.add_turn(Turn(role="user", content=content, intent=intent))
        self._extract_slots(session, content)
        return session

    def record_assistant(self, session_id: str, content: str) -> SessionMemory:
        session = self.get(session_id)
        session.add_turn(Turn(role="assistant", content=content))
        return session

    # ---------------------------------------------------------------- slots

    @staticmethod
    def _extract_slots(session: SessionMemory, text: str) -> None:
        lower = text.lower()
        for symptom, patterns in _SYMPTOM_ALIASES.items():
            if symptom in session.symptoms:
                continue
            if any(re.search(pattern, lower) for pattern in patterns):
                session.symptoms.append(symptom)

        for sym in _SYMPTOM_VOCAB:
            if sym in lower and sym not in session.symptoms:
                session.symptoms.append(sym)

        for pat in _TIME_PATTERNS:
            m = re.search(pat, lower)
            if m:
                session.appointment_preferences["when"] = m.group(0)
                break
