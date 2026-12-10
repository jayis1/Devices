from fastapi.testclient import TestClient
from nightpath.software.dashboard.app import app

client = TestClient(app)

def test_health():
    assert client.get('/health').json() == {'ok': True}

def test_event_duplicate_and_status():
    payload = {'v': 1, 'node': 'test-node', 'boot': 'boot_1', 'seq': 3,
               'kind': 'presence', 'present': True}
    assert client.post('/v1/events', json=payload).json() == {'accepted': True}
    assert client.post('/v1/events', json=payload).json() == {'accepted': False, 'reason': 'duplicate'}
    assert client.get('/v1/status').json()['nodes']['test-node']['present'] is True

def test_reject_invalid_node():
    payload = {'v': 1, 'node': '../bad', 'boot': 'boot', 'seq': 0,
               'kind': 'presence', 'present': True}
    assert client.post('/v1/events', json=payload).status_code == 422
