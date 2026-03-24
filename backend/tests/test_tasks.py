"""
Tests for Task CRUD operations.
Covers all acceptance criteria in SPECS/task-crud.md.
"""
from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

import app.storage as storage_module
from app.main import app
from app.storage import InMemoryTaskStore

client = TestClient(app)


@pytest.fixture(autouse=True)
def reset_store():
    """Guarantee a clean store before and after every test."""
    storage_module.store = InMemoryTaskStore()
    yield
    storage_module.store = InMemoryTaskStore()


# --------------------------------------------------------------------------- #
# POST /tasks                                                                  #
# --------------------------------------------------------------------------- #

class TestCreateTask:
    def test_returns_201(self):
        resp = client.post("/tasks", json={"title": "Buy milk"})
        assert resp.status_code == 201

    def test_response_body(self):
        resp = client.post("/tasks", json={"title": "Buy milk"})
        body = resp.json()
        assert body["id"] == 1
        assert body["title"] == "Buy milk"
        assert body["status"] == "pending"
        assert body["description"] is None
        assert "created_at" in body

    def test_with_all_fields(self):
        payload = {"title": "Workout", "description": "30 min run", "status": "in_progress"}
        resp = client.post("/tasks", json=payload)
        assert resp.status_code == 201
        body = resp.json()
        assert body["description"] == "30 min run"
        assert body["status"] == "in_progress"

    def test_ids_are_sequential(self):
        id1 = client.post("/tasks", json={"title": "First"}).json()["id"]
        id2 = client.post("/tasks", json={"title": "Second"}).json()["id"]
        assert id2 == id1 + 1

    def test_missing_title_returns_422(self):
        resp = client.post("/tasks", json={"description": "no title"})
        assert resp.status_code == 422

    def test_empty_title_returns_422(self):
        resp = client.post("/tasks", json={"title": ""})
        assert resp.status_code == 422

    def test_invalid_status_returns_422(self):
        resp = client.post("/tasks", json={"title": "Bad", "status": "unknown"})
        assert resp.status_code == 422


# --------------------------------------------------------------------------- #
# GET /tasks                                                                   #
# --------------------------------------------------------------------------- #

class TestListTasks:
    def test_empty_store_returns_200_empty_list(self):
        resp = client.get("/tasks")
        assert resp.status_code == 200
        assert resp.json() == []

    def test_returns_all_tasks(self):
        client.post("/tasks", json={"title": "A"})
        client.post("/tasks", json={"title": "B"})
        resp = client.get("/tasks")
        assert resp.status_code == 200
        assert len(resp.json()) == 2


# --------------------------------------------------------------------------- #
# GET /tasks/{id}                                                              #
# --------------------------------------------------------------------------- #

class TestGetTask:
    def test_existing_task_returns_200(self):
        created = client.post("/tasks", json={"title": "Test"}).json()
        resp = client.get(f"/tasks/{created['id']}")
        assert resp.status_code == 200
        assert resp.json()["id"] == created["id"]

    def test_nonexistent_task_returns_404(self):
        resp = client.get("/tasks/999")
        assert resp.status_code == 404

    def test_returns_correct_fields(self):
        created = client.post("/tasks", json={"title": "Fields", "description": "desc"}).json()
        fetched = client.get(f"/tasks/{created['id']}").json()
        assert fetched["title"] == "Fields"
        assert fetched["description"] == "desc"
        assert fetched["created_at"] == created["created_at"]


# --------------------------------------------------------------------------- #
# PUT /tasks/{id}                                                              #
# --------------------------------------------------------------------------- #

class TestUpdateTask:
    def test_returns_200(self):
        created = client.post("/tasks", json={"title": "Old"}).json()
        resp = client.put(f"/tasks/{created['id']}", json={"title": "New"})
        assert resp.status_code == 200

    def test_update_title_only(self):
        created = client.post("/tasks", json={"title": "Old"}).json()
        body = client.put(f"/tasks/{created['id']}", json={"title": "New"}).json()
        assert body["title"] == "New"
        assert body["status"] == "pending"  # unchanged

    def test_update_status_only(self):
        created = client.post("/tasks", json={"title": "Work"}).json()
        body = client.put(f"/tasks/{created['id']}", json={"status": "done"}).json()
        assert body["status"] == "done"
        assert body["title"] == "Work"  # unchanged

    def test_created_at_is_immutable(self):
        created = client.post("/tasks", json={"title": "Time"}).json()
        original_ts = created["created_at"]
        updated = client.put(f"/tasks/{created['id']}", json={"title": "Updated"}).json()
        assert updated["created_at"] == original_ts

    def test_nonexistent_task_returns_404(self):
        resp = client.put("/tasks/999", json={"title": "Ghost"})
        assert resp.status_code == 404

    def test_invalid_status_returns_422(self):
        created = client.post("/tasks", json={"title": "Task"}).json()
        resp = client.put(f"/tasks/{created['id']}", json={"status": "invalid"})
        assert resp.status_code == 422


# --------------------------------------------------------------------------- #
# DELETE /tasks/{id}                                                           #
# --------------------------------------------------------------------------- #

class TestDeleteTask:
    def test_returns_204(self):
        created = client.post("/tasks", json={"title": "Temp"}).json()
        resp = client.delete(f"/tasks/{created['id']}")
        assert resp.status_code == 204

    def test_removes_task_from_store(self):
        created = client.post("/tasks", json={"title": "Gone"}).json()
        client.delete(f"/tasks/{created['id']}")
        assert client.get(f"/tasks/{created['id']}").status_code == 404

    def test_nonexistent_task_returns_404(self):
        resp = client.delete("/tasks/999")
        assert resp.status_code == 404

    def test_does_not_affect_other_tasks(self):
        t1 = client.post("/tasks", json={"title": "Keep"}).json()
        t2 = client.post("/tasks", json={"title": "Remove"}).json()
        client.delete(f"/tasks/{t2['id']}")
        assert client.get(f"/tasks/{t1['id']}").status_code == 200


# --------------------------------------------------------------------------- #
# End-to-end workflow                                                          #
# --------------------------------------------------------------------------- #

class TestEndToEndWorkflow:
    def test_full_task_lifecycle(self):
        """Create → Read → Update → Delete, verifying state at each step."""
        # Create
        task = client.post(
            "/tasks", json={"title": "E2E Task", "description": "Full lifecycle"}
        ).json()
        assert task["status"] == "pending"
        task_id = task["id"]

        # Read
        assert client.get(f"/tasks/{task_id}").json()["title"] == "E2E Task"

        # Update to in_progress
        updated = client.put(f"/tasks/{task_id}", json={"status": "in_progress"}).json()
        assert updated["status"] == "in_progress"

        # Verify persisted
        assert client.get(f"/tasks/{task_id}").json()["status"] == "in_progress"

        # Delete
        assert client.delete(f"/tasks/{task_id}").status_code == 204

        # Verify gone
        assert client.get(f"/tasks/{task_id}").status_code == 404
