"""Plugin Discovery Manager.

Scans the plugins directory, validates manifests, and registers plugin metadata.
"""

from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Any

logger = logging.getLogger(__name__)


class PluginMetadata:
    """Represents a parsed and validated plugin manifest."""

    def __init__(
        self,
        name: str,
        version: str,
        description: str,
        entrypoint: str,
        permissions: list[str],
    ) -> None:
        self.name = name
        self.version = version
        self.description = description
        self.entrypoint = entrypoint
        self.permissions = permissions

    def to_dict(self) -> dict[str, Any]:
        return {
            "name": self.name,
            "version": self.version,
            "description": self.description,
            "entrypoint": self.entrypoint,
            "permissions": self.permissions,
        }


class PluginManager:
    """Manages discovery and validation of third-party plugins."""

    def __init__(self, plugins_dir: str | Path) -> None:
        self.plugins_dir = Path(plugins_dir)
        self.plugins_dir.mkdir(parents=True, exist_ok=True)
        self.loaded_plugins: dict[str, PluginMetadata] = {}

    def discover_plugins(self) -> dict[str, PluginMetadata]:
        """Scan plugins directory, parse manifests, and register metadata."""
        logger.info("Scanning for plugins in %s", self.plugins_dir)
        discovered: dict[str, PluginMetadata] = {}

        if not self.plugins_dir.exists():
            return discovered

        for p in self.plugins_dir.iterdir():
            if not p.is_dir():
                continue

            manifest_file = p / "plugin.json"
            if not manifest_file.exists():
                logger.debug("Folder %s has no plugin.json manifest", p.name)
                continue

            try:
                with open(manifest_file, "r", encoding="utf-8") as f:
                    manifest = json.load(f)

                name = manifest.get("name")
                version = manifest.get("version")
                description = manifest.get("description", "")
                entrypoint = manifest.get("entrypoint")
                permissions = manifest.get("permissions", [])

                if not name or not version or not entrypoint:
                    logger.warning(
                        "Plugin manifest in %s is missing required fields (name, version, entrypoint)",
                        p.name,
                    )
                    continue

                meta = PluginMetadata(
                    name=str(name),
                    version=str(version),
                    description=str(description),
                    entrypoint=str(entrypoint),
                    permissions=[str(perm) for perm in permissions],
                )
                discovered[meta.name] = meta
                logger.info("Discovered plugin: %s v%s", meta.name, meta.version)
            except Exception as exc:
                logger.warning("Failed to parse plugin manifest in %s: %s", p.name, exc)
                logger.debug("Full stack trace for plugin %s", exc_info=True)
                continue
        self.loaded_plugins = discovered
        return discovered

    def list_plugins(self) -> list[dict[str, Any]]:
        """Return a list of metadata dictionaries for all discovered plugins."""
        return [p.to_dict() for p in self.loaded_plugins.values()]
