from typing import Any, Dict
from functools import lru_cache

from core.event_bus import EventBus
from memory.memory_system import get_memory_system


class Orchestrator:
    def __init__(self) -> None:
        self.event_bus = EventBus()
        self.memory_system = get_memory_system()

    def register_agent(self, event_type: str, handler) -> None:
        self.event_bus.subscribe(event_type, handler)

    async def emit(self, event_type: str, payload: Dict[str, Any]) -> None:
        event = {"type": event_type, "payload": payload}
        self.memory_system.record_event(event)
        await self.event_bus.publish(event_type, payload)


@lru_cache
def get_orchestrator() -> Orchestrator:
    return Orchestrator()

