"""Memory service interface.

Defines the structure for session dialogue turns and the memory management service contract.
"""

from __future__ import annotations

import time
from abc import abstractmethod
from dataclasses import dataclass, field
from app.core.interfaces.base import BaseService


@dataclass
class Turn:
    """Represents a single conversational turn (user or assistant)."""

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
    """Holds conversation history and extracted clinical/appointment slots."""

    session_id: str
    turns: list[Turn] = field(default_factory=list)
    symptoms: list[str] = field(default_factory=list)
    appointment_preferences: dict[str, str] = field(default_factory=dict)
    last_intent: str | None = None

    def add_turn(self, turn: Turn) -> None:
        self.turns.append(turn)
        # Bounded context to ~last 8 exchanges (16 turns)
        if len(self.turns) > 16:
            self.turns = self.turns[-16:]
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


class MemoryService(BaseService):
    """Abstract interface for session-scoped memory storage and slot extraction."""

    @abstractmethod
    def get(self, session_id: str) -> SessionMemory:
        """Retrieve the SessionMemory object for the given session ID."""
        pass

    @abstractmethod
    def reset(self, session_id: str) -> None:
        """Reset the conversation memory for the given session ID."""
        pass

    @abstractmethod
    def record_user(self, session_id: str, content: str, intent: str | None) -> SessionMemory:
        """Record a user utterance and extract semantic slots."""
        pass

    @abstractmethod
    def record_assistant(self, session_id: str, content: str) -> SessionMemory:
        """Record an assistant response."""
        pass
