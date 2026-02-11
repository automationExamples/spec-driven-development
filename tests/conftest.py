"""Pytest configuration and fixtures"""
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.repository import TaskRepository
from app.service import TaskService
from app.routes import get_task_service


# Create a fresh repository for each test
@pytest.fixture
def task_repository():
    """Provide a fresh task repository for each test"""
    repo = TaskRepository()
    yield repo
    repo.clear()


@pytest.fixture
def task_service(task_repository):
    """Provide a task service with a fresh repository"""
    return TaskService(task_repository)


@pytest.fixture
def client(task_service):
    """Provide a test client with dependency override"""
    # Override the dependency to use our test service
    app.dependency_overrides[get_task_service] = lambda: task_service
    
    with TestClient(app) as test_client:
        yield test_client
    
    # Clean up
    app.dependency_overrides.clear()


@pytest.fixture
def sample_task_data():
    """Provide sample task data for testing"""
    return {
        "title": "Test Task",
        "description": "This is a test task",
        "status": "todo",
        "completed": False
    }


@pytest.fixture
def create_sample_tasks(client):
    """Helper fixture to create multiple sample tasks"""
    def _create_tasks(count=3):
        tasks = []
        for i in range(count):
            task_data = {
                "title": f"Task {i+1}",
                "description": f"Description for task {i+1}",
                "status": ["todo", "in_progress", "done"][i % 3],
                "completed": i % 2 == 0
            }
            response = client.post("/tasks", json=task_data)
            tasks.append(response.json())
        return tasks
    
    return _create_tasks
