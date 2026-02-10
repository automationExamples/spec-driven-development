import pytest
from app import app, tasks, Task


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        tasks.clear()
        yield client


def test_health_check(client):
    response = client.get("/")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "ok"


def test_create_task_success(client):
    response = client.post(
        "/api/tasks",
        json={"title": "Test Task", "description": "This is a test"}
    )
    assert response.status_code == 201
    data = response.get_json()
    assert data["title"] == "Test Task"
    assert data["description"] == "This is a test"
    assert data["status"] == "pending"
    assert "id" in data
    assert "created_at" in data


def test_create_task_with_status(client):
    response = client.post(
        "/api/tasks",
        json={"title": "Completed Task", "status": "completed"}
    )
    assert response.status_code == 201
    data = response.get_json()
    assert data["status"] == "completed"


def test_create_task_missing_title(client):
    response = client.post(
        "/api/tasks",
        json={"description": "No title"}
    )
    assert response.status_code == 400
    data = response.get_json()
    assert "error" in data


def test_create_task_empty_json(client):
    response = client.post("/api/tasks", json={})
    assert response.status_code == 400


def test_list_tasks_empty(client):
    response = client.get("/api/tasks")
    assert response.status_code == 200
    data = response.get_json()
    assert data == []


def test_list_tasks_with_data(client):
    client.post("/api/tasks", json={"title": "Task 1"})
    client.post("/api/tasks", json={"title": "Task 2"})
    
    response = client.get("/api/tasks")
    assert response.status_code == 200
    data = response.get_json()
    assert len(data) == 2
    assert data[0]["title"] == "Task 1"
    assert data[1]["title"] == "Task 2"


def test_get_task_success(client):
    create_response = client.post(
        "/api/tasks",
        json={"title": "Get Me", "description": "Find this task"}
    )
    task_id = create_response.get_json()["id"]
    
    response = client.get(f"/api/tasks/{task_id}")
    assert response.status_code == 200
    data = response.get_json()
    assert data["title"] == "Get Me"
    assert data["description"] == "Find this task"
    assert data["id"] == task_id


def test_get_task_not_found(client):
    response = client.get("/api/tasks/non-existent-id")
    assert response.status_code == 404
    data = response.get_json()
    assert "error" in data


def test_update_task_success(client):
    create_response = client.post(
        "/api/tasks",
        json={"title": "Original Title", "status": "pending"}
    )
    task_id = create_response.get_json()["id"]
    
    response = client.put(
        f"/api/tasks/{task_id}",
        json={"title": "Updated Title", "status": "completed", "description": "New description"}
    )
    assert response.status_code == 200
    data = response.get_json()
    assert data["title"] == "Updated Title"
    assert data["status"] == "completed"
    assert data["description"] == "New description"


def test_update_task_partial(client):
    create_response = client.post(
        "/api/tasks",
        json={"title": "Original", "description": "Original desc"}
    )
    task_id = create_response.get_json()["id"]
    
    response = client.put(
        f"/api/tasks/{task_id}",
        json={"title": "New Title"}
    )
    assert response.status_code == 200
    data = response.get_json()
    assert data["title"] == "New Title"
    assert data["description"] == "Original desc"


def test_update_task_not_found(client):
    response = client.put(
        "/api/tasks/non-existent-id",
        json={"title": "Updated"}
    )
    assert response.status_code == 404


def test_update_task_no_data(client):
    create_response = client.post("/api/tasks", json={"title": "Test"})
    task_id = create_response.get_json()["id"]
    
    response = client.put(f"/api/tasks/{task_id}", json={})
    assert response.status_code == 400


def test_delete_task_success(client):
    create_response = client.post("/api/tasks", json={"title": "To Delete"})
    task_id = create_response.get_json()["id"]
    
    response = client.delete(f"/api/tasks/{task_id}")
    assert response.status_code == 200
    data = response.get_json()
    assert "message" in data
    
    get_response = client.get(f"/api/tasks/{task_id}")
    assert get_response.status_code == 404


def test_delete_task_not_found(client):
    response = client.delete("/api/tasks/non-existent-id")
    assert response.status_code == 404


def test_full_workflow(client):
    task1_response = client.post("/api/tasks", json={"title": "Workflow Task 1"})
    task2_response = client.post("/api/tasks", json={"title": "Workflow Task 2"})
    
    task1_id = task1_response.get_json()["id"]
    task2_id = task2_response.get_json()["id"]
    
    list_response = client.get("/api/tasks")
    assert list_response.status_code == 200
    assert len(list_response.get_json()) == 2
    
    get_response = client.get(f"/api/tasks/{task1_id}")
    assert get_response.status_code == 200
    assert get_response.get_json()["title"] == "Workflow Task 1"
    
    update_response = client.put(
        f"/api/tasks/{task1_id}",
        json={"status": "completed"}
    )
    assert update_response.status_code == 200
    assert update_response.get_json()["status"] == "completed"
    
    delete_response = client.delete(f"/api/tasks/{task1_id}")
    assert delete_response.status_code == 200
    
    list_response = client.get("/api/tasks")
    assert len(list_response.get_json()) == 1
    assert list_response.get_json()[0]["id"] == task2_id
