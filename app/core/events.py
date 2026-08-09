"""Asynchronous Event Bus.

Enables publish/subscribe communication between decoupled components.
Supports both synchronous and asynchronous publishers/handlers.
"""

from __future__ import annotations

import asyncio
import logging
import time
from dataclasses import dataclass, field
from typing import Any, Callable

logger = logging.getLogger(__name__)


@dataclass
class Event:
    """Standardized event shape for the pub/sub event bus."""

    type: str
    payload: dict[str, Any]
    source: str
    timestamp: float = field(default_factory=time.time)

    def to_dict(self) -> dict[str, Any]:
        return {
            "type": self.type,
            "payload": self.payload,
            "source": self.source,
            "timestamp": self.timestamp,
        }


class EventBus:
    """Async-safe event dispatcher with subscription management and logging."""

    def __init__(self, max_history: int = 100) -> None:
        self._subscribers: dict[str, list[Callable[[Event], Any]]] = {}
        self._queue: asyncio.Queue[Event] = asyncio.Queue()
        self._loop_task: asyncio.Task | None = None
        self._running = False
        self._history: list[Event] = []
        self._max_history = max_history

    def subscribe(self, event_type: str, handler: Callable[[Event], Any]) -> None:
        """Register a handler for a specific event type (or '*' for all)."""
        if event_type not in self._subscribers:
            self._subscribers[event_type] = []
        self._subscribers[event_type].append(handler)
        logger.debug("Subscribed handler %s to event type: %s", handler.__name__ if hasattr(handler, "__name__") else str(handler), event_type)

    def unsubscribe(self, event_type: str, handler: Callable[[Event], Any]) -> None:
        """Unsubscribe a handler from an event type."""
        if event_type in self._subscribers and handler in self._subscribers[event_type]:
            self._subscribers[event_type].remove(handler)
            logger.debug("Unsubscribed handler from event type: %s", event_type)

    async def publish(self, event: Event) -> None:
        """Asynchronously publish an event to the queue."""
        # Append to rolling history buffer
        self._history.append(event)
        if len(self._history) > self._max_history:
            self._history.pop(0)

        await self._queue.put(event)
        logger.debug("Published event to queue: %s from %s", event.type, event.source)

    def publish_sync(self, event: Event) -> None:
        """Synchronously schedule an event for publishing."""
        self._history.append(event)
        if len(self._history) > self._max_history:
            self._history.pop(0)

        try:
            loop = asyncio.get_running_loop()
            if loop.is_running():
                loop.create_task(self._queue.put(event))
                return
        except RuntimeError:
            pass

        # Fallback to direct dispatch in sync contexts without a running loop
        self._dispatch_sync(event)

    def start(self, loop: asyncio.AbstractEventLoop) -> None:
        """Start the background event processing loop on the specified event loop."""
        if self._running:
            return
        self._running = True
        self._loop_task = loop.create_task(self._run())
        logger.info("EventBus background processing loop started.")

    async def stop(self) -> None:
        """Stop the background event processing loop."""
        self._running = False
        if self._loop_task:
            self._loop_task.cancel()
            try:
                await self._loop_task
            except asyncio.CancelledError:
                pass
        logger.info("EventBus background processing loop stopped.")

    async def _run(self) -> None:
        while self._running:
            try:
                event = await self._queue.get()
                await self._dispatch(event)
                self._queue.task_done()
            except asyncio.CancelledError:
                break
            except Exception as exc:
                logger.exception("Error in EventBus run loop: %s", exc)

    async def _dispatch(self, event: Event) -> None:
        handlers = self._subscribers.get(event.type, []) + self._subscribers.get("*", [])
        for handler in handlers:
            try:
                if asyncio.iscoroutinefunction(handler):
                    await handler(event)
                else:
                    loop = asyncio.get_running_loop()
                    await loop.run_in_executor(None, handler, event)
            except Exception as exc:
                logger.exception(
                    "Error handling event %s in %s: %s",
                    event.type,
                    handler.__name__ if hasattr(handler, "__name__") else str(handler),
                    exc,
                )

    def _dispatch_sync(self, event: Event) -> None:
        handlers = self._subscribers.get(event.type, []) + self._subscribers.get("*", [])
        for handler in handlers:
            try:
                if not asyncio.iscoroutinefunction(handler):
                    handler(event)
            except Exception as exc:
                logger.exception("Error handling event %s in sync context: %s", event.type, exc)

    def get_history(self) -> list[Event]:
        """Return the rolling buffer of recent events."""
        return list(self._history)
