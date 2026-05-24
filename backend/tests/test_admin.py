def test_admin_users_requires_admin(client, register_user, login_user, auth_headers):
    register_user("regular@acme.io", "Pass123!")
    token = login_user("regular@acme.io", "Pass123!")
    response = client.get("/api/admin/users", headers=auth_headers(token))
    assert response.status_code == 403


def test_admin_users_ok(client, admin_token):
    token = admin_token()
    response = client.get("/api/admin/users", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    data = response.json()
    assert any(user["email"] == "admin@acme.io" for user in data)


def test_admin_stats_ok(client, admin_token):
    token = admin_token()
    response = client.get("/api/admin/stats", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    payload = response.json()
    assert "users_total" in payload
    assert "algorithms_total" in payload
    assert "comments_total" in payload
