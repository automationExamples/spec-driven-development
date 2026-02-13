# Feature Spec: Test Case Manager API (Backend-only)

## Goal
Provide a local, testable REST API to create, view, and search QA test cases with deterministic behavior and strong validation.

## Scope
- In:
  - REST API (Python, FastAPI) with in-memory persistence
  - Create + retrieve + list/search workflow
  - Validation + consistent error responses
  - Local test harness (unit + API-level)
- Out:
  - Authentication/authorization
  - External databases
  - External AI model calls / API keys
  - UI/frontend

## Requirements

### Data Model
A `TestCase` has:
- `id` (string, server-generated)
- `title` (string, required, 3–120 chars)
- `description` (string, optional, <= 2000 chars)
- `steps` (string[], required, 1–20 items, each 1–500 chars)
- `expectedResult` (string, required, 1–1000 chars)
- `status` (enum: `draft | ready | deprecated`, default `draft`)
- `priority` (enum: `low | medium | high`, default `medium`)
- `tags` (string[], optional, 0–10 items, lowercase normalized)
- `createdAt` (ISO string, server-generated)
- `updatedAt` (ISO string, server-generated)

### API Endpoints
- `GET /health`
  - 200 `{ "ok": true }`

- `POST /testcases`
  - Creates a test case
  - Request body: fields except id/createdAt/updatedAt
  - Response: 201 `TestCase`
  - Errors:
    - 400 validation error `{ "error": { "code": "VALIDATION_ERROR", "message": "...", "details": [...] } }`

- `GET /testcases/:id`
  - Response: 200 `TestCase`
  - Errors:
    - 404 `{ "error": { "code": "NOT_FOUND", "message": "TestCase not found" } }`

- `GET /testcases`
  - Supports filtering:
    - `status` (optional)
    - `priority` (optional)
    - `tag` (optional, single tag match)
    - `q` (optional: case-insensitive contains search on title + description)
  - Sorting:
    - default `createdAt` descending
  - Response: 200 `{ "items": TestCase[], "count": number }`

### Persistence
- In-memory store (data resets on server restart)
- IDs must be unique; implementation may use UUID

### Determinism
- Sorting and filtering results must be deterministic given the same stored data.

## Acceptance Criteria
- [x] A local server runs and responds to `GET /health` with `{ ok: true }`.
- [x] `POST /testcases` creates a test case and returns 201 with server-generated `id`, `createdAt`, `updatedAt`.
- [x] Validation rejects missing/invalid `title`, empty `steps`, invalid enums, and oversized fields with a 400 `VALIDATION_ERROR`.
- [x] `GET /testcases/:id` returns the created item; unknown IDs return 404 `NOT_FOUND`.
- [x] `GET /testcases` returns a deterministic list sorted by `createdAt desc`.
- [x] `GET /testcases` supports `status`, `priority`, `tag`, and `q` filters and combinations of filters.
- [x] Test suite runs locally via a single command and covers:
  - create → get → list workflow
  - filter/search behavior
  - 400 validation cases
  - 404 not found case
- [x] Implementation uses Python + FastAPI with in-memory persistence only.
- [x] Tests run with `pytest` as the single local command.
- [x] README documents: install, run server, run tests, and example curl commands.
- [x] No secrets/credentials are present in repo.
