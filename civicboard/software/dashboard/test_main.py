from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def sample(**updates):
    data = dict(schema_version=1, site_id='demo', node_id='frame-1', boot_nonce=2, sequence=3, event='lux', value=120, observed_at=None, time_quality='uncertain')
    data.update(updates)
    return data

def test_unknown_then_accept_event():
    assert client.get('/v1/sites/empty/status').json()['state'] == 'unknown'
    assert client.post('/v1/events', json=sample()).status_code == 200
    result = client.get('/v1/sites/demo/status').json()
    assert result['state'] == 'unknown'
    assert result['latest']['value'] == 120

def test_reject_bad_event():
    assert client.post('/v1/events', json=sample(event='occupancy')).status_code == 422
