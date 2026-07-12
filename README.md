# EMMA-Lite — AI Healthcare Voice Receptionist

> A polished prototype of a conversational, voice-first AI receptionist for primary-care clinics. Built to demonstrate end-to-end voice AI, RAG, intent routing, conversational memory, and healthcare-safe response design.

EMMA-Lite is **not** a medical device. It is an interview-grade engineering prototype showcasing how a modern voice-agent stack can be assembled for a healthcare-front-desk use case.

---

## Highlights

- **Voice in, voice out.** Browser microphone → OpenAI Whisper (local) → Gemini → pyttsx3 → `<audio>` playback.
- **RAG-grounded answers.** LangChain + FAISS + sentence-transformers over a small healthcare knowledge base. Retrieved chunks are shown in the UI for transparency.
- **Intent routing.** Lightweight rule-based classifier with an emergency override so unsafe scenarios are detected before they reach the LLM.
- **Conversational memory.** Per-session tracking of symptoms, appointment preferences, and prior turns.
- **Healthcare safety guardrails.** A hard-coded emergency response path, prompt-engineered refusals for diagnosis/prescription, and an emergency banner in the UI.
- **Polished SaaS UI.** Sidebar + dashboard layout, status indicators, intent chips, latency display, retrieval panel, waveform, typing indicator.
- **Resilient demo.** Gracefully falls back to a deterministic response if Gemini is unreachable, so the rest of the pipeline still demos cleanly.

---

## Architecture

```
 ┌──────────────────────────── Browser (HTML / CSS / Vanilla JS) ───────────────────────────┐
 │   MediaRecorder ─▶ /api/voice              text input ─▶ /api/chat            <audio>     │
 └─────────────────────────────────────────────┬────────────────────────────────────────────┘
                                               │
                                  Flask (app.py) — pipeline orchestrator
                                               │
       ┌───────────────┬───────────────┬───────┴────────┬──────────────┬──────────────┐
       ▼               ▼               ▼                ▼              ▼              ▼
   STT (Whisper)  Intent router    RAG service     LLM service     Memory       TTS (pyttsx3)
   stt_service    intent_service   rag_service     llm_service     memory_       tts_service
                                   FAISS + ST       Gemini          service
                                   knowledge_base/                  per-session
```

Pipeline layers, in order:

1. **STT layer** — Whisper transcribes browser audio to text.
2. **Intent layer** — regex/keyword router classifies the turn and flags emergencies.
3. **Retrieval layer** — FAISS similarity search over chunked healthcare docs.
4. **Prompt orchestration** — system prompt + retrieved context + memory + intent → Gemini-ready prompt.
5. **LLM layer** — Gemini generates a grounded, persona-aligned reply (or a safety message if an emergency was detected).
6. **TTS layer** — pyttsx3 renders the reply to WAV; the browser plays it back.

---

## Project layout

```
.
├── app.py                       # Flask entrypoint + pipeline orchestration
├── requirements.txt
├── .env.example
├── README.md
├── knowledge_base/              # markdown KB consumed by RAG
│   ├── symptoms.md
│   ├── appointments.md
│   ├── emergencies.md
│   └── faqs.md
├── rag/                         # FAISS index cache (generated at runtime)
└── app/
    ├── services/
    │   ├── stt_service.py       # Whisper wrapper
    │   ├── tts_service.py       # pyttsx3 wrapper
    │   ├── llm_service.py       # Gemini + prompt orchestration
    │   ├── rag_service.py       # LangChain + FAISS + sentence-transformers
    │   ├── intent_service.py    # rule-based intent + emergency router
    │   └── memory_service.py    # session memory + slot extraction
    ├── templates/
    │   └── index.html
    └── static/
        ├── css/styles.css
        ├── js/main.js
        └── tts/                 # generated WAVs are served from here
```

---

## Setup

### 1. Bootstrap the environment

On Windows:

```powershell
.\scripts\setup.ps1
```

On macOS or Linux:

```bash
bash scripts/setup.sh
```

The bootstrap scripts create `.venv`, install runtime and dev dependencies, copy `.env.example` to `.env` if needed, and install the pre-commit hook locally.

### 2. Review configuration

Open `.env` and set any required values, especially `GEMINI_API_KEY` if you want live Gemini responses.

Notes:

- `openai-whisper` will lazily download the chosen model weights on first transcription.
- `pyttsx3` uses your OS speech engine. On Linux you may need `sudo apt-get install espeak ffmpeg`; on macOS, the built-in voices work out of the box; on Windows, SAPI is used automatically.
- `faiss-cpu` is sufficient for the demo-scale KB.

Get a Gemini key from https://aistudio.google.com/app/apikey.

If the key is missing the app still runs — `LLMService` falls back to a deterministic safe response so the rest of the pipeline can be demoed.

### 3. Run the app

```bash
python app.py
```

### 4. Development workflow

```bash
pre-commit run --all-files
```

Use `CONTRIBUTING.md` for naming, branching, and review expectations.

Open http://localhost:5000 in a modern browser (Chrome / Edge / Safari).

The first request triggers two one-time loads:

- the sentence-transformers embedding model (~80 MB),
- the Whisper model you selected (e.g. `base` ≈ 140 MB).

Both are cached after that.

---

## Trying the demo

The sidebar includes one-click quick prompts:

- “I have a fever since yesterday and a sore throat.” → symptom_check, RAG hits `symptoms.md`.
- “I'd like to book an appointment for tomorrow morning.” → appointment_booking, RAG hits `appointments.md`, memory stores `{when: "tomorrow"}`.
- “What are the symptoms of dehydration?” → general_health_query, grounded in KB.
- “I have severe chest pain and shortness of breath.” → emergency: banner appears, LLM is short-circuited, safety message is returned.

You can also press the microphone to speak. Whisper will transcribe in the background; the transcript appears as a user bubble.

### Screenshots

Add screenshots to `docs/screenshots/` and reference them here once you have them, for example:

- `docs/screenshots/dashboard.png` — main console
- `docs/screenshots/emergency.png` — emergency banner and safety response
- `docs/screenshots/retrieval.png` — retrieved KB sources

---

## Engineering notes

### Prompt engineering

`SYSTEM_PROMPT` in `app/services/llm_service.py` enforces EMMA's persona, hard rules, and voice-length budget. Each user prompt is wrapped with a structured envelope containing:

- detected intent,
- session symptoms,
- appointment preferences,
- retrieved knowledge chunks,
- the raw user message.

This makes the prompt deterministic and testable, and it gives Gemini a clear contract for what counts as a grounded answer vs. a refusal.

### Hallucination mitigation

- Clinic facts (hours, policies, fees, emergency numbers) are only sourced from the KB.
- The system prompt instructs the LLM to admit when a topic is not covered, instead of inventing details.
- The intent layer short-circuits emergencies to a fixed safety response so the LLM cannot offer dangerous advice in those moments.

### Latency considerations

- The embedding model and FAISS index are loaded once at startup and cached on disk (`rag/cache/`) keyed by a manifest of KB file mtimes/sizes — so subsequent boots skip the rebuild.
- Whisper and pyttsx3 are loaded lazily on first use to keep cold-start fast.
- The latency of each turn is surfaced in the UI top bar so you can demo the end-to-end timing honestly.

### Memory

`MemoryService` is in-process and keyed by Flask `session["sid"]`. For a real product you'd swap this for Redis or a vector-backed long-term memory, but in-memory is the right choice for an MVP demo.

---

## Healthcare safety notes

EMMA-Lite is intended only as a demonstration of voice-agent engineering. It must not be used to make medical decisions. In particular:

- It does not provide diagnoses or prescribe medication.
- It hard-codes an emergency response path for chest pain, stroke, anaphylaxis, severe bleeding, unconsciousness, suicidal intent, and similar inputs.
- All clinic facts in the demo are illustrative — replace the KB with your own clinic policies before piloting.
- For any clinical workflow, you would also need: PHI handling controls, audit logging, BAA / regional compliance (HIPAA, GDPR, etc.), clinician oversight, and red-team evaluation of the LLM behavior.

---

## Future improvements

- Streaming STT and incremental LLM responses for sub-second perceived latency.
- Tool-using agent for real booking (calendar integration) and patient-record lookup.
- Multilingual support (Whisper handles it natively; persona prompts would need localization).
- Vector-backed long-term memory keyed by patient ID.
- LLM-as-classifier intent layer with a confidence-routed fallback to rules.
- Eval harness with scripted patient personas and expected behaviors (especially emergency drills).
- Replace pyttsx3 with a higher-fidelity neural TTS for a more natural voice.

---

## License

Prototype — provided as-is for interview / demonstration purposes.
