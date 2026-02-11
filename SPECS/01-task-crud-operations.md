# Feature Spec: Task CRUD Operations

## Goal
- Provide a RESTful API for creating, reading, updating, and deleting tasks
- Enable users to manage their task list through HTTP endpoints

## Scope
- In:
  - Create new tasks with title, description, and status
  - Retrieve individual tasks by ID
  - Retrieve all tasks
  - Update task fields (title, description, status, completion)
  - Delete tasks by ID
  - In-memory data persistence
  - Unique task IDs generation
- Out:
  - Database persistence (future enhancement)
  - User authentication/authorization
  - Task assignment to multiple users
  - Task attachments or comments

## Requirements
- FastAPI framework for REST API
- Pydantic models for request/response validation
- HTTP status codes following REST conventions
- Task model with fields: id, title, description, status, completed, created_at, updated_at
- Repository pattern for data access abstraction
- Service layer for business logic

## Acceptance Criteria
- [x] POST /tasks creates a new task and returns 201 with task details
- [x] GET /tasks returns 200 with list of all tasks
- [x] GET /tasks/{id} returns 200 with single task or 404 if not found
- [x] PUT /tasks/{id} updates a task and returns 200 with updated task or 404 if not found
- [x] DELETE /tasks/{id} removes a task and returns 204 or 404 if not found
- [x] Tasks have unique auto-generated IDs (UUID)
- [x] Tasks have timestamps for created_at and updated_at
- [x] Invalid input returns 422 with validation errors
- [x] API returns proper JSON responses
