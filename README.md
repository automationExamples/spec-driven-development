# Transaction Categorizer API

A FastAPI backend that automatically categorizes financial transactions using rule-based keyword matching.

## Features

- Create, list, filter, and delete transactions
- Auto-categorization into 6 categories
- In-memory storage (no database required)
- 100% test coverage with pytest

## Setup

1. Clone the repo and switch to the project directory:
   ```sh
   git clone <repo-url>
   cd spec-driven-development
   ```
2. Create a virtual environment (Python 3.9+):
   ```sh
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Install dependencies:
   ```sh
   pip install -r requirements.txt
   ```

## Running the App

```sh
uvicorn app.main:app --reload
```

## Running Tests

```sh
pytest --cov=app
```

## API Reference

See SPECS/api-spec.md for full API contract.

- When you are complete, put up a Pull Request against this repository with your changes.
- A short summary of your approach and tools used in your PR submission
- Any additional information or approach that helped you.
