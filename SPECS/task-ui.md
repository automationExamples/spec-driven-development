# Feature Spec: Task Manager UI

## Goal
- Provide a React single-page application that lets users manage tasks through
  a browser, backed by the Task Manager REST API.

## Scope

- In:
  - Display a list of all tasks fetched from the API.
  - Create a new task via a form (title required, description optional).
  - Update a task's status inline (cycle through pending → in_progress → done).
  - Delete a task.
  - Filter the visible task list by status (All / Pending / In Progress / Done).
  - Show loading and error states during API calls.
- Out:
  - User authentication
  - Offline/cached mode
  - Drag-and-drop reordering
  - Rich text descriptions

## Requirements
- The UI fetches tasks from `http://localhost:8000` (the FastAPI backend).
- The task list updates immediately after create, update, or delete — no
  full-page reload required.
- The status filter applies client-side against the current task list; switching
  filter tabs does not make additional API calls.
- A task card must display: title, description (if present), status badge
  (color-coded), a status-advance button, and a delete button.
- The create form must clear its inputs after a successful submission.
- If an API call fails, a visible error message is shown to the user.

## Acceptance Criteria
- [ ] Task list is populated on page load from `GET /tasks`.
- [ ] Creating a task via the form calls `POST /tasks` and prepends the new task
      to the list without a page reload.
- [ ] The create form clears after successful submission.
- [ ] Clicking the status-advance button on a card calls `PUT /tasks/{id}` and
      updates the displayed status.
- [ ] Clicking delete on a card calls `DELETE /tasks/{id}` and removes the card
      from the list.
- [ ] The status filter bar shows: All, Pending, In Progress, Done.
- [ ] Selecting a filter tab shows only matching tasks; selecting All shows all.
- [ ] The active filter tab is visually distinguished.
- [ ] A loading indicator is shown while tasks are being fetched.
- [ ] An error banner is shown if an API call fails.
- [ ] Status badges are color-coded: pending (gray), in_progress (blue), done (green).
