# Architecture Documentation — Blocking Calls Audit

This document identifies all synchronous, blocking calls within the EMMA-Lite pipeline and details their mitigation strategies via async execution to keep loop response times under 50ms.

---

## Identified Bottlenecks

| File & Method | Operation Type | Severity | Execution Time | Description | Mitigation Strategy |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `stt_service.py` (transcribe) | CPU Inference (Whisper) | 🔴 Critical | 1s - 5s | Local Speech-to-Text inference on audio files | Offload to `loop.run_in_executor(None, ...)` using a thread pool. |
| `tts_service.py` (synthesize) | CPU / OS I/O (pyttsx3) | 🔴 Critical | 500ms - 2s | local OS TTS engine driving audio render to disk | Run pyttsx3 synthesizer logic entirely within an executor thread. |
| `rag_service.py` (initialize) | CPU / Disk I/O | 🟧 High | 10s - 30s | First-time local HuggingFace embeddings extraction and index build | Pre-warmed asynchronously on application boot. |
| `rag_service.py` (retrieve) | CPU Inference (FAISS) | 🟨 Medium | 100ms - 300ms | Extract query embeddings and calculate vector cosine similarity | Offload similarity search computation to `run_in_executor`. |
| `llm_service.py` (generate) | Network Request (Gemini API) | 🟧 High | 500ms - 3s | Blocks main execution waiting for Google's cloud API response | Offload HTTP generation calls to `run_in_executor` with timeout controls. |

---

## Mitigation Architecture

By running all async coroutines on a single background event loop (`app/core/loop.py`), we ensure that view execution is non-blocking. Whenever a service method needs to run a blocking operation listed above, it submits it to the loop's default `ThreadPoolExecutor`:

```python
loop = asyncio.get_running_loop()
result = await loop.run_in_executor(None, sync_blocking_function, arg1, arg2)
```

This guarantees that the main event loop thread is freed up immediately, preserving low-latency event bus dispatching and avoiding UI stutters.
