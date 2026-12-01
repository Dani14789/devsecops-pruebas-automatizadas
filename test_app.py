import unittest

from app import app


class TestApp(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_index(self):
        r = self.client.get("/")
        self.assertEqual(r.status_code, 200)

    def test_hello(self):
        r = self.client.get("/hello?name=TEST")
        self.assertEqual(r.status_code, 200)
        self.assertIn(b"Hola, TEST", r.data)

    def test_user(self):
        r = self.client.get("/user?id=1")
        self.assertIn(b"admin", r.data)


if __name__ == "__main__":
    unittest.main()
