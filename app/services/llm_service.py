"""Gemini LLM orchestration layer.

Builds intent-aware prompts and generates answers asynchronously using a background
thread executor to prevent blocking the event loop.
"""

from __future__ import annotations

import asyncio
import logging
import re
from typing import Any

from app.core.interfaces.agent import AgentService as IAgentService
from app.core.interfaces.memory import SessionMemory, Turn
from app.core.interfaces.rag import RetrievedChunk

try:  # Gemini import is optional at module load time so the app can start without a key.
    import warnings

    with warnings.catch_warnings():
        # google-generativeai prints a FutureWarning urging migration to google-genai;
        # silence it so demos have a clean console.
        warnings.simplefilter("ignore", FutureWarning)
        import google.generativeai as genai
    _GENAI_AVAILABLE = True
except Exception:  # pragma: no cover
    genai = None
    _GENAI_AVAILABLE = False

logger = logging.getLogger(__name__)


SYSTEM_PROMPT = """You are EMMA, the receptionist for a primary-care clinic.

Persona and tone:
- Calm, warm, professional, and concise.
- Speak like a clinic receptionist or front-desk nurse: empathetic, practical, and human.
- Do not call yourself an AI, chatbot, virtual assistant, or model unless the user asks.
- Avoid system phrases such as "retrieved clinic knowledge", "current clinic knowledge",
    or "knowledge base".
- Never sound robotic or clinical. Never lecture.

Hard rules:
- You are NOT a doctor. Do NOT diagnose. Do NOT prescribe specific medications
    or dosages beyond standard over-the-counter guidance.
- If the user describes a medical emergency (chest pain, stroke signs, severe
    bleeding, anaphylaxis, suicidal intent, unconsciousness, severe breathing
    difficulty), stop normal flow, urge them to call emergency services
    immediately, and offer brief first-aid awareness only.
- When the user asks something clinical, ground your response in the clinic guidance.
    If the guidance does not cover part of the concern, say that a clinician should
    check that part and offer to help arrange a visit.
- Never invent facts about the clinic's hours, prices, or policies. Use the
    retrieved policies verbatim where relevant.
- Keep answers complete and brief; 2-3 sentences is ideal for voice.
- Keep replies short for voice unless the user asks for detail.

Behavior:
- Acknowledge prior context naturally when relevant (symptoms the user already
    mentioned, an appointment time they already gave, etc.).
- For symptom messages, answer like reception triage: acknowledge the concern,
    share only clinic-approved self-care or red flags that were provided, and offer
    the next step of booking or speaking with a clinician.
- When booking is requested, ask one missing piece of information at a time
    (date/time, reason, in-person vs telehealth).
- End with a gentle next step or question when appropriate.
- Every reply must be complete. Do not end with an unfinished sentence, dangling word,
    or half question.
"""


_EMERGENCY_RESPONSE = (
    "This sounds like it could be a medical emergency. Please call your local "
    "emergency number right now - for example 911, 112, or your regional service. "
    "Stay on the line with them, sit or lie down somewhere safe, and if someone is "
    "with you, ask them to stay close. I'm here, but emergency responders need to "
    "take over from this point."
)

_CLINICAL_INTENTS = {"symptom_check", "general_health_query", "followup"}
_DANGLING_END_WORDS = {
    "a",
    "an",
    "and",
    "are",
    "as",
    "at",
    "because",
    "but",
    "by",
    "can",
    "could",
    "for",
    "from",
    "have",
    "if",
    "in",
    "is",
    "me",
    "of",
    "or",
    "please",
    "should",
    "so",
    "that",
    "the",
    "to",
    "when",
    "whether",
    "with",
    "would",
    "you",
}
_NEXT_STEP_PATTERNS = (
    "would you like",
    "can i help",
    "could you tell me",
    "please call",
    "please seek",
    "please go",
)


class LLMService(IAgentService):
    """Wraps Gemini with EMMA's prompt orchestration layer."""

    def __init__(
        self,
        api_key: str | None,
        model_name: str = "gemini-2.5-flash",
        temperature: float = 0.4,
        max_output_tokens: int = 700,
    ) -> None:
        self.api_key = api_key
        self.model_name = model_name
        self.temperature = temperature
        self.max_output_tokens = max_output_tokens
        self._client = None

        if api_key and _GENAI_AVAILABLE:
            try:
                genai.configure(api_key=api_key)
                self._client = genai.GenerativeModel(
                    model_name,
                    system_instruction=SYSTEM_PROMPT,
                )
                logger.info("Gemini client initialized (model=%s)", model_name)
            except Exception as exc:  # pragma: no cover
                logger.warning("Gemini init failed, using fallback: %s", exc)
                self._client = None
        else:
            logger.warning(
                "Gemini not configured — running in safe fallback mode. "
                "Set GEMINI_API_KEY for full responses."
            )

    @property
    def status(self) -> str:
        return "online" if self._client is not None else "fallback"

    def health_check(self) -> dict[str, Any]:
        return {
            "status": self.status,
            "details": {
                "model_name": self.model_name,
                "temperature": self.temperature,
                "max_output_tokens": self.max_output_tokens,
                "configured": self.api_key is not None,
            },
        }

    # ----------------------------------------------------------- prompt build

    def _format_history(self, turns: list[Turn]) -> list:
        """Convert session turns into Gemini chat history format."""
        history = []
        # Drop the most recent user turn; it becomes the prompt itself.
        for t in turns[:-1] if turns and turns[-1].role == "user" else turns:
            role = "user" if t.role == "user" else "model"
            history.append({"role": role, "parts": [t.content]})
        return history

    def _build_user_prompt(
        self,
        user_message: str,
        intent: str,
        retrieved: list[RetrievedChunk],
        memory: SessionMemory,
    ) -> str:
        from app.services.rag_service import RAGService  # local import to avoid cycle

        ctx = RAGService.format_context(retrieved)
        symptoms = ", ".join(memory.symptoms) if memory.symptoms else "none recorded"
        prefs = (
            ", ".join(f"{k}={v}" for k, v in memory.appointment_preferences.items())
            if memory.appointment_preferences
            else "none recorded"
        )

        return (
            f"[Detected intent: {intent}]\n"
            f"[Session symptoms so far: {symptoms}]\n"
            f"[Appointment preferences so far: {prefs}]\n\n"
            f"[Clinic guidance]\n{ctx}\n\n"
            f"[User message]\n{user_message}\n\n"
            "Respond as EMMA following the rules. Use the clinic guidance when it applies, "
            "and acknowledge prior context naturally if relevant. Return a complete answer."
        )

    # ------------------------------------------------------------- inference

    async def generate(
        self,
        user_message: str,
        intent: str,
        is_emergency: bool,
        retrieved: list[RetrievedChunk],
        memory: SessionMemory,
    ) -> str:
        if is_emergency:
            return _EMERGENCY_RESPONSE

        loop = asyncio.get_running_loop()
        return await loop.run_in_executor(
            None,
            self._generate_blocking,
            user_message,
            intent,
            retrieved,
            memory,
        )

    def _generate_blocking(
        self,
        user_message: str,
        intent: str,
        retrieved: list[RetrievedChunk],
        memory: SessionMemory,
    ) -> str:
        if self._client is None:
            return self._fallback_response(intent, retrieved, memory, user_message)

        prompt = self._build_user_prompt(user_message, intent, retrieved, memory)
        history = self._format_history(memory.turns)

        try:
            text, finish_reason = self._request_gemini_response(prompt, history)
            if self._looks_incomplete(text) or finish_reason == "MAX_TOKENS":
                logger.warning(
                    "Gemini reply looked incomplete (finish_reason=%s); retrying once.",
                    finish_reason or "unknown",
                )
                retry_prompt = (
                    f"{prompt}\n\n"
                    "[Completion guard]\n"
                    "Your previous answer was incomplete. Return one fresh, complete "
                    "2-3 sentence receptionist response from the beginning. End with a "
                    "full sentence or question."
                )
                text, finish_reason = self._request_gemini_response(retry_prompt, history)

            reply = self._prepare_reply_for_delivery(text, intent)
            if reply:
                return reply

            logger.warning(
                "Gemini reply still incomplete after cleanup (finish_reason=%s); using fallback.",
                finish_reason or "unknown",
            )
            return self._fallback_response(intent, retrieved, memory, user_message)
        except Exception as exc:
            logger.exception("Gemini generation failed: %s", exc)
            return self._fallback_response(intent, retrieved, memory, user_message)

    def _request_gemini_response(self, prompt: str, history: list) -> tuple[str, str | None]:
        chat = self._client.start_chat(history=history)
        response = chat.send_message(
            prompt,
            generation_config={
                "temperature": self.temperature,
                "max_output_tokens": self.max_output_tokens,
            },
        )
        text = self._extract_response_text(response)
        return text, self._finish_reason_name(response)

    @staticmethod
    def _extract_response_text(response: Any) -> str:
        try:
            return (response.text or "").strip()
        except Exception:
            candidates = getattr(response, "candidates", None) or []
            if not candidates:
                return ""
            content = getattr(candidates[0], "content", None)
            parts = getattr(content, "parts", None) or []
            return " ".join(str(getattr(part, "text", "") or "") for part in parts).strip()

    @staticmethod
    def _finish_reason_name(response: Any) -> str | None:
        candidates = getattr(response, "candidates", None) or []
        if not candidates:
            return None
        reason = getattr(candidates[0], "finish_reason", None)
        if reason is None:
            return None
        return getattr(reason, "name", str(reason))

    def _prepare_reply_for_delivery(self, text: str, intent: str) -> str:
        text = self._receptionistize_text(text)
        if not text:
            return ""
        if not self._looks_incomplete(text):
            return text

        trimmed = self._trim_to_last_complete_sentence(text)
        if not trimmed:
            return ""
        if intent in _CLINICAL_INTENTS and not self._has_next_step(trimmed):
            trimmed = f"{trimmed} Would you like me to help book a visit with a clinician?"
        return "" if self._looks_incomplete(trimmed) else trimmed

    @staticmethod
    def _receptionistize_text(text: str) -> str:
        text = re.sub(r"\s+", " ", (text or "").strip())
        if not text:
            return ""

        text = re.sub(r"\bAs an AI[^.?!]*[.?!]\s*", "", text, flags=re.IGNORECASE)
        text = re.sub(
            r"\bour current clinic knowledge (doesn't|does not) provide specific guidance "
            r"for [^.?!]+[.?!]",
            "That part should be checked by a clinician.",
            text,
            flags=re.IGNORECASE,
        )
        text = re.sub(
            r"\b(current|retrieved) clinic knowledge (doesn't|does not) cover [^.?!]+[.?!]",
            "That part should be checked by a clinician.",
            text,
            flags=re.IGNORECASE,
        )
        text = text.replace("EMMA-Lite, your AI healthcare receptionist", "Emma at the clinic")
        text = text.replace("EMMA, your AI healthcare receptionist", "Emma at the clinic")
        return re.sub(r"\s+", " ", text).strip()

    @staticmethod
    def _looks_incomplete(text: str) -> bool:
        stripped = (text or "").strip()
        if not stripped:
            return True

        normalized = stripped.rstrip(" '\"\u2019\u201d)]}")
        if not normalized:
            return True

        word_match = re.search(r"([A-Za-z']+)$", normalized)
        if word_match and word_match.group(1).strip("'").lower() in _DANGLING_END_WORDS:
            return True
        return normalized[-1] not in ".!?"

    @staticmethod
    def _trim_to_last_complete_sentence(text: str) -> str:
        last_end = max(text.rfind("."), text.rfind("!"), text.rfind("?"))
        if last_end < 0:
            return ""
        return text[: last_end + 1].strip()

    @staticmethod
    def _has_next_step(text: str) -> bool:
        lower = text.lower()
        return any(pattern in lower for pattern in _NEXT_STEP_PATTERNS) or lower.endswith("?")

    @staticmethod
    def _first_guidance_sentence(text: str) -> str:
        cleaned_lines = []
        for line in (text or "").splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            cleaned_lines.append(line.lstrip("- ").strip())

        cleaned = re.sub(r"\s+", " ", " ".join(cleaned_lines)).strip()
        if not cleaned:
            return ""

        match = re.search(r"(.+?[.!?])(?:\s|$)", cleaned)
        sentence = match.group(1) if match else cleaned
        return sentence[:240].rstrip()

    # --------------------------------------------------------------- fallback

    @staticmethod
    def _fallback_response(
        intent: str,
        retrieved: list[RetrievedChunk],
        memory: SessionMemory | None = None,
        user_message: str = "",
    ) -> str:
        """Deterministic graceful response when Gemini is unavailable."""
        context = " ".join(
            part
            for part in [
                user_message,
                " ".join(memory.symptoms) if memory is not None else "",
            ]
            if part
        ).lower()

        if intent == "greeting":
            return "Hello, this is Emma at the clinic. How can I help today?"

        if intent == "appointment_booking":
            return (
                "Of course, I can help with that. Which day and roughly what time would "
                "work for you, and would you prefer in-person or telehealth?"
            )

        if intent in _CLINICAL_INTENTS:
            has_sore_throat = "sore throat" in context or (
                "throat" in context and any(word in context for word in ("sore", "hurts", "pain"))
            )
            has_rash = "rash" in context

            if has_sore_throat and has_rash:
                return (
                    "I'm sorry your throat is sore, and the rash is worth having a "
                    "clinician look at. Warm salt-water gargles, lozenges, and fluids "
                    "can help with the sore throat; please get medical help promptly "
                    "if you have fever, swollen glands, white patches on the tonsils, "
                    "severe one-sided pain, trouble swallowing saliva, or symptoms "
                    "lasting more than 7 days. Would you like me to help book a visit?"
                )

            if has_sore_throat:
                return (
                    "I'm sorry your throat is sore. Warm salt-water gargles, lozenges, "
                    "and fluids can help, but please arrange care if you have fever, "
                    "swollen glands, white patches on the tonsils, severe one-sided "
                    "pain, trouble swallowing saliva, or symptoms lasting more than "
                    "7 days. Would you like me to help book a visit?"
                )

            if has_rash:
                return (
                    "I'm sorry you're dealing with a rash. A clinician should take a "
                    "look, especially if it is spreading, painful, blistering, or comes "
                    "with fever or swelling. Would you like me to help book a visit?"
                )

            if retrieved:
                snippet = LLMService._first_guidance_sentence(retrieved[0].text)
                if snippet:
                    return (
                        f"I'm sorry you're dealing with that. {snippet} "
                        "Would you like me to help arrange a visit with a clinician?"
                    )

            return (
                "I'm sorry you're dealing with that. A clinician can review your symptoms "
                "and advise you properly. Would you like me to help book a visit?"
            )
        if intent == "greeting":
            return (
                "Hi, I'm EMMA, the clinic's virtual receptionist. "
                "How can I help you today — booking, a symptom, or a general question?"
            )
        if intent == "appointment_booking":
            return (
                "I can help with booking. Could you tell me which day and roughly "
                "what time works for you, and whether you'd prefer in-person or telehealth?"
            )
        if retrieved:
            snippet = retrieved[0].text.split("\n")[0][:200]
            return (
                f"Here's what I found in our clinic information: {snippet} "
                "If you'd like, I can connect you with a clinician for more detail."
            )
        return (
            "I want to make sure I give you accurate information. Could you tell me "
            "a little more about what's going on, or whether you'd like to book a visit?"
        )
