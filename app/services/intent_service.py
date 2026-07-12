"""Lightweight intent classifier.

Combines fast rule-based matching (so the UI can react in <10ms) with
emergency-keyword detection. Returns a structured result the orchestrator
can use to choose prompt templates and emergency flows.
"""

from __future__ import annotations

import re
from collections.abc import Iterable
from dataclasses import dataclass, field

INTENTS = (
    "emergency",
    "symptom_check",
    "appointment_booking",
    "greeting",
    "followup",
    "general_health_query",
)

# Patterns ordered by priority. Emergency always wins.
_EMERGENCY_PATTERNS = [
    r"\bchest pain\b",
    r"\bcan'?t breathe\b",
    r"\bcannot breathe\b",
    r"\bdifficulty breathing\b",
    r"\bshortness of breath\b.*\b(severe|sudden)\b",
    r"\bunconscious\b",
    r"\bunresponsive\b",
    r"\bsevere bleeding\b",
    r"\bbleeding heavily\b",
    r"\bstroke\b",
    r"\bface (is )?drooping\b",
    r"\bslurred speech\b",
    r"\bseizure\b",
    r"\banaphylaxis\b",
    r"\bthroat (is )?closing\b",
    r"\bsuicid(e|al)\b",
    r"\bharm (myself|others)\b",
    r"\boverdose\b",
]

_APPOINTMENT_PATTERNS = [
    r"\bbook (an? )?appointment\b",
    r"\bschedule (an? )?appointment\b",
    r"\breschedul",
    r"\bcancel (my )?appointment\b",
    r"\bavailable slot",
    r"\bsee (a )?(doctor|gp|specialist)\b",
    r"\bvisit (the )?(clinic|doctor)\b",
]

_GREETING_PATTERNS = [
    r"^\s*(hi|hello|hey|good (morning|afternoon|evening)|namaste)\b",
    r"^\s*(how are you|what'?s up)\b",
]

_SYMPTOM_PATTERNS = [
    r"\bi have\b",
    r"\bi'?ve been\b",
    r"\bi feel\b",
    r"\bi'?m feeling\b",
    r"\bmy (head|throat|stomach|back|chest|leg|arm|ear|eye)\b",
    r"\b(fever|cough|headache|nausea|vomit|rash|dizzy|sore throat|fatigue|pain)\b",
]

_FOLLOWUP_PATTERNS = [
    r"\b(also|and what about|what else|tell me more|continue|go on)\b",
    r"^\s*(yes|yeah|yep|sure|okay|ok|no|nope)\b\s*\??\s*$",
]


@dataclass
class IntentResult:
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


class IntentService:
    """Rule-based intent router with emergency override."""

    def classify(self, text: str) -> IntentResult:
        if not text or not text.strip():
            return IntentResult(intent="general_health_query", confidence=0.2)

        lower = text.lower().strip()

        matches = list(self._find_matches(lower, _EMERGENCY_PATTERNS))
        if matches:
            return IntentResult(
                intent="emergency",
                confidence=0.99,
                matched_keywords=matches,
                is_emergency=True,
            )

        matches = list(self._find_matches(lower, _APPOINTMENT_PATTERNS))
        if matches:
            return IntentResult(
                intent="appointment_booking",
                confidence=0.9,
                matched_keywords=matches,
            )

        matches = list(self._find_matches(lower, _GREETING_PATTERNS))
        if matches and len(lower.split()) <= 6:
            return IntentResult(
                intent="greeting",
                confidence=0.85,
                matched_keywords=matches,
            )

        matches = list(self._find_matches(lower, _SYMPTOM_PATTERNS))
        if matches:
            return IntentResult(
                intent="symptom_check",
                confidence=0.8,
                matched_keywords=matches,
            )

        matches = list(self._find_matches(lower, _FOLLOWUP_PATTERNS))
        if matches:
            return IntentResult(
                intent="followup",
                confidence=0.6,
                matched_keywords=matches,
            )

        return IntentResult(intent="general_health_query", confidence=0.4)

    @staticmethod
    def _find_matches(text: str, patterns: Iterable[str]) -> Iterable[str]:
        for pat in patterns:
            m = re.search(pat, text)
            if m:
                yield m.group(0)
