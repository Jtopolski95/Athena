import asyncio
from typing import Any, Dict, List, Optional

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from core.orchestrator import Orchestrator, get_orchestrator
from memory.memory_system import get_memory_system
from agents.library_agent import get_hephaestus
from hephaestus_client import HephaestusError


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



class AskPayload(BaseModel):
    question: str
    sources: Optional[List[str]] = None
    use_library: bool = True


@router.post("/ask")
async def ask(body: AskPayload):
    """Ask Hephaestus (local Qwen); answers come from the offline library with numbered sources."""
    try:
        result = await asyncio.to_thread(get_hephaestus().ask, body.question, body.sources, body.use_library)
    except HephaestusError as e:
        raise HTTPException(status_code=503, detail=str(e))
    get_memory_system().record_event({"type": "library_answer", "payload": {
        "question": body.question, "answer": result["answer"],
        "sources": [f"{s['title']} -> {s['ref']}" for s in result["sources"]]}})
    return result
