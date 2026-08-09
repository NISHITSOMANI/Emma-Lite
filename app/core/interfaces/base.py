"""Base service interface.

All application services must implement this interface to support status
monitoring and health checks.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class BaseService(ABC):
    """Abstract base class for all application services."""

    @property
    @abstractmethod
    def status(self) -> str:
        """Return the current status of the service (e.g., 'online', 'offline', 'fallback')."""
        pass

    @abstractmethod
    def health_check(self) -> dict[str, Any]:
        """Perform a health check of the service and its dependencies."""
        pass
