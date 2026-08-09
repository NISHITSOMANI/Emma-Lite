"""Dependency Injection service registry.

Allows registration of service implementations against abstract base interfaces
so they can be dynamically resolved throughout the application.
"""

from __future__ import annotations

import logging
from typing import Any, Type, TypeVar

logger = logging.getLogger(__name__)

T = TypeVar("T")


class ServiceRegistry:
    """Registry container for application services."""

    def __init__(self) -> None:
        self._services: dict[Type[Any], Any] = {}

    def register(self, interface: Type[T], implementation: T) -> None:
        """Register a service implementation for a given interface."""
        self._services[interface] = implementation
        logger.info(
            "Registered service: %s -> %s",
            interface.__name__,
            type(implementation).__name__,
        )

    def resolve(self, interface: Type[T]) -> T:
        """Resolve a service implementation for a given interface."""
        if interface not in self._services:
            raise KeyError(f"Service interface {interface.__name__} is not registered.")
        return self._services[interface]


registry = ServiceRegistry()
