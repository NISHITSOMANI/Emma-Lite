# Configuration

Emma-Lite currently loads configuration from environment variables and `.env`
using `app/config.py`.

## Available settings

- `FLASK_SECRET_KEY` - Secret used by Flask sessions. Defaults to a development-only value if unset.
- `FLASK_HOST` - Host binding for the local server. Defaults to `0.0.0.0`.
- `FLASK_PORT` - Port for the local server. Defaults to `5000`.
- `FLASK_DEBUG` - Enables Flask debug mode when set to a truthy value.
- `GEMINI_API_KEY` - Optional Gemini API key. If missing, the app uses deterministic fallback responses.
- `GEMINI_MODEL` - Gemini model name. Defaults to `gemini-2.5-flash`.
- `WHISPER_MODEL` - Whisper model size. Defaults to `base`.
- `EMBEDDINGS_MODEL` - Sentence-transformers embedding model name. Defaults to `sentence-transformers/all-MiniLM-L6-v2`.
- `FEATURE_FLAGS` - Optional JSON object or comma-separated key/value list for experimental toggles.

## Precedence

1. Values from the current environment.
2. Values loaded from `.env` if present.
3. Safe defaults for local development.

## Notes

- The config layer is intentionally small right now so the current app behavior stays stable.
- Any future secret-bearing setting should be added here first rather than being read directly from `os.environ` in runtime code.