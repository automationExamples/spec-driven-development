"""Unit tests for Pydantic models.

Tests data validation, enum values, and model constraints.
"""

import pytest
from pydantic import ValidationError

from app.models import (
    TaskCreate,
    TaskUpdate,
    Task,
    TaskStatus,
    TaskPriority,
)


class TestTaskStatus:
    """Tests for TaskStatus enum."""

    def test_valid_statuses(self):
        """All valid status values should be accepted."""
        assert TaskStatus.PENDING == "pending"
        assert TaskStatus.IN_PROGRESS == "in_progress"
        assert TaskStatus.COMPLETED == "completed"

    def test_status_values(self):
        """Status enum should have exactly 3 values."""
        assert len(TaskStatus) == 3


class TestTaskPriority:
    """Tests for TaskPriority enum."""

    def test_valid_priorities(self):
        """All valid priority values should be accepted."""
        assert TaskPriority.LOW == "low"
        assert TaskPriority.MEDIUM == "medium"
        assert TaskPriority.HIGH == "high"

    def test_priority_values(self):
        """Priority enum should have exactly 3 values."""
        assert len(TaskPriority) == 3


class TestTaskCreate:
    """Tests for TaskCreate model validation."""

    def test_valid_task_minimal(self):
        """Task with only required fields should be valid."""
        task = TaskCreate(title="Test Task")
        assert task.title == "Test Task"
        assert task.description is None
        assert task.status == TaskStatus.PENDING
        assert task.priority == TaskPriority.MEDIUM

    def test_valid_task_full(self):
        """Task with all fields should be valid."""
        task = TaskCreate(
            title="Full Task",
            description="A detailed description",
            status=TaskStatus.IN_PROGRESS,
            priority=TaskPriority.HIGH
        )
        assert task.title == "Full Task"
        assert task.description == "A detailed description"
        assert task.status == TaskStatus.IN_PROGRESS
        assert task.priority == TaskPriority.HIGH

    def test_title_required(self):
        """Task without title should raise validation error."""
        with pytest.raises(ValidationError) as exc_info:
            TaskCreate()
        assert "title" in str(exc_info.value)

    def test_title_cannot_be_empty(self):
        """Empty title should raise validation error."""
        with pytest.raises(ValidationError):
            TaskCreate(title="")

    def test_title_cannot_be_whitespace(self):
        """Whitespace-only title should raise validation error."""
        with pytest.raises(ValidationError):
            TaskCreate(title="   ")

    def test_title_max_length(self):
        """Title exceeding 200 chars should raise validation error."""
        with pytest.raises(ValidationError):
            TaskCreate(title="x" * 201)

    def test_title_at_max_length(self):
        """Title at exactly 200 chars should be valid."""
        task = TaskCreate(title="x" * 200)
        assert len(task.title) == 200

    def test_description_max_length(self):
        """Description exceeding 2000 chars should raise validation error."""
        with pytest.raises(ValidationError):
            TaskCreate(title="Test", description="x" * 2001)

    def test_description_at_max_length(self):
        """Description at exactly 2000 chars should be valid."""
        task = TaskCreate(title="Test", description="x" * 2000)
        assert len(task.description) == 2000

    def test_invalid_status(self):
        """Invalid status should raise validation error."""
        with pytest.raises(ValidationError):
            TaskCreate(title="Test", status="invalid")

    def test_invalid_priority(self):
        """Invalid priority should raise validation error."""
        with pytest.raises(ValidationError):
            TaskCreate(title="Test", priority="invalid")

    def test_title_trimmed(self):
        """Title with surrounding whitespace should be trimmed."""
        task = TaskCreate(title="  Test Task  ")
        assert task.title == "Test Task"


class TestTaskUpdate:
    """Tests for TaskUpdate model validation."""

    def test_all_fields_optional(self):
        """Update with no fields should be valid."""
        update = TaskUpdate()
        assert update.title is None
        assert update.description is None
        assert update.status is None
        assert update.priority is None

    def test_partial_update(self):
        """Update with some fields should be valid."""
        update = TaskUpdate(title="New Title", status=TaskStatus.COMPLETED)
        assert update.title == "New Title"
        assert update.status == TaskStatus.COMPLETED

    def test_title_cannot_be_empty_when_provided(self):
        """Empty title when provided should raise validation error."""
        with pytest.raises(ValidationError):
            TaskUpdate(title="")

    def test_title_cannot_be_whitespace_when_provided(self):
        """Whitespace-only title when provided should raise validation error."""
        with pytest.raises(ValidationError):
            TaskUpdate(title="   ")


class TestTask:
    """Tests for Task model."""

    def test_auto_generated_id(self):
        """Task should have auto-generated UUID."""
        task = Task(title="Test")
        assert task.id is not None
        assert len(task.id) == 36  # UUID format

    def test_auto_generated_timestamps(self):
        """Task should have auto-generated timestamps."""
        task = Task(title="Test")
        assert task.created_at is not None
        assert task.updated_at is not None

    def test_unique_ids(self):
        """Each task should have a unique ID."""
        task1 = Task(title="Test 1")
        task2 = Task(title="Test 2")
        assert task1.id != task2.id
