"""Session-scoped conversational memory.

Tracks dialogue turns and extracts lightweight semantic slots
(symptoms, appointment preferences) so the LLM can refer back to
them naturally on future turns.
"""

from __future__ import annotations

import re
import threading
import time
from collections import defaultdict
from dataclasses import dataclass, field

MAX_TURNS = 16  # keep memory bounded to ~last 8 exchanges


@dataclass
class Turn:
    role: str  # "user" or "assistant"
    content: str
    intent: str | None = None
    timestamp: float = field(default_factory=time.time)

    def to_dict(self) -> dict:
        return {
            "role": self.role,
            "content": self.content,
            "intent": self.intent,
            "timestamp": self.timestamp,
        }


@dataclass
class SessionMemory:
    session_id: str
    turns: list[Turn] = field(default_factory=list)
    symptoms: list[str] = field(default_factory=list)
    appointment_preferences: dict[str, str] = field(default_factory=dict)
    last_intent: str | None = None

    def add_turn(self, turn: Turn) -> None:
        self.turns.append(turn)
        if len(self.turns) > MAX_TURNS:
            # drop oldest, keep most recent
            self.turns = self.turns[-MAX_TURNS:]
        if turn.role == "user" and turn.intent:
            self.last_intent = turn.intent

    def recent_dialogue(self, n: int = 8) -> list[Turn]:
        return self.turns[-n:]

    def summary(self) -> dict:
        return {
            "session_id": self.session_id,
            "symptoms": self.symptoms,
            "appointment_preferences": self.appointment_preferences,
            "last_intent": self.last_intent,
            "turn_count": len(self.turns),
        }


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

_TIME_PATTERNS = [
    r"\btomorrow\b",
    r"\btoday\b",
    r"\bnext week\b",
    r"\bthis (morning|afternoon|evening)\b",
    r"\bon (monday|tuesday|wednesday|thursday|friday|saturday|sunday)\b",
    r"\bat (\d{1,2})(:\d{2})?\s*(am|pm)\b",
]


class MemoryService:
    """Thread-safe in-memory store keyed by session_id."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._sessions: dict[str, SessionMemory] = defaultdict(lambda: SessionMemory(session_id=""))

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
        for sym in _SYMPTOM_VOCAB:
            if sym in lower and sym not in session.symptoms:
                session.symptoms.append(sym)

        for pat in _TIME_PATTERNS:
            m = re.search(pat, lower)
            if m:
                session.appointment_preferences["when"] = m.group(0)
                break
