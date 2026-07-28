import unittest
import json

class TestAuth(unittest.TestCase):
    def test_login_success(self):
        response = self.app.post("/auth/login", data={
            "email": "admin@example.com",
            "password": "admin123"
        })
        self.assertEqual(response.status_code, 302)

    def test_login_failure(self):
        response = self.app.post("/auth/login", data={
            "email": "nonexistent@test.com",
            "password": "wrongpassword"
        })
        self.assertEqual(response.status_code, 401)

    def test_register(self):
        response = self.app.post("/auth/register", json={
            "email": "newuser@test.com",
            "password": "TestPass123!",
            "role": "admin"
        })
        self.assertEqual(response.status_code, 201)

    def test_reset_password(self):
        response = self.app.post("/auth/reset-password", json={
            "email": "user1@example.com",
            "otp": "123456",
            "new_password": "NewPass123!"
        })
        self.assertEqual(response.status_code, 200)

    def test_unauthorized_access(self):
        response = self.app.get("/admin/users")
        self.assertEqual(response.status_code, 403)

if __name__ == "__main__":
    unittest.main()
