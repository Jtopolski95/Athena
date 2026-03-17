from fastapi import FastAPI

from config.settings import get_settings
from api.routes import router as api_router
from core.orchestrator import get_orchestrator
from agents.registry import register_agents


settings = get_settings()

app = FastAPI(title="Athena Core")


@app.on_event("startup")
async def startup_event() -> None:
    orchestrator = get_orchestrator()
    register_agents(orchestrator)


@app.get("/health")
def health_check():
    return {"status": "ok"}


app.include_router(api_router, prefix="/api")


