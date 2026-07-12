# Contributing to Emma-Lite

This project is being tightened up in Phase 0 so future changes stay predictable and safe.

## Naming conventions

- Modules and files use `snake_case`.
- Classes use `PascalCase`.
- Functions, methods, and variables use `snake_case`.
- Constants use `UPPER_SNAKE_CASE`.
- Keep public helper names descriptive rather than clever.

## Branching and changes

- Keep changes focused and small.
- Do not reformat unrelated files when editing.
- Avoid large behavior changes in the same commit as mechanical cleanup.
- When refactoring, keep the app runnable between batches.

## Required checks

- Run `pre-commit run --all-files` before opening a PR.
- Run `mypy app app.py` when touching typed code paths.
- Prefer `ruff format`/`ruff check` for Python style issues.

## Documentation expectations

- Update the roadmap or relevant docs when behavior, setup, or structure changes.
- Add real bug findings to the known issues log rather than leaving them in memory.
- Record technical debt when you intentionally leave a limitation in place.

## Pull request guidance

- Explain what changed, why it changed, and how it was validated.
- Mention any follow-up work that remains deliberately out of scope.
- Call out anything that is still unverified across platforms.