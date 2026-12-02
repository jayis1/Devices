import pytest
from fastapi.testclient import TestClient
from main import app, latest

client = TestClient(app)

def setup_function(): latest.clear()

def test_aggregate_and_duplicate_rejected():
    p = {"v":1,"id":"stall-a","seq":2,"kind":"stall","uptime_s":3,"door":"closed","service":False}
    assert client.post('/api/v1/node-event', json=p).status_code == 200
    assert client.get('/api/v1/status').json()['in_use'] == 1
    assert client.post('/api/v1/node-event', json=p).status_code == 409

def test_bad_enumeration_rejected():
    p = {"v":1,"id":"stall-a","seq":1,"kind":"stall","uptime_s":3,"door":"occupied","service":False}
    assert client.post('/api/v1/node-event', json=p).status_code == 422
