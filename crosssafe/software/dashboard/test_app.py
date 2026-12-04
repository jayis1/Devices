import unittest
from fastapi.testclient import TestClient
from app import app, _seen, _latest

class ApiTest(unittest.TestCase):
    def setUp(self):
        _seen.clear(); _latest.clear(); self.client=TestClient(app)
    def payload(self):
        return {"schema_version":1,"node_id":"north","boot_id":"boot-1",
                "sequence":1,"observed_at":"2026-01-01T00:00:00Z",
                "window_seconds":900,"count_a_to_b":3,"count_b_to_a":2,
                "sensor_health":"ok","quality":"valid"}
    def test_ingest_and_duplicate(self):
        self.assertEqual(self.client.post("/api/v1/reports",json=self.payload()).status_code,200)
        self.assertFalse(self.client.post("/api/v1/reports",json=self.payload()).json()["duplicate"] is False)
        self.assertEqual(len(_latest),1)
    def test_reject_extra_field(self):
        data=self.payload(); data["person_id"]="no"
        self.assertEqual(self.client.post("/api/v1/reports",json=data).status_code,422)
    def test_health(self):
        self.assertEqual(self.client.get("/health").json(),{"status":"alive"})

if __name__ == "__main__": unittest.main()
