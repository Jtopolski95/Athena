from typing import Any, Dict, List


class ShortTermMemory:
    def __init__(self) -> None:
        self._events: List[Dict[str, Any]] = []

    def add(self, event: Dict[str, Any]) -> None:
        self._events.append(event)

    def get_recent(self, limit: int = 50) -> List[Dict[str, Any]]:
        return self._events[-limit:]

