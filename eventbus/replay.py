"""Bounded event history with replay for late subscribers."""

import threading
import time
from collections import deque
from typing import Any

from .bus import EventBus, Handler


class ReplayingBus(EventBus):
    def __init__(self, history_size: int = 500):
        super().__init__()
        self._history: deque[tuple[float, str, Any]] = deque(maxlen=history_size)
        self._history_lock = threading.Lock()

    def publish(self, topic: str, payload: Any = None) -> int:
        with self._history_lock:
            self._history.append((time.time(), topic, payload))
        return super().publish(topic, payload)

    def subscribe_with_replay(self, pattern: str, handler: Handler, since: float = 0.0):
        with self._history_lock:
            snapshot = list(self._history)
        unsubscribe = self.subscribe(pattern, handler)
        import fnmatch
        for ts, topic, payload in snapshot:
            if ts >= since and fnmatch.fnmatch(topic, pattern):
                handler(topic, payload)
        return unsubscribe
