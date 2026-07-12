# Target Folder Structure

This is the target structure for Phase 0. The goal is to keep the top level
small, make module ownership obvious, and leave room for later phases without
forcing a second large refactor.

## Proposed layout

```
.
├── app.py
├── app/
│   ├── core/
│   ├── services/
│   ├── memory/
│   ├── voice/
│   ├── tools/
│   ├── ui/
│   ├── templates/
│   └── static/
├── docs/
│   ├── architecture/
│   ├── voice/
│   ├── performance/
│   └── security/
├── knowledge_base/
├── rag/
├── scripts/
├── tests/
├── README.md
├── requirements.txt
└── .env.example
```

## Notes

- Keep the top-level folder count bounded; add new domain areas under `app/` before creating another root folder.
- Move code in small batches so the application stays runnable between each step.
- Keep generated artifacts out of the source tree where possible; they should be cacheable, ignorable, or downloadable on demand.