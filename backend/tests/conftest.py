import os
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select

TEST_DB_PATH = Path(__file__).resolve().parent / "test.db"

os.environ["DATABASE_URL"] = f"sqlite:///{TEST_DB_PATH.as_posix()}"
os.environ["SECRET_KEY"] = "test-secret"
os.environ["ADMIN_EMAIL"] = "admin@acme.io"
os.environ["ADMIN_PASSWORD"] = "Admin123!"
os.environ["AUTO_SEED"] = "false"
os.environ["CORS_ORIGINS"] = "[\"http://localhost:5173\"]"
os.environ["AP_VIEW_POINTS"] = "2"
os.environ["AP_COPY_POINTS"] = "10"
os.environ["COMMENT_MIN_POINTS"] = "30"

from app.main import app
from app.db.base import Base
from app.db.session import SessionLocal, engine
from app.models.user import User


@pytest.fixture(scope="session", autouse=True)
def cleanup_test_db():
    if TEST_DB_PATH.exists():
        TEST_DB_PATH.unlink()
    yield
    engine.dispose()
    if TEST_DB_PATH.exists():
        TEST_DB_PATH.unlink()


@pytest.fixture()
def client():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture()
def auth_headers():
    def _auth_headers(token: str) -> dict:
        return {"Authorization": f"Bearer {token}"}

    return _auth_headers


@pytest.fixture()
def register_user(client):
    def _register_user(email: str, password: str = "Test123!") -> dict:
        payload = {
            "name": "Test",
            "lastname": "User",
            "email": email,
            "password": password,
            "job": "Developer",
            "job_experience": "1-3",
            "gender": "erkek",
            "favorite_algorithm": "Binary Search",
        }
        response = client.post("/api/auth/register", json=payload)
        assert response.status_code == 200
        return response.json()

    return _register_user


@pytest.fixture()
def login_user(client):
    def _login_user(email: str, password: str) -> str:
        response = client.post(
            "/api/auth/login",
            data={"username": email, "password": password},
        )
        assert response.status_code == 200
        return response.json()["access_token"]

    return _login_user


@pytest.fixture()
def admin_token(login_user):
    def _admin_token() -> str:
        return login_user(os.environ["ADMIN_EMAIL"], os.environ["ADMIN_PASSWORD"])

    return _admin_token


@pytest.fixture()
def create_algorithm(client, auth_headers):
    def _create_algorithm(token: str, slug: str = "binary-search", title: str = "Binary Search") -> dict:
        payload = {
            "slug": slug,
            "title": title,
            "category": "search",
            "summary": "Search a sorted list quickly.",
            "description": "Binary search halves the search space each step.",
            "use_cases": "Sorted arrays, lookup tables.",
            "pros_cons": "Fast on sorted data; needs ordering.",
            "cpp_code": "int bin(int a[], int n, int x) { return -1; }",
            "image_key": "search",
        }
        response = client.post("/api/admin/algorithms", json=payload, headers=auth_headers(token))
        assert response.status_code == 200
        return response.json()

    return _create_algorithm


@pytest.fixture()
def set_user_points():
    def _set_user_points(email: str, points: int) -> None:
        with SessionLocal() as db:
            user = db.execute(select(User).where(User.email == email)).scalar_one()
            user.ap_points = points
            db.commit()

    return _set_user_points
