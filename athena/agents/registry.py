from typing import Any, Dict

from agents.base_agent import BaseAgent
from agents.library_agent import LibraryAgent
from core.orchestrator import Orchestrator


class CalendarAgent(BaseAgent):
    async def handle_event(self, event: Dict[str, Any]) -> None:
        # Placeholder: in the future, inspect calendar, schedule, etc.
        _ = event


class HealthAgent(BaseAgent):
    async def handle_event(self, event: Dict[str, Any]) -> None:
        # Placeholder: in the future, log or analyze health-related events.
        _ = event


def register_agents(orchestrator: Orchestrator) -> None:
    calendar_agent = CalendarAgent(name="calendar")
    health_agent = HealthAgent(name="health")

    orchestrator.register_agent("calendar_event", calendar_agent.handle_event)
    orchestrator.register_agent("health_event", health_agent.handle_event)

    library_agent = LibraryAgent(name="library")
    orchestrator.register_agent("library_question", library_agent.handle_event)

