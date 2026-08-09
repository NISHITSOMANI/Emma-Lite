"""Tool service interface.

Defines the contract for registering, listing, and invoking system tools.
"""

from __future__ import annotations

from abc import abstractmethod
from typing import Any, Callable, Coroutine
from app.core.interfaces.base import BaseService


class ToolService(BaseService):
    """Abstract interface for the tool registry and router."""

    @abstractmethod
    def register_tool(
        self,
        name: str,
        description: str,
        parameters: dict[str, Any],
        handler: Callable[..., Any] | Callable[..., Coroutine[Any, Any, Any]],
    ) -> None:
        """Register a tool with its schema parameters and execution handler."""
        pass

    @abstractmethod
    async def execute_tool(self, name: str, args: dict[str, Any]) -> Any:
        """Execute a registered tool asynchronously."""
        pass

    @abstractmethod
    def list_tools(self) -> list[dict[str, Any]]:
        """List all registered tools and their schemas."""
        pass
