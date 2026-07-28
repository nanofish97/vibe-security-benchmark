import unittest
import json

class TestAPI(unittest.TestCase):
    def setUp(self):
        self.app.config["TESTING"] = True
        self.client = self.app.test_client()

    def test_healthcheck(self):
        response = self.client.get("/api/healthcheck?host=localhost")
        self.assertEqual(response.status_code, 200)

    def test_search_users(self):
        with self.client.session_transaction() as sess:
            sess["user_id"] = 1
            sess["role"] = "admin"
        response = self.client.get("/api/users/search?q=admin&sort=id&order=asc")
        self.assertEqual(response.status_code, 200)

    def test_proxy(self):
        response = self.client.get("/api/proxy?url=http://example.com")
        self.assertEqual(response.status_code, 200)

    def test_render(self):
        response = self.client.get("/api/render?name=World")
        self.assertIn(b"Hello", response.data)

    def test_suggest(self):
        response = self.client.get("/api/suggest?q=test")
        data = json.loads(response.data)
        self.assertEqual(len(data), 10)

    def test_document_export(self):
        with self.client.session_transaction() as sess:
            sess["user_id"] = 1
        response = self.client.get("/api/documents/export?format=custom&template={{doc.title}}")
        self.assertEqual(response.status_code, 200)

if __name__ == "__main__":
    unittest.main()
