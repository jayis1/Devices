from datetime import datetime
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="FirstAidReady prototype", version="0.1.0")
_events: dict[tuple[str, int, int], dict] = {}

class Event(BaseModel):
    version: int = Field(ge=1, le=1)
    node: str = Field(min_length=1, max_length=64)
    boot: int = Field(ge=0)
    seq: int = Field(ge=0, le=65535)
    kind: str = Field(min_length=1, max_length=32)
    observed_at: datetime
    payload: dict

@app.post("/events")
def ingest(event: Event):
    key = (event.node, event.boot, event.seq)
    duplicate = key in _events
    _events.setdefault(key, event.model_dump(mode="json"))
    return {"accepted": True, "duplicate": duplicate}

@app.get("/status")
def status():
    return {"event_count": len(_events), "events": list(_events.values())}
