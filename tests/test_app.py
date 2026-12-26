import unittest

from app import app


class ApplicationTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_index_page(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Customer churn prediction", response.data)

    def test_health_endpoint(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["status"], "healthy")

    def test_valid_prediction(self):
        payload = {
            "Account Length": 101,
            "Int'l Plan": 0,
            "VMail Plan": 0,
            "VMail Message": 8,
            "Day Mins": 179.8,
            "Eve Mins": 201.0,
            "Night Mins": 200.9,
            "Intl Mins": 10.2,
            "Intl Calls": 4,
            "Intl Charge": 2.76,
            "CustServ Calls": 1,
        }
        response = self.client.post("/api/predict", json=payload)
        self.assertEqual(response.status_code, 200)
        body = response.get_json()
        self.assertIn(body["prediction"], (0, 1))
        self.assertTrue(0.0 <= body["churn_probability"] <= 1.0)

    def test_missing_field_is_reported(self):
        response = self.client.post("/api/predict", json={"Account Length": 100})
        self.assertEqual(response.status_code, 400)
        self.assertIn("Missing required field", response.get_json()["error"])


if __name__ == "__main__":
    unittest.main()
