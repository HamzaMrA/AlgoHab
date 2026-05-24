from app.schemas.user import UserOut


def test_register_and_login(client, register_user, login_user, auth_headers):
    register_user("user1@acme.io", "Pass123!")
    token = login_user("user1@acme.io", "Pass123!")
    response = client.get("/api/users/me", headers=auth_headers(token))
    assert response.status_code == 200
    data = UserOut(**response.json())
    assert data.email == "user1@acme.io"


def test_register_duplicate_email(client, register_user):
    register_user("dup@acme.io")
    response = client.post(
        "/api/auth/register",
        json={
            "name": "Test",
            "lastname": "User",
            "email": "dup@acme.io",
            "password": "Test123!",
            "job": "Developer",
            "job_experience": "1-3",
            "gender": "erkek",
            "favorite_algorithm": "Binary Search",
        },
    )
    assert response.status_code == 400


def test_login_invalid_credentials(client, register_user):
    register_user("wrongpass@acme.io", "Pass123!")
    response = client.post(
        "/api/auth/login",
        data={"username": "wrongpass@acme.io", "password": "BadPass1!"},
    )
    assert response.status_code == 401
