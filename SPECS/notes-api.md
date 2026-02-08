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

- [x] A user can create a note using a POST request
- [x] A user can retrieve all notes
- [x] A user can retrieve a note by ID
- [x] A user can search notes by keyword
- [x] Invalid requests return 400-level errors
- [x] Automated tests cover all endpoints
