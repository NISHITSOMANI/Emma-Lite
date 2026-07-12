# Technical Debt Log

| ID     | Description | Severity | Introduced In | Status |
| ------ | ----------- | -------- | ------------- | ------ |
| TD-001 | Runtime configuration was previously scattered across `app.py` and environment lookups. | 🟧 High | Pre-roadmap | ⬜ Open |
| TD-002 | The application still uses a single-process, monolithic Flask bootstrap rather than the future service registry. | 🟧 High | Phase 0 | ⬜ Open |
| TD-003 | No automated tests exist yet for the current prototype slice. | 🟥 Critical | Phase 0 | ⬜ Open |
| TD-004 | Dependency management is now pinned, but a future lockfile/CI flow is still needed for reproducible installs. | 🟨 Medium | Phase 0 | ⬜ Open |

## Notes

- Treat this as a live list, not a one-time cleanup artifact.
- Anything intentionally deferred should land here with a reason.