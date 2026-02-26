"""Integration tests for Task API endpoints.

Tests all CRUD operations, filtering, search, and error handling.
"""

import pytest


class TestRootEndpoints:
    """Tests for root and health endpoints."""

    def test_root_endpoint(self, client):
        """Root endpoint should return API info."""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "Task Management API"
        assert "version" in data

    def test_health_endpoint(self, client):
        """Health endpoint should return healthy status."""
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "healthy"


class TestCreateTask:
    """Tests for POST /api/tasks endpoint."""

    def test_create_task_minimal(self, client):
        """Creating task with only title should succeed."""
        response = client.post("/api/tasks", json={"title": "New Task"})
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "New Task"
        assert data["status"] == "pending"
        assert data["priority"] == "medium"
        assert "id" in data
        assert "created_at" in data
        assert "updated_at" in data

    def test_create_task_full(self, client):
        """Creating task with all fields should succeed."""
        task_data = {
            "title": "Complete Task",
            "description": "A full task with all fields",
            "status": "in_progress",
            "priority": "high"
        }
        response = client.post("/api/tasks", json=task_data)
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "Complete Task"
        assert data["description"] == "A full task with all fields"
        assert data["status"] == "in_progress"
        assert data["priority"] == "high"

    def test_create_task_missing_title(self, client):
        """Creating task without title should return 422."""
        response = client.post("/api/tasks", json={})
        assert response.status_code == 422

    def test_create_task_empty_title(self, client):
        """Creating task with empty title should return 422."""
        response = client.post("/api/tasks", json={"title": ""})
        assert response.status_code == 422

    def test_create_task_whitespace_title(self, client):
        """Creating task with whitespace-only title should return 422."""
        response = client.post("/api/tasks", json={"title": "   "})
        assert response.status_code == 422

    def test_create_task_invalid_status(self, client):
        """Creating task with invalid status should return 422."""
        response = client.post("/api/tasks", json={
            "title": "Test",
            "status": "invalid_status"
        })
        assert response.status_code == 422

    def test_create_task_invalid_priority(self, client):
        """Creating task with invalid priority should return 422."""
        response = client.post("/api/tasks", json={
            "title": "Test",
            "priority": "invalid_priority"
        })
        assert response.status_code == 422

    def test_create_task_title_too_long(self, client):
        """Creating task with title > 200 chars should return 422."""
        response = client.post("/api/tasks", json={"title": "x" * 201})
        assert response.status_code == 422


class TestListTasks:
    """Tests for GET /api/tasks endpoint."""

    def test_list_tasks_empty(self, client):
        """Listing tasks when empty should return empty list."""
        response = client.get("/api/tasks")
        assert response.status_code == 200
        data = response.json()
        assert data["tasks"] == []
        assert data["total"] == 0

    def test_list_tasks_with_data(self, client, sample_task):
        """Listing tasks should return all tasks."""
        response = client.get("/api/tasks")
        assert response.status_code == 200
        data = response.json()
        assert len(data["tasks"]) == 1
        assert data["total"] == 1
        assert data["tasks"][0]["id"] == sample_task["id"]

    def test_list_tasks_multiple(self, client):
        """Listing multiple tasks should return all."""
        for i in range(3):
            client.post("/api/tasks", json={"title": f"Task {i}"})
        
        response = client.get("/api/tasks")
        assert response.status_code == 200
        data = response.json()
        assert len(data["tasks"]) == 3
        assert data["total"] == 3

    def test_filter_by_status(self, client):
        """Filtering by status should return matching tasks."""
        client.post("/api/tasks", json={"title": "Pending", "status": "pending"})
        client.post("/api/tasks", json={"title": "Completed", "status": "completed"})
        
        response = client.get("/api/tasks?status=pending")
        assert response.status_code == 200
        data = response.json()
        assert len(data["tasks"]) == 1
        assert data["tasks"][0]["title"] == "Pending"

    def test_filter_by_priority(self, client):
        """Filtering by priority should return matching tasks."""
        client.post("/api/tasks", json={"title": "Low", "priority": "low"})
        client.post("/api/tasks", json={"title": "High", "priority": "high"})
        
        response = client.get("/api/tasks?priority=high")
        assert response.status_code == 200
        data = response.json()
        assert len(data["tasks"]) == 1
        assert data["tasks"][0]["title"] == "High"

    def test_filter_by_status_and_priority(self, client):
        """Filtering by both status and priority should work."""
        client.post("/api/tasks", json={
            "title": "Urgent Pending",
            "status": "pending",
            "priority": "high"
        })
        client.post("/api/tasks", json={
            "title": "Normal Pending",
            "status": "pending",
            "priority": "medium"
        })
        
        response = client.get("/api/tasks?status=pending&priority=high")
        assert response.status_code == 200
        data = response.json()
        assert len(data["tasks"]) == 1
        assert data["tasks"][0]["title"] == "Urgent Pending"

    def test_filter_invalid_status(self, client):
        """Invalid status filter should return 422."""
        response = client.get("/api/tasks?status=invalid")
        assert response.status_code == 422


class TestGetTask:
    """Tests for GET /api/tasks/{id} endpoint."""

    def test_get_task_exists(self, client, sample_task):
        """Getting existing task should return task details."""
        response = client.get(f"/api/tasks/{sample_task['id']}")
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == sample_task["id"]
        assert data["title"] == sample_task["title"]

    def test_get_task_not_found(self, client):
        """Getting non-existent task should return 404."""
        response = client.get("/api/tasks/nonexistent-id")
        assert response.status_code == 404
        assert "not found" in response.json()["detail"].lower()


class TestUpdateTask:
    """Tests for PUT /api/tasks/{id} endpoint."""

    def test_update_task_title(self, client, sample_task):
        """Updating task title should succeed."""
        response = client.put(
            f"/api/tasks/{sample_task['id']}",
            json={"title": "Updated Title"}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["title"] == "Updated Title"
        assert data["description"] == sample_task["description"]  # unchanged

    def test_update_task_status(self, client, sample_task):
        """Updating task status should succeed."""
        response = client.put(
            f"/api/tasks/{sample_task['id']}",
            json={"status": "completed"}
        )
        assert response.status_code == 200
        assert response.json()["status"] == "completed"

    def test_update_task_multiple_fields(self, client, sample_task):
        """Updating multiple fields should succeed."""
        response = client.put(
            f"/api/tasks/{sample_task['id']}",
            json={
                "title": "New Title",
                "status": "in_progress",
                "priority": "high"
            }
        )
        assert response.status_code == 200
        data = response.json()
        assert data["title"] == "New Title"
        assert data["status"] == "in_progress"
        assert data["priority"] == "high"

    def test_update_task_not_found(self, client):
        """Updating non-existent task should return 404."""
        response = client.put(
            "/api/tasks/nonexistent-id",
            json={"title": "Test"}
        )
        assert response.status_code == 404

    def test_update_task_invalid_status(self, client, sample_task):
        """Updating with invalid status should return 422."""
        response = client.put(
            f"/api/tasks/{sample_task['id']}",
            json={"status": "invalid"}
        )
        assert response.status_code == 422

    def test_update_task_updates_timestamp(self, client, sample_task):
        """Updating task should update the updated_at timestamp."""
        import time
        time.sleep(0.1)  # Ensure time difference
        
        response = client.put(
            f"/api/tasks/{sample_task['id']}",
            json={"title": "Updated"}
        )
        assert response.status_code == 200
        assert response.json()["updated_at"] != sample_task["updated_at"]


class TestDeleteTask:
    """Tests for DELETE /api/tasks/{id} endpoint."""

    def test_delete_task_exists(self, client, sample_task):
        """Deleting existing task should succeed."""
        response = client.delete(f"/api/tasks/{sample_task['id']}")
        assert response.status_code == 204
        
        # Verify task is gone
        get_response = client.get(f"/api/tasks/{sample_task['id']}")
        assert get_response.status_code == 404

    def test_delete_task_not_found(self, client):
        """Deleting non-existent task should return 404."""
        response = client.delete("/api/tasks/nonexistent-id")
        assert response.status_code == 404

    def test_delete_removes_from_list(self, client, sample_task):
        """Deleted task should not appear in list."""
        client.delete(f"/api/tasks/{sample_task['id']}")
        
        response = client.get("/api/tasks")
        assert response.status_code == 200
        assert response.json()["total"] == 0


class TestSearchTasks:
    """Tests for GET /api/tasks/search endpoint."""

    def test_search_by_title(self, client):
        """Searching should find tasks by title."""
        client.post("/api/tasks", json={"title": "Buy groceries"})
        client.post("/api/tasks", json={"title": "Clean house"})
        
        response = client.get("/api/tasks/search?q=groceries")
        assert response.status_code == 200
        data = response.json()
        assert len(data["tasks"]) == 1
        assert "groceries" in data["tasks"][0]["title"].lower()

    def test_search_by_description(self, client):
        """Searching should find tasks by description."""
        client.post("/api/tasks", json={
            "title": "Task 1",
            "description": "Contains special keyword"
        })
        client.post("/api/tasks", json={
            "title": "Task 2",
            "description": "Normal description"
        })
        
        response = client.get("/api/tasks/search?q=special")
        assert response.status_code == 200
        data = response.json()
        assert len(data["tasks"]) == 1

    def test_search_case_insensitive(self, client):
        """Search should be case insensitive."""
        client.post("/api/tasks", json={"title": "UPPERCASE TASK"})
        
        response = client.get("/api/tasks/search?q=uppercase")
        assert response.status_code == 200
        assert len(response.json()["tasks"]) == 1

    def test_search_no_results(self, client, sample_task):
        """Search with no matches should return empty list."""
        response = client.get("/api/tasks/search?q=nonexistent")
        assert response.status_code == 200
        data = response.json()
        assert len(data["tasks"]) == 0
        assert data["total"] == 0

    def test_search_empty_query(self, client):
        """Search with empty query should return 422."""
        response = client.get("/api/tasks/search?q=")
        assert response.status_code == 422

    def test_search_missing_query(self, client):
        """Search without query param should return 422."""
        response = client.get("/api/tasks/search")
        assert response.status_code == 422


class TestEdgeCases:
    """Edge case and boundary tests."""

    def test_concurrent_operations(self, client):
        """Multiple operations should work correctly."""
        # Create multiple tasks
        tasks = []
        for i in range(5):
            resp = client.post("/api/tasks", json={"title": f"Task {i}"})
            tasks.append(resp.json())
        
        # Update some
        client.put(f"/api/tasks/{tasks[0]['id']}", json={"status": "completed"})
        client.put(f"/api/tasks/{tasks[1]['id']}", json={"status": "completed"})
        
        # Delete one
        client.delete(f"/api/tasks/{tasks[2]['id']}")
        
        # Verify final state
        response = client.get("/api/tasks")
        assert response.json()["total"] == 4
        
        completed = client.get("/api/tasks?status=completed")
        assert completed.json()["total"] == 2

    def test_special_characters_in_title(self, client):
        """Special characters in title should be handled."""
        response = client.post("/api/tasks", json={
            "title": "Task with <special> & \"characters\""
        })
        assert response.status_code == 201
        assert "<special>" in response.json()["title"]

    def test_unicode_in_title(self, client):
        """Unicode characters should be supported."""
        response = client.post("/api/tasks", json={
            "title": "Task with emoji 🎉 and 日本語"
        })
        assert response.status_code == 201
        assert "🎉" in response.json()["title"]

    def test_long_description(self, client):
        """Long description at limit should work."""
        response = client.post("/api/tasks", json={
            "title": "Task",
            "description": "x" * 2000
        })
        assert response.status_code == 201
        assert len(response.json()["description"]) == 2000
