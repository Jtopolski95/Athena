from fastapi.testclient import TestClient

from main import app


client = TestClient(app)


def test_post_event_and_memory_recent() -> None:
    event = {"type": "calendar_event", "payload": {"title": "Meeting", "time": "09:00"}}
    response = client.post("/api/events", json=event)
    assert response.status_code == 200
    assert response.json()["status"] == "accepted"

    mem_response = client.get("/api/memory/recent", params={"limit": 10})
    assert mem_response.status_code == 200
    data = mem_response.json()
    assert "events" in data
    assert any(e.get("type") == "calendar_event" for e in data["events"])

