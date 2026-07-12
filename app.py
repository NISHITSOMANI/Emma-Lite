"""EMMA-Lite Flask entrypoint.

Orchestrates the voice + chat pipeline:

    Audio  -> STT (Whisper)
    Text   -> Intent classifier
    Text   -> RAG (FAISS over healthcare knowledge base)
    Prompt -> Gemini LLM
    Reply  -> TTS (pyttsx3)

Each stage is a small, isolated service under `app/services/`. This file
just routes HTTP traffic between them and the browser.
"""

from __future__ import annotations

import logging
import os
import tempfile
import time
import uuid
from logging.handlers import RotatingFileHandler
from pathlib import Path

from app.config import config
from app.services.intent_service import IntentService
from app.services.llm_service import LLMService
from app.services.memory_service import MemoryService
from app.services.rag_service import RAGService
from app.services.stt_service import STTService
from app.services.tts_service import TTSService
from flask import (
    Flask,
    jsonify,
    render_template,
    request,
    send_from_directory,
    session,
)
from werkzeug.exceptions import HTTPException

# ---------------------------------------------------------------- setup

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
TTS_DIR.mkdir(parents=True, exist_ok=True)
LOG_DIR.mkdir(parents=True, exist_ok=True)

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

# --------------------------------------------------------------- services

intent_service = IntentService()
memory_service = MemoryService()
rag_service = RAGService(
    kb_dir=KB_DIR,
    cache_dir=RAG_CACHE_DIR,
    embeddings_model=config.embeddings_model,
)
llm_service = LLMService(
    api_key=config.gemini_api_key,
    model_name=config.gemini_model,
)
stt_service = STTService(model_size=config.whisper_model)
tts_service = TTSService(
    output_dir=TTS_DIR,
    enabled=config.feature_flags.get("tts_enabled", True),
)


def _ensure_session_id() -> str:
    sid = session.get("sid")
    if not sid:
        sid = uuid.uuid4().hex
        session["sid"] = sid
    return sid


def _warm_rag():
    """Preload FAISS so the first user request is fast."""
    try:
        rag_service.initialize()
        logger.info("RAG index ready.")
    except Exception as exc:
        logger.exception("RAG initialization failed: %s", exc)


# --------------------------------------------------------------- routes


@app.route("/")
def index():
    _ensure_session_id()
    return render_template("index.html")


@app.route("/api/status")
def api_status():
    return jsonify(
        {
            "llm": llm_service.status,
            "stt": "ready",
            "tts": "ready" if tts_service._available else "unavailable",
            "rag": "ready" if rag_service._vectorstore is not None else "loading",
            "kb_files": [p.name for p in sorted(KB_DIR.glob("*")) if p.is_file()],
        }
    )


@app.route("/api/chat", methods=["POST"])
def api_chat():
    """Text-in, text-out conversational endpoint."""
    payload = request.get_json(silent=True) or {}
    message = (payload.get("message") or "").strip()
    if not message:
        return jsonify({"error": "Empty message"}), 400

    return jsonify(_handle_turn(message))


@app.route("/api/voice", methods=["POST"])
def api_voice():
    """Audio-in endpoint. Transcribes with Whisper, then runs the chat turn."""
    if "audio" not in request.files:
        return jsonify({"error": "No audio uploaded"}), 400

    audio = request.files["audio"]
    suffix = Path(audio.filename or "audio.webm").suffix or ".webm"
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        audio.save(tmp.name)
        tmp_path = tmp.name

    try:
        transcript = stt_service.transcribe(tmp_path)
    except Exception as exc:
        logger.exception("STT failed: %s", exc)
        return jsonify({"error": f"Transcription failed: {exc}"}), 500
    finally:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass

    if not transcript.strip():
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
                "memory": memory_service.get(_ensure_session_id()).summary(),
                "latency_ms": 0,
            }
        )

    result = _handle_turn(transcript)
    result["transcript"] = transcript
    return jsonify(result)


@app.route("/api/reset", methods=["POST"])
def api_reset():
    sid = _ensure_session_id()
    memory_service.reset(sid)
    return jsonify({"ok": True})


@app.route("/static/tts/<path:filename>")
def serve_tts(filename: str):
    return send_from_directory(str(TTS_DIR), filename)


@app.errorhandler(Exception)
def handle_unexpected_error(exc: Exception):
    if isinstance(exc, HTTPException):
        return exc

    logger.exception("Unhandled application error")
    payload = {"error": "Something went wrong. I've logged it."}
    if request.path.startswith("/api/") or request.accept_mimetypes.accept_json:
        return jsonify(payload), 500
    return payload["error"], 500


# --------------------------------------------------------------- core turn


def _handle_turn(user_message: str) -> dict:
    """Run a single conversational turn through the full pipeline."""
    sid = _ensure_session_id()
    started = time.perf_counter()

    intent = intent_service.classify(user_message)
    memory = memory_service.record_user(sid, user_message, intent.intent)

    retrieved = []
    if not intent.is_emergency:
        try:
            retrieved = rag_service.retrieve(user_message, k=3)
        except Exception as exc:
            logger.exception("Retrieval failed: %s", exc)

    reply = llm_service.generate(
        user_message=user_message,
        intent=intent.intent,
        is_emergency=intent.is_emergency,
        retrieved=retrieved,
        memory=memory,
    )
    memory_service.record_assistant(sid, reply)

    audio_filename = tts_service.synthesize(reply)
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


# --------------------------------------------------------------- main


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
