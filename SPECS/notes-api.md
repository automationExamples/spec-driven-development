# Feature Spec: Notes API

## Goal

Provide a simple backend API that allows users to create, view, and search notes.

## Scope

- In:
  - Create a note with a title and content
  - View all notes
  - View a single note by ID
  - Search notes by keyword
  - Run locally without external dependencies
- Out:
  - Authentication
  - Database persistence (in-memory only)
  - Frontend UI

## Requirements

- Notes must have a unique ID
- Notes must include title and content
- API must return JSON responses
- Invalid requests must return appropriate HTTP status codes

## Acceptance Criteria

- [ ] A user can create a note using a POST request
- [ ] A user can retrieve all notes
- [ ] A user can retrieve a note by ID
- [ ] A user can search notes by keyword
- [ ] Invalid requests return 400-level errors
- [ ] Automated tests cover all endpoints
