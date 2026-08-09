"""Tests for EMMA's LLM response guardrails."""

from __future__ import annotations

import unittest

from app.core.interfaces.memory import SessionMemory
from app.services.llm_service import LLMService


class _FakeResponse:
    def __init__(self, text: str) -> None:
        self.text = text
        self.candidates = []


class _FakeChat:
    def __init__(self, responses: list[str]) -> None:
        self._responses = responses

    def send_message(self, prompt: str, generation_config: dict) -> _FakeResponse:
        return _FakeResponse(self._responses.pop(0))


class _FakeClient:
    def __init__(self, responses: list[str]) -> None:
        self.responses = responses
        self.chat_starts = 0

    def start_chat(self, history: list) -> _FakeChat:
        self.chat_starts += 1
        return _FakeChat(self.responses)


class TestLLMService(unittest.TestCase):
    def test_incomplete_clinical_reply_is_trimmed_and_closed(self) -> None:
        service = LLMService(api_key=None)

        reply = service._prepare_reply_for_delivery(
            (
                "For your sore throat, warm salt-water gargles can help. "
                "Regarding the rash, our current clinic knowledge doesn't provide "
                "specific guidance for rashes. It would be best to speak with a "
                "clinician for an accurate assessment. Would"
            ),
            "symptom_check",
        )

        self.assertNotIn("current clinic knowledge", reply.lower())
        self.assertFalse(reply.endswith("Would"))
        self.assertTrue(reply.endswith("Would you like me to help book a visit with a clinician?"))

    def test_generate_retries_once_for_incomplete_model_reply(self) -> None:
        service = LLMService(api_key=None)
        service._build_user_prompt = lambda user_message, intent, retrieved, memory: "Prompt"
        service._client = _FakeClient(
            [
                "I'm sorry to hear you're having a headache. To help me",
                "I'm sorry you're having a headache. Would you like me to help book a visit?",
            ]
        )
        memory = SessionMemory(session_id="test")

        reply = service._generate_blocking("I am having a headache", "symptom_check", [], memory)

        self.assertEqual(
            reply,
            "I'm sorry you're having a headache. Would you like me to help book a visit?",
        )
        self.assertEqual(service._client.chat_starts, 2)

    def test_symptom_fallback_sounds_like_reception_for_sore_throat_and_rash(self) -> None:
        memory = SessionMemory(session_id="test", symptoms=["rash"])

        reply = LLMService._fallback_response(
            "symptom_check",
            [],
            memory,
            "Mine's throat is sore and I have rash.",
        )

        self.assertIn("clinician look", reply)
        self.assertIn("Warm salt-water gargles", reply)
        self.assertIn("book a visit", reply)
        self.assertNotIn("AI", reply)


if __name__ == "__main__":
    unittest.main()
