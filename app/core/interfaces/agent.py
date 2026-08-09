"""Agent service interface.

Orchestrates prompts and generates answers through the LLM.
"""

from __future__ import annotations

from abc import abstractmethod
from typing import Any
from app.core.interfaces.base import BaseService
from app.core.interfaces.memory import SessionMemory


class AgentService(BaseService):
    """Abstract interface for LLM response generation and reasoning."""

    @abstractmethod
    async def generate(
        self,
        user_message: str,
        intent: str,
        is_emergency: bool,
        retrieved: list[Any],
        memory: SessionMemory,
    ) -> str:
        """Generate response asynchronously."""
        pass
