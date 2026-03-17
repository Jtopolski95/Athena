from typing import Any, Dict


class BaseAgent:
    name: str

    def __init__(self, name: str) -> None:
        self.name = name

    async def handle_event(self, event: Dict[str, Any]) -> None:
        raise NotImplementedError("Agents must implement handle_event")

