"""
Tests for task filtering by status.
Covers all acceptance criteria in SPECS/task-filtering.md.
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


def _seed_one_of_each() -> tuple:
    """Create one task per status and return them."""
    t1 = client.post("/tasks", json={"title": "Pending task", "status": "pending"}).json()
    t2 = client.post("/tasks", json={"title": "Active task", "status": "in_progress"}).json()
    t3 = client.post("/tasks", json={"title": "Done task", "status": "done"}).json()
    return t1, t2, t3


class TestStatusFilter:
    def test_filter_pending(self):
        _seed_one_of_each()
        resp = client.get("/tasks?status=pending")
        assert resp.status_code == 200
        tasks = resp.json()
        assert len(tasks) == 1
        assert tasks[0]["status"] == "pending"

    def test_filter_in_progress(self):
        _seed_one_of_each()
        resp = client.get("/tasks?status=in_progress")
        assert resp.status_code == 200
        tasks = resp.json()
        assert len(tasks) == 1
        assert tasks[0]["status"] == "in_progress"

    def test_filter_done(self):
        _seed_one_of_each()
        resp = client.get("/tasks?status=done")
        assert resp.status_code == 200
        tasks = resp.json()
        assert len(tasks) == 1
        assert tasks[0]["status"] == "done"

    def test_no_filter_returns_all(self):
        _seed_one_of_each()
        resp = client.get("/tasks")
        assert resp.status_code == 200
        assert len(resp.json()) == 3

    def test_invalid_status_returns_422(self):
        resp = client.get("/tasks?status=invalid")
        assert resp.status_code == 422

    def test_empty_result_returns_200_not_404(self):
        resp = client.get("/tasks?status=done")
        assert resp.status_code == 200
        assert resp.json() == []

    def test_multiple_matching_tasks(self):
        client.post("/tasks", json={"title": "A", "status": "done"})
        client.post("/tasks", json={"title": "B", "status": "done"})
        client.post("/tasks", json={"title": "C", "status": "pending"})
        tasks = client.get("/tasks?status=done").json()
        assert len(tasks) == 2
        assert all(t["status"] == "done" for t in tasks)

    def test_reflects_real_time_updates(self):
        """A task updated to done must appear immediately under ?status=done."""
        task = client.post("/tasks", json={"title": "Moving", "status": "pending"}).json()

        assert client.get("/tasks?status=done").json() == []

        client.put(f"/tasks/{task['id']}", json={"status": "done"})

        done_tasks = client.get("/tasks?status=done").json()
        assert len(done_tasks) == 1
        assert done_tasks[0]["id"] == task["id"]

        assert client.get("/tasks?status=pending").json() == []
