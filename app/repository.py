"""Repository layer for data access - In-memory implementation"""
from datetime import datetime
from typing import Dict, List, Optional
from uuid import UUID
from app.models import Task, TaskCreate, TaskUpdate


class TaskRepository:
    """In-memory repository for task data management"""
    
    def __init__(self):
        """Initialize empty task storage"""
        self._tasks: Dict[UUID, Task] = {}
    
    def create(self, task_data: TaskCreate) -> Task:
        """Create a new task"""
        task = Task(**task_data.model_dump())
        self._tasks[task.id] = task
        return task
    
    def get_by_id(self, task_id: UUID) -> Optional[Task]:
        """Retrieve a task by ID"""
        return self._tasks.get(task_id)
    
    def get_all(self) -> List[Task]:
        """Retrieve all tasks"""
        return list(self._tasks.values())
    
    def update(self, task_id: UUID, task_data: TaskUpdate) -> Optional[Task]:
        """Update an existing task"""
        task = self._tasks.get(task_id)
        if not task:
            return None
        
        # Update only provided fields
        update_data = task_data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(task, field, value)
        
        # Update timestamp
        task.updated_at = datetime.utcnow()
        
        return task
    
    def delete(self, task_id: UUID) -> bool:
        """Delete a task by ID"""
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False
    
    def clear(self) -> None:
        """Clear all tasks (useful for testing)"""
        self._tasks.clear()
