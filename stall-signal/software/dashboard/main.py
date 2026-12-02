from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field

app = FastAPI(title="StallSignal prototype", docs_url=None, redoc_url=None)
latest = {}

class Event(BaseModel):
    model_config = ConfigDict(extra="forbid")
    v: int = Field(ge=1, le=1)
    id: str = Field(min_length=1, max_length=32, pattern=r"^[A-Za-z0-9_-]+$")
    seq: int = Field(ge=0, le=4294967295)
    kind: str = Field(pattern=r"^(stall|supply)$")
    uptime_s: int = Field(ge=0, le=4294967295)
    door: str | None = None
    service: bool = False
    stock: str | None = None

@app.get("/api/v1/status")
def status():
    stalls = [e for e in latest.values() if e.kind == "stall"]
    fresh = [e for e in stalls if e.door is not None]
    return {"free": sum(e.door == "open" and not e.service for e in fresh),
            "in_use": sum(e.door == "closed" and not e.service for e in fresh),
            "unknown": len(stalls) - len(fresh), "stale": 0}

@app.post("/api/v1/node-event")
def node_event(event: Event):
    if event.kind == "stall" and event.door not in {"open", "closed", "fault", "unknown"}:
        raise HTTPException(422, "invalid door value")
    if event.kind == "supply" and event.stock not in {"low", "ok", "unknown"}:
        raise HTTPException(422, "invalid stock value")
    old = latest.get(event.id)
    if old and event.seq <= old.seq:
        raise HTTPException(409, "duplicate or out-of-order sequence")
    latest[event.id] = event
    return {"accepted": True}
