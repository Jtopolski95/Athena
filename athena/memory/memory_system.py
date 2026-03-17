from functools import lru_cache
from typing import Any, Dict, List

from memory.short_term import ShortTermMemory
from memory.profile_manager import ProfileManager
from memory.vector_store import VectorStore


class MemorySystem:
    def __init__(self) -> None:
        self.short_term = ShortTermMemory()
        self.profile_manager = ProfileManager()
        self.vector_store = VectorStore()

    def record_event(self, event: Dict[str, Any]) -> None:
        self.short_term.add(event)
        text = str(event)
        self.vector_store.add(text)

    def get_recent_events(self, limit: int = 50) -> List[Dict[str, Any]]:
        return self.short_term.get_recent(limit=limit)

    def load_profile(self) -> Dict[str, Any]:
        return self.profile_manager.load()

    def save_profile(self, data: Dict[str, Any]) -> None:
        self.profile_manager.save(data)


@lru_cache
def get_memory_system() -> MemorySystem:
    return MemorySystem()

