# Feature Spec: Test Case Manager API (Backend-only)

## Goal
Provide a local, testable REST API to create, retrieve, and search QA test cases with deterministic behavior, strict validation, and consistent error responses.

## Scope
### In
- REST API (Python, FastAPI) with **in-memory persistence**
- Create → retrieve → list/search workflow
- Validation with clear, stable API contracts
- Local test harness (pytest) covering core behaviors

### Out
- Authentication/authorization
- External databases (SQLite/Postgres/etc.)
- External AI model calls / API keys
- UI/frontend

---

## Data Model

A `TestCase` has:

- `id` (string, server-generated; unique, may be UUID)
- `title` (string, required, **3–120 chars**)
- `description` (string, optional, **<= 2000 chars**)
- `steps` (string[], required, **1–20 items**, each **1–500 chars**)
- `expectedResult` (string, required, **1–1000 chars**)
- `status` (enum: `draft | ready | deprecated`, default `draft`)
- `priority` (enum: `low | medium | high`, default `medium`)
- `tags` (string[], optional, **0–10 items**, **lowercase normalized**, trimmed, unique)
- `createdAt` (ISO-8601 string, server-generated)
- `updatedAt` (ISO-8601 string, server-generated)

### Normalization Rules
- `tags` are normalized to lowercase and trimmed of surrounding whitespace.
- Duplicate tags are removed (preserve first occurrence order).
- `q` search input is trimmed; empty/whitespace-only `q` is treated as not provided.

---

## API Contract

### Response Shapes
All successful responses are JSON.

All non-2xx responses MUST return:

```json
{
  "error": {
    "code": "STRING_CODE",
    "message": "Human-readable message",
    "details": []
  }
}
```

Notes:
- `details` is optional and is only included when relevant (e.g., validation failures).

---

## Endpoints

### `GET /health`
- **200**
```json
{ "ok": true }
```

---

### `POST /testcases`
Create a test case.

#### Request Body
Fields except `id`, `createdAt`, `updatedAt`.

#### Success
- **201** `TestCase`

#### Errors
- **400** `VALIDATION_ERROR`
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid request body",
    "details": [
      { "field": "title", "message": "Must be between 3 and 120 characters" }
    ]
  }
}
```

---

### `GET /testcases/{id}`
Retrieve a test case by ID.

#### Success
- **200** `TestCase`

#### Errors
- **404** `NOT_FOUND`
```json
{
  "error": {
    "code": "NOT_FOUND",
    "message": "TestCase not found"
  }
}
```

---

### `GET /testcases`
List test cases with optional filtering and search.

#### Query Parameters (all optional)
- `status`: one of `draft | ready | deprecated`
- `priority`: one of `low | medium | high`
- `tag`: single tag; exact match against normalized tags
- `q`: case-insensitive substring search over `title` OR `description`

#### Sorting (Deterministic)
- Default sort: `createdAt` **descending**
- Tie-breaker (when `createdAt` is equal): `id` **ascending**
- Filtering is applied before sorting.

#### Response
- **200**
```json
{ "items": [/* TestCase */], "count": 0 }
```

---

## Persistence

### In-Memory Store
- Data resets on server restart.
- Implementation may use an in-memory dictionary keyed by `id`.

---

## Determinism Requirements

Given identical stored data and identical request inputs:
- Filtering results MUST be identical.
- Sorting MUST be stable and deterministic.
- When multiple items share the same `createdAt`, order MUST be determined by `id` ascending.

---

## Acceptance Criteria

- [x] Local server responds to `GET /health` with `{ "ok": true }`.
- [x] `POST /testcases` returns **201** with server-generated `id`, `createdAt`, `updatedAt`.
- [x] Validation rejects:
  - missing/invalid `title`
  - empty `steps`
  - invalid enums (`status`, `priority`)
  - oversized fields (as specified above)
  with a **400** `VALIDATION_ERROR` error shape.
- [x] `GET /testcases/{id}` returns the created item; unknown IDs return **404** `NOT_FOUND`.
- [x] `GET /testcases` returns a deterministic list sorted by `createdAt desc` with `id asc` tie-break.
- [x] `GET /testcases` supports `status`, `priority`, `tag`, and `q` filters (individually and in combination).
- [x] Test suite runs locally via a single command (`pytest`) and covers:
  - create → get → list workflow
  - filter/search behavior
  - 400 validation cases
  - 404 not found case
  - determinism/tie-break sorting behavior
- [x] Implementation uses Python + FastAPI with **in-memory persistence only**.
- [x] README documents: install, run server, run tests, and example curl commands.
- [x] No secrets/credentials are present in the repo.