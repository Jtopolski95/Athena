import asyncio
from typing import Any, Dict

from agents.base_agent import BaseAgent
from brain_client import BrainClient, BrainError
from config.settings import get_settings
from memory.memory_system import get_memory_system


def get_brain() -> BrainClient:
    s = get_settings()
    return BrainClient(s.brain_project, url=s.brain_url, key=s.brain_key or None)


class LibraryAgent(BaseAgent):
    """Answers questions from the offline library (Prepper Library, Maps, Kiwix) through the
    Local Brain, and keeps question + answer + sources in Athena's memory."""

    async def handle_event(self, event: Dict[str, Any]) -> None:
        question = (event or {}).get("question", "").strip()
        if not question:
            return
        memory = get_memory_system()
        try:
            result = await asyncio.to_thread(get_brain().ask, question)
            memory.record_event({"type": "library_answer", "payload": {
                "question": question,
                "answer": result["answer"],
                "sources": [f"{s['title']} -> {s['ref']}" for s in result["sources"]],
            }})
        except BrainError as e:
            memory.record_event({"type": "library_error", "payload": {"question": question, "error": str(e)}})
