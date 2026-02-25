# Feature Spec: Architecture Overview

## Goal
- Define the overall architecture for the Expense Tracker application.

## Scope
- In: Frontend (React + TypeScript + Vite), Backend (Python + FastAPI + SQLite), E2E Tests (Playwright + TypeScript)
- Out: Authentication, multi-user support, cloud deployment

## Requirements
- Backend exposes a REST API on port 8000
- Frontend runs on port 5173 (Vite default)
- Data is persisted in a local SQLite database (`expenses.db`)
- Playwright tests run against the live frontend + backend

## Stack
| Layer    | Technology                    |
|----------|-------------------------------|
| Frontend | React + TypeScript + Vite     |
| Backend  | Python + FastAPI + SQLAlchemy |
| Database | SQLite (`expenses.db`)        |
| Tests    | Playwright + TypeScript       |

## Acceptance Criteria
- [ ] Frontend communicates with backend via REST API
- [ ] Backend persists data in SQLite
- [ ] All services run locally with simple commands
- [ ] Playwright tests can run against local stack

