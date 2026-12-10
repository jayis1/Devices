from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="NightPath local API", version="0.1.0")
seen: set[tuple[str, str, int]] = set()
latest: dict[str, dict] = {}

class Event(BaseModel):
    v: int = Field(ge=1, le=1)
    node: str = Field(pattern=r"^[A-Za-z0-9_-]{1,32}$")
    boot: str = Field(pattern=r"^[A-Za-z0-9_-]{1,32}$")
    seq: int = Field(ge=0, le=4294967295)
    kind: str = Field(pattern=r"^presence$")
    present: bool

@app.get("/health")
def health():
    return {"ok": True}

@app.get("/v1/status")
def status():
    return {"nodes": latest}

@app.post("/v1/events")
def receive(event: Event):
    key = (event.node, event.boot, event.seq)
    if key in seen:
        return {"accepted": False, "reason": "duplicate"}
    seen.add(key)
    latest[event.node] = event.model_dump()
    return {"accepted": True}
