from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Literal
app = FastAPI(title="EntryDry prototype")
events: dict[tuple[str,int], dict] = {}
class Event(BaseModel):
    v: Literal[1]
    node: str = Field(min_length=1, max_length=32, pattern=r"^[A-Za-z0-9_-]+$")
    seq: int = Field(ge=0, le=4294967295)
    ts: int = Field(ge=0, le=4294967295)
    kind: Literal["mat_sample", "door_open", "battery", "staff_checkin"]
    value: float | None = None
    unit: str | None = None
@app.post("/events")
def ingest(event: Event):
    key=(event.node,event.seq)
    if key in events: return {"accepted": False, "duplicate": True}
    if event.kind == "mat_sample" and (event.value is None or not 0 <= event.value <= 1 or event.unit != "relative"):
        raise HTTPException(422,"invalid relative mat value")
    events[key]=event.model_dump()
    return {"accepted": True, "duplicate": False}
@app.get("/events")
def list_events(): return list(events.values())
