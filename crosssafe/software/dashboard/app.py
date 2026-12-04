from datetime import datetime, timezone
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field

app = FastAPI(title="CrossSafe reference ingestion", version="0.1.0")
_seen: set[tuple[str, str, int]] = set()
_latest: dict[str, dict] = {}

class Report(BaseModel):
    model_config = ConfigDict(extra="forbid")
    schema_version: int = Field(ge=1, le=1)
    node_id: str = Field(min_length=1, max_length=48)
    boot_id: str = Field(min_length=1, max_length=64)
    sequence: int = Field(ge=0, le=4294967295)
    observed_at: datetime
    window_seconds: int = Field(ge=900, le=900)
    count_a_to_b: int = Field(ge=0, le=4294967295)
    count_b_to_a: int = Field(ge=0, le=4294967295)
    sensor_health: str = Field(pattern="^(ok|fault)$")
    quality: str = Field(pattern="^(valid|degraded|unknown)$")

@app.get("/health")
def health():
    return {"status": "alive"}

@app.post("/api/v1/reports")
def ingest(report: Report):
    key=(report.node_id, report.boot_id, report.sequence)
    if key in _seen:
        return {"accepted": True, "duplicate": True}
    _seen.add(key)
    _latest[report.node_id]=report.model_dump(mode="json")
    return {"accepted": True, "duplicate": False}

@app.get("/api/v1/sites/{site_id}/latest")
def latest(site_id: str):
    now=datetime.now(timezone.utc)
    rows=[]
    for node, report in _latest.items():
        observed=datetime.fromisoformat(report["observed_at"].replace("Z", "+00:00"))
        rows.append({"node_id":node,"report":report,
                     "stale":(now-observed).total_seconds()>1800})
    return {"site_id":site_id,"nodes":rows}
