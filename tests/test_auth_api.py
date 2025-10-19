import pytest
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework_simplejwt.tokens import RefreshToken


@pytest.mark.django_db
class TestAuthAPI:
    register_url = "/api/auth/register/"
    login_url = "/api/auth/login/"
    profile_url = "/api/auth/profile/"

    @pytest.fixture
    def client(self):
        return APIClient()

    @pytest.fixture
    def user(self, db):
        return User.objects.create_user(
            username="alex",
            email="alex@example.com",
            password="test12345",
            first_name="Alex",
            last_name="Miller",
        )

    def auth_client(self, user):
        client = APIClient()
        refresh = RefreshToken.for_user(user)
        client.credentials(HTTP_AUTHORIZATION=f"Bearer {str(refresh.access_token)}")
        return client

    def test_register_ok(self, client):
        payload = {
            "username": "newuser",
            "email": "new@user.com",
            "password": "secret123",
            "password_check": "secret123",
            "first_name": "New",
            "last_name": "User",
        }
        res = client.post(self.register_url, payload, format="json")
        assert res.status_code == 201
        assert res.data.get("message") == "User registered successfully"

    def test_register_invalid_email(self, client):
        payload = {
            "username": "badmail",
            "email": "not-an-email",
            "password": "secret123",
            "password_check": "secret123",
        }
        res = client.post(self.register_url, payload, format="json")
        assert res.status_code == 400
        assert "Invalid email" in res.data.get("error", "")

    def test_register_short_password(self, client):
        payload = {
            "username": "shortpass",
            "email": "ok@ok.com",
            "password": "123",
            "password_check": "123",
        }
        res = client.post(self.register_url, payload, format="json")
        assert res.status_code == 400
        assert "Password too short" in res.data.get("error", "")

    def test_register_password_mismatch(self, client):
        payload = {
            "username": "mismatch",
            "email": "ok@ok.com",
            "password": "secret123",
            "password_check": "different",
        }
        res = client.post(self.register_url, payload, format="json")
        assert res.status_code == 400
        assert "Passwords do not match" in res.data.get("error", "")

    def test_register_duplicate_username_email(self, client, user):
        payload = {
            "username": user.username,
            "email": user.email,
            "password": "secret123",
            "password_check": "secret123",
        }
        res = client.post(self.register_url, payload, format="json")
        assert res.status_code == 400
        assert (
            "taken" in (res.data.get("error") or "").lower()
            or "registered" in (res.data.get("error") or "").lower()
        )

    def test_login_ok(self, client, user):
        payload = {"username": user.username, "password": "test12345"}
        res = client.post(self.login_url, payload, format="json")
        assert res.status_code == 200
        assert "access" in res.data and "refresh" in res.data
        assert res.data.get("username") == user.username

    def test_login_invalid_creds(self, client):
        payload = {"username": "nope", "password": "wrong"}
        res = client.post(self.login_url, payload, format="json")
        assert res.status_code in (400, 401)
        assert "Invalid" in (res.data.get("error") or "")

    def test_profile_requires_auth(self, client):
        res = client.get(self.profile_url)
        assert res.status_code in (401, 403)

    def test_profile_get_ok(self, user):
        client = self.auth_client(user)
        res = client.get(self.profile_url)
        assert res.status_code == 200
        assert res.data.get("username") == user.username
        assert res.data.get("email") == user.email

    def test_profile_update_ok(self, user):
        client = self.auth_client(user)
        payload = {"first_name": "Updated", "last_name": "Name"}
        res = client.put(self.profile_url, payload, format="json")
        assert res.status_code in (200, 204)
        res2 = client.get(self.profile_url)
        assert res2.status_code == 200
        assert res2.data.get("first_name") in ("Updated", "Updated")
