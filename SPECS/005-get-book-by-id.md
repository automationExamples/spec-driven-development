# Feature 005 — Get Book by ID

## Description

Retrieve a single book by its ID.

## Endpoint

GET /books/{book_id}

## Behavior

- If book exists:
  - Return full book details
  - Include review_count
- If book does not exist:
  - Return 404

## Acceptance Criteria

- Valid ID returns book
- Invalid ID returns 404
- review_count matches number of reviews
