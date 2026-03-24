from __future__ import annotations

from datetime import datetime, timezone
from typing import Dict, List, Optional

from app.models import Task, TaskCreate, TaskStatus, TaskUpdate


class InMemoryTaskStore:
    """
    In-memory store for tasks.

    All operations are plain dict/list operations — no I/O, no database.
    Call `.clear()` to reset state between tests.
    """

    def __init__(self) -> None:
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    # ------------------------------------------------------------------ #
    # Write operations                                                     #
    # ------------------------------------------------------------------ #

    def create(self, data: TaskCreate) -> Task:
        task = Task(
            id=self._next_id,
            title=data.title,
            description=data.description,
            status=data.status,
            created_at=datetime.now(tz=timezone.utc),
        )
        self._tasks[task.id] = task
        self._next_id += 1
        return task

    def update(self, task_id: int, data: TaskUpdate) -> Optional[Task]:
        existing = self._tasks.get(task_id)
        if existing is None:
            return None

        # Merge only fields explicitly provided by the caller.
        updated_fields = existing.model_dump()
        patch = data.model_dump(exclude_unset=True)
        updated_fields.update(patch)

        # Restore created_at — it must never be mutated.
        updated_fields["created_at"] = existing.created_at

        updated_task = Task(**updated_fields)
        self._tasks[task_id] = updated_task
        return updated_task

    def delete(self, task_id: int) -> bool:
        if task_id not in self._tasks:
            return False
        del self._tasks[task_id]
        return True

    # ------------------------------------------------------------------ #
    # Read operations                                                      #
    # ------------------------------------------------------------------ #

    def get(self, task_id: int) -> Optional[Task]:
        return self._tasks.get(task_id)

    def list(self, status: Optional[TaskStatus] = None) -> List[Task]:
        tasks = list(self._tasks.values())
        if status is not None:
            tasks = [t for t in tasks if t.status == status]
        return tasks

    # ------------------------------------------------------------------ #
    # Utility                                                              #
    # ------------------------------------------------------------------ #

    def clear(self) -> None:
        """Reset all state. Used in tests to guarantee isolation."""
        self._tasks.clear()
        self._next_id = 1


# Module-level singleton imported by main.py.
# Tests override this attribute directly on the module to inject a clean store.
store = InMemoryTaskStore()
