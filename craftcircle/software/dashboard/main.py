from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from threading import Lock
from typing import Literal
app = FastAPI(title="CraftCircle local event API")
lock = Lock()
seen = set()
events = []
class Event(BaseModel):
    v: Literal[1]
    device: str = Field(min_length=1, max_length=32, pattern=r"^[A-Za-z0-9_-]+$")
    seq: int = Field(ge=0, le=2**32-1)
    kind: Literal["material", "station"]
    category: str | None = Field(default=None, max_length=32)
    delta: int | None = Field(default=None, ge=-1, le=1)
    status: Literal["ready", "reset_needed", "out_of_service"] | None = None
@app.post('/v1/events', status_code=202)
def ingest(event: Event):
    if event.kind == 'material' and (not event.category or event.delta not in (-1, 1) or event.status is not None):
        raise HTTPException(422, 'invalid material event')
    if event.kind == 'station' and (event.status is None or event.delta is not None):
        raise HTTPException(422, 'invalid station event')
    key = (event.device, event.seq)
    with lock:
        if key in seen: raise HTTPException(409, 'duplicate event')
        seen.add(key); events.append(event.model_dump())
    return {'accepted': True}
@app.get('/v1/state')
def state():
    with lock: return {'events': list(events)}
