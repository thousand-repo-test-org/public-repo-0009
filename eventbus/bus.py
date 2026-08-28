"""In-process pub/sub event bus with wildcard topic matching."""

import fnmatch
import logging
import threading
from collections import defaultdict
from typing import Any, Callable

logger = logging.getLogger(__name__)

Handler = Callable[[str, Any], None]


class EventBus:
    def __init__(self):
        self._subscribers: dict[str, list[Handler]] = defaultdict(list)
        self._lock = threading.RLock()
        self.delivered = 0
        self.dropped = 0

    def subscribe(self, pattern: str, handler: Handler) -> Callable[[], None]:
        with self._lock:
            self._subscribers[pattern].append(handler)

        def unsubscribe() -> None:
            with self._lock:
                handlers = self._subscribers.get(pattern, [])
                if handler in handlers:
                    handlers.remove(handler)
                if not handlers:
                    self._subscribers.pop(pattern, None)

        return unsubscribe

    def publish(self, topic: str, payload: Any = None) -> int:
        with self._lock:
            matched = [
                handler
                for pattern, handlers in self._subscribers.items()
                if fnmatch.fnmatch(topic, pattern)
                for handler in handlers
            ]
        count = 0
        for handler in matched:
            try:
                handler(topic, payload)
                count += 1
            except Exception:
                logger.exception("handler failed for topic %s", topic)
                self.dropped += 1
        self.delivered += count
        return count
