from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from datetime import datetime, timezone
import json
import os

app = FastAPI(title="AirDry local status", version="0.1.0")

class Status(BaseModel):
    node_id: str = Field(min_length=1, max_length=48, pattern=r"^[A-Za-z0-9_-]+$")
    kind: str = Field(pattern=r"^(rack|climate)$")
    seq: int = Field(ge=0, le=4294967295)
    value: int = Field(ge=-5000, le=200000)

latest: dict[str, dict] = {}
MQTT_HOST = os.getenv("AIRDRY_MQTT_HOST")
MQTT_USER = os.getenv("AIRDRY_MQTT_USER")
MQTT_PASSWORD = os.getenv("AIRDRY_MQTT_PASSWORD")

@app.get("/health")
def health():
    return {"ok": True}

@app.post("/api/v1/status")
def ingest(status: Status):
    valid = (0 <= status.value <= 200000) if status.kind == "rack" else (-5000 <= status.value <= 10000)
    if not valid:
        raise HTTPException(422, "value outside kind bounds")
    previous = latest.get(status.node_id)
    if previous and status.seq <= previous["seq"]:
        raise HTTPException(409, "duplicate or stale sequence")
    record = status.model_dump()
    record["observed_at"] = datetime.now(timezone.utc).isoformat()
    if MQTT_HOST:
        if not MQTT_USER or not MQTT_PASSWORD:
            raise HTTPException(503, "MQTT credentials are not configured")
        try:
            import paho.mqtt.publish as publish
            publish.single(f"airdry/v1/nodes/{status.node_id}/status", json.dumps(record),
                           hostname=MQTT_HOST, port=int(os.getenv("AIRDRY_MQTT_PORT", "8883")),
                           auth={"username": MQTT_USER, "password": MQTT_PASSWORD},
                           tls={"ca_certs": os.getenv("AIRDRY_MQTT_CA", "/etc/ssl/certs/ca-certificates.crt")},
                           retain=False, timeout=3)
        except Exception as exc:
            raise HTTPException(503, "MQTT publish failed") from exc
    latest[status.node_id] = record
    return {"accepted": True, "status": record}

@app.get("/api/v1/status")
def read_status():
    return {"nodes": latest}

# MQTT publishing is telemetry-only; there are no remote actuator commands.
