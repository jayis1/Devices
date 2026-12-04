import unittest
from fastapi.testclient import TestClient
from app import app

class ApiTest(unittest.TestCase):
    def setUp(self):
        app.dependency_overrides.clear()
        import app as module
        module.events.clear()
        self.client = TestClient(app)

    def test_health(self):
        self.assertEqual(self.client.get('/health').json()['status'], 'ok')

    def test_event_validation_and_idempotency(self):
        payload = {'event_id':'e1','node_id':'intake-01','kind':'intake','value':300}
        self.assertEqual(self.client.post('/events', json=payload).status_code, 200)
        self.client.post('/events', json=payload)
        self.assertEqual(self.client.get('/summary').json()['count'], 1)
        payload['value'] = 99999
        self.assertEqual(self.client.post('/events', json=payload).status_code, 422)

if __name__ == '__main__':
    unittest.main()
