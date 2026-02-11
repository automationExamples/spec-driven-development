"""Edge case and error scenario tests"""
import pytest
from uuid import uuid4


class TestNotFoundScenarios:
    """Test 404 Not Found error cases"""
    
    def test_get_nonexistent_task(self, client):
        """Test getting a task that doesn't exist"""
        fake_id = str(uuid4())
        response = client.get(f"/tasks/{fake_id}")
        assert response.status_code == 404
        assert "not found" in response.json()["detail"].lower()
    
    def test_update_nonexistent_task(self, client):
        """Test updating a task that doesn't exist"""
        fake_id = str(uuid4())
        response = client.put(f"/tasks/{fake_id}", json={"title": "Updated"})
        assert response.status_code == 404
        assert "not found" in response.json()["detail"].lower()
    
    def test_delete_nonexistent_task(self, client):
        """Test deleting a task that doesn't exist"""
        fake_id = str(uuid4())
        response = client.delete(f"/tasks/{fake_id}")
        assert response.status_code == 404
        assert "not found" in response.json()["detail"].lower()


class TestValidationErrors:
    """Test input validation and 422 errors"""
    
    def test_create_task_missing_title(self, client):
        """Test creating task without required title"""
        response = client.post("/tasks", json={
            "description": "No title provided"
        })
        assert response.status_code == 422
        assert "detail" in response.json()
    
    def test_create_task_empty_title(self, client):
        """Test creating task with empty title"""
        response = client.post("/tasks", json={"title": ""})
        assert response.status_code == 422
    
    def test_create_task_too_long_title(self, client):
        """Test creating task with title exceeding max length"""
        long_title = "A" * 201  # Max is 200
        response = client.post("/tasks", json={"title": long_title})
        assert response.status_code == 422
    
    def test_create_task_too_long_description(self, client):
        """Test creating task with description exceeding max length"""
        long_desc = "A" * 1001  # Max is 1000
        response = client.post("/tasks", json={
            "title": "Valid title",
            "description": long_desc
        })
        assert response.status_code == 422
    
    def test_create_task_invalid_status(self, client):
        """Test creating task with invalid status value"""
        response = client.post("/tasks", json={
            "title": "Test",
            "status": "invalid_status"
        })
        assert response.status_code == 422
    
    def test_update_task_invalid_data(self, client, sample_task_data):
        """Test updating task with invalid data"""
        # Create a task first
        create_response = client.post("/tasks", json=sample_task_data)
        task_id = create_response.json()["id"]
        
        # Try to update with invalid status
        response = client.put(f"/tasks/{task_id}", json={"status": "invalid"})
        assert response.status_code == 422


class TestInvalidUUIDs:
    """Test handling of invalid UUID formats"""
    
    def test_get_task_invalid_uuid(self, client):
        """Test getting task with invalid UUID format"""
        response = client.get("/tasks/not-a-valid-uuid")
        assert response.status_code == 422
    
    def test_update_task_invalid_uuid(self, client):
        """Test updating task with invalid UUID format"""
        response = client.put("/tasks/invalid-uuid", json={"title": "Test"})
        assert response.status_code == 422
    
    def test_delete_task_invalid_uuid(self, client):
        """Test deleting task with invalid UUID format"""
        response = client.delete("/tasks/bad-uuid")
        assert response.status_code == 422


class TestBoundaryConditions:
    """Test boundary conditions and edge values"""
    
    def test_create_task_minimum_title_length(self, client):
        """Test creating task with 1 character title"""
        response = client.post("/tasks", json={"title": "A"})
        assert response.status_code == 201
    
    def test_create_task_maximum_title_length(self, client):
        """Test creating task with maximum allowed title length"""
        max_title = "A" * 200
        response = client.post("/tasks", json={"title": max_title})
        assert response.status_code == 201
        assert len(response.json()["title"]) == 200
    
    def test_create_task_maximum_description_length(self, client):
        """Test creating task with maximum allowed description length"""
        max_desc = "B" * 1000
        response = client.post("/tasks", json={
            "title": "Test",
            "description": max_desc
        })
        assert response.status_code == 201
        assert len(response.json()["description"]) == 1000
    
    def test_create_task_null_description(self, client):
        """Test creating task with explicitly null description"""
        response = client.post("/tasks", json={
            "title": "Test",
            "description": None
        })
        assert response.status_code == 201
        assert response.json()["description"] is None


class TestTaskIdempotency:
    """Test that task IDs are unique and operations are consistent"""
    
    def test_task_ids_are_unique(self, client):
        """Test that each task gets a unique ID"""
        response1 = client.post("/tasks", json={"title": "Task 1"})
        response2 = client.post("/tasks", json={"title": "Task 2"})
        
        id1 = response1.json()["id"]
        id2 = response2.json()["id"]
        
        assert id1 != id2
    
    def test_update_preserves_id(self, client, sample_task_data):
        """Test that updating a task preserves its ID"""
        create_response = client.post("/tasks", json=sample_task_data)
        original_id = create_response.json()["id"]
        
        update_response = client.put(
            f"/tasks/{original_id}",
            json={"title": "Updated"}
        )
        updated_id = update_response.json()["id"]
        
        assert original_id == updated_id


class TestEmptyValueHandling:
    """Test handling of empty or whitespace values"""
    
    def test_update_task_empty_object(self, client, sample_task_data):
        """Test updating task with empty update object"""
        create_response = client.post("/tasks", json=sample_task_data)
        task_id = create_response.json()["id"]
        original_task = create_response.json()
        
        # Update with empty object
        response = client.put(f"/tasks/{task_id}", json={})
        assert response.status_code == 200
        
        # Task should remain unchanged except updated_at
        updated_task = response.json()
        assert updated_task["title"] == original_task["title"]
        assert updated_task["description"] == original_task["description"]
        assert updated_task["status"] == original_task["status"]


class TestConcurrentOperations:
    """Test behavior with multiple operations"""
    
    def test_delete_all_tasks_individually(self, client, create_sample_tasks):
        """Test deleting all tasks one by one"""
        tasks = create_sample_tasks(3)
        
        # Delete all tasks
        for task in tasks:
            response = client.delete(f"/tasks/{task['id']}")
            assert response.status_code == 204
        
        # Verify all tasks are gone
        response = client.get("/tasks")
        assert response.json() == []
    
    def test_multiple_updates_to_same_task(self, client, sample_task_data):
        """Test updating the same task multiple times"""
        create_response = client.post("/tasks", json=sample_task_data)
        task_id = create_response.json()["id"]
        
        # Perform multiple updates
        for i in range(5):
            response = client.put(
                f"/tasks/{task_id}",
                json={"title": f"Updated {i}"}
            )
            assert response.status_code == 200
            assert response.json()["title"] == f"Updated {i}"


class TestSpecialCharacters:
    """Test handling of special characters in input"""
    
    def test_task_with_special_characters_in_title(self, client):
        """Test creating task with special characters in title"""
        special_title = "Task: Review & Update! @2026 #urgent"
        response = client.post("/tasks", json={"title": special_title})
        assert response.status_code == 201
        assert response.json()["title"] == special_title
    
    def test_task_with_unicode_characters(self, client):
        """Test creating task with Unicode characters"""
        unicode_title = "任务: Tâche Aufgabe 🚀"
        response = client.post("/tasks", json={"title": unicode_title})
        assert response.status_code == 201
        assert response.json()["title"] == unicode_title
    
    def test_search_with_special_characters(self, client):
        """Test searching with special characters"""
        client.post("/tasks", json={"title": "Price: $100"})
        
        response = client.get("/tasks?search=$100")
        assert response.status_code == 200
        assert len(response.json()) == 1
