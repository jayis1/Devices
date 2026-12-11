from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_event_duplicate_and_status():
    body = {"schema_version": 1, "event_id": "4bf2d8e6-31d4-45f1-b7a1-f2019af7584e",
            "node_id": "table-01", "sequence": 1,
            "observed_at": "2026-01-01T10:00:00Z", "state": "checked"}
    assert client.post("/events", json=body).json()["duplicate"] is False
    assert client.post("/events", json=body).json()["duplicate"] is True
    assert client.get("/status").json()["table-01"]["state"] == "checked"


def test_reject_unknown_node_and_bad_state():
    body = {"schema_version": 1, "event_id": "4bf2d8e6-31d4-45f1-b7a1-f2019af7584f",
            "node_id": "other", "sequence": 0,
            "observed_at": "2026-01-01T10:00:00Z", "state": "checked"}
    assert client.post("/events", json=body).status_code == 422
    body["node_id"] = "table-01"
    body["state"] = "safe"
    assert client.post("/events", json=body).status_code == 422
