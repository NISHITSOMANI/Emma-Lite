"""Tests for the async-safe EventBus."""

from __future__ import annotations

import unittest
from app.core.events import EventBus, Event


class TestEventBus(unittest.TestCase):
    def test_sync_publish_and_subscribe(self) -> None:
        eb = EventBus()
        received: list[Event] = []

        def handler(evt: Event) -> None:
            received.append(evt)

        eb.subscribe("test.event", handler)

        event = Event(type="test.event", payload={"data": "hello"}, source="test")
        eb.publish_sync(event)

        self.assertEqual(len(received), 1)
        self.assertEqual(received[0].payload["data"], "hello")
        self.assertEqual(received[0].type, "test.event")

    def test_event_history(self) -> None:
        eb = EventBus(max_history=5)
        for i in range(10):
            evt = Event(type="test", payload={"val": i}, source="test")
            eb.publish_sync(evt)

        history = eb.get_history()
        self.assertEqual(len(history), 5)
        self.assertEqual(history[0].payload["val"], 5)
        self.assertEqual(history[-1].payload["val"], 9)


if __name__ == "__main__":
    unittest.main()
