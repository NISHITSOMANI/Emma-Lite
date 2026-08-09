# Architecture Documentation — Event Catalog

This document defines the events published and consumed across EMMA-Lite's decoupled services.

## Event System Overview

EMMA-Lite uses an asynchronous Pub/Sub Event Bus (`app/core/events.py`) to notify various parts of the system when significant pipeline transitions occur without tightly coupling calling code.

---

## Cataloged Events

### 1. `voice.transcribed`
- **Source:** `VoiceService` (STT transcription)
- **Description:** Published immediately after Whisper successfully transcribes an audio file into text.
- **Payload Shape:**
  ```json
  {
    "transcript": "Hello, I have a fever."
  }
  ```

### 2. `assistant.responded`
- **Source:** `AgentService` (LLM generation)
- **Description:** Published when the assistant generates a textual response.
- **Payload Shape:**
  ```json
  {
    "reply": "I'm sorry to hear you're feeling unwell..."
  }
  ```

### 3. `error.occurred`
- **Source:** Any service or error handler
- **Description:** Published when a pipeline component raises an unexpected exception.
- **Payload Shape:**
  ```json
  {
    "error": "Gemini API rate limit exceeded",
    "service": "AgentService"
  }
  ```
