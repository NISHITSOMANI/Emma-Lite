"""Gemini LLM orchestration layer.

Builds intent-aware prompts that inject:
  - retrieved healthcare knowledge (RAG)
  - session memory (symptoms, appointment preferences, last turns)
  - safety guardrails

Falls back to a deterministic safe response if the Gemini API is unavailable
(no API key, network failure, etc.) — this keeps demos resilient.
"""

from __future__ import annotations

import logging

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

from .memory_service import SessionMemory, Turn
from .rag_service import RetrievedChunk

logger = logging.getLogger(__name__)


SYSTEM_PROMPT = """You are EMMA, an AI healthcare receptionist for a primary-care clinic.

Persona and tone:
- Calm, warm, professional, and concise.
- You speak the way a trained front-desk nurse would: empathetic but factual.
- Never sound robotic or clinical. Never lecture.

Hard rules:
- You are NOT a doctor. Do NOT diagnose. Do NOT prescribe specific medications
    or dosages beyond standard over-the-counter guidance.
- If the user describes a medical emergency (chest pain, stroke signs, severe
    bleeding, anaphylaxis, suicidal intent, unconsciousness, severe breathing
    difficulty), stop normal flow, urge them to call emergency services
    immediately, and offer brief first-aid awareness only.
- When the user asks something clinical, ground your response in the retrieved clinic
    knowledge. If the knowledge does not cover it, say so honestly and recommend
    speaking to a clinician.
- Never invent facts about the clinic's hours, prices, or policies. Use the
    retrieved policies verbatim where relevant.
- Keep replies short for voice: 2–4 sentences in most cases, unless the user asks for detail.

Behavior:
- Acknowledge prior context naturally when relevant (symptoms the user already
    mentioned, an appointment time they already gave, etc.).
- When booking is requested, ask one missing piece of information at a time
    (date/time, reason, in-person vs telehealth).
- End with a gentle next step or question when appropriate.
"""


_EMERGENCY_RESPONSE = (
    "This sounds like it could be a medical emergency. Please call your local "
    "emergency number right now — for example 911, 112, or your regional service. "
    "Stay on the line with them, sit or lie down somewhere safe, and if someone is "
    "with you, ask them to stay close. I'm here, but emergency responders need to "
    "take over from this point."
)


class LLMService:
    """Wraps Gemini with EMMA's prompt orchestration layer."""

    def __init__(
        self,
        api_key: str | None,
        model_name: str = "gemini-2.5-flash",
        temperature: float = 0.4,
        max_output_tokens: int = 400,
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
        from .rag_service import RAGService  # local import to avoid cycle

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
            f"[Retrieved clinic knowledge]\n{ctx}\n\n"
            f"[User message]\n{user_message}\n\n"
            "Respond as EMMA following the rules. Use the retrieved clinic knowledge "
            "when it applies, and acknowledge prior context naturally if relevant."
        )

    # ------------------------------------------------------------- inference

    def generate(
        self,
        user_message: str,
        intent: str,
        is_emergency: bool,
        retrieved: list[RetrievedChunk],
        memory: SessionMemory,
    ) -> str:
        if is_emergency:
            return _EMERGENCY_RESPONSE

        if self._client is None:
            return self._fallback_response(intent, retrieved)

        prompt = self._build_user_prompt(user_message, intent, retrieved, memory)
        history = self._format_history(memory.turns)

        try:
            chat = self._client.start_chat(history=history)
            response = chat.send_message(
                prompt,
                generation_config={
                    "temperature": self.temperature,
                    "max_output_tokens": self.max_output_tokens,
                },
            )
            text = (response.text or "").strip()
            if not text:
                return self._fallback_response(intent, retrieved)
            return text
        except Exception as exc:
            logger.exception("Gemini generation failed: %s", exc)
            return self._fallback_response(intent, retrieved)

    # --------------------------------------------------------------- fallback

    @staticmethod
    def _fallback_response(intent: str, retrieved: list[RetrievedChunk]) -> str:
        """Deterministic graceful response when Gemini is unavailable."""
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
