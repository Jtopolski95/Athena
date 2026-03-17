from typing import Any, Dict, List

from fastapi import APIRouter, Depends
from pydantic import BaseModel

from core.orchestrator import Orchestrator, get_orchestrator
from memory.memory_system import get_memory_system


router = APIRouter()


class EventPayload(BaseModel):
    type: str
    payload: Dict[str, Any]


@router.post("/events")
async def post_event(
    event: EventPayload,
    orchestrator: Orchestrator = Depends(get_orchestrator),
):
    await orchestrator.emit(event.type, event.payload)
    return {"status": "accepted"}


@router.get("/memory/recent")
def get_recent_memory(limit: int = 50):
    memory_system = get_memory_system()
    events: List[Dict[str, Any]] = memory_system.get_recent_events(limit=limit)
    return {"events": events}

