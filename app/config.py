"""Central application configuration.

Loads environment-backed settings once and exposes typed accessors so the
runtime no longer has scattered ``os.getenv`` calls across the entrypoint.
"""

from __future__ import annotations

import json
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from dotenv import load_dotenv


class ConfigError(RuntimeError):
    """Raised when configuration values cannot be parsed safely."""


def _parse_bool(value: str | None, default: bool = False) -> bool:
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "y", "on"}


def _parse_int(value: str | None, default: int) -> int:
    if value is None or not value.strip():
        return default
    try:
        return int(value)
    except ValueError as exc:  # pragma: no cover - guarded by validation
        raise ConfigError(f"Invalid integer configuration value: {value!r}") from exc


def _parse_feature_flags(value: str | None) -> dict[str, bool]:
    if not value or not value.strip():
        return {}

    raw = value.strip()
    try:
        parsed = json.loads(raw)
    except json.JSONDecodeError:
        parsed = None

    if isinstance(parsed, dict):
        parsed_flags: dict[str, bool] = {}
        for key, flag_value in parsed.items():
            parsed_flags[str(key)] = bool(flag_value)
        return parsed_flags

    flags: dict[str, bool] = {}
    for item in raw.split(","):
        item = item.strip()
        if not item:
            continue
        key, separator, flag_value = item.partition("=")
        if not separator:
            flags[key] = True
            continue
        flags[key.strip()] = flag_value.strip().lower() in {"1", "true", "yes", "on"}
    return flags


@dataclass(frozen=True)
class Config:
    """Typed runtime configuration for Emma-Lite."""

    values: dict[str, Any]

    @classmethod
    def load(cls, env_file: str | Path | None = None) -> "Config":
        """Load configuration from ``.env`` and the current process environment."""

        project_root = Path(__file__).resolve().parents[1]
        dotenv_path = Path(env_file) if env_file is not None else project_root / ".env"
        load_dotenv(dotenv_path=dotenv_path if dotenv_path.exists() else None)

        values: dict[str, Any] = {
            "FLASK_SECRET_KEY": os.environ.get("FLASK_SECRET_KEY", "emma-lite-dev-secret"),
            "FLASK_HOST": os.environ.get("FLASK_HOST", "0.0.0.0"),
            "FLASK_PORT": _parse_int(os.environ.get("FLASK_PORT"), 5000),
            "FLASK_DEBUG": _parse_bool(os.environ.get("FLASK_DEBUG"), False),
            "GEMINI_API_KEY": os.environ.get("GEMINI_API_KEY") or None,
            "GEMINI_MODEL": os.environ.get("GEMINI_MODEL", "gemini-2.5-flash"),
            "WHISPER_MODEL": os.environ.get("WHISPER_MODEL", "base"),
            "EMBEDDINGS_MODEL": os.environ.get(
                "EMBEDDINGS_MODEL", "sentence-transformers/all-MiniLM-L6-v2"
            ),
            "FEATURE_FLAGS": _parse_feature_flags(os.environ.get("FEATURE_FLAGS")),
        }
        return cls(values=values)

    def get(self, key: str, default: Any = None) -> Any:
        return self.values.get(key, default)

    @property
    def flask_secret_key(self) -> str:
        return str(self.values["FLASK_SECRET_KEY"])

    @property
    def flask_host(self) -> str:
        return str(self.values["FLASK_HOST"])

    @property
    def flask_port(self) -> int:
        return int(self.values["FLASK_PORT"])

    @property
    def flask_debug(self) -> bool:
        return bool(self.values["FLASK_DEBUG"])

    @property
    def gemini_api_key(self) -> str | None:
        return self.values["GEMINI_API_KEY"]

    @property
    def gemini_model(self) -> str:
        return str(self.values["GEMINI_MODEL"])

    @property
    def whisper_model(self) -> str:
        return str(self.values["WHISPER_MODEL"])

    @property
    def embeddings_model(self) -> str:
        return str(self.values["EMBEDDINGS_MODEL"])

    @property
    def feature_flags(self) -> dict[str, bool]:
        return dict(self.values["FEATURE_FLAGS"])


config = Config.load()