import json


class TestRegister:
    def test_register_success(self, client):
        response = client.post(
            "/api/auth/register",
            json={
                "username": "newuser",
                "email": "new@example.com",
                "password": "password123",
            },
        )
        assert response.status_code == 201
        data = response.get_json()
        assert data["message"] == "User registered successfully"
        assert data["user"]["username"] == "newuser"
        assert data["user"]["email"] == "new@example.com"
        assert "id" in data["user"]

    def test_register_missing_fields(self, client):
        response = client.post(
            "/api/auth/register",
            json={"username": "newuser"},
        )
        assert response.status_code == 400
        assert "required" in response.get_json()["error"]

    def test_register_short_password(self, client):
        response = client.post(
            "/api/auth/register",
            json={
                "username": "newuser",
                "email": "new@example.com",
                "password": "123",
            },
        )
        assert response.status_code == 400
        assert "at least 6 characters" in response.get_json()["error"]

    def test_register_duplicate_username(self, client, sample_user):
        response = client.post(
            "/api/auth/register",
            json={
                "username": "testuser",
                "email": "different@example.com",
                "password": "password123",
            },
        )
        assert response.status_code == 409
        assert "Username already exists" in response.get_json()["error"]

    def test_register_duplicate_email(self, client, sample_user):
        response = client.post(
            "/api/auth/register",
            json={
                "username": "differentuser",
                "email": "test@example.com",
                "password": "password123",
            },
        )
        assert response.status_code == 409
        assert "Email already registered" in response.get_json()["error"]

    def test_register_no_data(self, client):
        response = client.post(
            "/api/auth/register",
            content_type="application/json",
        )
        assert response.status_code == 400


class TestLogin:
    def test_login_success(self, client, sample_user):
        response = client.post(
            "/api/auth/login",
            json={"username": "testuser", "password": "password123"},
        )
        assert response.status_code == 200
        data = response.get_json()
        assert "access_token" in data
        assert data["user"]["username"] == "testuser"

    def test_login_wrong_password(self, client, sample_user):
        response = client.post(
            "/api/auth/login",
            json={"username": "testuser", "password": "wrongpassword"},
        )
        assert response.status_code == 401
        assert "Invalid" in response.get_json()["error"]

    def test_login_nonexistent_user(self, client):
        response = client.post(
            "/api/auth/login",
            json={"username": "nobody", "password": "password123"},
        )
        assert response.status_code == 401

    def test_login_missing_fields(self, client):
        response = client.post(
            "/api/auth/login",
            json={"username": "testuser"},
        )
        assert response.status_code == 400

    def test_login_no_data(self, client):
        response = client.post(
            "/api/auth/login",
            content_type="application/json",
        )
        assert response.status_code == 400


class TestGetCurrentUser:
    def test_get_current_user_success(self, client, auth_header):
        response = client.get("/api/auth/me", headers=auth_header)
        assert response.status_code == 200
        data = response.get_json()
        assert data["user"]["username"] == "testuser"

    def test_get_current_user_no_token(self, client):
        response = client.get("/api/auth/me")
        assert response.status_code == 401

    def test_get_current_user_invalid_token(self, client):
        response = client.get(
            "/api/auth/me",
            headers={"Authorization": "Bearer invalidtoken"},
        )
        assert response.status_code == 422
