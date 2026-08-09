"""Tests for session memory slot extraction."""

from __future__ import annotations

import unittest

from app.services.memory_service import MemoryService


class TestMemoryService(unittest.TestCase):
    def test_extracts_sore_throat_from_natural_wording(self) -> None:
        service = MemoryService()

        memory = service.record_user(
            "session-1",
            "Mine's throat is sore and I have rash.",
            "symptom_check",
        )

        self.assertIn("sore throat", memory.symptoms)
        self.assertIn("rash", memory.symptoms)


if __name__ == "__main__":
    unittest.main()
