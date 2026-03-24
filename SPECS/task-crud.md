# Feature Spec: Task CRUD

## Goal
- Provide a REST API for creating, reading, updating, and deleting tasks,
  backed by in-memory storage.

## Scope

- In:
  - `POST /tasks` — create a new task
  - `GET /tasks` — list all tasks
  - `GET /tasks/{id}` — retrieve a single task by ID
  - `PUT /tasks/{id}` — partially update a task's fields
  - `DELETE /tasks/{id}` — remove a task
- Out:
  - Persistent database storage
  - Authentication / authorization
  - Pagination

## Requirements
- Tasks have the fields: `id` (int, auto-assigned), `title` (str, required),
  `description` (str, optional), `status` (enum: `pending` | `in_progress` | `done`,
  default: `pending`), `created_at` (ISO-8601 datetime, auto-assigned at creation).
- IDs are assigned sequentially starting from 1 and never reused.
- A task's `created_at` timestamp is set at creation and never mutated by updates.
- `PUT /tasks/{id}` only mutates fields explicitly provided in the request body.
- Fetching or deleting a non-existent task returns HTTP 404.
- Creating a task with a missing `title` or an empty string returns HTTP 422.
- Providing an invalid `status` value returns HTTP 422.

## Acceptance Criteria
- [ ] `POST /tasks` with valid body returns HTTP 201 and the created task object.
- [ ] `GET /tasks` returns HTTP 200 and a list of all tasks.
- [ ] `GET /tasks/{id}` returns HTTP 200 and the matching task.
- [ ] `GET /tasks/{id}` for an unknown id returns HTTP 404.
- [ ] `PUT /tasks/{id}` with a valid body returns HTTP 200 and the updated task.
- [ ] `PUT /tasks/{id}` for an unknown id returns HTTP 404.
- [ ] `DELETE /tasks/{id}` returns HTTP 204 with no body.
- [ ] `DELETE /tasks/{id}` for an unknown id returns HTTP 404.
- [ ] `POST /tasks` with a missing `title` returns HTTP 422.
- [ ] `POST /tasks` with an empty `title` returns HTTP 422.
- [ ] `created_at` is immutable: `PUT` does not change it.
- [ ] IDs increment by 1 for each new task.
- [ ] All responses use `application/json` (except 204).
