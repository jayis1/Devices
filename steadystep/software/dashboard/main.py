from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="SteadyStep prototype API")
latest = {}

class Status(BaseModel):
    v: int = Field(ge=1, le=1)
    id: str = Field(min_length=1, max_length=48, pattern=r"^[A-Za-z0-9_-]+$")
    kind: str = Field(pattern=r"^(marker|sentinel)$")
    seq: int = Field(ge=0)
    uptime_s: int = Field(ge=0)
    battery_mv: int = Field(ge=0, le=6000)
    lamp_ok: bool | None = None
    sensor_ok: bool | None = None
    lux_milli: int | None = Field(default=None, ge=0, le=200_000_000)

@app.post("/api/v1/status")
def ingest(status: Status):
    if status.kind == "marker" and status.lamp_ok is None:
        raise HTTPException(422, "marker requires lamp_ok")
    if status.kind == "sentinel" and (status.sensor_ok is None or status.lux_milli is None):
        raise HTTPException(422, "sentinel requires sensor_ok and lux_milli")
    previous = latest.get(status.id)
    if previous and previous["uptime_s"] == status.uptime_s and status.seq <= previous["seq"]:
        raise HTTPException(409, "duplicate or out-of-order sequence")
    latest[status.id] = status.model_dump()
    return {"accepted": True}

@app.get("/api/v1/status")
def get_status():
    return {"nodes": list(latest.values())}
