"""API routes for task management"""
from typing import List, Optional
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, Query, status
from app.models import Task, TaskCreate, TaskUpdate, TaskStatus
from app.service import TaskService
from app.repository import TaskRepository


# Singleton repository instance to persist data across requests
_repository = TaskRepository()


# Dependency injection for service
def get_task_service() -> TaskService:
    """Get task service instance with shared repository"""
    return TaskService(_repository)


# Create router
router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.post(
    "",
    response_model=Task,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new task"
)
def create_task(
    task_data: TaskCreate,
    service: TaskService = Depends(get_task_service)
) -> Task:
    """
    Create a new task with the following fields:
    - **title**: Task title (required, 1-200 characters)
    - **description**: Task description (optional, max 1000 characters)
    - **status**: Task status (todo/in_progress/done, default: todo)
    - **completed**: Completion flag (default: false)
    """
    return service.create_task(task_data)


@router.get(
    "",
    response_model=List[Task],
    summary="Get all tasks with optional filtering"
)
def get_tasks(
    completed: Optional[bool] = Query(None, description="Filter by completion status"),
    status: Optional[TaskStatus] = Query(None, description="Filter by task status"),
    search: Optional[str] = Query(None, description="Search in task title"),
    service: TaskService = Depends(get_task_service)
) -> List[Task]:
    """
    Retrieve all tasks with optional filtering:
    - **completed**: Filter by completion status (true/false)
    - **status**: Filter by task status (todo/in_progress/done)
    - **search**: Search for tasks by title (case-insensitive)
    
    Filters can be combined for more specific results.
    """
    return service.get_all_tasks(completed=completed, status=status, search=search)


@router.get(
    "/{task_id}",
    response_model=Task,
    summary="Get a specific task by ID"
)
def get_task(
    task_id: UUID,
    service: TaskService = Depends(get_task_service)
) -> Task:
    """
    Retrieve a specific task by its ID.
    Returns 404 if task not found.
    """
    task = service.get_task(task_id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found"
        )
    return task


@router.put(
    "/{task_id}",
    response_model=Task,
    summary="Update a task"
)
def update_task(
    task_id: UUID,
    task_data: TaskUpdate,
    service: TaskService = Depends(get_task_service)
) -> Task:
    """
    Update a task with new data.
    Only provided fields will be updated.
    Returns 404 if task not found.
    """
    task = service.update_task(task_id, task_data)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found"
        )
    return task


@router.delete(
    "/{task_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a task"
)
def delete_task(
    task_id: UUID,
    service: TaskService = Depends(get_task_service)
) -> None:
    """
    Delete a task by ID.
    Returns 204 on success, 404 if task not found.
    """
    deleted = service.delete_task(task_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found"
        )
