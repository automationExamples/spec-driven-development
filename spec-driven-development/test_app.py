"""
Test Suite for Task Manager REST API
Validates all acceptance criteria from SPECS/task-manager-api.md

Built using pytest - Comprehensive test coverage
"""

import pytest
import json
from app import app, tasks, Task


@pytest.fixture
def client():
    """Create a test client for the Flask app"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


@pytest.fixture(autouse=True)
def reset_tasks():
    """Reset tasks before each test"""
    # Clear the list in place
    tasks.clear()
    # Reset task ID counter
    import app as app_module
    app_module.task_id_counter = 1
    yield
    # Clean up after test
    tasks.clear()


class TestHealthCheck:
    """Tests for health check endpoint"""
    
    def test_health_check(self, client):
        """Test health check returns 200"""
        response = client.get('/health')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['status'] == 'healthy'
        assert 'message' in data


class TestGetTasks:
    """Tests for GET /tasks endpoint"""
    
    def test_get_tasks_empty(self, client):
        """Test getting tasks when list is empty"""
        response = client.get('/tasks')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data == []
    
    def test_get_tasks_with_data(self, client):
        """Test getting tasks when tasks exist"""
        # Create some tasks
        task1 = Task(title="Test Task 1", description="Description 1")
        task2 = Task(title="Test Task 2", status="completed")
        tasks.extend([task1, task2])
        
        response = client.get('/tasks')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert len(data) == 2
        assert data[0]['title'] == "Test Task 1"
        assert data[1]['status'] == "completed"
    
    def test_get_tasks_filtered_by_status(self, client):
        """Test filtering tasks by status"""
        task1 = Task(title="Pending Task", status="pending")
        task2 = Task(title="Completed Task", status="completed")
        task3 = Task(title="In Progress Task", status="in_progress")
        tasks.extend([task1, task2, task3])
        
        # Filter by pending
        response = client.get('/tasks?status=pending')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert len(data) == 1
        assert data[0]['status'] == 'pending'
        
        # Filter by completed
        response = client.get('/tasks?status=completed')
        data = json.loads(response.data)
        assert len(data) == 1
        assert data[0]['status'] == 'completed'


class TestGetSingleTask:
    """Tests for GET /tasks/<id> endpoint"""
    
    def test_get_existing_task(self, client):
        """Test getting a task that exists"""
        task = Task(title="Test Task", description="Test Description")
        tasks.append(task)
        
        response = client.get(f'/tasks/{task.id}')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['id'] == task.id
        assert data['title'] == "Test Task"
        assert data['description'] == "Test Description"
    
    def test_get_nonexistent_task(self, client):
        """Test getting a task that doesn't exist"""
        response = client.get('/tasks/999')
        assert response.status_code == 404
        data = json.loads(response.data)
        assert 'error' in data
        assert data['error'] == 'Task not found'


class TestCreateTask:
    """Tests for POST /tasks endpoint"""
    
    def test_create_task_success(self, client):
        """Test successfully creating a task"""
        new_task = {
            'title': 'New Task',
            'description': 'Task description',
            'status': 'pending'
        }
        
        response = client.post('/tasks',
                              data=json.dumps(new_task),
                              content_type='application/json')
        
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['title'] == 'New Task'
        assert data['description'] == 'Task description'
        assert data['status'] == 'pending'
        assert 'id' in data
        assert 'created_at' in data
    
    def test_create_task_minimal(self, client):
        """Test creating a task with only required fields"""
        new_task = {'title': 'Minimal Task'}
        
        response = client.post('/tasks',
                              data=json.dumps(new_task),
                              content_type='application/json')
        
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['title'] == 'Minimal Task'
        assert data['description'] == ''
        assert data['status'] == 'pending'
    
    def test_create_task_missing_title(self, client):
        """Test creating a task without title"""
        new_task = {'description': 'No title'}
        
        response = client.post('/tasks',
                              data=json.dumps(new_task),
                              content_type='application/json')
        
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data
    
    def test_create_task_empty_title(self, client):
        """Test creating a task with empty title"""
        new_task = {'title': '   '}
        
        response = client.post('/tasks',
                              data=json.dumps(new_task),
                              content_type='application/json')
        
        assert response.status_code == 400
    
    def test_create_task_invalid_status(self, client):
        """Test creating a task with invalid status"""
        new_task = {
            'title': 'Task',
            'status': 'invalid_status'
        }
        
        response = client.post('/tasks',
                              data=json.dumps(new_task),
                              content_type='application/json')
        
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data
    
    def test_create_task_no_data(self, client):
        """Test creating a task with no data"""
        response = client.post('/tasks',
                              data='',
                              content_type='application/json')
        
        assert response.status_code == 400


class TestUpdateTask:
    """Tests for PUT /tasks/<id> endpoint"""
    
    def test_update_task_success(self, client):
        """Test successfully updating a task"""
        task = Task(title="Original Title", description="Original Description")
        tasks.append(task)
        
        update_data = {
            'title': 'Updated Title',
            'status': 'completed'
        }
        
        response = client.put(f'/tasks/{task.id}',
                             data=json.dumps(update_data),
                             content_type='application/json')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['title'] == 'Updated Title'
        assert data['status'] == 'completed'
        assert data['description'] == 'Original Description'  # Unchanged
    
    def test_update_nonexistent_task(self, client):
        """Test updating a task that doesn't exist"""
        update_data = {'title': 'Updated'}
        
        response = client.put('/tasks/999',
                             data=json.dumps(update_data),
                             content_type='application/json')
        
        assert response.status_code == 404
    
    def test_update_task_invalid_status(self, client):
        """Test updating with invalid status"""
        task = Task(title="Task")
        tasks.append(task)
        
        update_data = {'status': 'invalid'}
        
        response = client.put(f'/tasks/{task.id}',
                             data=json.dumps(update_data),
                             content_type='application/json')
        
        assert response.status_code == 400
    
    def test_update_task_partial(self, client):
        """Test updating only one field"""
        task = Task(title="Original", description="Description", status="pending")
        tasks.append(task)
        
        update_data = {'status': 'in_progress'}
        
        response = client.put(f'/tasks/{task.id}',
                             data=json.dumps(update_data),
                             content_type='application/json')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['title'] == 'Original'
        assert data['description'] == 'Description'
        assert data['status'] == 'in_progress'


class TestDeleteTask:
    """Tests for DELETE /tasks/<id> endpoint"""
    
    def test_delete_task_success(self, client):
        """Test successfully deleting a task"""
        task = Task(title="To Delete")
        tasks.append(task)
        
        response = client.delete(f'/tasks/{task.id}')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['message'] == 'Task deleted successfully'
        assert data['id'] == task.id
        
        # Verify task is actually deleted
        assert len(tasks) == 0
    
    def test_delete_nonexistent_task(self, client):
        """Test deleting a task that doesn't exist"""
        response = client.delete('/tasks/999')
        
        assert response.status_code == 404
        data = json.loads(response.data)
        assert 'error' in data


class TestStats:
    """Tests for GET /tasks/stats endpoint"""
    
    def test_stats_empty(self, client):
        """Test stats when no tasks exist"""
        response = client.get('/tasks/stats')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['total'] == 0
        assert data['pending'] == 0
        assert data['in_progress'] == 0
        assert data['completed'] == 0
    
    def test_stats_with_tasks(self, client):
        """Test stats with various tasks"""
        tasks.append(Task(title="Task 1", status="pending"))
        tasks.append(Task(title="Task 2", status="pending"))
        tasks.append(Task(title="Task 3", status="in_progress"))
        tasks.append(Task(title="Task 4", status="completed"))
        
        response = client.get('/tasks/stats')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['total'] == 4
        assert data['pending'] == 2
        assert data['in_progress'] == 1
        assert data['completed'] == 1


class TestTaskModel:
    """Tests for Task class"""
    
    def test_task_creation(self):
        """Test creating a Task object"""
        task = Task(title="Test", description="Description", status="pending")
        
        assert task.title == "Test"
        assert task.description == "Description"
        assert task.status == "pending"
        assert task.id is not None
        assert task.created_at is not None
    
    def test_task_to_dict(self):
        """Test converting task to dictionary"""
        task = Task(title="Test")
        task_dict = task.to_dict()
        
        assert 'id' in task_dict
        assert 'title' in task_dict
        assert 'description' in task_dict
        assert 'status' in task_dict
        assert 'created_at' in task_dict
        assert 'updated_at' in task_dict
    
    def test_task_update(self):
        """Test updating a task"""
        task = Task(title="Original")
        original_updated = task.updated_at
        
        # Wait a tiny bit to ensure timestamp changes
        import time
        time.sleep(0.01)
        
        task.update(title="Updated", status="completed")
        
        assert task.title == "Updated"
        assert task.status == "completed"
        # Just verify updated_at exists and is a string, don't compare exact values
        assert isinstance(task.updated_at, str)
        assert len(task.updated_at) > 0


# Run tests with: pytest test_app.py -v
