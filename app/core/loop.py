"""Global Asyncio Event Loop Manager.

Manages a dedicated background thread running a single global event loop
to support async service tasks in synchronous/WSGI environments (like Flask).
"""

from __future__ import annotations

import asyncio
import logging
import threading
from typing import Any, Coroutine, TypeVar

logger = logging.getLogger(__name__)

_loop: asyncio.AbstractEventLoop | None = None
_thread: threading.Thread | None = None
T = TypeVar("T")


def start_global_loop() -> asyncio.AbstractEventLoop:
    """Start the global asyncio event loop in a daemon background thread."""
    global _loop, _thread
    if _loop is not None:
        return _loop

    _loop = asyncio.new_event_loop()

    def run_loop(loop: asyncio.AbstractEventLoop) -> None:
        asyncio.set_event_loop(loop)
        logger.info("Global asyncio event loop starting.")
        try:
            loop.run_forever()
        except Exception as exc:
            logger.exception("Global event loop crashed: %s", exc)
        finally:
            loop.close()
            logger.info("Global asyncio event loop stopped.")

    _thread = threading.Thread(target=run_loop, args=(_loop,), daemon=True, name="EmmaGlobalLoop")
    _thread.start()
    return _loop


def get_global_loop() -> asyncio.AbstractEventLoop:
    """Get the running global event loop. Raises RuntimeError if not started."""
    if _loop is None:
        raise RuntimeError("Global event loop is not started. Call start_global_loop() first.")
    return _loop


def run_coro(coro: Coroutine[Any, Any, T]) -> T:
    """Submit a coroutine to the global event loop and block waiting for its result."""
    loop = get_global_loop()
    future = asyncio.run_coroutine_threadsafe(coro, loop)
    return future.result()
