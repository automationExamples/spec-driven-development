# Feature Spec: Task Filtering by Status

## Goal
- Allow clients to filter the task list to only tasks matching a given status
  value, using a query parameter on the existing list endpoint.

## Scope

- In:
  - `GET /tasks?status=<value>` — return only tasks whose `status` equals `value`
- Out:
  - Multi-value / OR filtering
  - Sorting or ordering controls
  - Full-text search

## Requirements
- The `status` query parameter is optional; omitting it returns all tasks
  (identical to an unfiltered `GET /tasks`).
- Valid values are: `pending`, `in_progress`, `done` (case-sensitive).
- Passing an invalid `status` value (e.g. `"unknown"`) returns HTTP 422 with
  a descriptive error body.
- Filtering operates on the live in-memory state; newly created or updated
  tasks are immediately visible to subsequent filter queries.
- When no tasks match the filter, the response is HTTP 200 with an empty array
  (not HTTP 404).

## Acceptance Criteria
- [ ] `GET /tasks?status=pending` returns HTTP 200 with only pending tasks.
- [ ] `GET /tasks?status=in_progress` returns HTTP 200 with only in-progress tasks.
- [ ] `GET /tasks?status=done` returns HTTP 200 with only done tasks.
- [ ] `GET /tasks` with no `status` param returns all tasks regardless of status.
- [ ] `GET /tasks?status=invalid` returns HTTP 422.
- [ ] An empty array is returned (not 404) when no tasks match the filter.
- [ ] Results reflect real-time state: a task updated to `done` appears in
      `GET /tasks?status=done` immediately.
