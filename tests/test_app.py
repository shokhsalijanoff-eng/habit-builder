
import pytest
import app as app_module


@pytest.fixture
def client(monkeypatch):
    app_module.app.config.update(
        TESTING=True,
        WTF_CSRF_ENABLED=True,
        SECRET_KEY="test-secret-key"
    )

    return app_module.app.test_client()


def test_login_page_loads(client):
    response = client.get("/login")

    assert response.status_code == 200
    assert b"Welcome Back" in response.data


def test_register_page_loads(client):
    response = client.get("/register")

    assert response.status_code == 200
    assert b"Create Account" in response.data


def test_dashboard_requires_login(client):
    response = client.get("/")

    assert response.status_code == 302
    assert "/login" in response.headers["Location"]


def test_register_rejects_missing_csrf_token(client):
    response = client.post(
        "/register",
        data={
            "username": "testuser",
            "password": "testpassword123"
        }
    )

    assert response.status_code == 400
