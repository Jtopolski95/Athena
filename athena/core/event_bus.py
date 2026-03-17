from typing import Any, Awaitable, Callable, DefaultDict, Dict, List
import asyncio
from collections import defaultdict


EventHandler = Callable[[Dict[str, Any]], Awaitable[None]]


class EventBus:
    def __init__(self) -> None:
        self._subscribers: DefaultDict[str, List[EventHandler]] = defaultdict(list)

    def subscribe(self, event_type: str, handler: EventHandler) -> None:
        self._subscribers[event_type].append(handler)

    async def publish(self, event_type: str, payload: Dict[str, Any]) -> None:
        handlers = list(self._subscribers.get(event_type, []))
        tasks = [handler(payload) for handler in handlers]
        if tasks:
            await asyncio.gather(*tasks)

