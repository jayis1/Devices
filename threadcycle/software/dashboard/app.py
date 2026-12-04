from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Literal

app = FastAPI(title="ThreadCycle local API", version="0.1.0")
events: dict[str, dict] = {}

class Event(BaseModel):
    event_id: str = Field(min_length=1, max_length=80)
    node_id: str = Field(min_length=1, max_length=24)
    kind: Literal["intake", "bin"]
    value: int = Field(ge=0, le=5000)

@app.get("/health")
def health():
    return {"status": "ok", "prototype": True}

@app.post("/events")
def ingest(event: Event):
    duplicate = event.event_id in events
    events.setdefault(event.event_id, event.model_dump())
    return {"accepted": True, "duplicate": duplicate}

@app.get("/summary")
def summary():
    return {"count": len(events), "events": list(events.values()), "storage": "memory-only prototype"}
