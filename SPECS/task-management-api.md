# Feature Spec: Task Management API

## Goal
- Build a RESTful backend API for managing tasks
- Provide CRUD operations (Create, Read, Update, Delete) for tasks
- Include data persistence (in-memory storage)
- Create a comprehensive test suite

## Scope
- In:
  - REST API endpoints for task management
  - Task model with id, title, description, status, and created_at fields
  - In-memory data storage
  - Test suite with unit and integration tests
  - API documentation
- Out:
  - Frontend UI
  - Database persistence (using in-memory storage instead)
  - Authentication/Authorization
  - Advanced features like filtering, pagination

## Requirements
- API must be built using Python and Flask framework
- All endpoints must return JSON responses
- Tasks should have: id (auto-generated), title (required), description (optional), status (default: "pending"), created_at (timestamp)
- API should handle errors gracefully with appropriate HTTP status codes
- Tests must cover all endpoints and edge cases
- Application must run locally with simple setup

## Acceptance Criteria
- [ ] POST /api/tasks - Create a new task
- [ ] GET /api/tasks - List all tasks
- [ ] GET /api/tasks/{id} - Get a specific task by ID
- [ ] PUT /api/tasks/{id} - Update a task by ID
- [ ] DELETE /api/tasks/{id} - Delete a task by ID
- [ ] All endpoints return appropriate HTTP status codes (200, 201, 404, 400)
- [ ] Test suite covers all endpoints with success and error cases
- [ ] Application can be run with simple command (e.g., `python app.py` or `flask run`)
- [ ] README includes setup and run instructions
- [ ] Tests can be run with a simple command (e.g., `pytest`)
