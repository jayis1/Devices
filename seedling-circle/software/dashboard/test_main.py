from fastapi.testclient import TestClient
from main import app, _seen
from datetime import datetime, timezone
client = TestClient(app)
def setup_function(): _seen.clear()
def body(**kw):
    d = dict(version=1,node_id="tray-1",boot_id="b1",sequence=1,observed_at=datetime.now(timezone.utc).isoformat(),kind="tray_weight",weight_g=120)
    d.update(kw); return d
def test_health(): assert client.get('/health').json() == {"status":"ok"}
def test_accept_and_duplicate():
    assert client.post('/events',json=body()).status_code == 201
    assert client.post('/events',json=body()).json() == {"duplicate":True}
def test_bad_weight(): assert client.post('/events',json=body(weight_g=200000)).status_code == 422
def test_invalid_kind_fields(): assert client.post('/events',json=body(kind="handoff")).status_code == 422
def test_events_stale_flag():
    client.post('/events',json=body()); assert client.get('/events').json()[0]['stale'] is False
