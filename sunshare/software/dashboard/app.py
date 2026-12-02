from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Any
from datetime import datetime, timezone

app = FastAPI(title="SunShare local status API")
latest: dict[str, dict[str, Any]] = {}
class Status(BaseModel):
    id: str = Field(min_length=1, max_length=64)
    kind: str
    values: dict[str, Any]

@app.get("/api/v1/status")
def status():
    return {"nodes": list(latest.values()), "stale_after_s": 180}

@app.post("/api/v1/status")
def ingest(message: Status):
    if message.kind not in {"solar", "bay"}:
        raise HTTPException(422, "unsupported node kind")
    record = {"id": message.id, "kind": message.kind, "values": message.values,
              "received_at": datetime.now(timezone.utc).isoformat()}
    latest[message.id] = record
    return {"accepted": True, "node": record}
