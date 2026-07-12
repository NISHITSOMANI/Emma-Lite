# 🧠 Emma-Lite — Master Development Roadmap

### The Single Source of Truth for Building Emma-Lite into a Production-Ready, Commercial Agentic AI Assistant

> **Document Owner:** Nishit Somani
> **Doc Version:** 1.0
> **Last Updated:** 2026-07-11
> **Status:** 🟡 Active Development

---

## ⚠️ Assumptions Made In This Document

Since this roadmap is meant to be self-contained, a few defaults had to be assumed. Adjust the flagged items to match reality before you start, everything else is stack-agnostic:

- **Primary language:** Python 3.11+ for the core/agent/voice layers (swap notes if you're actually on Node/Electron — the task structure stays identical, only the "Implementation Notes" change).
- **LLM strategy:** Hybrid — local models (your CUDA/quantization background) for privacy-sensitive and low-latency tasks, cloud API fallback for heavy reasoning.
- **Target platforms:** Windows + Linux first-class, macOS best-effort, Cloud/web later.
- **Current state:** Emma-Lite exists as a working prototype with real bugs, some duplicated logic, and no formal architecture layer yet — i.e., an "MVP that runs" rather than a "system that scales."

If any of these are wrong, the **shape** of the roadmap (phases → epics → tasks) still applies — just edit the implementation notes.

---

## 📖 How To Use This Document

1. Work **top to bottom**, phase by phase. Do not skip Phase 0 — technical debt compounds.
2. Every task has a checkbox. Check it off (`[x]`) only when the **Definition of Done** is fully met.
3. Update the **Progress Tracking** section weekly — this is your project's heartbeat.
4. When a phase's **Exit Criteria** are met, freeze that phase and move on. Resist the urge to gold-plate.
5. The **Emma-Lite Master Checklist** at the very end mirrors every task in the document — use it for a bird's-eye view.
6. Legend:
   - 🟥 Critical | 🟧 High | 🟨 Medium | 🟩 Low (priority)
   - 🟢 Easy | 🟡 Medium | 🔴 Hard | ⚫ Very Hard (difficulty)
   - 💡 Tip · ⚠️ Warning · 📝 Note

---

## 🗺️ Roadmap At A Glance

| #  | Phase                                     | Priority    | Est. Duration               | Status         |
| -- | ----------------------------------------- | ----------- | --------------------------- | -------------- |
| 0  | Foundation & Stabilization                | 🟥 Critical | 1–2 weeks                  | 🟡 In Progress |
| 1  | Core Architecture Refactor                | 🟥 Critical | 2–3 weeks                  | ⬜ Not Started |
| 2  | Agentic AI Core (Planner/Reasoner/Router) | 🟥 Critical | 3–4 weeks                  | ⬜ Not Started |
| 3  | Memory System                             | 🟧 High     | 2–3 weeks                  | ⬜ Not Started |
| 4  | Voice System                              | 🟧 High     | 2–3 weeks                  | ⬜ Not Started |
| 5  | Tool System & Plugin SDK                  | 🟧 High     | 2–3 weeks                  | ⬜ Not Started |
| 6  | UI/UX (Desktop/Mobile/Web)                | 🟨 Medium   | 3–4 weeks                  | ⬜ Not Started |
| 7  | Security Hardening                        | 🟥 Critical | 1–2 weeks                  | ⬜ Not Started |
| 8  | Performance Optimization                  | 🟨 Medium   | 1–2 weeks                  | ⬜ Not Started |
| 9  | Testing & QA                              | 🟥 Critical | Ongoing + 2 weeks hardening | ⬜ Not Started |
| 10 | DevOps & CI/CD                            | 🟧 High     | 1–2 weeks                  | ⬜ Not Started |
| 11 | Deployment & Packaging                    | 🟧 High     | 1–2 weeks                  | ⬜ Not Started |
| 12 | Documentation                             | 🟨 Medium   | Ongoing + 1 week            | ⬜ Not Started |
| 13 | Commercial Readiness                      | 🟧 High     | 2–3 weeks                  | ⬜ Not Started |

**Estimated total: ~6–9 months** for one engineer working steadily, faster with 2–3 engineers or heavy AI-coding-tool leverage.

---

## 📊 Progress Tracking Dashboard

### Overall Project Progress

```
[=========                                         ] 1%
```

### Progress Per Phase

| Phase              | Progress | Epics Done | Tasks Done |
| ------------------ | -------- | ---------- | ---------- |
| 0. Foundation      | 86%      | 2/3        | 12/14      |
| 1. Architecture    | 0%       | 0/4        | 0/18       |
| 2. Agentic AI Core | 0%       | 0/5        | 0/22       |
| 3. Memory          | 0%       | 0/4        | 0/16       |
| 4. Voice           | 0%       | 0/4        | 0/17       |
| 5. Tool System     | 0%       | 0/4        | 0/16       |
| 6. UI/UX           | 0%       | 0/4        | 0/16       |
| 7. Security        | 0%       | 0/3        | 0/13       |
| 8. Performance     | 0%       | 0/3        | 0/11       |
| 9. Testing         | 0%       | 0/4        | 0/15       |
| 10. DevOps         | 0%       | 0/3        | 0/12       |
| 11. Deployment     | 0%       | 0/3        | 0/11       |
| 12. Documentation  | 0%       | 0/3        | 0/10       |
| 13. Commercial     | 0%       | 0/4        | 0/15       |

### Current Sprint

- [x] Centralized runtime config into `app/config.py` and removed direct env lookups from `app.py`
- [x] Added `docs/audit_current_structure.md`, `docs/config.md`, and `docs/architecture/folder_structure.md`
- [x] Added cross-platform bootstrap scripts: `scripts/setup.ps1` and `scripts/setup.sh`
- [x] Added a top-level crash handler and startup failure logging in `app.py`
- [x] Pinned runtime dependencies and added dev tooling: `requirements-dev.txt`, `pyproject.toml`, `.pre-commit-config.yaml`
- [x] Added `CONTRIBUTING.md`, `docs/known_issues.md`, and `docs/technical_debt.md`
- [x] Added persistent file logging for crash handling and wired bootstrap scripts to install dev tooling and pre-commit

### Next Sprint

- [ ] Phase 0 closeout: run the bootstrap flow on the target OS matrix and start the Phase 1 architecture refactor

### Blockers

- *(none logged yet — add as `BLOCKER: <description> — owner — date raised`)*

### Technical Debt Log

| ID     | Description                                          | Severity | Introduced In | Status  |
| ------ | ---------------------------------------------------- | -------- | ------------- | ------- |
| TD-001 | Runtime config is now centralized, but the app still uses a monolithic Flask entrypoint. | 🟧 High  | Phase 0       | ⬜ Open |
| TD-002 | Full CI, reproducible lockfiles, and automated regression tests are still future work. | 🟧 High  | Phase 0       | ⬜ Open |

### Known Issues Log

| ID      | Description                                          | Severity | Reported | Status  |
| ------- | ---------------------------------------------------- | -------- | -------- | ------- |
| BUG-001 | `README.md` had duplicate setup instructions and stale step numbering before the Phase 0 cleanup. | 🟨 Medium | 2026-07-12 | ⬜ Open |
| BUG-002 | Crash handling needed persistent file logging before the Phase 0 fix. | 🟧 High | 2026-07-12 | ⬜ Open |
| BUG-003 | `api_status()` used a private LLM client attribute instead of a public status accessor. | 🟨 Medium | 2026-07-12 | ⬜ Open |

> 💡 **Tip:** Keep the Technical Debt and Known Issues logs alive the entire project. They are not "Phase 0 only" artifacts — every phase will add and close entries here.

---

# Phase 0 — Foundation & Stabilization

## Phase Overview

- **Purpose:** Stop the bleeding. Before adding a single new capability, make the existing codebase safe to work in.
- **Goals:** Clean project structure, working environment setup, dependency sanity, and a documented list of every known bug.
- **Expected Outcome:** Any engineer (including future-you) can clone the repo, run one setup command, and have Emma-Lite running in under 10 minutes, with a clear map of what's broken.
- **Estimated Complexity:** 🟡 Medium
- **Priority:** 🟥 Critical
- **Dependencies:** None — this is the starting line.
- **Risks:** Skipping this phase and going straight to features. This is the #1 reason side projects stall — technical debt compounds silently until velocity collapses.
- **Deliverables:** Restructured repo, `requirements.txt`/`pyproject.toml` cleaned, `.env.example`, bug backlog, CONTRIBUTING.md stub.

---

## Epic 0.1 — Project Restructuring & Folder Organization

**Objective:** Establish a clean, conventional project layout that scales as modules are added.
**Why It Matters:** A flat or ad-hoc folder structure is the #1 cause of "spaghetti imports" later. Fixing it now costs hours; fixing it in Phase 5 costs days.
**Architecture Impact:** Defines the module boundaries every later phase builds on (core/, agents/, memory/, voice/, tools/, ui/, tests/).
**User Impact:** None directly, but every future feature ships faster.

### Task 0.1.1 — Audit Current Folder Structure

- **Description:** Document the current file/folder tree and annotate what each file does.
- **Why Needed:** You can't restructure what you haven't mapped.
- **Implementation Notes:** Run `tree -I '__pycache__|.git|node_modules'` and annotate manually. Flag dead files.
- **Dependencies:** None
- **Difficulty:** 🟢 Easy
- **Priority:** 🟥 Critical
- **Status:** [ ] Not Started
- **Acceptance Criteria:** A markdown file (`docs/audit_current_structure.md`) exists listing every file with a one-line purpose or "UNKNOWN/DEAD."
- **Definition of Done:** Committed to repo, reviewed once by you.

### Task 0.1.2 — Design Target Folder Structure

- **Description:** Define the new structure, e.g.:
  ```
  emma-lite/
    core/            # orchestration, config, app entrypoint
    agents/          # planner, reasoner, router, reflection
    memory/          # short-term, long-term, vector store
    voice/           # STT, TTS, wake word, VAD
    tools/           # tool implementations + plugin SDK
    ui/              # desktop/web/mobile frontends
    services/        # background services, IPC
    tests/           # unit, integration, e2e
    scripts/         # dev/build/deploy scripts
    docs/            # all documentation
    config/          # environment/config files
  ```
- **Why Needed:** Gives every future file a predictable home.
- **Implementation Notes:** Keep top-level folders ≤ 12. Prefer flat-ish over deeply nested.
- **Dependencies:** 0.1.1
- **Difficulty:** 🟢 Easy
- **Priority:** 🟥 Critical
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Structure diagram committed to `docs/architecture/folder_structure.md`.
- **Definition of Done:** Diagram approved by you as the "target."

### Task 0.1.3 — Migrate Files Into New Structure

- **Description:** Physically move files, fix imports, verify app still boots.
- **Why Needed:** Structure only helps once it's real.
- **Implementation Notes:** Do this in a dedicated branch (`refactor/folder-structure`). Move in small batches, run the app after every batch.
- **Dependencies:** 0.1.2
- **Difficulty:** 🟡 Medium
- **Priority:** 🟥 Critical
- **Status:** [ ] Not Started
- **Acceptance Criteria:** App boots from new structure with zero import errors.
- **Definition of Done:** Merged to main, old structure fully removed, README updated.

### Task 0.1.4 — Establish Naming Conventions

- **Description:** Document file, class, function, and variable naming conventions (snake_case modules, PascalCase classes, etc.).
- **Why Needed:** Consistency reduces cognitive load and merge conflicts.
- **Implementation Notes:** Add to `CONTRIBUTING.md`. Enforce later via linter (Phase 0.3).
- **Dependencies:** 0.1.3
- **Difficulty:** 🟢 Easy
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Conventions documented with examples.
- **Definition of Done:** Committed, referenced in PR template.

---

## Epic 0.2 — Configuration & Environment Management

**Objective:** Centralize all configuration (secrets, model paths, feature flags) into one predictable system.
**Why It Matters:** Scattered `os.getenv()` calls and hardcoded paths are a top source of "works on my machine" bugs and security leaks.
**Architecture Impact:** Introduces a `Config` service consumed by every other module — a foundational dependency.
**User Impact:** Enables per-user settings later (Phase 6) and safe multi-environment deployment (Phase 11).

### Task 0.2.1 — Centralized Config Module

- **Description:** Build a single `core/config.py` (or `config/settings.py`) that loads from `.env` + `config.yaml` with typed access.
- **Why Needed:** Removes scattered hardcoded values; single place to change behavior per environment.
- **Implementation Notes:** Use `pydantic-settings` (Python) or equivalent typed-config library. Support `dev`, `staging`, `prod` profiles.
- **Dependencies:** 0.1.3
- **Difficulty:** 🟡 Medium
- **Priority:** 🟥 Critical
- **Status:** [ ] Not Started
- **Acceptance Criteria:** All config values accessible via `Config.get("KEY")` with type validation; app fails fast with a clear error if required config is missing.
- **Definition of Done:** No remaining `os.getenv` calls outside `config.py`.

### Task 0.2.2 — `.env.example` & Secrets Separation

- **Description:** Create `.env.example` listing every required variable (no real secrets), ensure `.env` is gitignored.
- **Why Needed:** Prevents accidental secret leaks and lets new contributors set up quickly.
- **Implementation Notes:** Grep the whole repo for API keys/passwords committed in history — rotate any found immediately.
- **Dependencies:** 0.2.1
- **Difficulty:** 🟢 Easy
- **Priority:** 🟥 Critical
- **Status:** [ ] Not Started
- **Acceptance Criteria:** `.env` in `.gitignore`; `.env.example` covers 100% of required vars; git history scanned (e.g. with `gitleaks`).
- **Definition of Done:** Zero secrets in git history or tracked files.
- ⚠️ **Warning:** If a secret was ever committed, rotating it is mandatory — removing it from history is not sufficient, assume it's compromised.

### Task 0.2.3 — Environment Bootstrap Script

- **Description:** One script (`scripts/setup.sh` / `setup.ps1`) that creates venv, installs deps, copies `.env.example`, downloads required local models.
- **Why Needed:** "Clone and run one command" onboarding.
- **Implementation Notes:** Detect OS, print clear next steps, exit non-zero on failure with actionable messages.
- **Dependencies:** 0.2.1, 0.2.2
- **Difficulty:** 🟡 Medium
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Fresh clone → one script → app runs, verified on a clean VM/container.
- **Definition of Done:** Script tested on both Windows and Linux.

### Task 0.2.4 — Feature Flags System

- **Description:** Lightweight flag system (`config.yaml` section or a flags service) to toggle experimental features without code changes.
- **Why Needed:** Lets you ship agentic features (Phase 2+) behind flags safely.
- **Implementation Notes:** Simple `FEATURE_FLAGS: {planner_v2: false}` dict is enough at this stage — don't over-engineer.
- **Dependencies:** 0.2.1
- **Difficulty:** 🟢 Easy
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** At least one feature gated by a flag as a proof of concept.
- **Definition of Done:** Documented in `docs/config.md`.

---

## Epic 0.3 — Dependency Cleanup & Tooling Baseline

**Objective:** Get dependencies, linting, and formatting under control before the codebase grows further.
**Why It Matters:** Unpinned/unused dependencies cause "it worked yesterday" failures; no linter means style drift from day one.
**Architecture Impact:** None structurally, but gates code quality for every phase after this.
**User Impact:** Fewer environment-related crashes.

### Task 0.3.1 — Dependency Audit & Pinning

- **Description:** List all dependencies actually used vs. declared, remove unused, pin versions.
- **Why Needed:** Unpinned deps break builds unpredictably; unused deps bloat install size and attack surface.
- **Implementation Notes:** Use `pipreqs` or `pip-compile` (Python) / `depcheck` (Node) to detect unused packages.
- **Dependencies:** 0.1.3
- **Difficulty:** 🟢 Easy
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** `requirements.txt`/`pyproject.toml` contains only used, pinned (or ranged intentionally) packages.
- **Definition of Done:** Fresh install from lockfile succeeds and app runs.

### Task 0.3.2 — Linter & Formatter Setup

- **Description:** Configure `ruff`/`black`/`isort` (Python) or `eslint`/`prettier` (JS/TS).
- **Why Needed:** Automates the naming/style conventions from Task 0.1.4; removes bikeshedding.
- **Implementation Notes:** Add `pre-commit` hooks so linting runs before every commit.
- **Dependencies:** 0.1.4
- **Difficulty:** 🟢 Easy
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** `pre-commit run --all-files` passes clean on the whole repo.
- **Definition of Done:** CI (Phase 10) will later enforce this; for now, pre-commit hook is installed and documented.

### Task 0.3.3 — Type Hints Pass (Critical Modules)

- **Description:** Add type hints to core/config, agent interfaces, and tool interfaces (not the whole codebase yet).
- **Why Needed:** Type hints catch entire bug classes before runtime and make the agentic core (Phase 2) far easier to build safely.
- **Implementation Notes:** Use `mypy --strict` on `core/` and `agents/` only initially; expand gradually.
- **Dependencies:** 0.3.2
- **Difficulty:** 🟡 Medium
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** `mypy core/ agents/` passes with zero errors.
- **Definition of Done:** Added to pre-commit hook.

### Task 0.3.4 — Full Bug & Edge-Case Backlog

- **Description:** Systematically go through the app's current behavior and log every known bug, crash, and edge case into the Known Issues Log.
- **Why Needed:** You can't fix what isn't written down — this becomes the input to Phase 9 (Testing) regression suite.
- **Implementation Notes:** Categorize by severity (Critical/High/Medium/Low) and by subsystem (voice/memory/tools/UI).
- **Dependencies:** 0.1.3
- **Difficulty:** 🟡 Medium
- **Priority:** 🟥 Critical
- **Status:** [ ] Not Started
- **Acceptance Criteria:** At least 15 minutes of active "break the app" testing performed; every finding logged with repro steps.
- **Definition of Done:** Known Issues Log populated and prioritized.

### Task 0.3.5 — Crash & Error Handling Baseline

- **Description:** Wrap the app entrypoint in a top-level exception handler that logs crashes instead of silently dying or dumping raw tracebacks to the user.
- **Why Needed:** Prevents silent failures; critical for a voice assistant users will trust with tasks.
- **Implementation Notes:** Log to file with timestamp + stack trace; show a friendly message in UI/voice ("Something went wrong, I've logged it").
- **Dependencies:** 0.1.3
- **Difficulty:** 🟡 Medium
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Forced exceptions in each major subsystem are caught, logged, and don't crash the whole app.
- **Definition of Done:** Verified with at least 3 injected failure scenarios.

---

## 🚦 Phase 0 Exit Criteria

- [ ] Repo follows the new folder structure with zero broken imports
- [ ] All config centralized, no secrets in git history
- [ ] One-command environment setup verified on 2+ machines/OSes
- [ ] Dependencies audited, pinned, and lint/format tooling enforced via pre-commit
- [ ] Known Issues Log contains a real, prioritized bug backlog
- [ ] Top-level crash handler in place

---

# Phase 1 — Core Architecture Refactor

## Phase Overview

- **Purpose:** Turn Emma-Lite from a script-like prototype into a modular system with clear service boundaries.
- **Goals:** Event system, service layer, dependency injection, async-first design, plugin-ready core.
- **Expected Outcome:** New features (agentic AI, memory, tools) can be added as isolated modules without touching unrelated code.
- **Estimated Complexity:** 🔴 Hard
- **Priority:** 🟥 Critical
- **Dependencies:** Phase 0 complete
- **Risks:** Over-engineering (building a "framework" instead of an app). Keep abstractions minimal and justified by actual current needs, not hypothetical future ones.
- **Deliverables:** Event bus, service registry, async core loop, DI container, IPC layer (if multi-process).

---

## Epic 1.1 — Modular Architecture & Service Layer

**Objective:** Split the monolith into independently testable services (voice, memory, tools, agent) communicating through defined interfaces.
**Why It Matters:** This is the single highest-leverage refactor in the whole project — everything from Phase 2 onward depends on it.
**Architecture Impact:** Fundamental — introduces the service boundary pattern used for the rest of the project.
**User Impact:** Indirect: faster feature delivery, fewer regressions.

### Task 1.1.1 — Define Service Interfaces (Contracts)

- **Description:** Write abstract base classes/protocols for each core service: `VoiceService`, `MemoryService`, `AgentService`, `ToolService`.
- **Why Needed:** Interfaces let you build/replace implementations independently and mock them in tests.
- **Implementation Notes:** Python: use `typing.Protocol` or `abc.ABC`. Keep interfaces small (Interface Segregation Principle).
- **Dependencies:** Phase 0
- **Difficulty:** 🟡 Medium
- **Priority:** 🟥 Critical
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Each service has a documented interface with method signatures and docstrings, no implementation logic yet.
- **Definition of Done:** Interfaces reviewed and committed to `core/interfaces/`.

### Task 1.1.2 — Implement Service Registry / Dependency Injection

- **Description:** Build a lightweight DI container that wires concrete implementations to interfaces at startup.
- **Why Needed:** Enables swapping implementations (e.g., local STT vs. cloud STT) via config, and makes unit testing with mocks trivial.
- **Implementation Notes:** Don't reach for a heavy DI framework — a simple `ServiceRegistry` class with `register()`/`resolve()` is usually enough at this scale.
- **Dependencies:** 1.1.1
- **Difficulty:** 🔴 Hard
- **Priority:** 🟥 Critical
- **Status:** [ ] Not Started
- **Acceptance Criteria:** App boots by resolving all services through the registry, zero direct cross-module instantiation.
- **Definition of Done:** At least one service successfully swapped via config without touching calling code.

### Task 1.1.3 — Migrate Existing Logic Into Services

- **Description:** Move existing voice/memory/tool logic behind the new interfaces.
- **Why Needed:** The interfaces are useless until real logic lives behind them.
- **Implementation Notes:** Migrate one service at a time; keep the app runnable after each migration (feature-flag the new path if risky).
- **Dependencies:** 1.1.2
- **Difficulty:** 🔴 Hard
- **Priority:** 🟥 Critical
- **Status:** [ ] Not Started
- **Acceptance Criteria:** All pre-existing functionality works identically through the new service layer.
- **Definition of Done:** Manual regression pass against the Known Issues Log baseline — no new regressions introduced.

### Task 1.1.4 — Service Health Checks

- **Description:** Each service exposes a `health_check()` returning status (ready/degraded/down).
- **Why Needed:** Foundation for monitoring (Phase 10) and graceful degradation (e.g., voice still works if memory DB is down).
- **Implementation Notes:** Keep it cheap to call — no expensive I/O in the health check itself.
- **Dependencies:** 1.1.3
- **Difficulty:** 🟢 Easy
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** `GET /health` (or CLI equivalent) reports per-service status.
- **Definition of Done:** Verified by manually killing one service dependency and observing correct degraded status.

---

## Epic 1.2 — Event System

**Objective:** Introduce a pub/sub event bus so services communicate without direct coupling.
**Why It Matters:** The agentic core, voice system, and UI all need to react to the same events (e.g., "user spoke," "task completed") without hardwiring every subscriber.
**Architecture Impact:** Adds an `EventBus` singleton/service most modules will depend on.
**User Impact:** Enables real-time UI updates and reactive voice interruption later.

### Task 1.2.1 — Design Event Bus & Event Schema

- **Description:** Build `core/events.py` with `publish(event)`/`subscribe(event_type, handler)`, and define a base `Event` dataclass with `type`, `payload`, `timestamp`, `source`.
- **Why Needed:** Consistent event shape prevents ad-hoc payload formats across modules.
- **Implementation Notes:** Async-first (`asyncio.Queue` backed) so it doesn't block the voice loop.
- **Dependencies:** 1.1.2
- **Difficulty:** 🟡 Medium
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Publishing and subscribing works across at least 2 independent services in a test.
- **Definition of Done:** Documented event catalog started in `docs/architecture/events.md`.

### Task 1.2.2 — Migrate Direct Calls to Events Where Appropriate

- **Description:** Identify tightly coupled cross-service calls and replace with event emit/listen where it reduces coupling (not everywhere — direct calls are fine for synchronous request/response).
- **Why Needed:** Avoids "event soup" while still decoupling truly async, fire-and-forget interactions.
- **Implementation Notes:** Good candidates: "wake word detected," "response generated," "tool execution finished," "error occurred."
- **Dependencies:** 1.2.1
- **Difficulty:** 🟡 Medium
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** At least 3 real interactions migrated to events with documented rationale for each.
- **Definition of Done:** No regressions vs. Task 1.1.3 baseline.

### Task 1.2.3 — Event Logging / Replay for Debugging

- **Description:** Optionally persist a rolling buffer of recent events to disk for post-mortem debugging.
- **Why Needed:** Agentic systems are hard to debug without a timeline of what triggered what.
- **Implementation Notes:** Ring buffer of last N events is enough; full replay is a stretch goal, not required now.
- **Dependencies:** 1.2.1
- **Difficulty:** 🟢 Easy
- **Priority:** 🟩 Low
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Last 100 events dumpable to a debug log on demand.
- **Definition of Done:** Verified via manual trigger.

---

## Epic 1.3 — Async Redesign

**Objective:** Ensure the core loop is async-first so voice I/O, tool calls, and LLM calls never block each other.
**Why It Matters:** A synchronous core is the #1 cause of a voice assistant feeling "laggy" or unresponsive during tool use.
**Architecture Impact:** Touches almost every module's function signatures.
**User Impact:** Directly felt — responsiveness and the ability to interrupt Emma mid-response.

### Task 1.3.1 — Audit Blocking Calls

- **Description:** Grep for synchronous I/O (file, network, subprocess) inside the hot path (voice loop, agent loop).
- **Why Needed:** You can't fix blocking calls you haven't found.
- **Implementation Notes:** Look especially at STT/TTS calls and any `requests.get` instead of `httpx`/`aiohttp`.
- **Dependencies:** Phase 0
- **Difficulty:** 🟢 Easy
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Full list of blocking calls documented with file/line references.
- **Definition of Done:** Committed as `docs/architecture/blocking_calls_audit.md`.

### Task 1.3.2 — Convert Core Loop to `asyncio`

- **Description:** Rewrite the main event/agent loop to run on `asyncio`, with blocking calls wrapped in `run_in_executor` or replaced with async-native libraries.
- **Why Needed:** Root fix for responsiveness.
- **Implementation Notes:** Do this incrementally per-service, not as one giant rewrite — high regression risk otherwise.
- **Dependencies:** 1.3.1, 1.1.3
- **Difficulty:** ⚫ Very Hard
- **Priority:** 🟥 Critical
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Core loop runs under `asyncio.run()`; no single blocking call exceeds ~50ms on the main loop thread.
- **Definition of Done:** Verified with a profiler (Task 8.x) showing no main-loop stalls during a tool call.

### Task 1.3.3 — Cancellation & Timeout Handling

- **Description:** Ensure long-running async tasks (LLM calls, tool execution) can be cancelled (e.g., user says "stop") and have sane timeouts.
- **Why Needed:** Prevents Emma from hanging forever on a stuck tool or unresponsive API.
- **Implementation Notes:** Use `asyncio.wait_for` with per-tool configurable timeouts; propagate `CancelledError` cleanly.
- **Dependencies:** 1.3.2
- **Difficulty:** 🔴 Hard
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** A deliberately hung mock tool is cancellable mid-execution without crashing the app.
- **Definition of Done:** Covered by an integration test (Phase 9).

---

## Epic 1.4 — Plugin Architecture Foundation

**Objective:** Lay the groundwork (not the full SDK — that's Phase 5) for external code to extend Emma-Lite safely.
**Why It Matters:** A plugin marketplace (Phase 13) is a real revenue lever; the architecture needs to support it from early on or retrofitting is painful.
**Architecture Impact:** Introduces a plugin loader and a sandboxing boundary concept (hardened later in Phase 7).
**User Impact:** Long-term — third-party capabilities.

### Task 1.4.1 — Define Plugin Manifest Format

- **Description:** Design a `plugin.yaml`/`plugin.json` schema: name, version, permissions requested, entrypoint.
- **Why Needed:** Structured manifests are required for permissioning (Phase 7) and marketplace listing (Phase 13).
- **Implementation Notes:** Version the schema itself (`manifest_version: 1`) so it can evolve.
- **Dependencies:** 1.1.1
- **Difficulty:** 🟡 Medium
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Schema documented with a working example manifest.
- **Definition of Done:** Committed to `docs/architecture/plugin_manifest.md`.

### Task 1.4.2 — Basic Plugin Loader (Discovery Only)

- **Description:** Scan a `plugins/` directory, parse manifests, and register plugin metadata (do not execute untrusted code yet — that's gated behind Phase 7 sandboxing).
- **Why Needed:** Proves the discovery mechanism before investing in execution/sandboxing.
- **Implementation Notes:** Fail gracefully on malformed manifests; never crash core app startup due to a bad plugin.
- **Dependencies:** 1.4.1
- **Difficulty:** 🟡 Medium
- **Priority:** 🟩 Low
- **Status:** [ ] Not Started
- **Acceptance Criteria:** A dummy plugin folder is discovered and its metadata logged at startup.
- **Definition of Done:** Verified with one valid and one intentionally broken manifest.

---

## 🚦 Phase 1 Exit Criteria

- [ ] All core functionality runs through the service layer via DI, not direct instantiation
- [ ] Event bus operational with a documented event catalog
- [ ] Core loop is async with no main-thread blocking calls > 50ms
- [ ] Cancellation/timeout handling verified for at least one long-running operation
- [ ] Plugin manifest format defined and basic discovery working

---

# Phase 2 — Agentic AI Core

## Phase Overview

- **Purpose:** Build the "brain" — planning, reasoning, tool routing, and self-reflection that make Emma-Lite an *agent*, not just a chatbot with a mic.
- **Goals:** A working Planner → Tool Router → Executor → Reflector loop with context management.
- **Expected Outcome:** Emma can take a multi-step natural-language goal, break it into actions, execute tools, evaluate results, and recover from failure.
- **Estimated Complexity:** ⚫ Very Hard
- **Priority:** 🟥 Critical
- **Dependencies:** Phase 1 complete (service layer, async core, event bus)
- **Risks:** Over-engineering a multi-agent system before a single-agent loop is reliable. Build the simplest loop that works first, add orchestration complexity only when a real use case demands it.
- **Deliverables:** Planner, Reasoner, Tool Router, Context Manager, Reflection/self-evaluation loop, single-agent orchestrator (multi-agent is a stretch epic).

---

## Epic 2.1 — Planner

**Objective:** Convert a user goal into an ordered sequence of steps/tool calls.
**Why It Matters:** This is what separates "assistant that answers questions" from "assistant that gets things done."
**Architecture Impact:** New `agents/planner.py` service, consumes `AgentService` interface from Phase 1.
**User Impact:** Direct — enables multi-step commands like "book the meeting and email the team the notes."

### Task 2.1.1 — Define Plan & Step Data Structures

- **Description:** Create `Plan` and `Step` dataclasses: goal, ordered steps, each step's tool, args, expected outcome, status.
- **Why Needed:** Structured plans are inspectable, loggable, and resumable — free-text "plans" from an LLM are not.
- **Implementation Notes:** Include a `step.status` enum: `pending/running/done/failed/skipped`.
- **Dependencies:** Phase 1
- **Difficulty:** 🟢 Easy
- **Priority:** 🟥 Critical
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Data structures serialize to/from JSON cleanly (needed for logging + memory storage later).
- **Definition of Done:** Unit tested.

### Task 2.1.2 — LLM-Based Plan Generation

- **Description:** Prompt the LLM to decompose a goal into a `Plan` given the current available tool catalog.
- **Why Needed:** Core planning capability.
- **Implementation Notes:** Use structured output (JSON mode / function-calling schema) rather than parsing free text — far more reliable. Always validate the LLM's output against the `Plan` schema before executing anything.
- **Dependencies:** 2.1.1
- **Difficulty:** 🔴 Hard
- **Priority:** 🟥 Critical
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Given 10 varied test goals, the planner produces valid, schema-conformant plans for at least 9/10.
- **Definition of Done:** Test suite of sample goals + expected plan shapes committed to `tests/agents/test_planner.py`.
- 💡 **Tip:** Start with single-tool goals, then two-step goals, then multi-step. Don't test complex chains until simple ones are rock solid.

### Task 2.1.3 — Plan Validation Layer

- **Description:** Before execution, validate that every planned tool exists, required args are present, and no destructive step lacks confirmation (ties into Phase 7 permissions).
- **Why Needed:** Prevents the agent from confidently attempting to call a tool that doesn't exist or is missing required parameters.
- **Implementation Notes:** Reject and re-prompt the LLM with the validation error if the plan is invalid (self-correction loop, capped at N retries).
- **Dependencies:** 2.1.2, Epic 2.3 (Tool Router)
- **Difficulty:** 🟡 Medium
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Invalid plans are caught before execution 100% of the time in test cases.
- **Definition of Done:** Covered by unit tests including at least 3 deliberately malformed plans.

### Task 2.1.4 — Dynamic Re-Planning

- **Description:** If a step fails or the world state changes mid-execution, allow the planner to revise the remaining plan rather than blindly continuing.
- **Why Needed:** Real-world tool calls fail (network errors, permission denials) — rigid plans break immediately without this.
- **Implementation Notes:** Feed the Reflector's (Epic 2.5) failure analysis back into a re-plan prompt with the original goal + completed steps + failure reason.
- **Dependencies:** 2.1.2, Epic 2.5
- **Difficulty:** 🔴 Hard
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** A simulated mid-plan tool failure results in a revised plan that still achieves the goal or gracefully informs the user why it can't.
- **Definition of Done:** Verified via a scripted failure-injection test.

---

## Epic 2.2 — Reasoner

**Objective:** Provide step-by-step reasoning/decision-making for ambiguous requests before/during planning.
**Why It Matters:** Not every request needs a full plan — some need clarification, disambiguation, or a direct answer. The Reasoner decides "plan vs. answer vs. ask for clarification."
**Architecture Impact:** Sits in front of the Planner as a routing/triage layer.
**User Impact:** Fewer wrong actions taken on ambiguous commands ("send it" — send what, to whom?).

### Task 2.2.1 — Intent Classification Layer

- **Description:** Classify incoming user input into: `direct_answer`, `needs_plan`, `needs_clarification`, `chit_chat`.
- **Why Needed:** Prevents the heavy planner pipeline from firing on "hi Emma, how are you."
- **Implementation Notes:** A cheap/fast local model or a compact prompt is enough here — don't burn a full reasoning-model call on triage.
- **Dependencies:** Phase 1
- **Difficulty:** 🟡 Medium
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** ≥90% correct classification on a 30-example hand-labeled test set.
- **Definition of Done:** Test set + results committed to `tests/agents/test_intent_classifier.py`.

### Task 2.2.2 — Clarification Question Generation

- **Description:** When intent is ambiguous, generate a specific, minimal clarifying question rather than a generic "can you elaborate?"
- **Why Needed:** Bad clarification UX is a top complaint in agentic assistants — it should feel like Emma understood *what* was ambiguous.
- **Implementation Notes:** Prompt should include the specific missing slot (e.g., recipient, date, file) rather than the whole context blindly.
- **Dependencies:** 2.2.1
- **Difficulty:** 🟡 Medium
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** For 5 deliberately ambiguous test prompts, generated questions correctly target the missing information.
- **Definition of Done:** Manual review pass.

### Task 2.2.3 — Chain-of-Thought / Scratchpad Reasoning

- **Description:** For complex reasoning steps, give the model a private scratchpad separate from the user-facing response.
- **Why Needed:** Improves reasoning quality without leaking "thinking out loud" into voice output (which feels broken to users).
- **Implementation Notes:** Strip/never speak scratchpad content; only log it for debugging.
- **Dependencies:** 2.2.1
- **Difficulty:** 🟡 Medium
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Scratchpad reasoning never appears in TTS output or chat UI by default (debug mode may expose it).
- **Definition of Done:** Verified manually across 10 varied prompts.

---

## Epic 2.3 — Tool Router

**Objective:** Given a planned step, select and correctly invoke the right tool with validated arguments.
**Why It Matters:** This is the bridge between "the model decided to do something" and "something actually happened" — bugs here are the scariest class (wrong tool, wrong args, unintended side effects).
**Architecture Impact:** New `agents/tool_router.py`, tightly coupled to the Tool System (Phase 5).
**User Impact:** Direct — correctness and safety of every action Emma takes.

### Task 2.3.1 — Tool Registry & Schema Enforcement

- **Description:** Central registry of available tools with JSON-schema-defined input/output contracts.
- **Why Needed:** The planner and router both need a single source of truth for "what tools exist and what do they need."
- **Implementation Notes:** Reuse the plugin manifest concept from Task 1.4.1 — tools and plugins should share a registration pattern.
- **Dependencies:** Phase 1 (1.4.1)
- **Difficulty:** 🟡 Medium
- **Priority:** 🟥 Critical
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Every built-in tool is registered with a validated schema; unregistered tool calls are rejected.
- **Definition of Done:** Unit tested against at least 5 tools.

### Task 2.3.2 — Argument Validation & Coercion

- **Description:** Validate LLM-provided arguments against tool schema before execution; coerce safe types (e.g., string "5" → int 5).
- **Why Needed:** LLMs frequently produce near-correct but technically invalid arguments — strict rejection without coercion causes needless failures.
- **Implementation Notes:** Use `pydantic` models per tool for validation; log every coercion for later analysis.
- **Dependencies:** 2.3.1
- **Difficulty:** 🟡 Medium
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Malformed-but-recoverable args are coerced successfully in ≥80% of test cases; truly invalid args are rejected with a clear error fed back to the planner.
- **Definition of Done:** Covered by unit tests.

### Task 2.3.3 — Confirmation Gate for Destructive Actions

- **Description:** Tools marked `destructive: true` in their schema require explicit user confirmation before execution.
- **Why Needed:** Prevents Emma from, say, deleting files or sending an email without the user's final say — critical for trust.
- **Implementation Notes:** Confirmation should be spoken/shown clearly: "I'm about to delete 3 files — confirm?" Ties into Security (Phase 7) permission scopes.
- **Dependencies:** 2.3.1
- **Difficulty:** 🟡 Medium
- **Priority:** 🟥 Critical
- **Status:** [ ] Not Started
- **Acceptance Criteria:** 100% of tools flagged destructive require confirmation in test runs; no bypass path exists.
- **Definition of Done:** Verified via a security-focused test pass (cross-referenced in Phase 7).

### Task 2.3.4 — Tool Execution Sandboxing Hook

- **Description:** Route all tool execution through a single execution point that will later be wrapped by the sandbox (Phase 7) — don't let tools run arbitrary code directly from the router.
- **Why Needed:** Establishes the choke point security hardening will attach to later, rather than retrofitting it into scattered call sites.
- **Implementation Notes:** Even a no-op passthrough wrapper now saves a large refactor later.
- **Dependencies:** 2.3.1
- **Difficulty:** 🟢 Easy
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** All tool calls, without exception, pass through `ToolRouter.execute()`.
- **Definition of Done:** Verified via a code search — zero direct tool-function calls outside the router.

---

## Epic 2.4 — Context Management

**Objective:** Manage what information (conversation history, memory retrievals, tool results) is fed into each LLM call, within token budget.
**Why It Matters:** Poor context management is the #1 cause of both hallucination and blown API costs in agentic systems.
**Architecture Impact:** New `agents/context_manager.py`, consumed by Planner, Reasoner, and Tool Router.
**User Impact:** More accurate, more consistent responses; lower latency/cost.

### Task 2.4.1 — Context Window Budget System

- **Description:** Implement a token-budget allocator: X% for system prompt, Y% for conversation history, Z% for retrieved memory, reserve for output.
- **Why Needed:** Without an explicit budget, context silently overflows or gets truncated in unpredictable places.
- **Implementation Notes:** Use `tiktoken` or the model's tokenizer to count precisely, don't estimate by character count.
- **Dependencies:** Phase 1
- **Difficulty:** 🟡 Medium
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** No LLM call ever exceeds the model's context limit in testing, including long-conversation stress tests.
- **Definition of Done:** Verified with a 200-turn synthetic conversation test.

### Task 2.4.2 — Conversation History Summarization

- **Description:** When history exceeds budget, summarize older turns instead of hard-truncating.
- **Why Needed:** Hard truncation loses important early context (e.g., a stated user preference from 50 turns ago); summarization preserves gist.
- **Implementation Notes:** Trigger summarization asynchronously in the background before it's actually needed, to avoid adding latency to the critical path.
- **Dependencies:** 2.4.1
- **Difficulty:** 🔴 Hard
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** A fact stated early in a long conversation is still retrievable/referenced correctly after summarization triggers.
- **Definition of Done:** Verified via a scripted long-conversation test.

### Task 2.4.3 — Relevant-Context Retrieval Injection

- **Description:** Wire the Context Manager to query the Memory System (Phase 3) for relevant facts/preferences and inject them selectively, not wholesale.
- **Why Needed:** Ties short-term reasoning to long-term memory without blowing the token budget.
- **Implementation Notes:** Use retrieval scoring (Phase 3 vector search) with a relevance threshold, and cap the number of injected memories.
- **Dependencies:** 2.4.1, Phase 3
- **Difficulty:** 🔴 Hard
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Injected memories are demonstrably relevant (manual spot-check on 10 queries, ≥8/10 relevant).
- **Definition of Done:** Reviewed and logged.

---

## Epic 2.5 — Reflection & Self-Evaluation

**Objective:** After executing a plan/step, have the agent evaluate whether the outcome actually matches the goal, and learn from failures.
**Why It Matters:** Without reflection, a "successful" tool call (HTTP 200) can still fail the user's actual intent — reflection catches this gap.
**Architecture Impact:** New `agents/reflector.py`, feeds back into Dynamic Re-Planning (2.1.4) and Memory (Phase 3, for storing lessons).
**User Impact:** Fewer silent failures — Emma catches and corrects her own mistakes more often.

### Task 2.5.1 — Outcome Evaluation Against Goal

- **Description:** After each step/plan completion, prompt the model (or use heuristics) to judge success/failure against the original stated goal.
- **Why Needed:** Closes the loop — "the tool didn't error" ≠ "the goal was achieved."
- **Implementation Notes:** Keep evaluation cheap for simple/deterministic tools (e.g., file exists check) and reserve LLM-based judgment for ambiguous outcomes.
- **Dependencies:** 2.1.1, 2.3.1
- **Difficulty:** 🔴 Hard
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** In 10 test scenarios with intentionally subtle failures (e.g., email sent to wrong recipient format), ≥7/10 are correctly flagged.
- **Definition of Done:** Test suite committed.

### Task 2.5.2 — Failure Reason Extraction

- **Description:** On failure, extract a structured reason (`tool_error`, `wrong_args`, `permission_denied`, `ambiguous_goal`, `unexpected_result`) rather than just a free-text error.
- **Why Needed:** Structured failure reasons power both the re-planning loop and the technical-debt/known-issues logging automatically.
- **Implementation Notes:** Map common exception types to reasons deterministically; fall back to LLM classification for novel errors.
- **Dependencies:** 2.5.1
- **Difficulty:** 🟡 Medium
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** 100% of test failures produce a non-null structured reason.
- **Definition of Done:** Verified in unit tests.

### Task 2.5.3 — Lessons-Learned Memory Write-Back

- **Description:** Store notable failures/successes as memory entries (Phase 3) so future planning avoids repeating the same mistake.
- **Why Needed:** True "learning" behavior — this is what makes Emma feel like it improves over time rather than repeating errors.
- **Implementation Notes:** Tag these memories distinctly (`type: lesson`) so they can be weighted differently in retrieval.
- **Dependencies:** 2.5.2, Phase 3
- **Difficulty:** 🔴 Hard
- **Priority:** 🟩 Low
- **Status:** [ ] Not Started
- **Acceptance Criteria:** A repeated failure scenario is handled differently (better) the second time it's encountered in a test.
- **Definition of Done:** Verified via a before/after scripted test.

---

## Epic 2.6 — Single-Agent Orchestration Loop (Multi-Agent Deferred)

**Objective:** Wire Planner → Reasoner → Tool Router → Reflector into one coherent, observable loop.
**Why It Matters:** This is the actual "agent" — all the previous epics are components; this is the assembly.
**Architecture Impact:** New `agents/orchestrator.py` — the top-level entrypoint for any agentic request.
**User Impact:** This is what the user experiences as "Emma."

### Task 2.6.1 — Orchestrator State Machine

- **Description:** Implement the loop as an explicit state machine: `Idle → Reasoning → Planning → Executing → Reflecting → (Replanning | Done)`.
- **Why Needed:** Explicit states make the system debuggable and preventable from getting stuck in silent loops.
- **Implementation Notes:** Emit an event (Epic 1.2) on every state transition for observability/UI feedback (Phase 6).
- **Dependencies:** Epics 2.1–2.5
- **Difficulty:** ⚫ Very Hard
- **Priority:** 🟥 Critical
- **Status:** [ ] Not Started
- **Acceptance Criteria:** A 3-step real-world goal ("check my calendar, summarize today's meetings, and read it to me") completes end-to-end through the full state machine.
- **Definition of Done:** End-to-end integration test passes (Phase 9).

### Task 2.6.2 — Max Iteration / Loop Guard

- **Description:** Hard cap on re-planning iterations and total tool calls per goal to prevent infinite loops (and runaway API cost).
- **Why Needed:** Agentic loops can silently spiral — a stuck reflection→replan cycle without a cap could hang or spend money indefinitely.
- **Implementation Notes:** Configurable cap (e.g., 5 replans, 20 total tool calls); on cap hit, gracefully inform the user rather than crashing.
- **Dependencies:** 2.6.1
- **Difficulty:** 🟡 Medium
- **Priority:** 🟥 Critical
- **Status:** [ ] Not Started
- **Acceptance Criteria:** A deliberately unsolvable goal terminates gracefully within the configured cap in a test.
- **Definition of Done:** Verified via a scripted "impossible goal" test.
- ⚠️ **Warning:** Skipping this task is a real financial risk if you're using paid LLM APIs — a bad loop can burn through budget in minutes.

### Task 2.6.3 — (Stretch) Multi-Agent Delegation

- **Description:** Allow the orchestrator to spin up specialized sub-agents (e.g., a "research agent," a "coding agent") for complex sub-goals.
- **Why Needed:** Only pursue this once the single-agent loop is proven reliable in production use — premature multi-agent complexity is a common cause of unshippable agentic projects.
- **Implementation Notes:** Gate behind a feature flag (Task 0.2.4). Treat as Phase 2.5, not Phase 2 core.
- **Dependencies:** 2.6.1, 2.6.2, real-world usage data
- **Difficulty:** ⚫ Very Hard
- **Priority:** 🟩 Low
- **Status:** [ ] Not Started
- **Acceptance Criteria:** N/A until scoped — do not start this task until Phase 2.1–2.6.2 have been running stably for real usage.
- **Definition of Done:** N/A — revisit after MVP commercial validation (Phase 13).

---

## 🚦 Phase 2 Exit Criteria

- [ ] Planner reliably produces valid plans for varied real-world goals
- [ ] Reasoner correctly triages direct-answer vs. plan vs. clarification cases
- [ ] Tool Router validates, coerces, and safely gates all tool execution
- [ ] Context Manager keeps every LLM call within budget on long conversations
- [ ] Reflection loop catches subtle failures and can trigger re-planning
- [ ] Full orchestration loop passes an end-to-end multi-step integration test
- [ ] Loop guard prevents runaway execution/cost

---

# Phase 3 — Memory System

## Phase Overview

- **Purpose:** Give Emma-Lite persistent, retrievable memory — both short-term working memory and long-term knowledge about the user.
- **Goals:** Vector-backed long-term memory, structured short-term context, preference storage, pruning strategy.
- **Expected Outcome:** Emma remembers user preferences and past interactions across sessions and retrieves them relevantly, without unbounded storage growth.
- **Estimated Complexity:** 🔴 Hard
- **Priority:** 🟧 High
- **Dependencies:** Phase 1 (service layer), feeds Phase 2 (Context Manager)
- **Risks:** Storing too much (privacy/performance) or retrieving irrelevant memories (context pollution). Treat memory design as a precision problem, not a "store everything" problem.
- **Deliverables:** Short-term memory store, vector DB integration, embedding pipeline, preferences store, pruning job, retrieval scoring.

---

## Epic 3.1 — Short-Term Memory

**Objective:** Maintain working memory for the current session/task (recent turns, active plan state).
**Why It Matters:** This is what makes a conversation coherent turn-to-turn without hitting the vector DB for every trivial lookup.
**Architecture Impact:** `memory/short_term.py`, in-process/in-memory store with optional Redis backing for multi-process setups.
**User Impact:** Conversational coherence within a session.

### Task 3.1.1 — Session-Scoped Memory Store

- **Description:** In-memory ring buffer of recent turns + active plan/task state, keyed by session ID.
- **Why Needed:** Foundation for any conversational coherence.
- **Implementation Notes:** Cap by both turn count and token count, whichever hits first.
- **Dependencies:** Phase 1
- **Difficulty:** 🟢 Easy
- **Priority:** 🟥 Critical
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Session memory correctly persists and expires per configured limits.
- **Definition of Done:** Unit tested.

### Task 3.1.2 — Session Persistence Across Restarts (Optional Resume)

- **Description:** Optionally serialize short-term memory to disk so a session can resume after app restart.
- **Why Needed:** Crashes/updates shouldn't lose an in-progress multi-step task.
- **Implementation Notes:** Only persist if a plan was actively in-progress — don't bother for idle chit-chat sessions.
- **Dependencies:** 3.1.1
- **Difficulty:** 🟡 Medium
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** An in-progress multi-step plan survives an app restart and resumes correctly in a test.
- **Definition of Done:** Verified via a forced-restart integration test.

---

## Epic 3.2 — Long-Term Memory & Vector Database

**Objective:** Store durable facts/preferences/history with semantic retrieval.
**Why It Matters:** This is the technical differentiator you're best positioned to own given your fine-tuning/local-LLM/embeddings background — worth investing real care here.
**Architecture Impact:** `memory/long_term.py` + vector DB integration (e.g., Chroma, Qdrant, or SQLite+FAISS for a lightweight local-first setup).
**User Impact:** "Emma remembers me" — the single highest-perceived-value memory feature.

### Task 3.2.1 — Vector DB Selection & Integration

- **Description:** Choose and integrate a local-first vector store (Chroma/Qdrant/LanceDB) suited to a desktop-installed product.
- **Why Needed:** Local-first fits both your privacy-sensitive-vertical thesis and avoids cloud dependency for a core feature.
- **Implementation Notes:** Favor an embedded DB (no separate server process required) for consumer install simplicity; something like Qdrant-in-process or Chroma's local mode.
- **Dependencies:** Phase 1
- **Difficulty:** 🟡 Medium
- **Priority:** 🟥 Critical
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Vector DB installs and runs with zero extra setup steps beyond the Task 0.2.3 bootstrap script.
- **Definition of Done:** Verified on a clean environment.

### Task 3.2.2 — Embedding Pipeline

- **Description:** Build the pipeline that turns memory-worthy text (facts, preferences, summaries) into embeddings and stores them with metadata.
- **Why Needed:** Core retrieval mechanism.
- **Implementation Notes:** Leverage your local embedding model experience — running embeddings locally (e.g., a small sentence-transformer, quantized) avoids per-call API cost and keeps user data on-device, a genuine selling point for privacy-sensitive verticals.
- **Dependencies:** 3.2.1
- **Difficulty:** 🟡 Medium
- **Priority:** 🟥 Critical
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Text → embedding → stored → retrievable round-trip verified.
- **Definition of Done:** Unit tested with sample facts.

### Task 3.2.3 — Memory Write Policy (What Gets Stored)

- **Description:** Define explicit rules for what qualifies as long-term-memory-worthy (stated preferences, recurring facts, explicit "remember this") vs. what should never be stored (transient chit-chat, sensitive data without consent).
- **Why Needed:** Prevents both memory bloat and privacy risk — this is a policy decision, not just a technical one.
- **Implementation Notes:** Start conservative: only store explicitly confirmed facts/preferences, expand write policy based on real usage patterns.
- **Dependencies:** 3.2.2
- **Difficulty:** 🟡 Medium
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Policy documented; a review of 20 sample conversations shows no over-storage of transient/sensitive content.
- **Definition of Done:** Documented in `docs/architecture/memory_policy.md`.

### Task 3.2.4 — Retrieval Scoring & Relevance Filtering

- **Description:** Rank retrieved memories by a combination of semantic similarity, recency, and confirmed importance; filter below a relevance threshold.
- **Why Needed:** Raw top-K similarity search alone frequently surfaces stale or tangential memories.
- **Implementation Notes:** Simple weighted score: `0.6*similarity + 0.3*recency_decay + 0.1*importance_flag` is a reasonable starting formula — tune empirically.
- **Dependencies:** 3.2.2, feeds Task 2.4.3
- **Difficulty:** 🔴 Hard
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** On a 15-query relevance test set, ≥85% of top-3 retrieved memories are judged relevant by manual review.
- **Definition of Done:** Test set + scoring results committed.

### Task 3.2.5 — Memory Pruning & Decay

- **Description:** Periodic job to decay/archive/delete low-value, stale, or superseded memories.
- **Why Needed:** Unbounded memory growth degrades both retrieval quality and performance over months of use.
- **Implementation Notes:** Prefer soft-archival over hard delete initially (safer, reversible); add a user-facing "forget this" command too (ties to Task 3.4.x).
- **Dependencies:** 3.2.4
- **Difficulty:** 🟡 Medium
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** A simulated 6-month memory accumulation test shows pruning keeps retrieval latency stable.
- **Definition of Done:** Verified with a synthetic load test.

---

## Epic 3.3 — User Preferences Store

**Objective:** Fast, structured (non-semantic) storage for explicit user settings/preferences distinct from freeform long-term memory.
**Why It Matters:** Preferences (units, wake word sensitivity, voice choice) need deterministic, instant lookup — not vector search.
**Architecture Impact:** `memory/preferences.py`, simple key-value store (SQLite table is sufficient).
**User Impact:** Personalization and Settings UI (Phase 6) depend directly on this.

### Task 3.3.1 — Preferences Schema & Store

- **Description:** Structured key-value store with typed values and defaults.
- **Why Needed:** Foundation for the Settings UI and personalized behavior.
- **Implementation Notes:** SQLite is sufficient and keeps the install lightweight; avoid adding a second DB just for this.
- **Dependencies:** Phase 1
- **Difficulty:** 🟢 Easy
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Preferences read/write round-trip with defaults fallback verified.
- **Definition of Done:** Unit tested.

### Task 3.3.2 — Preference-Aware Response Generation

- **Description:** Wire preferences (units, tone, verbosity) into the Context Manager (Task 2.4.x) so responses respect them automatically.
- **Why Needed:** This is where preference storage becomes user-visible value rather than just a database table.
- **Implementation Notes:** Inject as a compact system-prompt fragment, not full preference dump every call.
- **Dependencies:** 3.3.1, Task 2.4.1
- **Difficulty:** 🟡 Medium
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Changing a preference (e.g., "use metric units") visibly changes subsequent responses in a test.
- **Definition of Done:** Manually verified across 3 preference types.

---

## Epic 3.4 — Memory Transparency & User Control

**Objective:** Give users visibility into and control over what Emma remembers — critical for trust and for privacy-sensitive commercial verticals.
**Why It Matters:** This directly supports your stated PharmaDox/privacy-sensitive-vertical thesis — memory transparency is a sellable trust feature, not just a nice-to-have.
**Architecture Impact:** Read/delete APIs on the memory service, surfaced in UI (Phase 6).
**User Impact:** Direct trust and compliance value.

### Task 3.4.1 — "What Do You Remember About Me" Query

- **Description:** A command/UI view that lists stored long-term memories in human-readable form.
- **Why Needed:** Transparency is both a UX trust feature and, in regulated verticals, close to a compliance requirement.
- **Implementation Notes:** Group by category (preferences, facts, history) for readability.
- **Dependencies:** Epic 3.2
- **Difficulty:** 🟡 Medium
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Command returns an accurate, complete listing verified against direct DB inspection.
- **Definition of Done:** Manually verified.

### Task 3.4.2 — Selective & Full Memory Deletion

- **Description:** "Forget X" (targeted) and "forget everything" (full wipe) commands with confirmation.
- **Why Needed:** User control over personal data is both good practice and, in many jurisdictions, a legal expectation.
- **Implementation Notes:** Full wipe should also clear vector DB entries, not just metadata — verify no orphaned embeddings remain.
- **Dependencies:** 3.4.1
- **Difficulty:** 🟡 Medium
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Post-deletion, no trace of deleted content is retrievable via any query path.
- **Definition of Done:** Verified via direct DB inspection after deletion.

---

## 🚦 Phase 3 Exit Criteria

- [ ] Short-term memory maintains session coherence and survives restarts for in-progress tasks
- [ ] Long-term memory stores and retrieves relevant facts with ≥85% relevance on the test set
- [ ] Explicit memory write policy documented and followed
- [ ] Pruning job keeps performance stable under simulated long-term load
- [ ] Preferences store integrated into response generation
- [ ] User can view and fully delete their stored memory

---

# Phase 4 — Voice System

## Phase Overview

- **Purpose:** Make voice interaction feel natural, fast, and interruptible — the core UX differentiator of a voice-first assistant.
- **Goals:** Reliable wake word, accurate STT, natural TTS, streaming responses, mid-response interruption, noise handling.
- **Expected Outcome:** Voice interaction feels closer to a real conversation than a walkie-talkie exchange.
- **Estimated Complexity:** 🔴 Hard
- **Priority:** 🟧 High
- **Dependencies:** Phase 1 (async core), benefits from Phase 2 (agent loop) for full command handling
- **Risks:** Underestimating how much latency and interruption handling matter to perceived quality — this is usually where "impressive demo" and "usable product" diverge most sharply.
- **Deliverables:** Wake word engine, STT pipeline, TTS pipeline, streaming audio I/O, VAD, noise suppression, interruption handling.

---

## Epic 4.1 — Wake Word & Voice Activity Detection

**Objective:** Reliable, low-latency, low-false-positive wake word detection running continuously with minimal resource use.
**Why It Matters:** A wake word that misfires or misses is the single fastest way to lose user trust in a voice product.
**Architecture Impact:** `voice/wake_word.py`, always-on background listener feeding the main pipeline via events.
**User Impact:** First impression of every single interaction.

### Task 4.1.1 — Wake Word Engine Selection/Tuning

- **Description:** Select (e.g., Porcupine, openWakeWord) or fine-tune a wake word model for "Emma."
- **Why Needed:** Foundation of the whole voice interaction loop.
- **Implementation Notes:** Given your fine-tuning background, training a custom wake-word model on "Emma" specifically (vs. a generic library default) is a real quality differentiator worth the investment.
- **Dependencies:** Phase 1
- **Difficulty:** 🔴 Hard
- **Priority:** 🟥 Critical
- **Status:** [ ] Not Started
- **Acceptance Criteria:** <5% false-negative rate and <1 false-positive/hour in a real-room test.
- **Definition of Done:** Measured against a recorded test set of 100+ utterances (mix of wake phrase, similar-sounding phrases, and silence/background noise).

### Task 4.1.2 — Voice Activity Detection (VAD)

- **Description:** Detect start/end of user speech after wake word triggers, to know when to stop listening and start processing.
- **Why Needed:** Without VAD, Emma either cuts users off mid-sentence or waits too long after they finish, both feel broken.
- **Implementation Notes:** `webrtcvad` or `silero-vad` are solid lightweight options; tune silence-timeout empirically.
- **Dependencies:** 4.1.1
- **Difficulty:** 🟡 Medium
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** End-of-speech detected within 300–500ms of actual silence in test recordings, across varied speaking paces.
- **Definition of Done:** Measured against a test set of recordings with varied pause patterns.

### Task 4.1.3 — Noise Suppression

- **Description:** Apply noise suppression/echo cancellation before wake word/STT processing.
- **Why Needed:** Real-world environments (fans, TV, other voices) will otherwise tank both wake word and STT accuracy.
- **Implementation Notes:** `RNNoise` or `webrtc` audio processing modules are good lightweight starting points.
- **Dependencies:** 4.1.1
- **Difficulty:** 🔴 Hard
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** STT accuracy on a noisy test set improves measurably (document before/after WER — word error rate).
- **Definition of Done:** Before/after WER comparison committed to `docs/voice/noise_suppression_results.md`.

---

## Epic 4.2 — Speech Recognition (STT)

**Objective:** Fast, accurate transcription with support for both local (privacy) and cloud (accuracy ceiling) backends.
**Why It Matters:** STT accuracy directly caps every downstream capability — the agent can't act on what it misheard.
**Architecture Impact:** `voice/stt.py`, implements the `VoiceService` STT interface from Phase 1, swappable backend.
**User Impact:** Direct — every single voice command's accuracy floor.

### Task 4.2.1 — Local STT Integration (Whisper or equivalent)

- **Description:** Integrate a local STT model (e.g., faster-whisper, quantized for your GPU setup) as the default privacy-preserving backend.
- **Why Needed:** Aligns with the local-LLM/privacy-sensitive-vertical positioning and avoids per-request cloud cost/latency.
- **Implementation Notes:** Use a quantized model sized to run comfortably on consumer GPUs (your RTX 4060 Ti-class target) with acceptable latency — this is squarely your area of expertise.
- **Dependencies:** Phase 1
- **Difficulty:** 🔴 Hard
- **Priority:** 🟥 Critical
- **Status:** [ ] Not Started
- **Acceptance Criteria:** <1.5s transcription latency for a 5-second utterance on target hardware; WER <10% on a clean-audio test set.
- **Definition of Done:** Benchmarked and documented in `docs/voice/stt_benchmarks.md`.

### Task 4.2.2 — Cloud STT Fallback (Optional Backend)

- **Description:** Optional cloud STT backend for higher accuracy or lower-end hardware, toggleable via config/preferences.
- **Why Needed:** Not every user will have GPU headroom — a fallback broadens addressable users.
- **Implementation Notes:** Abstract behind the same `STTService` interface so switching is a config change, not a code change.
- **Dependencies:** 4.2.1, Task 1.1.1
- **Difficulty:** 🟡 Medium
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Backend switch via config with zero code changes required.
- **Definition of Done:** Verified by switching backends and re-running the benchmark suite.

### Task 4.2.3 — Streaming Partial Transcription

- **Description:** Emit partial transcripts as the user speaks (not just final result) for responsive UI feedback.
- **Why Needed:** Seeing live transcription (even imperfect) makes the system feel responsive rather than frozen.
- **Implementation Notes:** Emit partials via the Event Bus (Epic 1.2) for UI consumption; only the final transcript feeds the agent loop.
- **Dependencies:** 4.2.1
- **Difficulty:** 🔴 Hard
- **Priority:** 🟩 Low
- **Status:** [ ] Not Started
- **Acceptance Criteria:** UI (once Phase 6 exists) shows live-updating text during speech.
- **Definition of Done:** Verified visually.

---

## Epic 4.3 — Text-to-Speech (TTS)

**Objective:** Natural-sounding, low-latency, streaming TTS output.
**Why It Matters:** Robotic or laggy TTS undermines the whole "assistant" illusion no matter how good the reasoning is.
**Architecture Impact:** `voice/tts.py`, implements `TTSService` interface.
**User Impact:** Direct — the "voice" of the product, and a real brand/personality lever.

### Task 4.3.1 — TTS Engine Selection

- **Description:** Evaluate local (Piper, Coqui) vs. cloud (ElevenLabs, Azure) TTS for the quality/latency/cost/privacy tradeoff.
- **Why Needed:** This decision affects cost structure, latency, and the privacy-first positioning simultaneously.
- **Implementation Notes:** Consider a hybrid: local for quick acks/short responses, cloud-quality voice for longer/important responses if budget allows — but only if it doesn't break interruption timing.
- **Dependencies:** Phase 1
- **Difficulty:** 🟡 Medium
- **Priority:** 🟥 Critical
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Decision documented with a comparison table (latency, quality (subjective 1-5), cost/request, offline capability).
- **Definition of Done:** Committed to `docs/voice/tts_decision.md`.

### Task 4.3.2 — Streaming TTS Output

- **Description:** Start audio playback as soon as the first sentence/chunk of the response is generated, rather than waiting for the full response.
- **Why Needed:** This is the single biggest perceived-latency win available — full-response-then-speak feels sluggish even if total time is similar.
- **Implementation Notes:** Requires the LLM response itself to stream (Phase 2 orchestrator should support streaming output), chunked by sentence boundary for natural TTS cadence.
- **Dependencies:** 4.3.1, Task 2.6.1 (streaming-capable orchestrator)
- **Difficulty:** ⚫ Very Hard
- **Priority:** 🟥 Critical
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Time-to-first-audio is <1s for a typical response on target hardware.
- **Definition of Done:** Benchmarked and documented.

### Task 4.3.3 — Voice Personality/Consistency Tuning

- **Description:** Tune pitch/speed/tone parameters (and select a consistent voice) to establish "Emma's voice" as a recognizable brand element.
- **Why Needed:** Consistent voice identity is part of product differentiation, especially if you pursue consumer positioning.
- **Implementation Notes:** A/B test 2–3 candidate voices informally before locking one in.
- **Dependencies:** 4.3.1
- **Difficulty:** 🟢 Easy
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** One voice finalized and set as default across the app.
- **Definition of Done:** Documented decision + sample audio committed.

---

## Epic 4.4 — Interruption Handling & Full-Duplex Feel

**Objective:** Allow the user to interrupt Emma mid-response naturally (barge-in), the way a human conversation works.
**Why It Matters:** This is one of the hardest and most differentiating voice-UX features — most hobby voice assistants skip it entirely, which is exactly why nailing it stands out.
**Architecture Impact:** Deep integration between VAD (4.1.2), TTS playback (4.3.2), and the agent loop's cancellation (Task 1.3.3).
**User Impact:** Massive — this is what separates "walkie talkie" from "conversation."

### Task 4.4.1 — Barge-In Detection During TTS Playback

- **Description:** Continue listening for voice activity even while Emma is speaking, and detect user speech onset as an interruption signal.
- **Why Needed:** Core mechanic for natural interruption.
- **Implementation Notes:** Requires echo cancellation (ties to 4.1.3) so Emma's own voice from speakers doesn't self-trigger detection.
- **Dependencies:** 4.1.2, 4.1.3, 4.3.2
- **Difficulty:** ⚫ Very Hard
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** User speech during playback is detected within 300ms without false-triggering on Emma's own voice, in a mic+speaker test setup.
- **Definition of Done:** Verified via live hardware test (not just simulated audio).

### Task 4.4.2 — Graceful Response Cancellation on Interrupt

- **Description:** On barge-in, immediately stop TTS playback and cancel the in-flight LLM generation (using Task 1.3.3's cancellation support).
- **Why Needed:** Half-finished words or a delayed stop feels broken; this must be near-instant.
- **Implementation Notes:** Stopping audio playback should be near-instant (<100ms); cancelling the LLM call can lag slightly behind without being noticeable.
- **Dependencies:** 4.4.1, Task 1.3.3
- **Difficulty:** 🔴 Hard
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Interrupting mid-sentence stops audio within 100ms in manual testing.
- **Definition of Done:** Verified via live test with timing measurement.

### Task 4.4.3 — Context Preservation Across Interruptions

- **Description:** When interrupted, preserve enough context that the new user input is understood in relation to what was being said, if relevant.
- **Why Needed:** "Wait, actually—" style corrections need Emma to understand what's being corrected.
- **Implementation Notes:** Mark the interrupted response as `partial` in short-term memory (Epic 3.1) rather than discarding it.
- **Dependencies:** 4.4.2, Epic 3.1
- **Difficulty:** 🔴 Hard
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** A scripted "interrupt and correct" scenario produces a coherent follow-up response in testing.
- **Definition of Done:** Manually verified across 5 interrupt scenarios.

---

## 🚦 Phase 4 Exit Criteria

- [ ] Wake word meets false-positive/negative targets in real-room testing
- [ ] STT meets latency and WER targets on target hardware
- [ ] TTS streams audio with <1s time-to-first-audio
- [ ] Barge-in interruption works reliably on live hardware without self-triggering
- [ ] Noise suppression measurably improves STT accuracy in noisy conditions

---

# Phase 5 — Tool System & Plugin SDK

## Phase Overview

- **Purpose:** Build the actual capabilities Emma can execute — files, browser, terminal, calendar, email, APIs — plus a real SDK for third parties.
- **Goals:** A robust built-in tool library and a documented, sandboxed plugin SDK.
- **Expected Outcome:** Emma can perform real useful actions, and third-party developers (later, Phase 13 marketplace) can extend her safely.
- **Estimated Complexity:** 🔴 Hard
- **Priority:** 🟧 High
- **Dependencies:** Phase 2 (Tool Router), Phase 7 (sandboxing, in parallel/tightly coupled)
- **Risks:** Building tools before the router/sandbox contract (Phase 2.3, Phase 7) is stable — leads to rework. Build 2–3 tools early to validate the contract, then scale out the rest.
- **Deliverables:** File system tool, browser tool, terminal tool, calendar/email tools, notification tool, generic API tool, Plugin SDK + docs.

---

## Epic 5.1 — Core Built-In Tools

**Objective:** Ship the tools that deliver 80% of daily value: files, browser, terminal, notifications.
**Why It Matters:** These are the tools every demo and early customer will actually use first.
**Architecture Impact:** Each tool implements the `Tool` interface/schema from Task 2.3.1.
**User Impact:** Direct, immediate utility.

### Task 5.1.1 — File System Tool

- **Description:** Read/write/search/organize files within permitted directories.
- **Why Needed:** One of the most requested "do something real" capabilities.
- **Implementation Notes:** Enforce a permitted-directory allowlist from day one (ties to Phase 7) — never allow unrestricted filesystem access by default.
- **Dependencies:** Task 2.3.1
- **Difficulty:** 🟡 Medium
- **Priority:** 🟥 Critical
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Read/write/search operations work correctly and respect directory restrictions in tests, including attempted path-traversal (`../../`) attacks.
- **Definition of Done:** Security-focused unit tests pass (cross-ref Phase 7).

### Task 5.1.2 — Browser Automation Tool

- **Description:** Open URLs, search the web, extract page content for the agent to reason over.
- **Why Needed:** Enables research-style and web-action tasks.
- **Implementation Notes:** Use a headless-capable browser automation lib (Playwright) with a visible-window option for transparency during sensitive actions.
- **Dependencies:** Task 2.3.1
- **Difficulty:** 🔴 Hard
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Can navigate, extract text, and fill simple forms on 5 varied real websites in testing.
- **Definition of Done:** Manually verified against the test site list.

### Task 5.1.3 — Terminal / Shell Command Tool

- **Description:** Execute shell commands with strict allowlisting/sandboxing.
- **Why Needed:** High power, high risk — needed for developer-facing use cases, but must be the most tightly gated tool in the system.
- **Implementation Notes:** Default to a command allowlist, not a denylist (denylists are always incomplete). Require explicit confirmation for anything not on the allowlist.
- **Dependencies:** Task 2.3.1, Task 2.3.3 (confirmation gate)
- **Difficulty:** 🔴 Hard
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Attempted execution of a non-allowlisted or destructive command is blocked/requires confirmation 100% of the time in tests.
- **Definition of Done:** Security review pass (Phase 7) required before this task can be marked done.
- ⚠️ **Warning:** This is the single highest-risk built-in tool in the entire system. Do not ship it without a completed Phase 7 sandboxing pass, even in beta.

### Task 5.1.4 — Notification Tool

- **Description:** Send OS-level notifications and/or proactive spoken alerts.
- **Why Needed:** Enables proactive assistant behavior (reminders, alerts) rather than purely reactive.
- **Implementation Notes:** Rate-limit to avoid notification spam — define a sane default max/hour.
- **Dependencies:** Task 2.3.1
- **Difficulty:** 🟢 Easy
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Notifications fire correctly on Windows and Linux.
- **Definition of Done:** Verified on both target OSes.

---

## Epic 5.2 — Productivity Integrations

**Objective:** Calendar, email, and generic API connectivity — the tools that turn Emma into a genuine daily-driver assistant.
**Why It Matters:** These integrations are what make the difference between "cool demo" and "I use this every day."
**Architecture Impact:** OAuth/credential handling ties into Security (Phase 7 secrets management).
**User Impact:** High — daily workflow value.

### Task 5.2.1 — Calendar Integration (Google/Outlook)

- **Description:** Read, create, and modify calendar events.
- **Why Needed:** One of the most common "assistant" use cases.
- **Implementation Notes:** OAuth tokens must go through the Secrets Management system (Phase 7), never stored in plaintext config.
- **Dependencies:** Task 2.3.1, Phase 7 (secrets)
- **Difficulty:** 🔴 Hard
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Create/read/update/delete event operations verified against a real test calendar account.
- **Definition of Done:** Manually verified, credentials confirmed encrypted at rest.

### Task 5.2.2 — Email Integration (Read/Draft/Send)

- **Description:** Read inbox, draft, and send emails, with send always behind a confirmation gate (Task 2.3.3).
- **Why Needed:** High-value, high-risk workflow automation.
- **Implementation Notes:** Never auto-send without confirmation, regardless of confidence — a wrongly-sent email is a serious trust failure.
- **Dependencies:** Task 2.3.1, Task 2.3.3, Phase 7 (secrets)
- **Difficulty:** 🔴 Hard
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Send action is unreachable without explicit confirmation in 100% of test paths, including via re-planning shortcuts.
- **Definition of Done:** Security review pass required.

### Task 5.2.3 — Generic REST API Tool

- **Description:** A configurable tool that can call arbitrary allowlisted REST APIs based on an OpenAPI-like schema.
- **Why Needed:** Massively extends capability without writing a bespoke tool for every service.
- **Implementation Notes:** Require an explicit allowlist of base URLs — no arbitrary outbound calls to attacker-influenced URLs.
- **Dependencies:** Task 2.3.1
- **Difficulty:** 🔴 Hard
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Successfully calls 2 different allowlisted third-party APIs correctly in tests; rejects a non-allowlisted URL.
- **Definition of Done:** Verified in tests.

---

## Epic 5.3 — Smart Home & Extended Tools (Stretch)

**Objective:** Smart home control and other extended-capability tools once core tools are stable.
**Why It Matters:** Nice differentiator for consumer positioning, but genuinely lower priority than core productivity tools for a commercial-first roadmap.
**Architecture Impact:** Same tool interface, likely via a home-automation hub API (Home Assistant, etc.) rather than device-specific integrations.
**User Impact:** Medium — appeals to a specific user segment.

### Task 5.3.1 — Home Assistant / Smart Home Hub Integration

- **Description:** Integrate with a home automation hub API for device control.
- **Why Needed:** Broadens use case for consumer users; lower priority than commercial-vertical tools given your stated commercial goals.
- **Implementation Notes:** Defer until Epics 5.1–5.2 are solid — don't let this compete for time with revenue-relevant tools early on.
- **Dependencies:** Task 2.3.1
- **Difficulty:** 🔴 Hard
- **Priority:** 🟩 Low
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Basic on/off/status control verified against at least one real or simulated smart home device.
- **Definition of Done:** Manually verified.

---

## Epic 5.4 — Plugin SDK

**Objective:** Turn the plugin foundation from Phase 1 into a real, documented, sandboxed SDK third parties can build against.
**Why It Matters:** Directly enables the Plugin Marketplace revenue stream planned in Phase 13.
**Architecture Impact:** Formalizes the plugin loader (Task 1.4.2) into an executable, sandboxed runtime.
**User Impact:** Indirect but high long-term — ecosystem growth.

### Task 5.4.1 — Sandboxed Plugin Execution Runtime

- **Description:** Execute third-party plugin code in an isolated environment (subprocess with restricted permissions, or a WASM runtime) — never in-process with full app privileges.
- **Why Needed:** Without this, any installed plugin is a full system compromise vector — a non-negotiable prerequisite for a marketplace.
- **Implementation Notes:** Evaluate `subprocess` + OS-level sandboxing (e.g., restricted user, seccomp on Linux) vs. a WASM runtime (`wasmtime`) for true isolation; WASM is more work but meaningfully safer.
- **Dependencies:** Task 1.4.2, Phase 7 (sandboxing)
- **Difficulty:** ⚫ Very Hard
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** A deliberately malicious test plugin (attempting filesystem/network access outside its declared permissions) is blocked.
- **Definition of Done:** Security review + penetration-style test pass.

### Task 5.4.2 — Plugin Permission Model

- **Description:** Plugins declare required permissions in their manifest (Task 1.4.1); user must approve at install time; runtime enforces the declared scope.
- **Why Needed:** Mirrors mobile-app permission models users already understand and trust.
- **Implementation Notes:** Deny-by-default; every capability (network, filesystem, other tools) must be explicitly requested.
- **Dependencies:** 5.4.1, Task 1.4.1
- **Difficulty:** 🔴 Hard
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** A plugin requesting undeclared capabilities is blocked at runtime, not just at install-time review.
- **Definition of Done:** Verified in tests.

### Task 5.4.3 — Plugin SDK Documentation & Starter Template

- **Description:** Public-facing docs + a starter plugin template repo for third-party developers.
- **Why Needed:** SDK adoption depends entirely on documentation quality — this is a Phase 13 revenue prerequisite.
- **Implementation Notes:** Include a "hello world" plugin, permission examples, and a local testing workflow.
- **Dependencies:** 5.4.1, 5.4.2
- **Difficulty:** 🟡 Medium
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** An external developer (or you, cold, following only the docs) can build and load a working plugin in under 30 minutes.
- **Definition of Done:** Verified via a timed dry-run.

---

## 🚦 Phase 5 Exit Criteria

- [ ] Core tools (file, browser, terminal, notification) implemented and pass security tests
- [ ] Calendar/email integrations work end-to-end with credentials properly secured
- [ ] Generic API tool restricted to allowlisted endpoints
- [ ] Plugin runtime sandboxed and permission model enforced
- [ ] Plugin SDK documented with a working starter template

---

# Phase 6 — UI/UX (Desktop / Mobile / Web)

## Phase Overview

- **Purpose:** Give Emma-Lite a visual presence — status, settings, dashboard, and accessible interaction beyond voice-only.
- **Goals:** Desktop floating assistant UI, settings/dashboard, accessibility baseline, groundwork for mobile/web.
- **Expected Outcome:** Users can see what Emma is doing, configure her, and interact via text when voice isn't appropriate.
- **Estimated Complexity:** 🟡 Medium
- **Priority:** 🟨 Medium
- **Dependencies:** Phase 1 (event bus for real-time UI updates), Phase 2 (orchestrator state for status display)
- **Risks:** Polishing UI before the underlying agent/voice loop is reliable — sequence this after Phases 2 and 4 are functionally solid.
- **Deliverables:** Desktop floating widget, settings panel, dashboard, accessibility pass, mobile/web scoping doc.

---

## Epic 6.1 — Desktop Floating Assistant UI

**Objective:** A lightweight, always-available visual presence showing Emma's state (listening/thinking/speaking/idle).
**Why It Matters:** Voice-only feedback is ambiguous — users need to *see* that Emma heard them and is working.
**Architecture Impact:** Subscribes to Event Bus (Epic 1.2) state-transition events from the orchestrator (Task 2.6.1).
**User Impact:** Direct — removes the "is it even listening?" uncertainty that plagues voice UIs.

### Task 6.1.1 — Floating Widget Shell

- **Description:** Minimal always-on-top window showing an animated state indicator.
- **Why Needed:** Core visual anchor for the whole product.
- **Implementation Notes:** Keep resource usage minimal — this runs continuously in the background.
- **Dependencies:** Phase 1
- **Difficulty:** 🟡 Medium
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Widget renders and stays responsive with <2% idle CPU usage.
- **Definition of Done:** Measured on target hardware.

### Task 6.1.2 — Real-Time State Visualization

- **Description:** Wire the widget to orchestrator state events (idle/listening/thinking/executing/speaking).
- **Why Needed:** This is the actual payoff of Task 6.1.1 — without it, the widget is just decoration.
- **Implementation Notes:** Subscribe via Event Bus, not polling.
- **Dependencies:** 6.1.1, Task 1.2.1, Task 2.6.1
- **Difficulty:** 🟡 Medium
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Widget state visibly and correctly reflects every orchestrator state transition in manual testing.
- **Definition of Done:** Verified across a full multi-step task execution.

### Task 6.1.3 — Text Input Fallback

- **Description:** Allow typed input as an alternative/supplement to voice, feeding the same agent pipeline.
- **Why Needed:** Voice isn't always appropriate (meetings, public spaces, noisy environments) — text fallback broadens usability substantially.
- **Implementation Notes:** Should hit the exact same orchestrator entrypoint as voice input — no parallel code path.
- **Dependencies:** 6.1.1, Task 2.6.1
- **Difficulty:** 🟢 Easy
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Typed commands produce identical behavior to equivalent spoken commands in test cases.
- **Definition of Done:** Verified for 5 parallel voice/text test cases.

---

## Epic 6.2 — Settings & Dashboard

**Objective:** A proper settings panel exposing preferences, permissions, memory controls, and a dashboard for usage/history.
**Why It Matters:** This is where configuration (Phase 0/3), permissions (Phase 7), and memory transparency (Phase 3.4) become actually usable, rather than CLI-only.
**Architecture Impact:** Consumes Preferences Store (Epic 3.3), Permission system (Phase 7), Memory transparency APIs (Epic 3.4).
**User Impact:** Direct — control and trust.

### Task 6.2.1 — Settings Panel (Preferences, Voice, Model Selection)

- **Description:** UI for all user-configurable preferences from Epic 3.3, plus voice/model backend selection (local vs. cloud, per Phase 4 decisions).
- **Why Needed:** Central configuration surface — without it, every setting requires editing config files.
- **Implementation Notes:** Group logically: General, Voice, Privacy, Tools/Permissions, Advanced.
- **Dependencies:** Epic 3.3, Phase 4 decisions
- **Difficulty:** 🟡 Medium
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Every preference from Epic 3.3 is editable via UI and takes effect without app restart (where feasible).
- **Definition of Done:** Manually verified for each setting.

### Task 6.2.2 — Permissions & Tool Access Dashboard

- **Description:** UI showing what tools/plugins have what permissions, with revoke capability.
- **Why Needed:** Direct extension of the permission model (Task 5.4.2) into something users can actually manage.
- **Implementation Notes:** Mirror mobile OS app-permission UX patterns users already know.
- **Dependencies:** Task 5.4.2, Phase 7
- **Difficulty:** 🟡 Medium
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Revoking a permission in UI immediately takes effect (verified by attempting a now-blocked action).
- **Definition of Done:** Verified in a live test.

### Task 6.2.3 — Activity / History Dashboard

- **Description:** Chronological log of past interactions, tool executions, and plan outcomes.
- **Why Needed:** Transparency + debugging aid for users, and a natural surface for the Memory Transparency feature (Epic 3.4).
- **Implementation Notes:** Reuse the Event Log (Task 1.2.3) as the data source where possible.
- **Dependencies:** Task 1.2.3, Epic 3.4
- **Difficulty:** 🟡 Medium
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** A completed multi-step task is fully visible and inspectable in the dashboard afterward.
- **Definition of Done:** Verified manually.

---

## Epic 6.3 — Accessibility

**Objective:** Ensure the product is usable by people with visual, motor, or hearing impairments — and compliant enough for enterprise/commercial sale.
**Why It Matters:** Accessibility is both an ethical baseline and, for enterprise commercial deals (Phase 13), frequently a hard procurement requirement.
**Architecture Impact:** Cross-cutting — touches every UI component.
**User Impact:** Expands addressable market and is often legally required for enterprise sales.

### Task 6.3.1 — Keyboard Navigation & Screen Reader Support

- **Description:** Ensure all UI is fully keyboard-navigable and screen-reader-labeled (ARIA if web-based).
- **Why Needed:** Baseline accessibility requirement, and a common enterprise procurement checklist item.
- **Implementation Notes:** Test with an actual screen reader (NVDA on Windows), not just automated linting.
- **Dependencies:** Epic 6.1, 6.2
- **Difficulty:** 🟡 Medium
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Full settings flow completable using only keyboard + screen reader.
- **Definition of Done:** Verified via manual accessibility test pass.

### Task 6.3.2 — High-Contrast / Font-Scaling Support

- **Description:** Support OS-level high-contrast themes and font scaling.
- **Why Needed:** Visual accessibility for low-vision users.
- **Implementation Notes:** Avoid hardcoded pixel font sizes; use relative units.
- **Dependencies:** Epic 6.1, 6.2
- **Difficulty:** 🟢 Easy
- **Priority:** 🟩 Low
- **Status:** [ ] Not Started
- **Acceptance Criteria:** UI remains usable at 200% OS font scaling.
- **Definition of Done:** Verified visually.

---

## Epic 6.4 — Mobile & Web (Scoping Only For Now)

**Objective:** Scope, not build, mobile and web companion experiences — full build is a post-MVP phase.
**Why It Matters:** Premature multi-platform investment before desktop-core is proven would dilute focus from your commercial validation goals.
**Architecture Impact:** Informs whether the core needs a client-server split (local core + thin clients) sooner rather than later.
**User Impact:** Future — not in MVP scope.

### Task 6.4.1 — Client-Server Architecture Decision Doc

- **Description:** Decide whether mobile/web will be thin clients to a local core (LAN/remote access) or fully independent — write up the tradeoffs.
- **Why Needed:** This decision has deep architectural implications (Phase 1 service layer should already support it if designed with this in mind) — better decided deliberately than backed into.
- **Implementation Notes:** A thin-client-over-local-network model preserves the privacy-first positioning better than a cloud-relay model.
- **Dependencies:** Phase 1 architecture
- **Difficulty:** 🟡 Medium
- **Priority:** 🟩 Low
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Decision doc reviewed and committed, informing (not necessarily triggering) Phase 1 design choices in retrospect.
- **Definition of Done:** Committed to `docs/architecture/mobile_web_scoping.md`.

---

## 🚦 Phase 6 Exit Criteria

- [ ] Desktop floating widget accurately reflects real-time agent state
- [ ] Text input fallback fully functional and equivalent to voice
- [ ] Settings panel covers all preferences and permissions
- [ ] Activity dashboard shows accurate history
- [ ] Keyboard/screen-reader accessibility verified on core flows
- [ ] Mobile/web architecture decision documented (build deferred)

---

# Phase 7 — Security Hardening

## Phase Overview

- **Purpose:** Ensure Emma-Lite is safe to run with real credentials, real files, and real third-party plugins — this is what makes it commercially trustworthy, especially in privacy-sensitive verticals.
- **Goals:** Auth, secrets management, encryption, permissions enforcement, sandboxing, audit logging.
- **Expected Outcome:** A security posture defensible in front of a technical buyer or auditor in a regulated vertical (healthcare/legal/fintech).
- **Estimated Complexity:** 🔴 Hard
- **Priority:** 🟥 Critical
- **Dependencies:** Threads through Phases 2, 5 (sandboxing hooks already established there)
- **Risks:** Treating security as a final "hardening pass" instead of a running concern — many of these tasks should have been gated into earlier phases already (and are cross-referenced there); this phase closes remaining gaps and formalizes what's already in place.
- **Deliverables:** Auth system, secrets manager, encryption at rest, permission enforcement audit, sandbox validation, audit log.

---

## Epic 7.1 — Authentication & Authorization

**Objective:** Ensure only authorized users/processes can control Emma and access her data.
**Why It Matters:** A voice assistant with filesystem/email/calendar access is a serious target if left unauthenticated, especially on shared or networked machines.
**Architecture Impact:** New `security/auth.py`, gates entry points (voice, text, remote/API access).
**User Impact:** Direct — protects the user's actual data and actions.

### Task 7.1.1 — Local User Authentication

- **Description:** Require a local unlock (OS session tie-in, PIN, or biometric where available) before Emma acts on sensitive commands.
- **Why Needed:** Prevents unauthorized use if the device is physically accessible to others.
- **Implementation Notes:** Tie to OS-level session/user identity where possible rather than building a fully custom auth system from scratch.
- **Dependencies:** Phase 1
- **Difficulty:** 🟡 Medium
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Sensitive actions (file access, email send) are blocked without a valid authenticated session in tests.
- **Definition of Done:** Verified in tests.

### Task 7.1.2 — Voice-Based Speaker Verification (Stretch)

- **Description:** Optional voice-print verification so Emma can distinguish the primary user from others.
- **Why Needed:** Higher-trust interactions (destructive actions) can require verified-speaker confirmation.
- **Implementation Notes:** Treat as a stretch/premium feature — not required for MVP commercial launch.
- **Dependencies:** 7.1.1, Phase 4
- **Difficulty:** ⚫ Very Hard
- **Priority:** 🟩 Low
- **Status:** [ ] Not Started
- **Acceptance Criteria:** N/A until scoped for a specific commercial tier.
- **Definition of Done:** Defer — revisit post-MVP.

### Task 7.1.3 — Remote/API Access Authorization (If Applicable)

- **Description:** If any remote/mobile-client access exists (per Task 6.4.1), require token-based auth with scoped permissions.
- **Why Needed:** Any network-exposed control surface is a serious attack vector if unauthenticated.
- **Implementation Notes:** Short-lived tokens, refresh flow, per-device revocation.
- **Dependencies:** Task 6.4.1 decision, 7.1.1
- **Difficulty:** 🔴 Hard
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Only applicable once remote access is built — track as blocked/deferred until then.
- **Definition of Done:** N/A until remote access is in scope.

---

## Epic 7.2 — Secrets Management & Encryption

**Objective:** No credential, API key, or sensitive user data ever sits in plaintext at rest.
**Why It Matters:** This is the single highest-leverage security investment for a product handling calendars, email, and (in your PharmaDox thesis) potentially regulated health data.
**Architecture Impact:** `security/secrets.py`, consumed by every integration (Epic 5.2) and Task 0.2.2.
**User Impact:** Trust and, in regulated verticals, a hard compliance requirement.

### Task 7.2.1 — OS-Native Secrets Storage Integration

- **Description:** Store credentials/tokens via OS-native secure storage (Windows Credential Manager, macOS Keychain, Linux Secret Service) rather than files.
- **Why Needed:** Leverages battle-tested OS security infrastructure instead of reinventing encrypted storage.
- **Implementation Notes:** `keyring` (Python) abstracts most of this cross-platform.
- **Dependencies:** Task 0.2.2, Epic 5.2
- **Difficulty:** 🟡 Medium
- **Priority:** 🟥 Critical
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Zero credentials found in plaintext files/config after a full-repo grep post-implementation.
- **Definition of Done:** Verified via `gitleaks`/manual grep.

### Task 7.2.2 — Encryption At Rest for Memory/Preferences DB

- **Description:** Encrypt the vector DB and preferences store (or at minimum the sensitive fields) at rest.
- **Why Needed:** Long-term memory (Phase 3) can contain highly sensitive personal information — this is a direct extension of the memory-transparency trust story.
- **Implementation Notes:** SQLCipher for SQLite-backed stores is a solid, low-effort option.
- **Dependencies:** Epic 3.2, 3.3
- **Difficulty:** 🔴 Hard
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** DB files are unreadable without the app's encryption key when inspected directly on disk.
- **Definition of Done:** Verified by attempting direct file inspection.

### Task 7.2.3 — Key Rotation & Secret Expiry Policy

- **Description:** Document and implement rotation policy for any long-lived secrets/tokens the app manages.
- **Why Needed:** Reduces blast radius of any future credential leak.
- **Implementation Notes:** OAuth refresh tokens should auto-rotate; document manual rotation steps for anything that can't.
- **Dependencies:** 7.2.1
- **Difficulty:** 🟡 Medium
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Policy documented; at least OAuth token refresh verified working automatically.
- **Definition of Done:** Committed to `docs/security/secrets_policy.md`.

---

## Epic 7.3 — Permission Enforcement, Sandboxing & Audit

**Objective:** Formalize and audit everything staged in Phase 2/5 (confirmation gates, tool permissions, plugin sandbox) — close any remaining gaps.
**Why It Matters:** This is the pass that turns "we built permission checks" into "we verified permission checks actually can't be bypassed."
**Architecture Impact:** Cross-cutting audit across Task 2.3.3, 5.4.1, 5.4.2.
**User Impact:** Trust — this is the pass that makes the product defensible to a security-conscious buyer.

### Task 7.3.1 — Permission Bypass Penetration Test

- **Description:** Actively attempt to bypass every confirmation gate and permission boundary (destructive tool confirmation, plugin sandbox, file access allowlist) as an attacker would.
- **Why Needed:** The only way to know a security boundary holds is to try to break it, not just to have written the code.
- **Implementation Notes:** Write down every attempted bypass and result, whether it succeeded or failed — this becomes your security documentation for enterprise buyers.
- **Dependencies:** Task 2.3.3, 5.1.1, 5.1.3, 5.4.1, 5.4.2
- **Difficulty:** 🔴 Hard
- **Priority:** 🟥 Critical
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Zero successful bypasses of any declared security boundary.
- **Definition of Done:** Full pen-test report committed to `docs/security/pentest_report.md`, all findings resolved.

### Task 7.3.2 — Audit Logging

- **Description:** Immutable, append-only log of all sensitive actions (tool executions, permission grants/revokes, auth events).
- **Why Needed:** Required for post-incident investigation and, in regulated verticals, often a compliance requirement (e.g., HIPAA audit trails for the PharmaDox direction).
- **Implementation Notes:** Write-only log file or append-only DB table; never allow the app itself to delete/edit audit entries.
- **Dependencies:** Task 1.2.1 (event bus can feed this)
- **Difficulty:** 🟡 Medium
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Every destructive/sensitive action produces a corresponding audit entry, verified across 10 test actions.
- **Definition of Done:** Verified in tests.

### Task 7.3.3 — Dependency Vulnerability Scanning

- **Description:** Automated scanning of dependencies for known CVEs.
- **Why Needed:** Third-party dependency vulnerabilities are one of the most common real-world breach vectors.
- **Implementation Notes:** `pip-audit`/`safety` (Python) or `npm audit`, wired into CI (Phase 10).
- **Dependencies:** Task 0.3.1
- **Difficulty:** 🟢 Easy
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Zero known-critical CVEs in current dependency set.
- **Definition of Done:** Clean scan result committed/documented.

---

## 🚦 Phase 7 Exit Criteria

- [ ] Authentication gates all sensitive actions
- [ ] No plaintext secrets anywhere in the codebase, config, or git history
- [ ] Memory/preferences DB encrypted at rest
- [ ] Penetration test finds zero successful permission/sandbox bypasses
- [ ] Full audit logging in place for all sensitive actions
- [ ] Dependency scan shows zero critical vulnerabilities

---

# Phase 8 — Performance Optimization

## Phase Overview

- **Purpose:** Make Emma-Lite fast enough to feel like a real-time assistant, not a slow-loading app.
- **Goals:** Latency reduction across the pipeline, startup time, memory footprint, caching strategy.
- **Expected Outcome:** Sub-2-second perceived response time for common commands on target hardware; fast startup; stable memory usage over long sessions.
- **Estimated Complexity:** 🟡 Medium
- **Priority:** 🟨 Medium
- **Dependencies:** Phase 1 (async core), Phase 2/3/4 all contribute latency that gets optimized here
- **Risks:** Optimizing before profiling — always measure first, don't guess at bottlenecks.
- **Deliverables:** Latency benchmarks, startup optimization, caching layer, memory profiling report.

---

## Epic 8.1 — Latency Profiling & Reduction

**Objective:** Measure and reduce end-to-end latency across the full voice-to-response pipeline.
**Why It Matters:** Latency is the single most-felt performance dimension in a voice assistant — every extra second is directly perceived by the user.
**Architecture Impact:** Adds instrumentation/timing hooks across Phases 2 and 4.
**User Impact:** Direct — responsiveness is a top-line quality signal.

### Task 8.1.1 — End-to-End Latency Instrumentation

- **Description:** Add timing instrumentation at every pipeline stage (wake word → STT → planning → tool exec → TTS start).
- **Why Needed:** You can't optimize what you haven't measured — this is a prerequisite, not optional polish.
- **Implementation Notes:** Emit timing data via the Event Bus (Epic 1.2) so it's visible in the Activity Dashboard (Task 6.2.3) too.
- **Dependencies:** Phase 1, 2, 4
- **Difficulty:** 🟡 Medium
- **Priority:** 🟥 Critical
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Per-stage timing breakdown available for every interaction.
- **Definition of Done:** Verified across 10 sample interactions.

### Task 8.1.2 — Bottleneck Identification & Optimization Pass

- **Description:** Using data from 8.1.1, identify and address the top 3 latency contributors.
- **Why Needed:** Targeted optimization based on real data beats guessing.
- **Implementation Notes:** Common culprits: cold model loads, unnecessary sequential (vs. parallel) awaits, unbounded context causing slow LLM calls.
- **Dependencies:** 8.1.1
- **Difficulty:** 🔴 Hard
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Total end-to-end latency for a typical single-tool command reduced by ≥30% from baseline measurement.
- **Definition of Done:** Before/after benchmark documented in `docs/performance/latency_report.md`.

### Task 8.1.3 — Model Warm-Start / Preloading

- **Description:** Preload local models (STT, embeddings, wake word) at app startup rather than on first use.
- **Why Needed:** Eliminates a large, jarring first-interaction delay.
- **Implementation Notes:** Load in background thread/process so it doesn't block UI startup itself.
- **Dependencies:** Phase 4
- **Difficulty:** 🟡 Medium
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** First interaction after app launch is no slower than subsequent interactions.
- **Definition of Done:** Benchmarked.

---

## Epic 8.2 — Memory & Resource Optimization

**Objective:** Keep RAM/VRAM/CPU usage stable and reasonable over long-running sessions.
**Why It Matters:** An always-on background assistant that leaks memory or hogs resources will get uninstalled, no matter how good the AI is.
**Architecture Impact:** Cross-cutting — profiling and fixes across all long-running services.
**User Impact:** Indirect but critical for retention — resource hogs get uninstalled.

### Task 8.2.1 — Memory Leak Profiling (Long-Running Session)

- **Description:** Run Emma-Lite continuously for 24+ hours under simulated periodic use, profile memory growth.
- **Why Needed:** Leaks that are invisible in short dev sessions become critical in real always-on usage.
- **Implementation Notes:** Use `memory_profiler`/`tracemalloc` (Python) with periodic snapshots.
- **Dependencies:** Phase 1–5 substantially complete
- **Difficulty:** 🔴 Hard
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Memory usage plateaus rather than growing unbounded over a 24-hour test.
- **Definition of Done:** Report committed to `docs/performance/memory_profile.md`.

### Task 8.2.2 — GPU/VRAM Usage Optimization

- **Description:** Ensure local model VRAM usage (STT, embeddings, any local LLM) stays within target hardware budgets, with graceful degradation on lower-VRAM machines.
- **Why Needed:** Directly leverages your quantization expertise, and determines the realistic minimum-spec hardware you can market to.
- **Implementation Notes:** Consider dynamic model selection (smaller quantized model on lower-VRAM hardware) as a config-driven fallback.
- **Dependencies:** Phase 4 (STT), Phase 3 (embeddings)
- **Difficulty:** 🔴 Hard
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** App runs within a documented VRAM budget (e.g., ≤6GB) without crashing on the target minimum-spec GPU.
- **Definition of Done:** Verified on minimum-spec target hardware, documented.

### Task 8.2.3 — Startup Time Optimization

- **Description:** Reduce cold-start time to app-ready state.
- **Why Needed:** First-run and every-boot experience directly affects perceived polish.
- **Implementation Notes:** Lazy-load non-critical services; parallelize independent startup tasks.
- **Dependencies:** 8.1.3
- **Difficulty:** 🟡 Medium
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Cold start to "ready" state under a defined target (e.g., <10s) on target hardware.
- **Definition of Done:** Benchmarked and documented.

---

## Epic 8.3 — Caching Strategy

**Objective:** Cache expensive, repeatable operations (embeddings, common tool results, LLM responses to identical prompts where safe) to cut latency and cost.
**Why It Matters:** Caching is often the highest ROI-per-effort performance lever available.
**Architecture Impact:** New `core/cache.py`, consumed selectively across Memory (Phase 3) and Tool Router (Phase 2).
**User Impact:** Faster repeated interactions, lower cloud API cost.

### Task 8.3.1 — Embedding Cache

- **Description:** Cache embeddings for previously-seen text to avoid recomputation.
- **Why Needed:** Embedding generation is a common repeated cost, especially for frequently-referenced facts.
- **Implementation Notes:** Simple hash-of-text → embedding LRU cache is sufficient.
- **Dependencies:** Task 3.2.2
- **Difficulty:** 🟢 Easy
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Repeated identical text does not trigger recomputation, verified in tests.
- **Definition of Done:** Unit tested.

### Task 8.3.2 — Tool Result Caching (Where Safe)

- **Description:** Cache results of idempotent, side-effect-free tool calls (e.g., "what's on my calendar today" within a short TTL) — never cache destructive/stateful actions.
- **Why Needed:** Avoids redundant API calls for rapidly repeated queries without risking stale-data errors on state-changing actions.
- **Implementation Notes:** Explicit per-tool `cacheable: bool` + `ttl` in the tool schema (Task 2.3.1) — default to non-cacheable unless explicitly marked safe.
- **Dependencies:** Task 2.3.1
- **Difficulty:** 🟡 Medium
- **Priority:** 🟩 Low
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Cached tool results respect TTL and are never served for tools not explicitly marked cacheable.
- **Definition of Done:** Unit tested.

---

## 🚦 Phase 8 Exit Criteria

- [ ] End-to-end latency instrumented and top bottlenecks resolved (≥30% improvement from baseline)
- [ ] 24-hour session shows stable, non-growing memory usage
- [ ] VRAM usage documented and within target budget on minimum-spec hardware
- [ ] Startup time meets documented target
- [ ] Caching implemented for embeddings and explicitly safe tool results

---

# Phase 9 — Testing & QA

## Phase Overview

- **Purpose:** Build the safety net that lets you refactor and ship confidently, catching regressions before users do.
- **Goals:** Unit, integration, e2e, voice-specific, regression, performance, and load testing.
- **Expected Outcome:** A test suite that runs in CI (Phase 10) and gives real confidence before every release.
- **Estimated Complexity:** 🔴 Hard
- **Priority:** 🟥 Critical
- **Dependencies:** Runs alongside every phase, formalized here; heaviest lift once Phases 1–7 exist to test against
- **Risks:** Treating testing as a final phase rather than ongoing practice — this phase should really start in parallel with Phase 1, not wait until everything else is "done."
- **Deliverables:** Unit test suite, integration test suite, e2e test suite, voice test harness, regression suite (from Known Issues Log), performance/load test suite.

> 📝 **Note:** Ideally, testing tasks below are being written *as* each earlier phase is built, not deferred entirely to this point. This phase formalizes coverage, closes gaps, and builds the harder cross-cutting test types (e2e, voice, load).

---

## Epic 9.1 — Unit & Integration Testing

**Objective:** Solid unit coverage on core logic, integration coverage across service boundaries.
**Why It Matters:** Unit tests catch logic bugs cheaply; integration tests catch the "the pieces don't actually fit together" bugs that unit tests miss.
**Architecture Impact:** None — purely additive test code.
**User Impact:** Indirect — fewer bugs reach users.

### Task 9.1.1 — Unit Test Coverage for Core Services

- **Description:** Achieve meaningful unit test coverage (not just a %, but coverage of actual edge cases) for Config, Memory, Tool Router, Planner.
- **Why Needed:** These are the highest-blast-radius modules — bugs here affect everything downstream.
- **Implementation Notes:** Prioritize edge cases and failure paths over happy-path-only tests — happy paths are usually already implicitly tested by manual use.
- **Dependencies:** Phases 1–3
- **Difficulty:** 🟡 Medium
- **Priority:** 🟥 Critical
- **Status:** [ ] Not Started
- **Acceptance Criteria:** ≥80% line coverage on `core/`, `agents/`, `memory/`, with explicit edge-case tests for each (not just coverage-for-coverage's-sake).
- **Definition of Done:** Coverage report committed, reviewed for meaningful (not padded) tests.

### Task 9.1.2 — Integration Tests Across Service Boundaries

- **Description:** Test real interactions between services (e.g., Planner → Tool Router → Memory write-back) using real (not mocked) implementations where feasible.
- **Why Needed:** Catches contract mismatches between services that unit tests with mocks would hide.
- **Implementation Notes:** Use a test-only local vector DB instance / sandboxed filesystem so tests don't touch real user data.
- **Dependencies:** 9.1.1
- **Difficulty:** 🔴 Hard
- **Priority:** 🟥 Critical
- **Status:** [ ] Not Started
- **Acceptance Criteria:** At least 10 real cross-service integration scenarios covered, including at least 3 failure-path scenarios.
- **Definition of Done:** Test suite committed and passing.

### Task 9.1.3 — Mocking Strategy for External Dependencies

- **Description:** Standardize mocks/fixtures for LLM calls, external APIs (calendar/email), and hardware (mic/speaker) so tests are fast and deterministic.
- **Why Needed:** Tests that hit real APIs/hardware are slow, flaky, and costly — a consistent mocking strategy is essential for a fast CI loop.
- **Implementation Notes:** Record real response fixtures once, replay them in tests (VCR-style) rather than hand-writing every mock from scratch.
- **Dependencies:** 9.1.2
- **Difficulty:** 🟡 Medium
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Full test suite runs without any real network/API/hardware calls.
- **Definition of Done:** Verified by running tests with network disabled.

---

## Epic 9.2 — End-to-End & Voice-Specific Testing

**Objective:** Validate full real-world user journeys, including the voice-specific quality dimensions that unit/integration tests can't capture.
**Why It Matters:** This is the closest proxy to "does it actually work for a real user" before shipping.
**Architecture Impact:** None — test infrastructure only.
**User Impact:** Direct quality assurance for the exact experience users will have.

### Task 9.2.1 — End-to-End Scenario Test Suite

- **Description:** Scripted full-journey tests: wake word → command → tool execution → spoken response, for the top 10 real use cases.
- **Why Needed:** Validates the entire pipeline as users will actually experience it, not just individual pieces.
- **Implementation Notes:** Use recorded audio fixtures for wake word/STT input to keep tests deterministic and CI-runnable.
- **Dependencies:** All prior phases substantially complete
- **Difficulty:** 🔴 Hard
- **Priority:** 🟥 Critical
- **Status:** [ ] Not Started
- **Acceptance Criteria:** All 10 top use cases pass end-to-end without manual intervention.
- **Definition of Done:** Suite runs in CI (Phase 10).

### Task 9.2.2 — Voice Quality Test Harness (WER, Latency, Barge-In)

- **Description:** Automated harness measuring STT word-error-rate, TTS latency, and barge-in responsiveness against a standard recorded test set.
- **Why Needed:** Formalizes the ad-hoc benchmarks from Phase 4 into a repeatable regression check — catches quality regressions from future changes.
- **Implementation Notes:** Reuse the test sets built in Tasks 4.1.1, 4.2.1, 4.4.1.
- **Dependencies:** Phase 4
- **Difficulty:** 🔴 Hard
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Harness runs and reports WER/latency/barge-in metrics automatically, flags regressions beyond a defined threshold.
- **Definition of Done:** Integrated into CI as a scheduled (not necessarily every-commit) job.

### Task 9.2.3 — Regression Suite From Known Issues Log

- **Description:** Convert every entry in the Known Issues Log (Task 0.3.4 and ongoing) into a permanent regression test once fixed.
- **Why Needed:** Prevents previously-fixed bugs from silently reappearing — the single most common way "fixed" bugs come back.
- **Implementation Notes:** Every bug fix PR should include its regression test as part of the Definition of Done going forward.
- **Dependencies:** Task 0.3.4, ongoing
- **Difficulty:** 🟡 Medium
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** 100% of closed Known Issues have a corresponding regression test.
- **Definition of Done:** Verified via cross-reference between the log and test suite.

---

## Epic 9.3 — Performance & Load Testing

**Objective:** Validate the app holds up under sustained and concurrent use, not just single-shot interactions.
**Why It Matters:** Real usage is bursty and sustained, not a single clean demo interaction — this is where hidden scaling issues surface.
**Architecture Impact:** None — test infrastructure.
**User Impact:** Indirect — prevents degradation under real daily use.

### Task 9.3.1 — Sustained Load Test (Simulated Full-Day Usage)

- **Description:** Simulate a realistic full day of interactions (dozens of commands, mixed tool types) and monitor for degradation.
- **Why Needed:** Catches slow-building issues (memory growth, DB fragmentation, connection leaks) invisible in short tests.
- **Implementation Notes:** Builds directly on the Task 8.2.1 memory profiling infrastructure.
- **Dependencies:** Task 8.2.1
- **Difficulty:** 🔴 Hard
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** No measurable performance degradation between hour 1 and hour 8 of simulated use.
- **Definition of Done:** Report committed to `docs/performance/load_test_report.md`.

### Task 9.3.2 — Concurrent Tool Execution Stress Test

- **Description:** Test behavior when multiple tool calls/plans are triggered in rapid succession (e.g., a queued backlog of commands).
- **Why Needed:** Validates the loop guard (Task 2.6.2) and async design (Phase 1.3) actually hold under real concurrent pressure, not just theoretical design.
- **Implementation Notes:** Include at least one intentionally conflicting pair of commands (e.g., two file-writes to the same file) to test for race conditions.
- **Dependencies:** Task 2.6.2, Phase 1.3
- **Difficulty:** 🔴 Hard
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** No crashes, deadlocks, or data corruption under concurrent load in testing.
- **Definition of Done:** Verified via a scripted concurrency test.

---

## Epic 9.4 — QA Process & Manual Test Passes

**Objective:** Formalize a manual QA checklist for pre-release sign-off, complementing automated tests with human judgment (especially for voice naturalness and UX feel).
**Why It Matters:** Some quality dimensions — does this *feel* natural, is this response *actually* helpful — genuinely need human judgment, not just assertions.
**Architecture Impact:** None — process only.
**User Impact:** Direct — the last line of defense before release.

### Task 9.4.1 — Pre-Release Manual QA Checklist

- **Description:** A documented checklist covering core flows, edge cases, and subjective quality (voice naturalness, response helpfulness) to run before every release.
- **Why Needed:** Formalizes what would otherwise be ad-hoc "seems fine" testing before shipping.
- **Implementation Notes:** Keep it short enough to actually get run every release (aim for <1 hour to complete) — a checklist too long to follow gets skipped.
- **Dependencies:** All prior testing epics
- **Difficulty:** 🟢 Easy
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Checklist committed and successfully run once as a dry-run before first use as a real gate.
- **Definition of Done:** Committed to `docs/qa/pre_release_checklist.md`.

---

## 🚦 Phase 9 Exit Criteria

- [ ] Core services have meaningful unit + integration coverage
- [ ] Full test suite runs deterministically without real network/hardware dependencies
- [ ] Top 10 real-world use cases pass automated end-to-end tests
- [ ] Voice quality harness in place with regression thresholds
- [ ] Every closed Known Issue has a corresponding regression test
- [ ] Sustained load test shows no degradation over a simulated full day
- [ ] Pre-release manual QA checklist documented and dry-run once

---

# Phase 10 — DevOps & CI/CD

## Phase Overview

- **Purpose:** Automate build, test, and release so shipping updates is fast, safe, and repeatable.
- **Goals:** CI pipeline, containerization (where useful), monitoring/logging/metrics, health checks, crash recovery, auto-update mechanism.
- **Expected Outcome:** Every commit is automatically tested; releases are a one-command/one-click process; production issues are visible before users report them.
- **Estimated Complexity:** 🟡 Medium
- **Priority:** 🟧 High
- **Dependencies:** Phase 9 (test suite must exist for CI to run something meaningful)
- **Risks:** Building elaborate DevOps infrastructure disproportionate to team size (of 1–2 engineers) — keep it lean and genuinely useful, not resume-driven.
- **Deliverables:** CI pipeline (GitHub Actions or equivalent), Docker setup (if applicable), logging/metrics pipeline, health check endpoint, crash recovery, auto-update system.

---

## Epic 10.1 — Continuous Integration

**Objective:** Every push/PR automatically runs lint, type-check, and the full test suite.
**Why It Matters:** This is what makes the Phase 9 test suite actually protective rather than aspirational — untested code doesn't merge.
**Architecture Impact:** None — CI configuration only.
**User Impact:** Indirect — fewer regressions ship.

### Task 10.1.1 — CI Pipeline Setup (Lint, Type-Check, Test)

- **Description:** GitHub Actions (or equivalent) workflow running pre-commit checks (Task 0.3.2), mypy (Task 0.3.3), and the full test suite (Phase 9) on every PR.
- **Why Needed:** Automates quality gates that would otherwise be easy to skip under deadline pressure.
- **Implementation Notes:** Fail the build on any check failure — no "soft warnings" that get ignored.
- **Dependencies:** Phase 9
- **Difficulty:** 🟡 Medium
- **Priority:** 🟥 Critical
- **Status:** [ ] Not Started
- **Acceptance Criteria:** A deliberately broken PR (failing test or lint) is blocked from merge by CI.
- **Definition of Done:** Verified with a test PR.

### Task 10.1.2 — CI Performance & Caching

- **Description:** Optimize CI run time via dependency caching, parallel test execution.
- **Why Needed:** Slow CI gets bypassed or ignored — keeping it fast keeps it useful.
- **Implementation Notes:** Target under 10 minutes for the standard PR check suite; push slower tests (voice harness, load tests) to a scheduled/nightly job instead.
- **Dependencies:** 10.1.1
- **Difficulty:** 🟢 Easy
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Standard PR CI run completes in under the target time.
- **Definition of Done:** Measured and documented.

### Task 10.1.3 — Scheduled/Nightly Extended Test Jobs

- **Description:** Run the heavier tests (voice quality harness, load tests, security scans) on a nightly schedule rather than every PR.
- **Why Needed:** Keeps fast tests fast while still running comprehensive checks regularly.
- **Implementation Notes:** Alert (email/Slack) on nightly failures so they don't go unnoticed.
- **Dependencies:** Task 9.2.2, 9.3.1, 7.3.3
- **Difficulty:** 🟡 Medium
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Nightly job runs and reports results automatically.
- **Definition of Done:** Verified over 3 consecutive nightly runs.

---

## Epic 10.2 — Monitoring, Logging & Health

**Objective:** Real visibility into how Emma-Lite behaves in the wild — errors, performance, usage patterns.
**Why It Matters:** You can't fix or improve what you can't see; this is essential once there are real users beyond you.
**Architecture Impact:** Builds on Task 0.3.5 (crash handler), Task 1.1.4 (health checks), Task 7.3.2 (audit log).
**User Impact:** Indirect but critical for reliability and support quality.

### Task 10.2.1 — Structured Logging Pipeline

- **Description:** Consistent structured (JSON) logging across all services with log levels, correlated by request/session ID.
- **Why Needed:** Unstructured print-statement-style logs are nearly useless for debugging production issues at scale.
- **Implementation Notes:** Python's `structlog` or standard `logging` with a JSON formatter; include session/request IDs for traceability across the async pipeline.
- **Dependencies:** Phase 1
- **Difficulty:** 🟡 Medium
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Logs from a single user interaction are traceable end-to-end via a shared correlation ID.
- **Definition of Done:** Verified manually.

### Task 10.2.2 — Opt-In Error/Crash Telemetry

- **Description:** Anonymized, explicitly opt-in crash/error reporting to help you catch production issues without compromising the privacy-first positioning.
- **Why Needed:** Balances real operational visibility against the privacy commitments that are core to your commercial thesis.
- **Implementation Notes:** Default OFF; clearly explain what's collected if the user opts in; never send raw user content/PII, only stack traces and anonymized metadata.
- **Dependencies:** 10.2.1, Phase 7
- **Difficulty:** 🟡 Medium
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Zero telemetry sent unless explicit opt-in is set; opt-in payloads verified to contain no PII.
- **Definition of Done:** Verified via traffic inspection during a test run.

### Task 10.2.3 — Health Check & Crash Recovery

- **Description:** Formalize the Task 1.1.4 health checks into a supervisory process that restarts crashed services automatically.
- **Why Needed:** A background assistant that silently dies is worse than one that's occasionally slow — auto-recovery is essential for an always-on product.
- **Implementation Notes:** Distinguish between a graceful service restart vs. a full app restart; log every auto-recovery event.
- **Dependencies:** Task 1.1.4, 10.2.1
- **Difficulty:** 🔴 Hard
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** A deliberately crashed service (e.g., killed process) is automatically detected and recovered within a defined time window.
- **Definition of Done:** Verified via a forced-crash test.

---

## Epic 10.3 — Auto-Updates & Release Automation

**Objective:** Ship updates to users safely and with minimal friction.
**Why It Matters:** A desktop-installed product needs a real update story, or you'll be stuck manually walking users through reinstalls.
**Architecture Impact:** New update-checker service; ties into Deployment (Phase 11) packaging.
**User Impact:** Direct — determines how painlessly users receive fixes and new features.

### Task 10.3.1 — Version Checking & Update Notification

- **Description:** App checks for new versions on startup/periodically and notifies the user.
- **Why Needed:** Baseline update awareness before building full auto-install.
- **Implementation Notes:** Simple version-manifest-on-a-server check is sufficient to start.
- **Dependencies:** Phase 11 (versioning scheme)
- **Difficulty:** 🟢 Easy
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** App correctly detects and notifies about an available newer version in a test.
- **Definition of Done:** Verified manually.

### Task 10.3.2 — Automated Update Installation

- **Description:** One-click (or fully automatic, with user control over timing) update download and install.
- **Why Needed:** Reduces update friction dramatically vs. manual reinstall — directly affects how quickly security fixes reach users.
- **Implementation Notes:** Verify update package integrity (signature/checksum) before installing — never install unverified update payloads.
- **Dependencies:** 10.3.1
- **Difficulty:** 🔴 Hard
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** A test update installs successfully and the app relaunches on the new version.
- **Definition of Done:** Verified on both Windows and Linux.

### Task 10.3.3 — Release Automation Script

- **Description:** One command that bumps version, builds artifacts (Phase 11), tags the release, and publishes.
- **Why Needed:** Manual multi-step releases are error-prone and slow; automation removes both risks.
- **Implementation Notes:** Enforce that releases can only be cut from a green CI run on main.
- **Dependencies:** 10.1.1, Phase 11
- **Difficulty:** 🟡 Medium
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** A full release (version bump → build → tag → publish) completes via one command.
- **Definition of Done:** Verified with a real (or dry-run) release.

---

## 🚦 Phase 10 Exit Criteria

- [ ] CI blocks merges on any lint/type/test failure
- [ ] Nightly extended test jobs running and alerting on failure
- [ ] Structured, correlated logging across all services
- [ ] Opt-in telemetry verified to leak zero PII
- [ ] Crashed services auto-recover within a defined window
- [ ] Update checking and installation verified on all target platforms
- [ ] One-command release process working end-to-end

---

# Phase 11 — Deployment & Packaging

## Phase Overview

- **Purpose:** Package Emma-Lite into installable, distributable artifacts for every target platform.
- **Goals:** Windows/Linux/macOS installers, versioning scheme, packaging pipeline, (optional) cloud deployment path.
- **Expected Outcome:** A user can download one file and have Emma-Lite running with no manual dependency installation.
- **Estimated Complexity:** 🟡 Medium
- **Priority:** 🟧 High
- **Dependencies:** Phase 10 (release automation feeds this)
- **Risks:** Underestimating cross-platform packaging quirks — budget real time for this, it's rarely as simple as it looks.
- **Deliverables:** Windows installer, Linux package(s), macOS package (best-effort), semantic versioning scheme, build pipeline.

---

## Epic 11.1 — Packaging & Installers

**Objective:** Produce real, double-click-installable artifacts for each target OS.
**Why It Matters:** "Clone the repo and run a Python script" is not a commercial product experience — this is a hard requirement before any paid launch.
**Architecture Impact:** Build tooling only — no runtime architecture changes, though it may surface bugs in path/resource assumptions.
**User Impact:** Direct — this is literally how users get the product.

### Task 11.1.1 — Windows Installer

- **Description:** Build a Windows installer (`.exe`/`.msi`) bundling the app, dependencies, and any local models.
- **Why Needed:** Windows is likely your largest addressable desktop user base.
- **Implementation Notes:** `PyInstaller`/`Nuitka` for the Python app + `Inno Setup`/`WiX` for the installer wrapper. Watch bundle size — local ML models can bloat installers significantly; consider downloading large models post-install rather than bundling.
- **Dependencies:** Phase 0–10 substantially complete
- **Difficulty:** 🔴 Hard
- **Priority:** 🟥 Critical
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Clean Windows VM, run installer, app launches and functions correctly with zero manual dependency steps.
- **Definition of Done:** Verified on a clean VM.

### Task 11.1.2 — Linux Package(s)

- **Description:** Build Linux distribution package(s) — AppImage is a strong first choice for cross-distro compatibility; `.deb` as a secondary target given Ubuntu is your dev environment.
- **Why Needed:** Matches your own dev environment and is a natural first Linux target audience (developers, technical early adopters).
- **Implementation Notes:** AppImage avoids the dependency-hell problem across different distros; test on both Ubuntu and at least one other distro.
- **Dependencies:** Phase 0–10 substantially complete
- **Difficulty:** 🔴 Hard
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Clean Ubuntu VM + one other distro, package installs/runs correctly.
- **Definition of Done:** Verified on 2 distros.

### Task 11.1.3 — macOS Package (Best-Effort)

- **Description:** Build a `.dmg`/`.pkg` for macOS, best-effort given likely lower initial priority.
- **Why Needed:** Broadens addressable market, but reasonable to sequence after Windows/Linux given your dev environment and likely early customer base.
- **Implementation Notes:** Code-signing and notarization are required for smooth Gatekeeper experience — budget time for the Apple Developer account setup.
- **Dependencies:** Phase 0–10 substantially complete
- **Difficulty:** 🔴 Hard
- **Priority:** 🟩 Low
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Package installs and runs on a clean macOS test machine/VM.
- **Definition of Done:** Verified once resourced — acceptable to defer past initial commercial launch.

### Task 11.1.4 — Model/Asset Download-On-Install Flow

- **Description:** For large local models, download during first-run setup rather than bundling in the installer.
- **Why Needed:** Keeps installer size manageable and lets you update models independently of the app binary.
- **Implementation Notes:** Show clear progress UI during first-run download; verify checksums post-download.
- **Dependencies:** 11.1.1, 11.1.2
- **Difficulty:** 🟡 Medium
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** First-run model download completes successfully and verifiably on a clean install.
- **Definition of Done:** Verified end-to-end.

---

## Epic 11.2 — Versioning & Build Pipeline

**Objective:** A clear, consistent versioning scheme and reproducible build process.
**Why It Matters:** Without this, "which version is this bug in" becomes an unanswerable question, and releases become inconsistent.
**Architecture Impact:** None — process/tooling.
**User Impact:** Indirect — enables reliable support and update flows.

### Task 11.2.1 — Semantic Versioning Scheme

- **Description:** Adopt and document SemVer (MAJOR.MINOR.PATCH) with clear rules for what triggers each bump.
- **Why Needed:** Standard, predictable versioning that both you and (eventually) customers/enterprise buyers expect.
- **Implementation Notes:** Automate version bumping as part of Task 10.3.3's release script rather than manual edits.
- **Dependencies:** None
- **Difficulty:** 🟢 Easy
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Versioning rules documented; version number single-sourced (not duplicated across files).
- **Definition of Done:** Committed to `docs/release/versioning.md`.

### Task 11.2.2 — Reproducible Build Pipeline

- **Description:** Ensure builds are reproducible from a clean checkout — no manual local-only build steps.
- **Why Needed:** "Works on my machine" builds are a liability the moment you're not the only person shipping releases.
- **Implementation Notes:** The build should run identically in CI (Phase 10) and locally.
- **Dependencies:** Task 10.1.1
- **Difficulty:** 🟡 Medium
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** A build from a fresh clone in CI produces a functionally identical artifact to a local build.
- **Definition of Done:** Verified by comparing checksums/behavior of both builds.

---

## Epic 11.3 — (Optional) Cloud Deployment Path

**Objective:** Scope a cloud-hosted option for customers who want managed/hosted Emma-Lite rather than self-installed (relevant for enterprise/B2B commercial paths).
**Why It Matters:** Some commercial verticals (especially SMB/enterprise) prefer managed hosting over self-install — worth scoping even if not built immediately.
**Architecture Impact:** Would require containerization and likely a multi-tenant data isolation model — significant additional architecture work.
**User Impact:** Expands addressable commercial market, particularly for B2B sales.

### Task 11.3.1 — Cloud Deployment Feasibility & Scoping Doc

- **Description:** Document what a hosted version would require (multi-tenancy, data isolation, compute cost model) without committing to build it yet.
- **Why Needed:** Keeps the option open and informs architecture decisions without diverting effort from the desktop-first commercial launch.
- **Implementation Notes:** Pay particular attention to how the privacy-first/local-LLM positioning would need to adapt for a cloud-hosted model — this is a genuine strategic tension worth thinking through early.
- **Dependencies:** None — planning only
- **Difficulty:** 🟡 Medium
- **Priority:** 🟩 Low
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Scoping doc reviewed and committed.
- **Definition of Done:** Committed to `docs/architecture/cloud_deployment_scoping.md`.

---

## 🚦 Phase 11 Exit Criteria

- [ ] Windows installer verified on a clean VM
- [ ] Linux package(s) verified on 2 distros
- [ ] macOS package built (or explicitly deferred with documented rationale)
- [ ] Model download-on-install flow works reliably
- [ ] Semantic versioning adopted and single-sourced
- [ ] Build pipeline reproducible between CI and local

---

# Phase 12 — Documentation

## Phase Overview

- **Purpose:** Ensure Emma-Lite is understandable, maintainable, and adoptable — by you in 6 months, by future contributors, and by end users.
- **Goals:** API docs, architecture docs, developer guide, user guide, contribution guide.
- **Expected Outcome:** Someone new (developer or user) can get productive with Emma-Lite using only the docs, no tribal knowledge required.
- **Estimated Complexity:** 🟢 Easy–🟡 Medium
- **Priority:** 🟨 Medium
- **Dependencies:** Best done incrementally throughout, formalized/completed here
- **Risks:** Docs drifting out of sync with the actual system — treat doc updates as part of the Definition of Done for future feature work, not a separate cleanup pass.
- **Deliverables:** API reference, architecture docs, developer guide, end-user guide, contribution guide.

---

## Epic 12.1 — Technical Documentation

**Objective:** Document the system's architecture and APIs for developers (including future-you).
**Why It Matters:** Most of this content has already been produced incrementally across earlier phases (each phase called for a `docs/...` artifact) — this epic collects and polishes it into a coherent whole.
**Architecture Impact:** None — documentation only.
**User Impact:** Indirect — affects development velocity and onboarding.

### Task 12.1.1 — Consolidated Architecture Documentation

- **Description:** Pull together all the `docs/architecture/*.md` files produced throughout this roadmap into one coherent architecture overview with diagrams.
- **Why Needed:** Scattered docs are hard to navigate; a single entry point with links out is much more usable.
- **Implementation Notes:** Include a high-level system diagram (services, data flow, event bus) as the anchor visual.
- **Dependencies:** All prior phases' architecture docs
- **Difficulty:** 🟡 Medium
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** A new developer can read this single doc and understand the system's major components and data flow.
- **Definition of Done:** Reviewed for completeness against the actual codebase.

### Task 12.1.2 — API Reference Documentation

- **Description:** Auto-generated or hand-written reference for all public interfaces (tool schemas, plugin SDK, service interfaces).
- **Why Needed:** Directly required for the Plugin SDK (Task 5.4.3) and any future API consumers.
- **Implementation Notes:** Prefer auto-generation from docstrings/type hints (Sphinx, mkdocs) to reduce drift risk vs. fully hand-maintained docs.
- **Dependencies:** Task 0.3.3 (type hints), Phase 5
- **Difficulty:** 🟡 Medium
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Every public interface has a corresponding doc entry, auto-verified against the codebase where possible.
- **Definition of Done:** Doc generation wired into CI (Task 10.1.1) so it can't silently go stale.

### Task 12.1.3 — Developer Onboarding Guide

- **Description:** A "start here" guide for new contributors: setup (Task 0.2.3), folder structure (Task 0.1.2), coding conventions (Task 0.1.4), how to run tests.
- **Why Needed:** This is the practical complement to the architecture doc — gets someone from zero to a merged PR.
- **Implementation Notes:** Test this doc literally by having someone (or yourself, cold) follow it exactly.
- **Dependencies:** 12.1.1
- **Difficulty:** 🟢 Easy
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** A cold follow-through of the guide results in a working dev environment and a passing test run.
- **Definition of Done:** Verified via a literal dry-run.

---

## Epic 12.2 — End-User Documentation

**Objective:** Help end users (non-technical) get value from Emma-Lite without needing to understand the internals.
**Why It Matters:** This directly reduces support burden and is part of the commercial product experience.
**Architecture Impact:** None.
**User Impact:** Direct — determines how quickly users become successful with the product.

### Task 12.2.1 — Getting Started / Quickstart Guide

- **Description:** Install → first launch → first voice command, written for a non-technical audience.
- **Why Needed:** First-run experience is make-or-break for retention.
- **Implementation Notes:** Keep it visual (screenshots/GIFs) and under 5 minutes to complete.
- **Dependencies:** Phase 11 (installers must exist)
- **Difficulty:** 🟢 Easy
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** A non-technical test user completes it unaided in under 5 minutes.
- **Definition of Done:** Verified via a user test.

### Task 12.2.2 — Feature/Capability Reference

- **Description:** A living list of what Emma-Lite can currently do (built-in tools, example commands).
- **Why Needed:** Users don't intuitively know an agentic assistant's capability boundaries — this reduces the "I didn't know it could do that" gap.
- **Implementation Notes:** Organize by use case ("Managing your calendar," "Working with files") rather than by internal tool name.
- **Dependencies:** Phase 5
- **Difficulty:** 🟢 Easy
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Every shipped built-in tool has a corresponding user-facing example.
- **Definition of Done:** Reviewed against the current tool registry.

### Task 12.2.3 — Troubleshooting & FAQ

- **Description:** Common issues (wake word not triggering, mic permissions, model download failures) with clear fixes.
- **Why Needed:** Reduces support load and user frustration for the most common early-adoption friction points.
- **Implementation Notes:** Seed this from your own testing pain points (Phase 0's bug backlog) plus early beta user feedback.
- **Dependencies:** Task 0.3.4, beta usage
- **Difficulty:** 🟢 Easy
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Covers at least the top 10 most likely friction points.
- **Definition of Done:** Reviewed and committed.

---

## Epic 12.3 — Contribution & Governance Docs

**Objective:** If opening the project (or the plugin ecosystem) to outside contributors, set clear expectations.
**Why It Matters:** Directly supports the Plugin Marketplace (Phase 13) — external contributors need clear rules of engagement.
**Architecture Impact:** None.
**User Impact:** Relevant to third-party developers, not end users.

### Task 12.3.1 — CONTRIBUTING.md

- **Description:** Code style, PR process, testing requirements, how to propose a plugin.
- **Why Needed:** Sets expectations before you have external contributors, not reactively after a messy first PR.
- **Implementation Notes:** Link out to Task 12.1.3's onboarding guide rather than duplicating content.
- **Dependencies:** 12.1.3
- **Difficulty:** 🟢 Easy
- **Priority:** 🟩 Low
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Document covers style, PR, and testing expectations completely.
- **Definition of Done:** Committed to repo root.

---

## 🚦 Phase 12 Exit Criteria

- [ ] Consolidated architecture doc covers all major components
- [ ] API reference auto-generated and CI-verified against codebase
- [ ] Developer onboarding guide dry-run successful
- [ ] Quickstart guide completed unaided by a non-technical test user in under 5 minutes
- [ ] Troubleshooting doc covers top 10 friction points
- [ ] CONTRIBUTING.md in place

---

# Phase 13 — Commercial Readiness

## Phase Overview

- **Purpose:** Turn Emma-Lite from a finished product into a sellable business — licensing, billing, analytics, marketplace, enterprise support.
- **Goals:** Licensing/entitlement system, billing/subscription integration, product analytics, plugin marketplace, enterprise support tier.
- **Expected Outcome:** Emma-Lite can be sold, billed, and supported as a real commercial product with a growth mechanism (marketplace) beyond your own feature velocity.
- **Estimated Complexity:** 🔴 Hard
- **Priority:** 🟧 High
- **Dependencies:** All prior phases substantially complete
- **Risks:** Building commercial infrastructure before validating anyone will pay — validate willingness-to-pay with the smallest viable version of licensing/billing first, then invest further based on real signal.
- **Deliverables:** License/entitlement system, subscription billing integration, analytics pipeline, plugin marketplace MVP, enterprise support process.

---

## Epic 13.1 — Licensing & Entitlements

**Objective:** Gate features/tiers (free vs. paid, personal vs. enterprise) via a licensing system.
**Why It Matters:** This is the technical prerequisite for any monetization model at all.
**Architecture Impact:** New `commercial/licensing.py`, gates feature availability at the service-registry level (Task 1.1.2).
**User Impact:** Direct — determines what each user/tier can access.

### Task 13.1.1 — License/Entitlement Model Design

- **Description:** Define tiers (e.g., Free/Pro/Enterprise) and what each unlocks (advanced tools, plugin marketplace access, higher usage limits).
- **Why Needed:** Foundational business decision that everything else in this phase depends on.
- **Implementation Notes:** Keep the free tier genuinely useful — a crippled free tier hurts word-of-mouth adoption more than it protects revenue at this stage.
- **Dependencies:** None — business decision
- **Difficulty:** 🟡 Medium
- **Priority:** 🟥 Critical
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Tier definitions documented and validated against at least informal customer feedback.
- **Definition of Done:** Committed to `docs/commercial/tiers.md`.

### Task 13.1.2 — License Validation & Enforcement

- **Description:** Implement license key validation (online or offline-tolerant) and feature-gating enforcement.
- **Why Needed:** Turns the tier design into something technically real.
- **Implementation Notes:** Support a reasonable offline grace period — don't hard-fail features the moment connectivity drops, this frustrates legitimate users more than it stops piracy.
- **Dependencies:** 13.1.1, Task 1.1.2
- **Difficulty:** 🔴 Hard
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Feature gating correctly reflects license tier in tests, including an offline-grace-period scenario.
- **Definition of Done:** Verified in tests.

---

## Epic 13.2 — Billing & Subscription

**Objective:** Integrate real payment/subscription processing.
**Why It Matters:** This is the actual revenue mechanism — without it, everything else is a demo.
**Architecture Impact:** Integrates a payment provider (Stripe is the standard choice) via webhook-driven entitlement updates.
**User Impact:** Direct — the purchase/upgrade experience.

### Task 13.2.1 — Payment Provider Integration (Stripe or Equivalent)

- **Description:** Integrate subscription billing, webhook-driven license entitlement updates.
- **Why Needed:** Avoids building custom payment infrastructure — use a proven provider.
- **Implementation Notes:** Handle webhook failure/retry robustly — a missed webhook shouldn't silently strand a paying customer without access.
- **Dependencies:** Task 13.1.2
- **Difficulty:** 🔴 Hard
- **Priority:** 🟥 Critical
- **Status:** [ ] Not Started
- **Acceptance Criteria:** A test subscription purchase correctly and promptly updates the user's entitlement.
- **Definition of Done:** Verified end-to-end with test-mode payments.

### Task 13.2.2 — Self-Service Upgrade/Downgrade/Cancel Flow

- **Description:** Let users manage their own subscription without contacting support.
- **Why Needed:** Reduces support burden significantly and is a baseline commercial SaaS expectation.
- **Implementation Notes:** Stripe's customer portal covers most of this out of the box — avoid building custom billing UI unless truly necessary.
- **Dependencies:** 13.2.1
- **Difficulty:** 🟡 Medium
- **Priority:** 🟧 High
- **Status:** [ ] Not Started
- **Acceptance Criteria:** A user can upgrade, downgrade, and cancel entirely without engineering/support intervention.
- **Definition of Done:** Verified via a full test walkthrough.

---

## Epic 13.3 — Product Analytics

**Objective:** Understand usage patterns to guide the product roadmap and prove value to prospective customers/investors — without compromising the privacy-first positioning.
**Why It Matters:** You genuinely can't prioritize post-launch work well without real usage data, but this must be built carefully given your privacy commitments.
**Architecture Impact:** New `commercial/analytics.py`, strictly opt-in, aggregated/anonymized.
**User Impact:** Indirect, but directly shapes what gets built next.

### Task 13.3.1 — Opt-In, Privacy-Respecting Usage Analytics

- **Description:** Track aggregate feature usage (which tools get used, session frequency) without capturing content/PII, fully opt-in.
- **Why Needed:** Real usage data is essential for prioritization, but must not undermine the privacy-first trust story that's central to your commercial positioning.
- **Implementation Notes:** Be maximally transparent about exactly what's collected — this transparency is itself a trust-building feature, not just a compliance checkbox.
- **Dependencies:** Task 10.2.2 (shares the opt-in telemetry infrastructure)
- **Difficulty:** 🟡 Medium
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Analytics payloads verified to contain zero user content/PII in testing.
- **Definition of Done:** Verified via traffic inspection.

### Task 13.3.2 — Business Metrics Dashboard (MRR, Churn, Activation)

- **Description:** Internal dashboard tracking the business metrics that actually matter: MRR, churn rate, activation rate, feature adoption.
- **Why Needed:** Directly supports the commercial validation goals stated in your product exploration — these are the numbers that tell you if the business is working.
- **Implementation Notes:** Stripe's dashboard covers billing metrics; combine with the usage analytics from 13.3.1 for the full picture.
- **Dependencies:** 13.2.1, 13.3.1
- **Difficulty:** 🟡 Medium
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Dashboard accurately reflects at least one real billing cycle of data.
- **Definition of Done:** Verified against Stripe's own reporting as ground truth.

---

## Epic 13.4 — Plugin Marketplace & Enterprise Support

**Objective:** Enable the ecosystem growth lever (marketplace) and the enterprise sales motion (dedicated support/SLAs).
**Why It Matters:** These are the two paths to revenue beyond your own direct feature output — marketplace scales via others' work, enterprise scales via higher-ACV deals.
**Architecture Impact:** Builds directly on the Plugin SDK (Epic 5.4).
**User Impact:** Marketplace: expands capability ecosystem. Enterprise: unlocks higher-value commercial deals.

### Task 13.4.1 — Plugin Marketplace MVP (Listing, Install, Rating)

- **Description:** A basic marketplace: browse plugins, one-click install, simple rating/review.
- **Why Needed:** This is the concrete realization of the Plugin SDK investment from Phase 5 — turns it into an actual ecosystem/revenue lever.
- **Implementation Notes:** Start with a curated/manually-reviewed plugin list rather than fully open submission — quality and security control matter more than breadth at launch.
- **Dependencies:** Epic 5.4 fully complete
- **Difficulty:** 🔴 Hard
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** A user can browse, install, and rate a plugin entirely through the marketplace UI.
- **Definition of Done:** Verified end-to-end with at least 3 real plugins listed.

### Task 13.4.2 — Plugin Revenue Share Model (If Applicable)

- **Description:** If charging for premium plugins, implement a revenue-share payment flow for third-party developers.
- **Why Needed:** Needed only if the marketplace includes paid plugins — a real incentive for third-party developer investment.
- **Implementation Notes:** Stripe Connect is the standard tool for marketplace-style revenue splits.
- **Dependencies:** 13.4.1, 13.2.1
- **Difficulty:** 🔴 Hard
- **Priority:** 🟩 Low
- **Status:** [ ] Not Started
- **Acceptance Criteria:** A test paid-plugin purchase correctly splits revenue between platform and developer.
- **Definition of Done:** Verified in Stripe Connect test mode.

### Task 13.4.3 — Enterprise Support Tier & SLA Process

- **Description:** Define and operationalize an enterprise support offering (response time SLAs, dedicated contact, deployment assistance) — directly relevant to your regulated-vertical (healthcare/legal/fintech) commercial thesis.
- **Why Needed:** Regulated-vertical enterprise buyers (per your PharmaDox/privacy-sensitive-vertical direction) typically require this before signing, more than they require additional features.
- **Implementation Notes:** Document the process even before you have enterprise customers — being able to show a defined support process is itself part of the sales pitch.
- **Dependencies:** None — process/business decision
- **Difficulty:** 🟡 Medium
- **Priority:** 🟨 Medium
- **Status:** [ ] Not Started
- **Acceptance Criteria:** Support tier terms and SLA documented and ready to present to a prospective enterprise buyer.
- **Definition of Done:** Committed to `docs/commercial/enterprise_support.md`.

---

## 🚦 Phase 13 Exit Criteria

- [ ] License tiers defined, validated, and technically enforced
- [ ] Subscription billing live and verified end-to-end (test mode minimum, ideally real transactions)
- [ ] Self-service subscription management working
- [ ] Opt-in usage analytics verified PII-free
- [ ] Business metrics dashboard reflects real billing data
- [ ] Plugin marketplace MVP live with real plugins
- [ ] Enterprise support process documented and ready to present

---

# ✅ Emma-Lite Master Checklist

> Every task from every phase, in one place. Check items off here as you complete them in their phase section above (keep both in sync).

## Phase 0 — Foundation & Stabilization

- [ ] 0.1.1 Audit Current Folder Structure
- [ ] 0.1.2 Design Target Folder Structure
- [ ] 0.1.3 Migrate Files Into New Structure
- [ ] 0.1.4 Establish Naming Conventions
- [ ] 0.2.1 Centralized Config Module
- [ ] 0.2.2 `.env.example` & Secrets Separation
- [ ] 0.2.3 Environment Bootstrap Script
- [ ] 0.2.4 Feature Flags System
- [ ] 0.3.1 Dependency Audit & Pinning
- [ ] 0.3.2 Linter & Formatter Setup
- [ ] 0.3.3 Type Hints Pass (Critical Modules)
- [ ] 0.3.4 Full Bug & Edge-Case Backlog
- [ ] 0.3.5 Crash & Error Handling Baseline

## Phase 1 — Core Architecture Refactor

- [ ] 1.1.1 Define Service Interfaces (Contracts)
- [ ] 1.1.2 Implement Service Registry / Dependency Injection
- [ ] 1.1.3 Migrate Existing Logic Into Services
- [ ] 1.1.4 Service Health Checks
- [ ] 1.2.1 Design Event Bus & Event Schema
- [ ] 1.2.2 Migrate Direct Calls to Events Where Appropriate
- [ ] 1.2.3 Event Logging / Replay for Debugging
- [ ] 1.3.1 Audit Blocking Calls
- [ ] 1.3.2 Convert Core Loop to `asyncio`
- [ ] 1.3.3 Cancellation & Timeout Handling
- [ ] 1.4.1 Define Plugin Manifest Format
- [ ] 1.4.2 Basic Plugin Loader (Discovery Only)

## Phase 2 — Agentic AI Core

- [ ] 2.1.1 Define Plan & Step Data Structures
- [ ] 2.1.2 LLM-Based Plan Generation
- [ ] 2.1.3 Plan Validation Layer
- [ ] 2.1.4 Dynamic Re-Planning
- [ ] 2.2.1 Intent Classification Layer
- [ ] 2.2.2 Clarification Question Generation
- [ ] 2.2.3 Chain-of-Thought / Scratchpad Reasoning
- [ ] 2.3.1 Tool Registry & Schema Enforcement
- [ ] 2.3.2 Argument Validation & Coercion
- [ ] 2.3.3 Confirmation Gate for Destructive Actions
- [ ] 2.3.4 Tool Execution Sandboxing Hook
- [ ] 2.4.1 Context Window Budget System
- [ ] 2.4.2 Conversation History Summarization
- [ ] 2.4.3 Relevant-Context Retrieval Injection
- [ ] 2.5.1 Outcome Evaluation Against Goal
- [ ] 2.5.2 Failure Reason Extraction
- [ ] 2.5.3 Lessons-Learned Memory Write-Back
- [ ] 2.6.1 Orchestrator State Machine
- [ ] 2.6.2 Max Iteration / Loop Guard
- [ ] 2.6.3 (Stretch) Multi-Agent Delegation

## Phase 3 — Memory System

- [ ] 3.1.1 Session-Scoped Memory Store
- [ ] 3.1.2 Session Persistence Across Restarts
- [ ] 3.2.1 Vector DB Selection & Integration
- [ ] 3.2.2 Embedding Pipeline
- [ ] 3.2.3 Memory Write Policy
- [ ] 3.2.4 Retrieval Scoring & Relevance Filtering
- [ ] 3.2.5 Memory Pruning & Decay
- [ ] 3.3.1 Preferences Schema & Store
- [ ] 3.3.2 Preference-Aware Response Generation
- [ ] 3.4.1 "What Do You Remember About Me" Query
- [ ] 3.4.2 Selective & Full Memory Deletion

## Phase 4 — Voice System

- [ ] 4.1.1 Wake Word Engine Selection/Tuning
- [ ] 4.1.2 Voice Activity Detection (VAD)
- [ ] 4.1.3 Noise Suppression
- [ ] 4.2.1 Local STT Integration
- [ ] 4.2.2 Cloud STT Fallback
- [ ] 4.2.3 Streaming Partial Transcription
- [ ] 4.3.1 TTS Engine Selection
- [ ] 4.3.2 Streaming TTS Output
- [ ] 4.3.3 Voice Personality/Consistency Tuning
- [ ] 4.4.1 Barge-In Detection During TTS Playback
- [ ] 4.4.2 Graceful Response Cancellation on Interrupt
- [ ] 4.4.3 Context Preservation Across Interruptions

## Phase 5 — Tool System & Plugin SDK

- [ ] 5.1.1 File System Tool
- [ ] 5.1.2 Browser Automation Tool
- [ ] 5.1.3 Terminal / Shell Command Tool
- [ ] 5.1.4 Notification Tool
- [ ] 5.2.1 Calendar Integration
- [ ] 5.2.2 Email Integration
- [ ] 5.2.3 Generic REST API Tool
- [ ] 5.3.1 Home Assistant / Smart Home Hub Integration
- [ ] 5.4.1 Sandboxed Plugin Execution Runtime
- [ ] 5.4.2 Plugin Permission Model
- [ ] 5.4.3 Plugin SDK Documentation & Starter Template

## Phase 6 — UI/UX

- [ ] 6.1.1 Floating Widget Shell
- [ ] 6.1.2 Real-Time State Visualization
- [ ] 6.1.3 Text Input Fallback
- [ ] 6.2.1 Settings Panel
- [ ] 6.2.2 Permissions & Tool Access Dashboard
- [ ] 6.2.3 Activity / History Dashboard
- [ ] 6.3.1 Keyboard Navigation & Screen Reader Support
- [ ] 6.3.2 High-Contrast / Font-Scaling Support
- [ ] 6.4.1 Client-Server Architecture Decision Doc

## Phase 7 — Security Hardening

- [ ] 7.1.1 Local User Authentication
- [ ] 7.1.2 Voice-Based Speaker Verification (Stretch)
- [ ] 7.1.3 Remote/API Access Authorization
- [ ] 7.2.1 OS-Native Secrets Storage Integration
- [ ] 7.2.2 Encryption At Rest for Memory/Preferences DB
- [ ] 7.2.3 Key Rotation & Secret Expiry Policy
- [ ] 7.3.1 Permission Bypass Penetration Test
- [ ] 7.3.2 Audit Logging
- [ ] 7.3.3 Dependency Vulnerability Scanning

## Phase 8 — Performance Optimization

- [ ] 8.1.1 End-to-End Latency Instrumentation
- [ ] 8.1.2 Bottleneck Identification & Optimization Pass
- [ ] 8.1.3 Model Warm-Start / Preloading
- [ ] 8.2.1 Memory Leak Profiling
- [ ] 8.2.2 GPU/VRAM Usage Optimization
- [ ] 8.2.3 Startup Time Optimization
- [ ] 8.3.1 Embedding Cache
- [ ] 8.3.2 Tool Result Caching

## Phase 9 — Testing & QA

- [ ] 9.1.1 Unit Test Coverage for Core Services
- [ ] 9.1.2 Integration Tests Across Service Boundaries
- [ ] 9.1.3 Mocking Strategy for External Dependencies
- [ ] 9.2.1 End-to-End Scenario Test Suite
- [ ] 9.2.2 Voice Quality Test Harness
- [ ] 9.2.3 Regression Suite From Known Issues Log
- [ ] 9.3.1 Sustained Load Test
- [ ] 9.3.2 Concurrent Tool Execution Stress Test
- [ ] 9.4.1 Pre-Release Manual QA Checklist

## Phase 10 — DevOps & CI/CD

- [ ] 10.1.1 CI Pipeline Setup
- [ ] 10.1.2 CI Performance & Caching
- [ ] 10.1.3 Scheduled/Nightly Extended Test Jobs
- [ ] 10.2.1 Structured Logging Pipeline
- [ ] 10.2.2 Opt-In Error/Crash Telemetry
- [ ] 10.2.3 Health Check & Crash Recovery
- [ ] 10.3.1 Version Checking & Update Notification
- [ ] 10.3.2 Automated Update Installation
- [ ] 10.3.3 Release Automation Script

## Phase 11 — Deployment & Packaging

- [ ] 11.1.1 Windows Installer
- [ ] 11.1.2 Linux Package(s)
- [ ] 11.1.3 macOS Package (Best-Effort)
- [ ] 11.1.4 Model/Asset Download-On-Install Flow
- [ ] 11.2.1 Semantic Versioning Scheme
- [ ] 11.2.2 Reproducible Build Pipeline
- [ ] 11.3.1 Cloud Deployment Feasibility & Scoping Doc

## Phase 12 — Documentation

- [ ] 12.1.1 Consolidated Architecture Documentation
- [ ] 12.1.2 API Reference Documentation
- [ ] 12.1.3 Developer Onboarding Guide
- [ ] 12.2.1 Getting Started / Quickstart Guide
- [ ] 12.2.2 Feature/Capability Reference
- [ ] 12.2.3 Troubleshooting & FAQ
- [ ] 12.3.1 CONTRIBUTING.md

## Phase 13 — Commercial Readiness

- [ ] 13.1.1 License/Entitlement Model Design
- [ ] 13.1.2 License Validation & Enforcement
- [ ] 13.2.1 Payment Provider Integration
- [ ] 13.2.2 Self-Service Upgrade/Downgrade/Cancel Flow
- [ ] 13.3.1 Opt-In, Privacy-Respecting Usage Analytics
- [ ] 13.3.2 Business Metrics Dashboard
- [ ] 13.4.1 Plugin Marketplace MVP
- [ ] 13.4.2 Plugin Revenue Share Model
- [ ] 13.4.3 Enterprise Support Tier & SLA Process

---

## 📌 Final Notes

- 💡 **On sequencing:** Phases are numbered for logical dependency, but Testing (9), DevOps (10), and Documentation (12) genuinely work best as *parallel, ongoing* practices from Phase 0 onward rather than strictly sequential blocks — the phase numbers reflect when they get *formalized*, not when they should start.
- ⚠️ **On scope discipline:** This document deliberately includes stretch/deferred items (multi-agent orchestration, speaker verification, cloud deployment, macOS packaging) clearly marked 🟩 Low priority. Resist scope creep — a working, secure, well-tested single-agent desktop assistant beats an ambitious half-finished multi-agent cloud platform every time.
- 💡 **On your specific edge:** Your fine-tuning, quantization, CUDA, and local-LLM background is the technical moat threaded through Phases 3, 4, and 8 (local embeddings, local STT, VRAM optimization). Lean into that — it's genuinely hard for a generalist team to replicate and it directly supports the privacy-first commercial positioning that differentiates this from cloud-only competitors.
- 📝 **On this document itself:** Treat it as a living artifact. Update the Progress Tracking Dashboard weekly, log new bugs/tech debt as you find them, and don't be afraid to re-prioritize entire phases if real user/customer feedback tells you to.

**Good luck — build it phase by phase, and don't skip Phase 0.**
