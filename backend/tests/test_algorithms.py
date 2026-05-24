def test_list_algorithms_empty(client):
    response = client.get("/api/algorithms")
    assert response.status_code == 200
    assert response.json() == []


def test_create_algorithm_admin_and_get(client, admin_token, create_algorithm):
    token = admin_token()
    algo = create_algorithm(token, slug="merge-sort", title="Merge Sort")
    response = client.get(f"/api/algorithms/{algo['slug']}")
    assert response.status_code == 200
    assert response.json()["title"] == "Merge Sort"


def test_view_algorithm_awards_points(client, register_user, login_user, auth_headers, admin_token, create_algorithm):
    token_admin = admin_token()
    create_algorithm(token_admin, slug="quick-sort", title="Quick Sort")
    register_user("viewer@acme.io", "Pass123!")
    token = login_user("viewer@acme.io", "Pass123!")
    response = client.post("/api/algorithms/quick-sort/view", headers=auth_headers(token))
    assert response.status_code == 200
    payload = response.json()
    assert payload["points_awarded"] == 2
    assert payload["current_points"] == 2


def test_copy_algorithm_requires_auth(client, admin_token, create_algorithm):
    token_admin = admin_token()
    create_algorithm(token_admin, slug="heap-sort", title="Heap Sort")
    response = client.post("/api/algorithms/heap-sort/copy")
    assert response.status_code == 401
