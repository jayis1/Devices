import unittest
from fastapi.testclient import TestClient
from main import app, latest

class ApiTests(unittest.TestCase):
    def setUp(self):
        latest.clear()
        self.client = TestClient(app)

    def test_ingest_and_read(self):
        r = self.client.post('/api/v1/status', json={'node_id':'rack_1','kind':'rack','seq':1,'value':1200})
        self.assertEqual(r.status_code, 200)
        self.assertIn('rack_1', self.client.get('/api/v1/status').json()['nodes'])

    def test_duplicate_and_invalid(self):
        data = {'node_id':'rack_1','kind':'rack','seq':1,'value':1200}
        self.assertEqual(self.client.post('/api/v1/status', json=data).status_code, 200)
        self.assertEqual(self.client.post('/api/v1/status', json=data).status_code, 409)
        data.update(seq=2, value=-1)
        self.assertEqual(self.client.post('/api/v1/status', json=data).status_code, 422)

if __name__ == '__main__':
    unittest.main()
