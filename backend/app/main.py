from __future__ import annotations

from typing import List, Optional

from fastapi import FastAPI, HTTPException, Query, status, Response
from fastapi.middleware.cors import CORSMiddleware

# Import the module (not the attribute) so that test-time reassignments of
# `app.storage.store` are visible to route handlers at call time.
import app.storage as storage_module
from app.models import Task, TaskCreate, TaskStatus, TaskUpdate

app = FastAPI(
    title="Task Manager API",
    description=(
        "A simple task management REST API built with FastAPI. "
        "Spec-driven development assessment submission."
    ),
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/", include_in_schema=False)
def read_root():
    return {
        "message": "Task Manager API is online",
        "docs": "Visit /docs for interactive Swagger UI",
        "status": "healthy"
    }

# --------------------------------------------------------------------------- #
# Helper                                                                       #
# --------------------------------------------------------------------------- #
# --------------------------------------------------------------------------- #
# Helper                                                                       #
# --------------------------------------------------------------------------- #

def _get_or_404(task_id: int) -> Task:
    task = storage_module.store.get(task_id)
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id={task_id} not found.",
        )
    return task


# --------------------------------------------------------------------------- #
# Routes                                                                       #
# --------------------------------------------------------------------------- #

@app.post(
    "/tasks",
    response_model=Task,
    status_code=status.HTTP_201_CREATED,
    summary="Create a task",
)
def create_task(body: TaskCreate) -> Task:
    return storage_module.store.create(body)


@app.get(
    "/tasks",
    response_model=List[Task],
    summary="List all tasks, optionally filtered by status",
)
def list_tasks(
    status: Optional[TaskStatus] = Query(
        default=None,
        description="Filter by status (pending | in_progress | done)",
    ),
) -> List[Task]:
    return storage_module.store.list(status=status)


@app.get(
    "/tasks/{task_id}",
    response_model=Task,
    summary="Get a single task by ID",
)
def get_task(task_id: int) -> Task:
    return _get_or_404(task_id)


@app.put(
    "/tasks/{task_id}",
    response_model=Task,
    summary="Partially update a task",
)
def update_task(task_id: int, body: TaskUpdate) -> Task:
    updated = storage_module.store.update(task_id, body)
    if updated is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id={task_id} not found.",
        )
    return updated


@app.delete(
    "/tasks/{task_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a task",
)
def delete_task(task_id: int):
    deleted = storage_module.store.delete(task_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id={task_id} not found.",
        )
    return Response(status_code=status.HTTP_204_NO_CONTENT)
