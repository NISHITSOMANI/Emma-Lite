"""Intent classifier service interface.

Defines the structure for intent classification results and the intent service contract.
"""

from __future__ import annotations

from abc import abstractmethod
from dataclasses import dataclass, field
from app.core.interfaces.base import BaseService


@dataclass
class IntentResult:
    """Structure for classified user message intents."""

    intent: str
    confidence: float
    matched_keywords: list[str] = field(default_factory=list)
    is_emergency: bool = False

    def to_dict(self) -> dict:
        return {
            "intent": self.intent,
            "confidence": round(self.confidence, 2),
            "matched_keywords": self.matched_keywords,
            "is_emergency": self.is_emergency,
        }


class IntentService(BaseService):
    """Abstract interface for user input intent classification."""

    @abstractmethod
    def classify(self, text: str) -> IntentResult:
        """Classify the intent of user text."""
        pass
