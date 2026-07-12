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
from pathlib import Path

from dotenv import load_dotenv
from flask import (
    Flask,
    jsonify,
    render_template,
    request,
    send_from_directory,
    session,
)

from app.services.intent_service import IntentService
from app.services.llm_service import LLMService
from app.services.memory_service import MemoryService
from app.services.rag_service import RAGService
from app.services.stt_service import STTService
from app.services.tts_service import TTSService


# ---------------------------------------------------------------- setup

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s — %(message)s",
)
logger = logging.getLogger("emma")

BASE_DIR = Path(__file__).resolve().parent
KB_DIR = BASE_DIR / "knowledge_base"
RAG_CACHE_DIR = BASE_DIR / "rag" / "cache"
TTS_DIR = BASE_DIR / "app" / "static" / "tts"
TTS_DIR.mkdir(parents=True, exist_ok=True)

app = Flask(
    __name__,
    template_folder=str(BASE_DIR / "app" / "templates"),
    static_folder=str(BASE_DIR / "app" / "static"),
)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "emma-lite-dev-secret")

# --------------------------------------------------------------- services

intent_service = IntentService()
memory_service = MemoryService()
rag_service = RAGService(
    kb_dir=KB_DIR,
    cache_dir=RAG_CACHE_DIR,
    embeddings_model=os.environ.get(
        "EMBEDDINGS_MODEL", "sentence-transformers/all-MiniLM-L6-v2"
    ),
)
llm_service = LLMService(
    api_key=os.environ.get("GEMINI_API_KEY"),
    model_name=os.environ.get("GEMINI_MODEL", "gemini-2.5-flash"),
)
stt_service = STTService(model_size=os.environ.get("WHISPER_MODEL", "base"))
tts_service = TTSService(output_dir=TTS_DIR)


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
    return jsonify({
        "llm": "online" if llm_service._client is not None else "fallback",
        "stt": "ready",
        "tts": "ready" if tts_service._available else "unavailable",
        "rag": "ready" if rag_service._vectorstore is not None else "loading",
        "kb_files": [p.name for p in sorted(KB_DIR.glob("*")) if p.is_file()],
    })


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
        return jsonify({
            "transcript": "",
            "reply": "I didn't catch that — could you try again?",
            "intent": {"intent": "general_health_query", "confidence": 0.1, "is_emergency": False},
            "sources": [],
            "audio_url": None,
            "memory": memory_service.get(_ensure_session_id()).summary(),
            "latency_ms": 0,
        })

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
    audio_url = (
        f"/static/tts/{audio_filename}?t={int(time.time())}"
        if audio_filename
        else None
    )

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
    _warm_rag()
    host = os.environ.get("FLASK_HOST", "0.0.0.0")
    port = int(os.environ.get("FLASK_PORT", "5000"))
    debug = os.environ.get("FLASK_DEBUG", "false").lower() == "true"
    logger.info("Starting EMMA-Lite on http://%s:%s", host, port)
    app.run(host=host, port=port, debug=debug, use_reloader=False)
