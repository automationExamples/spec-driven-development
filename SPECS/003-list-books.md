# Feature 003 — List Books

## Description

Allow clients to retrieve all books in the system.

Books should include:
- All required fields
- Computed average_rating
- Total number of reviews

## Endpoint

GET /books

## Query Parameters

None (basic listing for this feature)

## Success Response

Status: 200 OK

[
  {
    "id": 1,
    "title": "string",
    "author": "string",
    "published_year": 2024,
    "genre": "string",
    "description": "string",
    "average_rating": 4.5,
    "review_count": 2
  }
]

## Business Rules

- If no books exist, return an empty list.
- average_rating must reflect current value.
- review_count must match number of reviews.

## Acceptance Criteria

- Returns 200 OK.
- Returns list of all books.
- Includes review_count.
- Empty database returns [].
- Multiple books are returned correctly.
- Tests must cover:
  - Empty list
  - Single book
  - Multiple books
  - Correct review_count
