# Test Case Manager API

Backend-only REST API for managing QA test cases with deterministic filtering and sorting.

## Overview
This project was built using a spec-driven development approach. The feature contract is defined in `SPECS/TestCase-Manager-API.md` and the implementation strictly follows that specification.

The application provides:
- Create, retrieve, and list/search QA test cases
- Deterministic filtering and sorting
- Structured validation with consistent error envelopes
- A fully runnable local pytest test harness

## Requirements
- Python 3.11+

## Install
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

---

### Step 1: Open the Project

If you are new to this system:

1. Open a terminal.
2. Navigate into the project folder:

```bash
cd path/to/spec-driven-development
```

3. Activate the virtual environment:

```bash
source .venv/bin/activate
```

You should now see `(.venv)` at the beginning of your terminal prompt.

---

## Run Server (Terminal 1)

Open a **separate terminal window** for the API server.

In that new terminal:

```bash
cd path/to/spec-driven-development
source .venv/bin/activate
uvicorn app.main:app --reload
```

You should see output similar to:

```
Uvicorn running on http://127.0.0.1:8000
```

Leave this terminal running. The server must stay active while you make requests or run tests.

---

## Run Tests (Terminal 2)

Open a **second terminal window** (separate from the server terminal).

In this second terminal:

```bash
cd path/to/spec-driven-development
source .venv/bin/activate
pytest
```

All tests should pass. The tests validate the full API workflow (create → get → list).

You can run tests while the server terminal is open, but the test suite does not require the server to be running manually.

---

## Test Coverage
The test suite validates:
- End-to-end create → get → list workflow
- Filtering by status, priority, tag, and free-text query (`q`)
- Deterministic default ordering (`createdAt desc`)
- Validation failures (400 VALIDATION_ERROR)
- Not-found behavior (404 NOT_FOUND)

All tests run locally using:
```bash
pytest
```

## Example cURL
Create:
```bash
curl -X POST http://127.0.0.1:8000/testcases \
  -H "content-type: application/json" \
  -d '{
    "title": "Login happy path",
    "description": "Valid credentials",
    "steps": ["Go to login", "Enter credentials", "Click submit"],
    "expectedResult": "User lands on dashboard",
    "status": "ready",
    "priority": "high",
    "tags": ["auth", "smoke"]
  }'
```

Get by ID:
```bash
curl "http://127.0.0.1:8000/testcases/{actual-id-from-create-response}"
```

List with filters:
```bash
curl "http://127.0.0.1:8000/testcases?status=ready&priority=high&tag=auth&q=login"
```

Health:
```bash
curl http://127.0.0.1:8000/health
```

## Project Structure
```
app/
  main.py          # FastAPI application and routes
  __init__.py

tests/
  test_api.py      # API-level tests
  conftest.py      # Test configuration

SPECS/
  TestCase-Manager-API.md  # Feature specification
```

## Engineering Notes
- In-memory persistence for deterministic behavior (no external dependencies)
- Explicit schema validation using Pydantic models
- Consistent structured error envelopes
- No secrets or credentials included in this repository

## Code Generation Usage
Modern code generation tools were used to:
- Scaffold the initial FastAPI structure
- Generate test case scaffolding
- Draft validation logic and API contracts

All generated code was reviewed, executed locally, and validated with real pytest runs before submission.
