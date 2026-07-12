#!/usr/bin/env bash
set -euo pipefail

echo "[emma-lite] Bootstrapping Unix environment..."

PYTHON_BIN="${PYTHON_BIN:-python3}"
if ! command -v "$PYTHON_BIN" >/dev/null 2>&1; then
  PYTHON_BIN="python"
fi

if ! command -v "$PYTHON_BIN" >/dev/null 2>&1; then
  echo "Python 3.11+ was not found on PATH." >&2
  exit 1
fi

if [ ! -d ".venv" ]; then
  echo "Creating virtual environment..."
  "$PYTHON_BIN" -m venv .venv
fi

VENV_PYTHON=".venv/bin/python"
if [ ! -x "$VENV_PYTHON" ]; then
  echo "Virtual environment bootstrap failed: $VENV_PYTHON not found." >&2
  exit 1
fi

echo "Upgrading pip and installing dependencies..."
"$VENV_PYTHON" -m pip install --upgrade pip
"$VENV_PYTHON" -m pip install -r requirements.txt
if [ -f "requirements-dev.txt" ]; then
  "$VENV_PYTHON" -m pip install -r requirements-dev.txt
fi

"$VENV_PYTHON" -m pre_commit install

if [ ! -f ".env" ] && [ -f ".env.example" ]; then
  echo "Creating local .env from .env.example..."
  cp .env.example .env
fi

echo "Bootstrap complete."
echo "Next: update .env with your Gemini key (if needed), then run .venv/bin/python app.py"