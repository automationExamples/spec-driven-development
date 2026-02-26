"""Pytest fixtures and configuration.

Provides test client and storage reset fixtures for isolated testing.
"""

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.storage import reset_storage, get_storage


@pytest.fixture(autouse=True)
def clean_storage():
    """Reset storage before each test for isolation."""
    reset_storage()
    yield
    reset_storage()


@pytest.fixture
def client():
    """Provide a test client for API testing."""
    # Ensure storage is initialized before client is used
    get_storage()
    return TestClient(app)


@pytest.fixture
def sample_task_data():
    """Provide sample task data for testing."""
    return {
        "title": "Test Task",
        "description": "This is a test task description",
        "status": "pending",
        "priority": "medium"
    }


@pytest.fixture
def sample_task(client, sample_task_data):
    """Create and return a sample task."""
    response = client.post("/api/tasks", json=sample_task_data)
    return response.json()
