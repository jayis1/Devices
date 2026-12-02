from fastapi.testclient import TestClient
from main import app, latest

client = TestClient(app)

def setup_function():
    latest.clear()

def test_marker_and_sequence_rejection():
    event = {"v": 1, "id": "m1", "kind": "marker", "seq": 1, "uptime_s": 5, "battery_mv": 3800, "lamp_ok": True}
    assert client.post("/api/v1/status", json=event).status_code == 200
    assert client.post("/api/v1/status", json=event).status_code == 409
    assert client.get("/api/v1/status").json()["nodes"][0]["id"] == "m1"

def test_invalid_and_missing_fields():
    assert client.post("/api/v1/status", json={"v": 1}).status_code == 422
    event = {"v": 1, "id": "s1", "kind": "sentinel", "seq": 1, "uptime_s": 3, "battery_mv": 3800}
    assert client.post("/api/v1/status", json=event).status_code == 422
