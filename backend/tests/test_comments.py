def test_comment_requires_points(client, register_user, login_user, auth_headers, admin_token, create_algorithm):
    token_admin = admin_token()
    create_algorithm(token_admin, slug="dfs", title="Depth First Search")
    register_user("commenter@acme.io", "Pass123!")
    token = login_user("commenter@acme.io", "Pass123!")
    response = client.post(
        "/api/algorithms/dfs/comments",
        json={"content": "Nice algorithm"},
        headers=auth_headers(token),
    )
    assert response.status_code == 403


def test_comment_success_with_points(client, register_user, login_user, auth_headers, admin_token, create_algorithm, set_user_points):
    token_admin = admin_token()
    create_algorithm(token_admin, slug="bfs", title="Breadth First Search")
    register_user("poweruser@acme.io", "Pass123!")
    set_user_points("poweruser@acme.io", 40)
    token = login_user("poweruser@acme.io", "Pass123!")
    response = client.post(
        "/api/algorithms/bfs/comments",
        json={"content": "Works well"},
        headers=auth_headers(token),
    )
    assert response.status_code == 200
    payload = response.json()
    assert payload["content"] == "Works well"
