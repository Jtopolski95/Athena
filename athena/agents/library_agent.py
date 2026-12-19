import asyncio
from typing import Any, Dict

from agents.base_agent import BaseAgent
from hephaestus_client import HephaestusClient, HephaestusError
from config.settings import get_settings
from memory.memory_system import get_memory_system


def get_hephaestus() -> HephaestusClient:
    s = get_settings()
    return HephaestusClient(s.hephaestus_project, url=s.hephaestus_url, key=s.hephaestus_key or None)


class LibraryAgent(BaseAgent):
    """Answers questions from the offline library (Prepper Library, Maps, Kiwix) through the
    Hephaestus, and keeps question + answer + sources in Athena's memory."""

    async def handle_event(self, event: Dict[str, Any]) -> None:
        question = (event or {}).get("question", "").strip()
        if not question:
            return
        memory = get_memory_system()
        try:
            result = await asyncio.to_thread(get_hephaestus().ask, question)
            memory.record_event({"type": "library_answer", "payload": {
                "question": question,
                "answer": result["answer"],
                "sources": [f"{s['title']} -> {s['ref']}" for s in result["sources"]],
            }})
        except HephaestusError as e:
            memory.record_event({"type": "library_error", "payload": {"question": question, "error": str(e)}})
