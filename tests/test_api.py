from fastapi.testclient import TestClient

from app.main import InMemoryStore, app


client = TestClient(app)


def setup_function() -> None:
    app.state.store = InMemoryStore()


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"ok": True}


def test_create_get_and_list_workflow() -> None:
    create_response = client.post(
        "/testcases",
        json={
            "title": "Login works",
            "description": "Valid users can log in",
            "steps": ["Go to login page", "Enter credentials", "Submit"],
            "expectedResult": "User lands on dashboard",
            "status": "ready",
            "priority": "high",
            "tags": ["Auth", "Smoke"],
        },
    )

    assert create_response.status_code == 201
    created = create_response.json()
    assert created["id"]
    assert created["createdAt"]
    assert created["updatedAt"]
    assert created["tags"] == ["auth", "smoke"]

    get_response = client.get(f"/testcases/{created['id']}")
    assert get_response.status_code == 200
    assert get_response.json() == created

    list_response = client.get("/testcases")
    assert list_response.status_code == 200
    body = list_response.json()
    assert body["count"] == 1
    assert body["items"][0]["id"] == created["id"]


def test_list_default_sort_is_created_at_desc() -> None:
    first = client.post(
        "/testcases",
        json={
            "title": "Older case",
            "steps": ["one"],
            "expectedResult": "ok",
        },
    ).json()

    second = client.post(
        "/testcases",
        json={
            "title": "Newer case",
            "steps": ["one"],
            "expectedResult": "ok",
        },
    ).json()

    list_response = client.get("/testcases")
    items = list_response.json()["items"]
    assert items[0]["id"] == second["id"]
    assert items[1]["id"] == first["id"]


def test_filters_and_search_combinations() -> None:
    client.post(
        "/testcases",
        json={
            "title": "Login success",
            "description": "Checks standard path",
            "steps": ["step"],
            "expectedResult": "ok",
            "status": "ready",
            "priority": "high",
            "tags": ["auth", "smoke"],
        },
    )
    client.post(
        "/testcases",
        json={
            "title": "Login lockout",
            "description": "Failed attempts lock account",
            "steps": ["step"],
            "expectedResult": "ok",
            "status": "draft",
            "priority": "medium",
            "tags": ["auth", "security"],
        },
    )
    client.post(
        "/testcases",
        json={
            "title": "Cart checkout",
            "description": "Payment path",
            "steps": ["step"],
            "expectedResult": "ok",
            "status": "ready",
            "priority": "high",
            "tags": ["checkout"],
        },
    )

    filtered = client.get("/testcases", params={"status": "ready", "priority": "high"})
    assert filtered.status_code == 200
    assert filtered.json()["count"] == 2

    by_tag = client.get("/testcases", params={"tag": "AUTH"})
    assert by_tag.status_code == 200
    assert by_tag.json()["count"] == 2

    search = client.get("/testcases", params={"q": "lock"})
    assert search.status_code == 200
    assert search.json()["count"] == 1
    assert search.json()["items"][0]["title"] == "Login lockout"

    combo = client.get(
        "/testcases",
        params={"status": "ready", "priority": "high", "tag": "checkout", "q": "payment"},
    )
    assert combo.status_code == 200
    assert combo.json()["count"] == 1
    assert combo.json()["items"][0]["title"] == "Cart checkout"


def test_validation_errors_return_400() -> None:
    missing_title = client.post(
        "/testcases",
        json={
            "steps": ["step"],
            "expectedResult": "ok",
        },
    )
    assert missing_title.status_code == 400
    assert missing_title.json()["error"]["code"] == "VALIDATION_ERROR"
    assert isinstance(missing_title.json()["error"]["details"], list)

    empty_steps = client.post(
        "/testcases",
        json={
            "title": "short",
            "steps": [],
            "expectedResult": "ok",
        },
    )
    assert empty_steps.status_code == 400
    assert empty_steps.json()["error"]["code"] == "VALIDATION_ERROR"

    invalid_enum = client.post(
        "/testcases",
        json={
            "title": "Enum check",
            "steps": ["step"],
            "expectedResult": "ok",
            "status": "invalid",
        },
    )
    assert invalid_enum.status_code == 400
    assert invalid_enum.json()["error"]["code"] == "VALIDATION_ERROR"

    oversized = client.post(
        "/testcases",
        json={
            "title": "Valid title",
            "steps": ["x" * 501],
            "expectedResult": "ok",
        },
    )
    assert oversized.status_code == 400
    assert oversized.json()["error"]["code"] == "VALIDATION_ERROR"


def test_get_unknown_id_returns_404() -> None:
    response = client.get("/testcases/not-real")
    assert response.status_code == 404
    assert response.json() == {
        "error": {"code": "NOT_FOUND", "message": "TestCase not found"}
    }
