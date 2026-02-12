# Feature Specification: Task Manager REST API

**Status:** In Progress  
**Created:** 2026-02-11  
**Author:** Kavitha Pulipati (using Claude AI)  
**Version:** 1.0

---

## Overview

A RESTful API for managing tasks with full CRUD operations. This backend-only application demonstrates spec-driven development using AI code generation tools.

---

## Feature Description

### Core Functionality
- Create, read, update, and delete tasks
- Filter tasks by status
- View task statistics
- Persist tasks in memory

### Business Value
- Provides a working example of REST API design
- Demonstrates effective use of AI code generation
- Shows comprehensive test coverage
- Exhibits clean, maintainable code structure

---

## Domain Model

### Task Entity

```python
class Task:
    id: int              # Auto-generated, unique identifier
    title: str           # Required, non-empty task title
    description: str     # Optional task description (default: "")
    status: str          # Enum: "pending" | "in_progress" | "completed"
    created_at: str      # ISO 8601 datetime, auto-generated
    updated_at: str      # ISO 8601 datetime, auto-updated on changes
```

### Status Values

| Status | Description |
|--------|-------------|
| `pending` | Task not yet started (default) |
| `in_progress` | Task currently being worked on |
| `completed` | Task finished |

---

## API Endpoints

### 1. Health Check

**Endpoint:** `GET /health`

**Purpose:** Verify API availability

**Request:** None

**Response:**
```json
{
  "status": "healthy",
  "message": "Task Manager API is running"
}
```

**Status Codes:**
- `200 OK` - API is running

---

### 2. List All Tasks

**Endpoint:** `GET /tasks`

**Purpose:** Retrieve all tasks with optional filtering

**Query Parameters:**
- `status` (optional): Filter by status (`pending`, `in_progress`, `completed`)

**Request Examples:**
- `GET /tasks` - Get all tasks
- `GET /tasks?status=pending` - Get only pending tasks

**Response:**
```json
[
  {
    "id": 1,
    "title": "Complete assessment",
    "description": "Finish coding task",
    "status": "in_progress",
    "created_at": "2026-02-11T20:00:00.000000",
    "updated_at": "2026-02-11T20:00:00.000000"
  }
]
```

**Status Codes:**
- `200 OK` - Tasks retrieved successfully

---

### 3. Get Single Task

**Endpoint:** `GET /tasks/{id}`

**Purpose:** Retrieve a specific task by ID

**Path Parameters:**
- `id` (integer): Task identifier

**Success Response:**
```json
{
  "id": 1,
  "title": "Task title",
  "description": "Task description",
  "status": "pending",
  "created_at": "2026-02-11T20:00:00.000000",
  "updated_at": "2026-02-11T20:00:00.000000"
}
```

**Error Response:**
```json
{
  "error": "Task not found"
}
```

**Status Codes:**
- `200 OK` - Task found
- `404 Not Found` - Task does not exist

---

### 4. Create Task

**Endpoint:** `POST /tasks`

**Purpose:** Create a new task

**Request Body:**
```json
{
  "title": "Task title",          // Required, non-empty
  "description": "Description",   // Optional
  "status": "pending"             // Optional, default: "pending"
}
```

**Success Response:**
```json
{
  "id": 4,
  "title": "Task title",
  "description": "Description",
  "status": "pending",
  "created_at": "2026-02-11T20:05:00.000000",
  "updated_at": "2026-02-11T20:05:00.000000"
}
```

**Error Responses:**
```json
// Missing or empty title
{
  "error": "Title is required"
}

// Invalid status
{
  "error": "Invalid status. Must be: pending, in_progress, or completed"
}
```

**Status Codes:**
- `201 Created` - Task created successfully
- `400 Bad Request` - Invalid input

---

### 5. Update Task

**Endpoint:** `PUT /tasks/{id}`

**Purpose:** Update an existing task

**Path Parameters:**
- `id` (integer): Task identifier

**Request Body:**
```json
{
  "title": "Updated title",       // Optional
  "description": "Updated desc",  // Optional
  "status": "completed"           // Optional
}
```

**Success Response:**
```json
{
  "id": 1,
  "title": "Updated title",
  "description": "Updated description",
  "status": "completed",
  "created_at": "2026-02-11T20:00:00.000000",
  "updated_at": "2026-02-11T20:10:00.000000"
}
```

**Status Codes:**
- `200 OK` - Task updated successfully
- `404 Not Found` - Task does not exist
- `400 Bad Request` - Invalid input

---

### 6. Delete Task

**Endpoint:** `DELETE /tasks/{id}`

**Purpose:** Remove a task

**Path Parameters:**
- `id` (integer): Task identifier

**Success Response:**
```json
{
  "message": "Task deleted successfully",
  "id": 1
}
```

**Status Codes:**
- `200 OK` - Task deleted successfully
- `404 Not Found` - Task does not exist

---

### 7. Get Statistics

**Endpoint:** `GET /tasks/stats`

**Purpose:** Retrieve task statistics

**Response:**
```json
{
  "total": 10,
  "pending": 3,
  "in_progress": 5,
  "completed": 2
}
```

**Status Codes:**
- `200 OK` - Statistics retrieved

---

## Acceptance Criteria

### AC1: Health Check Endpoint
- **Given** the API is running
- **When** I send `GET /health`
- **Then** I receive status 200
- **And** response contains `{"status": "healthy"}`

### AC2: Create Task
- **Given** I have task data with a title
- **When** I send `POST /tasks` with valid data
- **Then** task is created with status 201
- **And** response contains auto-generated ID and timestamps
- **And** task is added to the task list

### AC3: Create Task Validation
- **Given** I send `POST /tasks` without a title
- **Then** I receive status 400
- **And** error message "Title is required"

**Given** I send `POST /tasks` with invalid status
- **Then** I receive status 400
- **And** error message about valid status values

### AC4: List All Tasks
- **Given** tasks exist in the system
- **When** I send `GET /tasks`
- **Then** I receive status 200
- **And** response contains array of all tasks

### AC5: Filter Tasks by Status
- **Given** tasks with different statuses exist
- **When** I send `GET /tasks?status=pending`
- **Then** I receive only tasks with status "pending"

### AC6: Get Single Task
- **Given** a task with ID 1 exists
- **When** I send `GET /tasks/1`
- **Then** I receive status 200
- **And** response contains task details

**Given** task with ID 999 does not exist
- **When** I send `GET /tasks/999`
- **Then** I receive status 404

### AC7: Update Task
- **Given** a task with ID 1 exists
- **When** I send `PUT /tasks/1` with updated data
- **Then** I receive status 200
- **And** task is updated
- **And** `updated_at` timestamp is refreshed

### AC8: Update Validation
- **Given** I send `PUT /tasks/1` with invalid status
- **Then** I receive status 400

**Given** I send `PUT /tasks/999` (non-existent)
- **Then** I receive status 404

### AC9: Delete Task
- **Given** a task with ID 1 exists
- **When** I send `DELETE /tasks/1`
- **Then** I receive status 200
- **And** task is removed from list

**Given** task with ID 999 does not exist
- **When** I send `DELETE /tasks/999`
- **Then** I receive status 404

### AC10: Statistics
- **Given** tasks exist with various statuses
- **When** I send `GET /tasks/stats`
- **Then** I receive accurate counts for each status

---

## Validation Rules

### Input Validation

| Field | Rule | Error Message |
|-------|------|---------------|
| title | Required, non-empty | "Title is required" |
| status | Must be valid enum | "Invalid status. Must be: pending, in_progress, or completed" |
| Request body | Must be valid JSON | "No data provided" |

### Business Rules

1. Task IDs are auto-generated and sequential
2. `created_at` is set automatically on creation
3. `updated_at` is refreshed on every update
4. Default status is "pending"
5. Default description is empty string

---

## Data Storage

**Type:** In-memory storage  
**Implementation:** Python list  
**Persistence:** None (data resets on server restart)

**Rationale:**
- No external dependencies required
- Simplifies setup and testing
- Adequate for assessment demonstration
- Easily replaceable with database in production

---

## Error Handling

### Error Response Format

All errors return JSON with an `error` key:

```json
{
  "error": "Error description"
}
```

### HTTP Status Codes

| Code | Usage |
|------|-------|
| 200 OK | Successful GET, PUT, DELETE |
| 201 Created | Successful POST |
| 400 Bad Request | Validation error or invalid input |
| 404 Not Found | Resource does not exist |
| 500 Internal Server Error | Unexpected error |

---

## Non-Functional Requirements

### Performance
- All endpoints respond within 100ms for small datasets
- Support up to 1000 tasks in memory

### Security
- CORS enabled for all origins (development only)
- No authentication (out of scope)

### Reliability
- Graceful error handling
- Descriptive error messages
- No silent failures

---

## Testing Strategy

### Test Coverage Requirements

1. **Endpoint Tests** (15+ tests)
   - Each endpoint with valid data
   - Each endpoint with invalid data
   - Edge cases (empty list, non-existent IDs)

2. **Validation Tests** (5+ tests)
   - Missing required fields
   - Invalid enum values
   - Empty/whitespace inputs

3. **Model Tests** (3+ tests)
   - Task creation
   - Task updates
   - Data conversion

### Test Framework
- **Tool:** pytest
- **Target:** 100% endpoint coverage
- **Assertions:** Status codes, response data, error messages

---

## Out of Scope

The following are explicitly NOT included in this version:

- Database persistence
- User authentication/authorization
- Task assignments or ownership
- Due dates or reminders
- File attachments
- Pagination
- Rate limiting
- API versioning
- Frontend interface

---

## Dependencies

### Runtime
- Python 3.7+
- Flask 3.1+
- Flask-CORS 5.0+

### Development
- pytest 8.3+
- requests 2.32+

---

## Success Metrics

This feature is considered successful when:

✅ All 7 endpoints are implemented and working  
✅ All acceptance criteria are met  
✅ Test suite passes with 30+ tests  
✅ API runs locally without errors  
✅ Documentation is complete and clear  
✅ Code follows Python best practices  

---

## Implementation Notes

### AI Code Generation
This feature will be implemented using **Claude AI** as the primary code generation tool.

**AI Usage:**
1. Generate Flask application structure
2. Create endpoint implementations
3. Develop comprehensive test suite
4. Produce documentation

### Code Quality Standards
- PEP 8 Python style guide
- Type hints where appropriate
- Docstrings for all functions
- Clear variable names
- DRY principle

---

## Change Log

| Date | Version | Changes |
|------|---------|---------|
| 2026-02-11 | 1.0 | Initial specification created |

---

**Next Steps:** See TODO.md for implementation tasks
