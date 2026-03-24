# SETUP

## Prerequisites

- Python 3.10 or higher
- Node.js 18 or higher
- npm 9 or higher

---

## Backend

1. Create and activate virtual environment:
   ```bash
   cd backend
   python3 -m venv .venv
   source .venv/bin/activate
   ```

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate       # macOS / Linux
# .venv\Scripts\activate        # Windows

pip install -r requirements.txt
```

### Run the API

```bash
uvicorn app.main:app --reload
```

The API is available at **http://localhost:8000**

Interactive docs (Swagger UI): **http://localhost:8000/docs**

### Run backend tests

```bash
pytest -v
```

---

## Frontend

```bash
cd frontend
npm install
```

### Run the dev server

```bash
npm run dev
```

The UI is available at **http://localhost:5173**

> The backend must also be running for the UI to load data.

### Run frontend tests

```bash
npm test
```

---

## Running both at once

Open two terminal tabs:

```bash
# Tab 1 — backend
cd backend && source .venv/bin/activate && uvicorn app.main:app --reload

# Tab 2 — frontend
cd frontend && npm run dev
```

---

### ✅ How to Verify the Implementation

1. **API Documentation:** Navigate to `http://localhost:8000/docs` to test the endpoints directly via the Swagger UI.
2. **Task Endpoints:** - `GET /tasks`: Retrieve all tasks (supports `?status=` filtering).
   - `POST /tasks`: Create a new task (validates via Pydantic).
3. **Frontend Integration:** Open `http://localhost:5173` to see the React UI interacting with the live backend state.

## Manual smoke test (curl)

```bash
# Create a task
curl -s -X POST http://localhost:8000/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy groceries", "description": "Milk, eggs, bread"}' | jq

# List all tasks
curl -s http://localhost:8000/tasks | jq

# Filter by status
curl -s "http://localhost:8000/tasks?status=pending" | jq

# Update a task (replace 1 with the actual id)
curl -s -X PUT http://localhost:8000/tasks/1 \
  -H "Content-Type: application/json" \
  -d '{"status": "in_progress"}' | jq

# Delete a task
curl -s -X DELETE http://localhost:8000/tasks/1 -o /dev/null -w "%{http_code}\n"

# Invalid status → 422
curl -s "http://localhost:8000/tasks?status=invalid" | jq
```
