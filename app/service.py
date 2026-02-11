"""Service layer for business logic"""
from typing import List, Optional
from uuid import UUID
from app.models import Task, TaskCreate, TaskUpdate, TaskStatus
from app.repository import TaskRepository


class TaskService:
    """Service for task management business logic"""
    
    def __init__(self, repository: TaskRepository):
        """Initialize service with repository"""
        self.repository = repository
    
    def create_task(self, task_data: TaskCreate) -> Task:
        """Create a new task"""
        return self.repository.create(task_data)
    
    def get_task(self, task_id: UUID) -> Optional[Task]:
        """Get a task by ID"""
        return self.repository.get_by_id(task_id)
    
    def get_all_tasks(
        self,
        completed: Optional[bool] = None,
        status: Optional[TaskStatus] = None,
        search: Optional[str] = None
    ) -> List[Task]:
        """
        Get all tasks with optional filtering
        
        Args:
            completed: Filter by completion status
            status: Filter by task status
            search: Search in task title (case-insensitive)
        
        Returns:
            List of tasks matching the filters
        """
        tasks = self.repository.get_all()
        
        # Apply filters
        if completed is not None:
            tasks = [t for t in tasks if t.completed == completed]
        
        if status is not None:
            tasks = [t for t in tasks if t.status == status]
        
        if search is not None:
            search_lower = search.lower()
            tasks = [t for t in tasks if search_lower in t.title.lower()]
        
        return tasks
    
    def update_task(self, task_id: UUID, task_data: TaskUpdate) -> Optional[Task]:
        """Update a task"""
        return self.repository.update(task_id, task_data)
    
    def delete_task(self, task_id: UUID) -> bool:
        """Delete a task"""
        return self.repository.delete(task_id)
