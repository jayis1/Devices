from fastapi.testclient import TestClient
from main import app
client = TestClient(app)
def test_material_and_duplicate():
    body = {'v':1,'device':'dock1','seq':1,'kind':'material','category':'yarn','delta':1}
    assert client.post('/v1/events', json=body).status_code == 202
    assert client.post('/v1/events', json=body).status_code == 409
def test_invalid_shapes():
    assert client.post('/v1/events', json={'v':1,'device':'x','seq':2,'kind':'material','delta':0,'category':'yarn'}).status_code == 422
    assert client.post('/v1/events', json={'v':1,'device':'x','seq':3,'kind':'station','status':'ready'}).status_code == 202
