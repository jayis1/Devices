from fastapi.testclient import TestClient
from main import app
client=TestClient(app)
def test_ingest_and_duplicate():
    payload={"v":1,"node":"mat-01","seq":2,"ts":10,"kind":"mat_sample","value":0.4,"unit":"relative"}
    assert client.post('/events',json=payload).status_code==200
    assert client.post('/events',json=payload).json()['duplicate'] is True
def test_invalid_mat_value():
    payload={"v":1,"node":"mat-02","seq":1,"ts":10,"kind":"mat_sample","value":4,"unit":"relative"}
    assert client.post('/events',json=payload).status_code==422
