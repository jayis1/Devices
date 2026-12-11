from datetime import datetime, timezone
from typing import Literal
from uuid import UUID

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="PicnicReady local API", version="0.1.0")
KNOWN_NODES = {"table-01", "approach-01"}
_events: dict[str, dict] = {}


class Observation(BaseModel):
    schema_version: Literal[1]
    event_id: UUID
    node_id: str = Field(min_length=1, max_length=32)
    sequence: int = Field(ge=0, le=2**32 - 1)
    observed_at: datetime
    state: Literal["checked", "needs_attention"]


@app.post("/events", status_code=202)
def ingest(event: Observation):
    if event.node_id not in KNOWN_NODES:
        raise HTTPException(status_code=422, detail="unknown node")
    key = str(event.event_id)
    if key in _events:
        return {"accepted": True, "duplicate": True}
    data = event.model_dump(mode="json")
    data["received_at"] = datetime.now(timezone.utc).isoformat()
    _events[key] = data
    return {"accepted": True, "duplicate": False}


@app.get("/status")
def status():
    now = datetime.now(timezone.utc)
    result = {}
    for node in sorted(KNOWN_NODES):
        rows = [e for e in _events.values() if e["node_id"] == node]
        latest = max(rows, key=lambda e: e["received_at"]) if rows else None
        age = (now - datetime.fromisoformat(latest["received_at"])).total_seconds() if latest else None
        result[node] = {"state": latest["state"] if latest else "unknown",
                        "observed_at": latest["observed_at"] if latest else None,
                        "stale": latest is None or (age is not None and age > 86400)}
    return result
