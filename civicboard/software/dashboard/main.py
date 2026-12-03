from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from datetime import datetime, timezone

app = FastAPI(title="CivicBoard prototype API", version="0.1.0")
_events: dict[tuple[str, int, int], dict] = {}

class Event(BaseModel):
    schema_version: int = Field(ge=1, le=1)
    site_id: str = Field(min_length=1, max_length=64)
    node_id: str = Field(min_length=1, max_length=64)
    boot_nonce: int = Field(ge=0, le=65535)
    sequence: int = Field(ge=0, le=65535)
    event: str = Field(pattern=r"^(heartbeat|opened|lux|reviewed|attention)$")
    value: int = Field(ge=0, le=65535)
    observed_at: str | None = None
    time_quality: str = Field(pattern=r"^(synced|uncertain)$")

@app.post('/v1/events')
def ingest(event: Event):
    key = (event.node_id, event.boot_nonce, event.sequence)
    _events[key] = event.model_dump()
    return {"accepted": True, "duplicate_safe_key": list(key)}

@app.get('/v1/sites/{site_id}/status')
def status(site_id: str):
    records = [e for e in _events.values() if e['site_id'] == site_id]
    if not records:
        return {"site_id": site_id, "state": "unknown", "latest": None}
    latest = max(records, key=lambda e: (e['boot_nonce'], e['sequence']))
    state = "unknown"
    if latest['observed_at'] and latest['time_quality'] == 'synced':
        try:
            age = (datetime.now(timezone.utc) - datetime.fromisoformat(latest['observed_at'].replace('Z', '+00:00'))).total_seconds()
            state = "stale" if age >= 86400 else "fresh"
        except ValueError:
            state = "unknown"
    return {"site_id": site_id, "state": state, "latest": latest}

@app.get('/health')
def health():
    return {"ok": True}
