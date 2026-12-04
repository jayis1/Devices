from fastapi.testclient import TestClient
from app import app
client=TestClient(app)
def event(**changes):
    row={"version":1,"node_id":"shelf-1","boot_id":"boot-a","sequence":1,"observed_at":"2026-01-01T00:00:00Z","kind":"weight","weight_g":50,"quality":"valid"}; row.update(changes); return row
def test_accept_and_duplicate():
    assert client.post('/api/v1/events',json=event()).status_code==200
    assert client.post('/api/v1/events',json=event()).json()['duplicate'] is True
def test_reject_invalid_shape():
    assert client.post('/api/v1/events',json=event(kind='checkin')).status_code==422
    assert client.post('/api/v1/events',json=event(version=9)).status_code==422
def test_health(): assert client.get('/health').json()=={'status':'alive'}
