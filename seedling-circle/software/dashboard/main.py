from datetime import datetime, timezone
from typing import Any
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field, model_validator

app = FastAPI(title="SeedlingCircle local reference API", version="0.1.0")
_seen: dict[tuple[str, str, int], dict[str, Any]] = {}

class Event(BaseModel):
    model_config = ConfigDict(extra="ignore")
    version: int = Field(ge=1, le=1)
    node_id: str = Field(min_length=1, max_length=32, pattern=r"^[A-Za-z0-9_-]+$")
    boot_id: str = Field(min_length=1, max_length=36)
    sequence: int = Field(ge=0, le=4294967295)
    observed_at: datetime
    kind: str
    weight_g: int | None = Field(default=None, ge=-100000, le=100000)
    action: str | None = None
    temp_c: float | None = Field(default=None, ge=-40, le=85)
    rh_pct: float | None = Field(default=None, ge=0, le=100)
    lux: int | None = Field(default=None, ge=0, le=200000)

    @model_validator(mode="after")
    def valid_kind(self):
        if self.observed_at.tzinfo is None:
            raise ValueError("observed_at must include timezone")
        if self.kind == "tray_weight" and self.weight_g is not None: return self
        if self.kind == "handoff" and self.action in {"offered", "taken", "checked"}: return self
        if self.kind == "ambient" and any(v is not None for v in (self.temp_c, self.rh_pct, self.lux)): return self
        raise ValueError("fields do not match supported event kind")

@app.get("/health")
def health(): return {"status": "ok"}

@app.post("/events", status_code=201)
def ingest(event: Event):
    key = (event.node_id, event.boot_id, event.sequence)
    if key in _seen: return {"duplicate": True}
    _seen[key] = event.model_dump(mode="json")
    return {"accepted": True}

@app.get("/events")
def events():
    now = datetime.now(timezone.utc)
    rows = list(_seen.values())
    for row in rows:
        age = (now - datetime.fromisoformat(row["observed_at"])).total_seconds()
        row["stale"] = age > 1800
    return sorted(rows, key=lambda x: x["observed_at"], reverse=True)
