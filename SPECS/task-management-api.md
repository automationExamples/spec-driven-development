# Feature Spec: Task Management API

## Goal
- Provide a RESTful API for managing tasks with full CRUD operations
- Enable users to organize, track, and filter tasks by status and priority
- Persist data in-memory with optional JSON file storage

## Scope
- In:
  - Create, read, update, delete tasks
  - List all tasks with filtering by status and priority
  - Search tasks by title or description
  - Data persistence (in-memory with file backup)
  - Input validation and error handling
- Out:
  - User authentication/authorization
  - Real-time notifications
  - Task assignments to multiple users
  - File attachments

## Requirements
- FastAPI framework for API implementation
- Pydantic models for request/response validation
- In-memory storage with JSON file persistence option
- RESTful endpoints following standard conventions
- Proper HTTP status codes and error responses

## Data Model
```
Task:
  - id: string (UUID)
  - title: string (required, 1-200 chars)
  - description: string (optional, max 2000 chars)
  - status: enum ["pending", "in_progress", "completed"]
  - priority: enum ["low", "medium", "high"]
  - created_at: datetime
  - updated_at: datetime
```

## API Endpoints
- POST /api/tasks - Create a new task
- GET /api/tasks - List all tasks (with optional filters)
- GET /api/tasks/{id} - Get a specific task
- PUT /api/tasks/{id} - Update a task
- DELETE /api/tasks/{id} - Delete a task
- GET /api/tasks/search - Search tasks by keyword

## Acceptance Criteria
- [x] POST /api/tasks creates a task and returns 201 with the created task
- [x] POST /api/tasks returns 422 for invalid input (missing title, invalid status)
- [x] GET /api/tasks returns all tasks with 200 status
- [x] GET /api/tasks?status=pending filters tasks by status
- [x] GET /api/tasks?priority=high filters tasks by priority
- [x] GET /api/tasks/{id} returns 200 with task details
- [x] GET /api/tasks/{id} returns 404 for non-existent task
- [x] PUT /api/tasks/{id} updates task and returns 200
- [x] PUT /api/tasks/{id} returns 404 for non-existent task
- [x] DELETE /api/tasks/{id} removes task and returns 204
- [x] DELETE /api/tasks/{id} returns 404 for non-existent task
- [x] GET /api/tasks/search?q=keyword returns matching tasks
- [x] All timestamps are automatically managed
- [x] API returns proper JSON error responses
