"""Task API router.

Implements all CRUD endpoints for task management.
"""

from typing import Optional

from fastapi import APIRouter, HTTPException, Query, status

from app.models import (
    Task,
    TaskCreate,
    TaskUpdate,
    TaskResponse,
    TaskListResponse,
    TaskStatus,
    TaskPriority,
)
from app.storage import get_storage

router = APIRouter(prefix="/api/tasks", tags=["tasks"])


@router.post("", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(task_data: TaskCreate) -> Task:
    """Create a new task.
    
    Args:
        task_data: Task creation data including title, description, status, priority.
    
    Returns:
        The created task with generated ID and timestamps.
    """
    storage = get_storage()
    return storage.create(task_data)


@router.get("", response_model=TaskListResponse)
def list_tasks(
    status: Optional[TaskStatus] = Query(None, description="Filter by status"),
    priority: Optional[TaskPriority] = Query(None, description="Filter by priority")
) -> TaskListResponse:
    """List all tasks with optional filtering.
    
    Args:
        status: Optional status filter (pending, in_progress, completed).
        priority: Optional priority filter (low, medium, high).
    
    Returns:
        List of tasks matching the filters.
    """
    storage = get_storage()
    tasks = storage.get_all(status=status, priority=priority)
    return TaskListResponse(tasks=tasks, total=len(tasks))


@router.get("/search", response_model=TaskListResponse)
def search_tasks(
    q: str = Query(..., min_length=1, description="Search query")
) -> TaskListResponse:
    """Search tasks by title or description.
    
    Args:
        q: Search query string.
    
    Returns:
        List of tasks matching the search query.
    """
    storage = get_storage()
    tasks = storage.search(q)
    return TaskListResponse(tasks=tasks, total=len(tasks))


@router.get("/{task_id}", response_model=TaskResponse)
def get_task(task_id: str) -> Task:
    """Get a specific task by ID.
    
    Args:
        task_id: The unique task identifier.
    
    Returns:
        The task details.
    
    Raises:
        HTTPException: 404 if task not found.
    """
    storage = get_storage()
    task = storage.get(task_id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id '{task_id}' not found"
        )
    return task


@router.put("/{task_id}", response_model=TaskResponse)
def update_task(task_id: str, task_data: TaskUpdate) -> Task:
    """Update an existing task.
    
    Args:
        task_id: The unique task identifier.
        task_data: Fields to update.
    
    Returns:
        The updated task.
    
    Raises:
        HTTPException: 404 if task not found.
    """
    storage = get_storage()
    task = storage.update(task_id, task_data)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id '{task_id}' not found"
        )
    return task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: str) -> None:
    """Delete a task.
    
    Args:
        task_id: The unique task identifier.
    
    Raises:
        HTTPException: 404 if task not found.
    """
    storage = get_storage()
    if not storage.delete(task_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id '{task_id}' not found"
        )
