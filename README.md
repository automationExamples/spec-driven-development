# Candidate Assessment: Spec-Driven Development With Codegen Tools

This assessment evaluates how you use modern code generation tools to design, build, and test a software application using a spec-driven development pattern. You may build a frontend, a backend, or both.

## Goals

- Build a working application with at least one feature.
- Create a testing framework to validate the application.
- Demonstrate effective use of code generation tools to accelerate delivery.

## Deliverables

- Application source code in this repository.
- A test suite and test harness that can be run locally.
- Documentation that explains how to run the app and the tests.

## Scope Options

Pick one of the following:

- Frontend-only application.
- Backend-only application.
- Full-stack application.

## Rules

- You must use a code generation tool (for example Codex, Claude, or similar). You can use multiple tools.
- You must build the application and a testing framework for it.
- The application and tests must run locally.
- Do not include secrets or credentials in this repository.

## Evaluation Criteria

- Working product: Does the app do what it claims?
- Test coverage: Do tests cover key workflows and edge cases?
- Engineering quality: Clarity, structure, and maintainability.
- Use of codegen: How effectively you used tools to accelerate work.
- Documentation: Clear setup and run instructions.

## Submission Criteria

- When you are complete, put up a Pull Request against this repository with your changes.
- Include a short summary of your approach and tools used in your PR submission.
- Include any additional information or approach that helped you.

---

# Task Management API

REST API for managing tasks: create, read, update, and delete. Implemented in Python with Flask.

## Setup

Requires Python 3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the App

Start the server:

```bash
python app.py
```

The API is available at `http://localhost:5000`.

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/` | Health check; returns status and message. |
| POST | `/api/tasks` | Create a task. Body must include `title`; `description` and `status` are optional. |
| GET | `/api/tasks` | List all tasks. |
| GET | `/api/tasks/{id}` | Get a single task by ID. |
| PUT | `/api/tasks/{id}` | Update a task. Body may include `title`, `description`, `status`. |
| DELETE | `/api/tasks/{id}` | Delete a task by ID. |

## Example Request

Create a task:

```bash
curl -X POST http://localhost:5000/api/tasks \
  -H "Content-Type: application/json" \
  -d "{\"title\": \"My task\", \"description\": \"Do something\"}"
```

## Running Tests

Run the full test suite:

```bash
pytest
```

For verbose output:

```bash
pytest -v
```

## Notes

- Tasks are stored in memory only; data is lost when the server stops.
- All request and response bodies are JSON.
