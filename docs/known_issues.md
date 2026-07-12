# Known Issues Log

This log captures concrete issues observed in the current prototype so they can
be tracked into Phase 9 regression coverage later.

| ID      | Description | Severity | Reported | Status |
| ------- | ----------- | -------- | -------- | ------ |
| BUG-001 | `README.md` had duplicate setup steps and ambiguous numbering; the setup section needed cleanup. | 🟨 Medium | 2026-07-12 | ⬜ Open |
| BUG-002 | Crash handling existed only on stdout/stderr; no persistent crash log was written before the Phase 0 fix. | 🟧 High | 2026-07-12 | ⬜ Open |
| BUG-003 | `api_status()` depended on the private `LLMService._client` attribute instead of a public status API. | 🟨 Medium | 2026-07-12 | ⬜ Open |
| BUG-004 | RAG score values are passed through directly from FAISS and may not represent a human-friendly similarity score. | 🟨 Medium | 2026-07-12 | ⬜ Open |
| BUG-005 | The prototype still uses a monolithic `app.py` entrypoint instead of a future service-layer bootstrap. | 🟧 High | 2026-07-12 | ⬜ Open |

## Notes

- As bugs are fixed, add a corresponding regression test in Phase 9.
- Keep descriptions concrete and reproducible.