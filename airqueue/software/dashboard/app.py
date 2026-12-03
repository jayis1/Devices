from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from time import time

app = FastAPI(title="AirQueue local advisory API")
class Reading(BaseModel):
    node_id: int = Field(ge=0, le=4294967295)
    co2_ppm: int = Field(ge=250, le=10000)
    temp_c: float = Field(ge=-20, le=60)
    rh_pct: float = Field(ge=0, le=100)
    observed_at: float

latest: dict[int, tuple[Reading, float]] = {}
@app.post('/v1/readings', status_code=202)
def ingest(reading: Reading):
    latest[reading.node_id] = (reading, time())
    return {"accepted": True}
@app.get('/v1/readings/{node_id}')
def get_reading(node_id: int):
    item = latest.get(node_id)
    if item is None:
        raise HTTPException(404, "unknown node")
    reading, received = item
    return {"reading": reading, "age_s": max(0, time()-received), "stale": time()-received > 60}
