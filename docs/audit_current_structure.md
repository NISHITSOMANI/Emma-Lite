# Current Structure Audit

This document records the current workspace state before the Phase 0 refactor.
Each entry gives the current purpose of the file or folder so later moves can be
done without losing track of what already exists.

## Root

- [app.py](../app.py) - Flask entrypoint and turn orchestration for chat and voice requests.
- [README.md](../README.md) - Prototype overview, setup steps, and user-facing notes.
- [requirements.txt](../requirements.txt) - Python dependencies for the current prototype.
- [requirements-dev.txt](../requirements-dev.txt) - Dev-only tooling dependencies for linting and type-checking.
- [pyproject.toml](../pyproject.toml) - Ruff and mypy configuration.
- [.pre-commit-config.yaml](../.pre-commit-config.yaml) - Pre-commit hook configuration.
- [CONTRIBUTING.md](../CONTRIBUTING.md) - Naming, workflow, and review guidance.
- [.env.example](../.env.example) - Local environment variable template.
- [emma-lite-master-roadmap.md](../emma-lite-master-roadmap.md) - Master delivery roadmap and Phase 0 tracker.
- [.env](../.env) - Local developer environment file, intentionally gitignored.
- [.gitignore](../.gitignore) - Ignore rules for runtime artifacts, caches, and local files.

## scripts

- [scripts/setup.ps1](../scripts/setup.ps1) - Windows bootstrap script for creating the virtual environment and installing dependencies.
- [scripts/setup.sh](../scripts/setup.sh) - Unix bootstrap script for creating the virtual environment and installing dependencies.

## app package

- [app/config.py](../app/config.py) - Central configuration loader and typed runtime settings.
- [app/__init__.py](../app/__init__.py) - Package marker for the Flask app package.
- [app/services/__init__.py](../app/services/__init__.py) - Package marker for service modules.
- [app/services/intent_service.py](../app/services/intent_service.py) - Rule-based intent and emergency classifier.
- [app/services/llm_service.py](../app/services/llm_service.py) - Gemini prompt orchestration and fallback responses.
- [app/services/memory_service.py](../app/services/memory_service.py) - Session memory and simple slot extraction.
- [app/services/rag_service.py](../app/services/rag_service.py) - Knowledge-base retrieval and FAISS cache management.
- [app/services/stt_service.py](../app/services/stt_service.py) - Whisper-backed speech-to-text wrapper.
- [app/services/tts_service.py](../app/services/tts_service.py) - pyttsx3 text-to-speech wrapper.

## app static assets

- [app/static/css/styles.css](../app/static/css/styles.css) - Frontend styling for the dashboard UI.
- [app/static/js/main.js](../app/static/js/main.js) - Frontend behavior for chat, mic capture, and playback.
- [app/static/tts/](../app/static/tts/) - Generated audio files served back to the browser.

## templates

- [app/templates/index.html](../app/templates/index.html) - Main browser UI for the assistant.

## knowledge base

- [knowledge_base/appointments.md](../knowledge_base/appointments.md) - Appointment-related clinic knowledge.
- [knowledge_base/emergencies.md](../knowledge_base/emergencies.md) - Emergency safety content for hard overrides.
- [knowledge_base/faqs.md](../knowledge_base/faqs.md) - General clinic FAQ content.
- [knowledge_base/symptoms.md](../knowledge_base/symptoms.md) - Symptom guidance content.

## generated cache

- [rag/cache/faiss_index/index.faiss](../rag/cache/faiss_index/index.faiss) - Cached FAISS vector index generated from the knowledge base.

## docs

- [docs/config.md](../docs/config.md) - Central configuration reference and environment variable documentation.
- [docs/audit_current_structure.md](../docs/audit_current_structure.md) - Snapshot of the current structure and file purposes.
- [docs/architecture/folder_structure.md](../docs/architecture/folder_structure.md) - Target folder layout for Phase 0 restructuring.
- [requirements-dev.txt](../requirements-dev.txt) - Dev-only tooling dependencies for linting and type-checking.
- [pyproject.toml](../pyproject.toml) - Ruff and mypy configuration.
- [.pre-commit-config.yaml](../.pre-commit-config.yaml) - Pre-commit hook configuration.
- [CONTRIBUTING.md](../CONTRIBUTING.md) - Naming, workflow, and review guidance.
- [docs/known_issues.md](../docs/known_issues.md) - Concrete backlog of observed bugs and defects.
- [docs/technical_debt.md](../docs/technical_debt.md) - Live technical debt log for intentional limitations.
- [docs/known_issues.md](../docs/known_issues.md) - Concrete backlog of observed bugs and defects.
- [docs/technical_debt.md](../docs/technical_debt.md) - Live technical debt log for intentional limitations.

## notes

- The repository now has a dedicated `docs/` structure and bootstrap scripts, but the application runtime remains intentionally anchored to the existing Flask entrypoint.
- The current app is intentionally small enough that the next refactor should keep behavior stable while moving configuration and startup concerns out of `app.py`.