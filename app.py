"""EMMA-Lite Flask entrypoint.

Refactored under Phase 1 to support an async-first architecture:
- Single global asyncio event loop running in a background thread.
- Decoupled Services registered and resolved via ServiceRegistry DI container.
- Pub/Sub EventBus managing inter-service events asynchronously.
- Automatic Plugin Discovery scanning and loading manifests.
"""

from __future__ import annotations

import logging
import os
import tempfile
import time
import uuid
from logging.handlers import RotatingFileHandler
from pathlib import Path

from flask import (
    Flask,
    jsonify,
    render_template,
    request,
    send_from_directory,
    session,
)
from werkzeug.exceptions import HTTPException

# 1. Configuration import
from app.config import config

# 2. Core architecture imports
from app.core.loop import start_global_loop, run_coro
from app.core.registry import registry
from app.core.events import EventBus, Event
from app.core.plugins import PluginManager

# 3. Service interfaces
from app.core.interfaces.intent import IntentService, IntentResult
from app.core.interfaces.memory import MemoryService, SessionMemory
from app.core.interfaces.rag import RAGService
from app.core.interfaces.agent import AgentService
from app.core.interfaces.voice import VoiceService
from app.core.interfaces.tool import ToolService

# 4. Concrete service implementations
from app.services.intent_service import IntentService as IntentServiceImpl
from app.services.memory_service import MemoryService as MemoryServiceImpl
from app.services.rag_service import RAGService as RAGServiceImpl
from app.services.llm_service import LLMService as LLMServiceImpl
from app.services.voice_service import VoiceServiceImpl
from app.services.stt_service import STTService as STTServiceImpl
from app.services.tts_service import TTSService as TTSServiceImpl
from app.services.tool_service import ToolService as ToolServiceImpl

# ---------------------------------------------------------------- logging setup

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s — %(message)s",
)
logger = logging.getLogger("emma")

BASE_DIR = Path(__file__).resolve().parent
LOG_DIR = BASE_DIR / "logs"
KB_DIR = BASE_DIR / "knowledge_base"
RAG_CACHE_DIR = BASE_DIR / "rag" / "cache"
TTS_DIR = BASE_DIR / "app" / "static" / "tts"
PLUGINS_DIR = BASE_DIR / "plugins"

TTS_DIR.mkdir(parents=True, exist_ok=True)
LOG_DIR.mkdir(parents=True, exist_ok=True)
PLUGINS_DIR.mkdir(parents=True, exist_ok=True)

file_handler = RotatingFileHandler(
    LOG_DIR / "emma.log",
    maxBytes=1_000_000,
    backupCount=3,
    encoding="utf-8",
)
file_handler.setLevel(logging.INFO)
file_handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(name)s — %(message)s"))

stream_handler = logging.StreamHandler()
stream_handler.setLevel(logging.INFO)
stream_handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(name)s — %(message)s"))

app = Flask(
    __name__,
    template_folder=str(BASE_DIR / "app" / "templates"),
    static_folder=str(BASE_DIR / "app" / "static"),
)
app.secret_key = config.flask_secret_key

root_logger = logging.getLogger()
root_logger.setLevel(logging.INFO)
root_logger.handlers.clear()
root_logger.addHandler(stream_handler)
root_logger.addHandler(file_handler)

# ------------------------------------------------------------- runtime & DI setup

# Start background asyncio event loop thread
global_loop = start_global_loop()

# Initialize and start unified event bus
event_bus = EventBus()
event_bus.start(global_loop)
registry.register(EventBus, event_bus)

# Example subscriber registrations (Task 1.2.1 / 1.2.2)
def setup_event_subscribers(eb: EventBus) -> None:
    def on_voice_transcribed(evt: Event) -> None:
        logger.info("[EVENT] User input received/transcribed: '%s' (Source: %s)", evt.payload.get("transcript"), evt.source)

    def on_assistant_responded(evt: Event) -> None:
        logger.info("[EVENT] Assistant response generated: '%s'", evt.payload.get("reply"))

    def on_error_occurred(evt: Event) -> None:
        logger.error("[EVENT] Pipeline error captured in service %s: %s", evt.payload.get("service"), evt.payload.get("error"))

    eb.subscribe("voice.transcribed", on_voice_transcribed)
    eb.subscribe("user.spoke", on_voice_transcribed)
    eb.subscribe("assistant.responded", on_assistant_responded)
    eb.subscribe("error.occurred", on_error_occurred)

setup_event_subscribers(event_bus)

# Instantiate and register service implementations
registry.register(IntentService, IntentServiceImpl())
registry.register(MemoryService, MemoryServiceImpl())
registry.register(
    RAGService,
    RAGServiceImpl(
        kb_dir=KB_DIR,
        cache_dir=RAG_CACHE_DIR,
        embeddings_model=config.embeddings_model,
    ),
)
registry.register(
    AgentService,
    LLMServiceImpl(
        api_key=config.gemini_api_key,
        model_name=config.gemini_model,
    ),
)

stt_impl = STTServiceImpl(model_size=config.whisper_model)
tts_impl = TTSServiceImpl(
    output_dir=TTS_DIR,
    enabled=config.feature_flags.get("tts_enabled", True),
)
registry.register(VoiceService, VoiceServiceImpl(stt_impl, tts_impl))
registry.register(ToolService, ToolServiceImpl())

# Initialize plugin discovery (Task 1.4.2)
plugin_manager = PluginManager(PLUGINS_DIR)
plugin_manager.discover_plugins()

# --------------------------------------------------------------- helpers

def _ensure_session_id() -> str:
    sid = session.get("sid")
    if not sid:
        sid = uuid.uuid4().hex
        session["sid"] = sid
    return sid


def _warm_rag() -> None:
    """Preload FAISS index so first response is fast."""
    try:
        rag_service = registry.resolve(RAGService)
        rag_service.initialize()
        logger.info("RAG index ready.")
    except Exception as exc:
        logger.exception("RAG initialization failed: %s", exc)


# --------------------------------------------------------------- Flask endpoints

@app.route("/")
def index():
    _ensure_session_id()
    return render_template("index.html")


@app.route("/api/status")
def api_status():
    """Report status and diagnostics resolved through DI."""
    agent_svc = registry.resolve(AgentService)
    voice_svc = registry.resolve(VoiceService)
    rag_svc = registry.resolve(RAGService)

    # Cast to implementation to read STT/TTS statuses
    assert isinstance(voice_svc, VoiceServiceImpl)

    return jsonify(
        {
            "llm": agent_svc.status,
            "stt": voice_svc.stt_service.status,
            "tts": voice_svc.tts_service.status,
            "rag": rag_svc.status,
            "kb_files": [p.name for p in sorted(KB_DIR.glob("*")) if p.is_file()],
            "plugins": plugin_manager.list_plugins(),
        }
    )


@app.route("/api/chat", methods=["POST"])
def api_chat():
    """Text-in, text-out endpoint delegated to async runtime."""
    payload = request.get_json(silent=True) or {}
    message = (payload.get("message") or "").strip()
    if not message:
        return jsonify({"error": "Empty message"}), 400

    result = run_coro(_handle_turn_async(message))
    return jsonify(result)


@app.route("/api/voice", methods=["POST"])
def api_voice():
    """Audio-in endpoint. Transcribes asynchronously in executor, then executes turn."""
    if "audio" not in request.files:
        return jsonify({"error": "No audio uploaded"}), 400

    audio = request.files["audio"]
    suffix = Path(audio.filename or "audio.webm").suffix or ".webm"
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        audio.save(tmp.name)
        tmp_path = tmp.name

    voice_svc = registry.resolve(VoiceService)
    event_bus_svc = registry.resolve(EventBus)

    try:
        # Async transcription in thread pool executor
        transcript = run_coro(voice_svc.transcribe(tmp_path))
    except Exception as exc:
        logger.exception("STT failed: %s", exc)
        run_coro(event_bus_svc.publish(Event(
            type="error.occurred",
            payload={"error": f"Transcription failed: {exc}", "service": "VoiceService"},
            source="VoiceEndpoint",
        )))
        return jsonify({"error": f"Transcription failed: {exc}"}), 500
    finally:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass

    if not transcript.strip():
        memory_svc = registry.resolve(MemoryService)
        return jsonify(
            {
                "transcript": "",
                "reply": "I didn't catch that — could you try again?",
                "intent": {
                    "intent": "general_health_query",
                    "confidence": 0.1,
                    "is_emergency": False,
                },
                "sources": [],
                "audio_url": None,
                "memory": memory_svc.get(_ensure_session_id()).summary(),
                "latency_ms": 0,
            }
        )

    result = run_coro(_handle_turn_async(transcript))
    result["transcript"] = transcript
    return jsonify(result)


@app.route("/api/reset", methods=["POST"])
def api_reset():
    sid = _ensure_session_id()
    memory_svc = registry.resolve(MemoryService)
    memory_svc.reset(sid)
    return jsonify({"ok": True})


@app.route("/static/tts/<path:filename>")
def serve_tts(filename: str):
    return send_from_directory(str(TTS_DIR), filename)


@app.errorhandler(Exception)
def handle_unexpected_error(exc: Exception):
    if isinstance(exc, HTTPException):
        return exc

    logger.exception("Unhandled application error")
    
    # Try publishing error event
    try:
        eb = registry.resolve(EventBus)
        eb.publish_sync(Event(
            type="error.occurred",
            payload={"error": str(exc), "service": "Application"},
            source="ErrorHandler"
        ))
    except Exception:
        pass

    payload = {"error": "Something went wrong. I've logged it."}
    if request.path.startswith("/api/") or request.accept_mimetypes.accept_json:
        return jsonify(payload), 500
    return payload["error"], 500


# ------------------------------------------------------------- core turn runner

async def _handle_turn_async(user_message: str) -> dict:
    """Run a single conversational turn asynchronously."""
    intent_svc = registry.resolve(IntentService)
    memory_svc = registry.resolve(MemoryService)
    rag_svc = registry.resolve(RAGService)
    agent_svc = registry.resolve(AgentService)
    voice_svc = registry.resolve(VoiceService)
    eb = registry.resolve(EventBus)

    sid = _ensure_session_id()
    started = time.perf_counter()

    # Intent classification
    intent = intent_svc.classify(user_message)
    
    # Store user turn
    memory = memory_svc.record_user(sid, user_message, intent.intent)
    
    # Publish input event
    await eb.publish(Event(
        type="user.spoke" if request.path.endswith("chat") else "voice.transcribed",
        payload={"transcript": user_message},
        source="TurnRunner",
    ))

    # Retrieve context
    retrieved = []
    if not intent.is_emergency:
        try:
            retrieved = await rag_svc.retrieve(user_message, k=3)
        except Exception as exc:
            logger.exception("Retrieval failed: %s", exc)
            await eb.publish(Event(
                type="error.occurred",
                payload={"error": f"RAG retrieve failed: {exc}", "service": "RAGService"},
                source="TurnRunner",
            ))

    # Generate response
    try:
        reply = await agent_svc.generate(
            user_message=user_message,
            intent=intent.intent,
            is_emergency=intent.is_emergency,
            retrieved=retrieved,
            memory=memory,
        )
    except Exception as exc:
        logger.exception("LLM generation failed: %s", exc)
        reply = "I'm sorry, I couldn't process that response."
        await eb.publish(Event(
            type="error.occurred",
            payload={"error": f"LLM generation failed: {exc}", "service": "AgentService"},
            source="TurnRunner",
        ))

    # Record reply in memory
    memory_svc.record_assistant(sid, reply)

    # Publish reply event
    await eb.publish(Event(
        type="assistant.responded",
        payload={"reply": reply},
        source="TurnRunner",
    ))

    # Synthesize audio response
    audio_filename = None
    try:
        audio_filename = await voice_svc.synthesize(reply)
    except Exception as exc:
        logger.exception("Voice synthesis failed: %s", exc)
        await eb.publish(Event(
            type="error.occurred",
            payload={"error": f"Voice synthesis failed: {exc}", "service": "VoiceService"},
            source="TurnRunner",
        ))

    audio_url = f"/static/tts/{audio_filename}?t={int(time.time())}" if audio_filename else None
    latency_ms = int((time.perf_counter() - started) * 1000)

    return {
        "reply": reply,
        "intent": intent.to_dict(),
        "sources": [c.to_dict() for c in retrieved],
        "audio_url": audio_url,
        "memory": memory.summary(),
        "latency_ms": latency_ms,
    }


# --------------------------------------------------------------- main entry

if __name__ == "__main__":
    try:
        _warm_rag()
        host = config.flask_host
        port = config.flask_port
        debug = config.flask_debug
        logger.info("Starting EMMA-Lite on http://%s:%s", host, port)
        app.run(host=host, port=port, debug=debug, use_reloader=False)
    except KeyboardInterrupt:
        logger.info("Shutdown requested by user.")
    except Exception:
        logger.exception("Fatal startup failure")
        raise SystemExit(1) from None
