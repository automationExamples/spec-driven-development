# Feature 004 — Filter Books by Minimum Rating

## Description

Allow clients to filter books by a minimum average rating.

This extends the existing GET /books endpoint.

## Endpoint

GET /books?min_rating=4

## Query Parameters

min_rating (optional)
- Type: float
- Range: 0.0 to 5.0 inclusive

## Behavior

- If min_rating is not provided:
  - Return all books (existing behavior)
- If min_rating is provided:
  - Return only books where average_rating >= min_rating

## Validation Rules

- min_rating must be between 0 and 5 inclusive
- Invalid values return 400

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

## Acceptance Criteria

- No query param returns all books.
- min_rating filters correctly.
- Filtering works with:
  - 0 reviews (rating = 0.0)
  - Multiple reviews
- Invalid min_rating returns 400.
- Tests must cover:
  - Filter works correctly
  - Edge value 0
  - Edge value 5
  - Invalid value (>5)
