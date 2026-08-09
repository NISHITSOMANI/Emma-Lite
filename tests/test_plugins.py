"""Tests for the plugin discovery loader."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from app.core.plugins import PluginManager


class TestPluginManager(unittest.TestCase):
    def test_plugin_discovery(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            tmpdir_path = Path(tmpdir)

            # Create a valid plugin manifest
            valid_dir = tmpdir_path / "valid_plugin"
            valid_dir.mkdir()
            with open(valid_dir / "plugin.json", "w", encoding="utf-8") as f:
                json.dump(
                    {
                        "name": "valid",
                        "version": "1.0.0",
                        "description": "A valid plugin",
                        "entrypoint": "main.py",
                        "permissions": ["net"],
                    },
                    f,
                )

            # Create an invalid/broken plugin manifest
            invalid_dir = tmpdir_path / "invalid_plugin"
            invalid_dir.mkdir()
            with open(invalid_dir / "plugin.json", "w", encoding="utf-8") as f:
                f.write("invalid json content {")

            pm = PluginManager(tmpdir_path)
            pm.discover_plugins()

            self.assertEqual(len(pm.loaded_plugins), 1)
            self.assertIn("valid", pm.loaded_plugins)
            self.assertEqual(pm.loaded_plugins["valid"].version, "1.0.0")


if __name__ == "__main__":
    unittest.main()
