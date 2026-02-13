# Test Case Manager API

Backend-only REST API for managing QA test cases with deterministic filtering and sorting.

## Requirements
- Python 3.11+

## Install
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run Server
```bash
uvicorn app.main:app --reload
```

## Run Tests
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
curl http://127.0.0.1:8000/testcases/<id>
```

List with filters:
```bash
curl "http://127.0.0.1:8000/testcases?status=ready&priority=high&tag=auth&q=login"
```

Health:
```bash
curl http://127.0.0.1:8000/health
```
