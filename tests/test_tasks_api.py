"""API endpoint tests for task management"""
import pytest
from uuid import uuid4


class TestHealthCheck:
    """Test health check endpoint"""
    
    def test_root_endpoint(self, client):
        """Test root health check endpoint"""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert "version" in data


class TestCreateTask:
    """Test task creation endpoint"""
    
    def test_create_task_success(self, client, sample_task_data):
        """Test successful task creation"""
        response = client.post("/tasks", json=sample_task_data)
        assert response.status_code == 201
        
        data = response.json()
        assert data["title"] == sample_task_data["title"]
        assert data["description"] == sample_task_data["description"]
        assert data["status"] == sample_task_data["status"]
        assert data["completed"] == sample_task_data["completed"]
        assert "id" in data
        assert "created_at" in data
        assert "updated_at" in data
    
    def test_create_minimal_task(self, client):
        """Test creating task with only required fields"""
        response = client.post("/tasks", json={"title": "Minimal Task"})
        assert response.status_code == 201
        
        data = response.json()
        assert data["title"] == "Minimal Task"
        assert data["description"] is None
        assert data["status"] == "todo"
        assert data["completed"] is False
    
    def test_create_task_with_different_statuses(self, client):
        """Test creating tasks with different status values"""
        statuses = ["todo", "in_progress", "done"]
        
        for status in statuses:
            response = client.post("/tasks", json={
                "title": f"Task with {status}",
                "status": status
            })
            assert response.status_code == 201
            assert response.json()["status"] == status


class TestGetAllTasks:
    """Test get all tasks endpoint"""
    
    def test_get_all_tasks_empty(self, client):
        """Test getting tasks when none exist"""
        response = client.get("/tasks")
        assert response.status_code == 200
        assert response.json() == []
    
    def test_get_all_tasks(self, client, create_sample_tasks):
        """Test getting all tasks"""
        created_tasks = create_sample_tasks(3)
        
        response = client.get("/tasks")
        assert response.status_code == 200
        
        tasks = response.json()
        assert len(tasks) == 3
        
        # Verify all created tasks are returned
        task_ids = {task["id"] for task in tasks}
        created_ids = {task["id"] for task in created_tasks}
        assert task_ids == created_ids


class TestGetTaskById:
    """Test get single task by ID endpoint"""
    
    def test_get_task_by_id_success(self, client, sample_task_data):
        """Test successfully getting a task by ID"""
        # Create a task first
        create_response = client.post("/tasks", json=sample_task_data)
        created_task = create_response.json()
        task_id = created_task["id"]
        
        # Get the task
        response = client.get(f"/tasks/{task_id}")
        assert response.status_code == 200
        
        data = response.json()
        assert data["id"] == task_id
        assert data["title"] == sample_task_data["title"]


class TestUpdateTask:
    """Test task update endpoint"""
    
    def test_update_task_success(self, client, sample_task_data):
        """Test successfully updating a task"""
        # Create a task first
        create_response = client.post("/tasks", json=sample_task_data)
        task_id = create_response.json()["id"]
        
        # Update the task
        update_data = {
            "title": "Updated Task",
            "completed": True,
            "status": "done"
        }
        response = client.put(f"/tasks/{task_id}", json=update_data)
        assert response.status_code == 200
        
        data = response.json()
        assert data["title"] == "Updated Task"
        assert data["completed"] is True
        assert data["status"] == "done"
        assert data["id"] == task_id
    
    def test_update_task_partial(self, client, sample_task_data):
        """Test updating only some fields"""
        # Create a task
        create_response = client.post("/tasks", json=sample_task_data)
        created_task = create_response.json()
        task_id = created_task["id"]
        
        # Update only title
        response = client.put(f"/tasks/{task_id}", json={"title": "New Title"})
        assert response.status_code == 200
        
        data = response.json()
        assert data["title"] == "New Title"
        # Other fields should remain unchanged
        assert data["description"] == sample_task_data["description"]
        assert data["status"] == sample_task_data["status"]


class TestDeleteTask:
    """Test task deletion endpoint"""
    
    def test_delete_task_success(self, client, sample_task_data):
        """Test successfully deleting a task"""
        # Create a task
        create_response = client.post("/tasks", json=sample_task_data)
        task_id = create_response.json()["id"]
        
        # Delete the task
        response = client.delete(f"/tasks/{task_id}")
        assert response.status_code == 204
        
        # Verify task no longer exists
        get_response = client.get(f"/tasks/{task_id}")
        assert get_response.status_code == 404


class TestTaskFiltering:
    """Test task filtering and search functionality"""
    
    def test_filter_by_completed_true(self, client, create_sample_tasks):
        """Test filtering by completed status (true)"""
        create_sample_tasks(5)
        
        response = client.get("/tasks?completed=true")
        assert response.status_code == 200
        
        tasks = response.json()
        assert all(task["completed"] is True for task in tasks)
    
    def test_filter_by_completed_false(self, client, create_sample_tasks):
        """Test filtering by completed status (false)"""
        create_sample_tasks(5)
        
        response = client.get("/tasks?completed=false")
        assert response.status_code == 200
        
        tasks = response.json()
        assert all(task["completed"] is False for task in tasks)
    
    def test_filter_by_status(self, client):
        """Test filtering by task status"""
        # Create tasks with different statuses
        client.post("/tasks", json={"title": "Todo Task", "status": "todo"})
        client.post("/tasks", json={"title": "In Progress", "status": "in_progress"})
        client.post("/tasks", json={"title": "Done Task", "status": "done"})
        
        # Filter by status
        response = client.get("/tasks?status=todo")
        assert response.status_code == 200
        
        tasks = response.json()
        assert len(tasks) == 1
        assert tasks[0]["status"] == "todo"
    
    def test_search_by_title(self, client):
        """Test searching tasks by title"""
        client.post("/tasks", json={"title": "Buy groceries"})
        client.post("/tasks", json={"title": "Buy coffee"})
        client.post("/tasks", json={"title": "Read book"})
        
        response = client.get("/tasks?search=buy")
        assert response.status_code == 200
        
        tasks = response.json()
        assert len(tasks) == 2
        assert all("buy" in task["title"].lower() for task in tasks)
    
    def test_search_case_insensitive(self, client):
        """Test that search is case-insensitive"""
        client.post("/tasks", json={"title": "Important Meeting"})
        
        response = client.get("/tasks?search=important")
        assert response.status_code == 200
        assert len(response.json()) == 1
        
        response = client.get("/tasks?search=IMPORTANT")
        assert response.status_code == 200
        assert len(response.json()) == 1
    
    def test_combined_filters(self, client):
        """Test combining multiple filters"""
        client.post("/tasks", json={
            "title": "Complete report",
            "status": "done",
            "completed": True
        })
        client.post("/tasks", json={
            "title": "Complete analysis",
            "status": "todo",
            "completed": False
        })
        
        response = client.get("/tasks?completed=true&status=done")
        assert response.status_code == 200
        
        tasks = response.json()
        assert len(tasks) == 1
        assert tasks[0]["completed"] is True
        assert tasks[0]["status"] == "done"
    
    def test_filter_no_matches(self, client, create_sample_tasks):
        """Test filtering with no matching results"""
        create_sample_tasks(3)
        
        response = client.get("/tasks?search=nonexistentquery")
        assert response.status_code == 200
        assert response.json() == []
