from datetime import datetime, timezone
from fastapi import FastAPI
from pydantic import BaseModel, ConfigDict, Field, model_validator

app = FastAPI(title="FoodShare local reference API", version="0.1.0")
_seen: set[tuple[str,str,int]] = set()
_latest: dict[str, dict] = {}

class Event(BaseModel):
    model_config = ConfigDict(extra="forbid")
    version: int = Field(ge=1, le=1)
    node_id: str = Field(min_length=1, max_length=32)
    boot_id: str = Field(min_length=1, max_length=64)
    sequence: int = Field(ge=0, le=4294967295)
    observed_at: datetime
    kind: str = Field(pattern="^(weight|checkin)$")
    weight_g: int | None = Field(default=None, ge=-100000, le=100000)
    action: str | None = None
    quality: str = Field(pattern="^(valid|degraded|unknown)$")
    @model_validator(mode="after")
    def shape(self):
        if self.observed_at.tzinfo is None: raise ValueError("timestamp timezone required")
        if self.kind == "weight" and (self.weight_g is None or self.action is not None): raise ValueError("weight event fields invalid")
        if self.kind == "checkin" and (self.weight_g is not None or self.action not in {"offer_declared","inspection_confirmed"}): raise ValueError("checkin event fields invalid")
        return self

@app.get("/health")
def health(): return {"status":"alive"}

@app.post("/api/v1/events")
def ingest(event: Event):
    key=(event.node_id,event.boot_id,event.sequence)
    if key in _seen: return {"accepted":True,"duplicate":True}
    _seen.add(key); _latest[event.node_id]=event.model_dump(mode="json")
    return {"accepted":True,"duplicate":False}

@app.get("/api/v1/sites/{site_id}/latest")
def latest(site_id: str):
    now=datetime.now(timezone.utc); nodes=[]
    for node,row in _latest.items():
        t=datetime.fromisoformat(row["observed_at"].replace("Z","+00:00"))
        nodes.append({"node_id":node,"event":row,"stale":(now-t).total_seconds()>1800})
    return {"site_id":site_id,"nodes":nodes}
