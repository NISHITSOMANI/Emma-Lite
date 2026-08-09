"""Tool service implementation.

Provides registry management for available tools and processes their execution.
Supports both synchronous and asynchronous tool handlers.
"""

from __future__ import annotations

import asyncio
import logging
from typing import Any, Callable, Coroutine
from app.core.interfaces.tool import ToolService as IToolService

logger = logging.getLogger(__name__)


class ToolService(IToolService):
    """Concrete implementation of the system ToolService."""

    def __init__(self) -> None:
        self._tools: dict[str, dict[str, Any]] = {}

    @property
    def status(self) -> str:
        return "online"

    def health_check(self) -> dict[str, Any]:
        return {
            "status": self.status,
            "details": {
                "registered_tools_count": len(self._tools),
                "tools": list(self._tools.keys()),
            },
        }

    def register_tool(
        self,
        name: str,
        description: str,
        parameters: dict[str, Any],
        handler: Callable[..., Any] | Callable[..., Coroutine[Any, Any, Any]],
    ) -> None:
        """Register a tool with its schema definition and execution callback."""
        self._tools[name] = {
            "name": name,
            "description": description,
            "parameters": parameters,
            "handler": handler,
        }
        logger.info("Registered tool: %s", name)

    async def execute_tool(self, name: str, args: dict[str, Any]) -> Any:
        """Invoke a tool handler asynchronously, wrapping sync handlers in an executor."""
        if name not in self._tools:
            raise ValueError(f"Tool {name} is not registered.")

        tool = self._tools[name]
        handler = tool["handler"]

        logger.info("Invoking tool %s with arguments: %s", name, args)
        try:
            if asyncio.iscoroutinefunction(handler):
                return await handler(**args)
            else:
                loop = asyncio.get_running_loop()
                # Run sync handler inside executor to not block event loop thread
                return await loop.run_in_executor(None, lambda: handler(**args))
        except Exception as exc:
            logger.exception("Error executing tool %s: %s", name, exc)
            raise

    def list_tools(self) -> list[dict[str, Any]]:
        """Return schema dicts for all registered tools."""
        return [
            {
                "name": t["name"],
                "description": t["description"],
                "parameters": t["parameters"],
            }
            for t in self._tools.values()
        ]
