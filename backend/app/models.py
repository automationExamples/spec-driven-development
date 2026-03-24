from __future__ import annotations

import enum
from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class TaskStatus(str, enum.Enum):
    pending = "pending"
    in_progress = "in_progress"
    done = "done"


class TaskCreate(BaseModel):
    """Request body for creating a task."""

    title: str = Field(..., min_length=1, description="Short title for the task")
    description: Optional[str] = Field(default=None, description="Optional longer description")
    status: TaskStatus = Field(default=TaskStatus.pending)


class TaskUpdate(BaseModel):
    """Request body for updating a task (all fields optional — partial update)."""

    title: Optional[str] = Field(default=None, min_length=1)
    description: Optional[str] = Field(default=None)
    status: Optional[TaskStatus] = Field(default=None)


class Task(BaseModel):
    """Full task representation returned by the API."""

    id: int
    title: str
    description: Optional[str]
    status: TaskStatus
    created_at: datetime

    model_config = {"from_attributes": True}
