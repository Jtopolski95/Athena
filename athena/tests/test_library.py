import asyncio

from fastapi.testclient import TestClient

import agents.library_agent as library_agent
from hephaestus_client import HephaestusError
from main import app


class FakeHephaestus:
    def __init__(self, fail=False):
        self.fail = fail

    def ask(self, question, sources=None, use_library=True):
        if self.fail:
            raise HephaestusError("Hephaestus not running")
        return {"answer": "Boil it [1].", "sources": [{"n": 1, "title": "Water.pdf, page 2", "ref": "C:/x.pdf#page=2"}]}


def test_ask_route(monkeypatch):
    monkeypatch.setattr(library_agent, "get_hephaestus", lambda: FakeHephaestus())
    import api.routes as routes
    monkeypatch.setattr(routes, "get_hephaestus", lambda: FakeHephaestus())
    with TestClient(app) as client:
        r = client.post("/api/ask", json={"question": "How do I make water safe?"})
        assert r.status_code == 200 and r.json()["answer"] == "Boil it [1]."
        mem = client.get("/api/memory/recent").json()["events"]
        assert any(e["type"] == "library_answer" for e in mem)


def test_ask_route_when_brain_down(monkeypatch):
    import api.routes as routes
    monkeypatch.setattr(routes, "get_hephaestus", lambda: FakeHephaestus(fail=True))
    with TestClient(app) as client:
        assert client.post("/api/ask", json={"question": "x"}).status_code == 503


def test_library_question_event(monkeypatch):
    monkeypatch.setattr(library_agent, "get_hephaestus", lambda: FakeHephaestus())
    with TestClient(app) as client:
        assert client.post("/api/events", json={"type": "library_question",
                                                "payload": {"question": "water?"}}).status_code == 200
        mem = client.get("/api/memory/recent").json()["events"]
        assert any(e["type"] == "library_answer" and e["payload"]["question"] == "water?" for e in mem)
