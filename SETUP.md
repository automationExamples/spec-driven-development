# Setup and Run Instructions

This document provides instructions for setting up and running the Task Management API.

## Prerequisites

- Python 3.9 or higher
- pip (Python package manager)

## Installation

1. **Clone the repository** (if not already done):
   ```bash
   git clone https://github.com/automationExamples/spec-driven-development.git
   cd spec-driven-development
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

### Start the API Server

```bash
uvicorn app.main:app --reload
```

The API will be available at:
- **API Base URL**: http://localhost:8000
- **Interactive API Docs (Swagger)**: http://localhost:8000/docs
- **Alternative Docs (ReDoc)**: http://localhost:8000/redoc

### Available Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | API information |
| GET | `/health` | Health check |
| POST | `/api/tasks` | Create a new task |
| GET | `/api/tasks` | List all tasks (with optional filters) |
| GET | `/api/tasks/search?q=` | Search tasks |
| GET | `/api/tasks/{id}` | Get a specific task |
| PUT | `/api/tasks/{id}` | Update a task |
| DELETE | `/api/tasks/{id}` | Delete a task |

### Query Parameters for Filtering

- `status`: Filter by status (`pending`, `in_progress`, `completed`)
- `priority`: Filter by priority (`low`, `medium`, `high`)

Example:
```bash
curl "http://localhost:8000/api/tasks?status=pending&priority=high"
```

## Running Tests

### Run All Tests

```bash
pytest
```

### Run Tests with Verbose Output

```bash
pytest -v
```

### Run Tests with Coverage Report

```bash
pytest --cov=app --cov-report=term-missing
```

### Run Specific Test File

```bash
pytest tests/test_tasks.py -v
```

### Run Specific Test Class

```bash
pytest tests/test_tasks.py::TestCreateTask -v
```

## Example API Usage

### Create a Task

```bash
curl -X POST "http://localhost:8000/api/tasks" \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy groceries", "priority": "high"}'
```

### List All Tasks

```bash
curl "http://localhost:8000/api/tasks"
```

### Search Tasks

```bash
curl "http://localhost:8000/api/tasks/search?q=groceries"
```

### Update a Task

```bash
curl -X PUT "http://localhost:8000/api/tasks/{task_id}" \
  -H "Content-Type: application/json" \
  -d '{"status": "completed"}'
```

### Delete a Task

```bash
curl -X DELETE "http://localhost:8000/api/tasks/{task_id}"
```

## Project Structure

```
/
├── SPECS/                    # Feature specifications
│   ├── feature-template.md
│   ├── task-management-api.md
│   ├── testing-framework.md
│   └── project-setup.md
├── app/                      # Application source code
│   ├── __init__.py
│   ├── main.py               # FastAPI application entry
│   ├── models.py             # Pydantic models
│   ├── storage.py            # Data persistence layer
│   └── routers/
│       └── tasks.py          # Task endpoints
├── tests/                    # Test suite
│   ├── __init__.py
│   ├── conftest.py           # Test fixtures
│   ├── test_models.py        # Model unit tests
│   └── test_tasks.py         # API integration tests
├── requirements.txt          # Python dependencies
├── README.md                 # Assessment instructions
├── RULES.md                  # Development rules
├── TODO.md                   # Task tracking
└── SETUP.md                  # This file
```

## Troubleshooting

### Port Already in Use

If port 8000 is in use, specify a different port:
```bash
uvicorn app.main:app --reload --port 8001
```

### Import Errors

Ensure you're in the project root directory and the virtual environment is activated.

### Test Failures

Tests are isolated and should pass independently. If tests fail, ensure no other process is using the same resources.
