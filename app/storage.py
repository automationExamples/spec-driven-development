"""In-memory storage layer for Task Management API.

Provides a simple in-memory storage with optional JSON file persistence.
Designed for demonstration purposes - not production-ready.
"""

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

from app.models import Task, TaskCreate, TaskUpdate, TaskStatus, TaskPriority


class TaskStorage:
    """In-memory task storage with optional file persistence."""

    def __init__(self, persist_path: Optional[str] = None):
        """Initialize storage.
        
        Args:
            persist_path: Optional path to JSON file for persistence.
        """
        self._tasks: dict[str, Task] = {}
        self._persist_path = Path(persist_path) if persist_path else None
        
        if self._persist_path and self._persist_path.exists():
            self._load_from_file()

    def _load_from_file(self) -> None:
        """Load tasks from JSON file."""
        try:
            with open(self._persist_path, 'r') as f:
                data = json.load(f)
                for task_data in data:
                    task = Task(**task_data)
                    self._tasks[task.id] = task
        except (json.JSONDecodeError, IOError):
            pass  # Start fresh if file is corrupted

    def _save_to_file(self) -> None:
        """Save tasks to JSON file."""
        if self._persist_path:
            with open(self._persist_path, 'w') as f:
                tasks_data = [task.model_dump(mode='json') for task in self._tasks.values()]
                json.dump(tasks_data, f, indent=2, default=str)

    def create(self, task_data: TaskCreate) -> Task:
        """Create a new task."""
        task = Task(
            title=task_data.title,
            description=task_data.description,
            status=task_data.status,
            priority=task_data.priority
        )
        self._tasks[task.id] = task
        self._save_to_file()
        return task

    def get(self, task_id: str) -> Optional[Task]:
        """Get a task by ID."""
        return self._tasks.get(task_id)

    def get_all(
        self,
        status: Optional[TaskStatus] = None,
        priority: Optional[TaskPriority] = None
    ) -> list[Task]:
        """Get all tasks with optional filtering."""
        tasks = list(self._tasks.values())
        
        if status:
            tasks = [t for t in tasks if t.status == status]
        if priority:
            tasks = [t for t in tasks if t.priority == priority]
        
        # Sort by created_at descending (newest first)
        return sorted(tasks, key=lambda t: t.created_at, reverse=True)

    def search(self, query: str) -> list[Task]:
        """Search tasks by title or description."""
        query_lower = query.lower()
        results = []
        
        for task in self._tasks.values():
            if query_lower in task.title.lower():
                results.append(task)
            elif task.description and query_lower in task.description.lower():
                results.append(task)
        
        return sorted(results, key=lambda t: t.created_at, reverse=True)

    def update(self, task_id: str, task_data: TaskUpdate) -> Optional[Task]:
        """Update an existing task."""
        task = self._tasks.get(task_id)
        if not task:
            return None
        
        update_data = task_data.model_dump(exclude_unset=True)
        
        for field, value in update_data.items():
            setattr(task, field, value)
        
        task.updated_at = datetime.now(timezone.utc)
        self._tasks[task_id] = task
        self._save_to_file()
        return task

    def delete(self, task_id: str) -> bool:
        """Delete a task by ID."""
        if task_id in self._tasks:
            del self._tasks[task_id]
            self._save_to_file()
            return True
        return False

    def clear(self) -> None:
        """Clear all tasks (useful for testing)."""
        self._tasks.clear()
        self._save_to_file()


# Global storage instance - using a class to ensure single instance
class StorageManager:
    """Singleton manager for task storage."""
    _instance: Optional[TaskStorage] = None
    
    @classmethod
    def get(cls) -> TaskStorage:
        """Get or create the storage instance."""
        if cls._instance is None:
            cls._instance = TaskStorage()
        return cls._instance
    
    @classmethod
    def reset(cls) -> None:
        """Reset storage (for testing)."""
        cls._instance = TaskStorage()


def get_storage() -> TaskStorage:
    """Get the global storage instance."""
    return StorageManager.get()


def reset_storage() -> None:
    """Reset storage (for testing)."""
    StorageManager.reset()
