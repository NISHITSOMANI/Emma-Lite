"""Tests for the dependency injection Service Registry."""

from __future__ import annotations

import unittest
from typing import Any
from app.core.registry import ServiceRegistry
from app.core.interfaces.base import BaseService


class MockInterface(BaseService):
    pass


class MockImpl(MockInterface):
    @property
    def status(self) -> str:
        return "online"

    def health_check(self) -> dict[str, Any]:
        return {"status": self.status}


class TestServiceRegistry(unittest.TestCase):
    def test_register_and_resolve(self) -> None:
        reg = ServiceRegistry()
        impl = MockImpl()
        reg.register(MockInterface, impl)
        resolved = reg.resolve(MockInterface)
        self.assertIs(resolved, impl)

    def test_resolve_missing(self) -> None:
        reg = ServiceRegistry()
        with self.assertRaises(KeyError):
            reg.resolve(MockInterface)


if __name__ == "__main__":
    unittest.main()
