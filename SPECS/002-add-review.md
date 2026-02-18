# Feature 002 — Add Review to Book

## Description

Allow clients to add a review to an existing Book.

Each review:
- Must belong to an existing Book
- Must contain rating and comment
- Must update the book's average_rating

## Endpoint

POST /books/{book_id}/reviews

## Request Body (JSON)

{
  "rating": 4,
  "comment": "Excellent book"
}

## Validation Rules

- book_id must exist
- rating must be:
  - integer
  - between 1 and 5 (inclusive)
- comment must not be empty

## Business Rules

- After a review is added:
  - The book's average_rating must be recalculated
  - average_rating = mean of all ratings for that book

## Success Response

Status: 201 Created

{
  "id": 1,
  "book_id": 1,
  "rating": 4,
  "comment": "Excellent book"
}

## Error Responses

404 Not Found:
- If book does not exist

400 Bad Request:
- Invalid rating
- Empty comment

## Acceptance Criteria

- A valid review is saved in database.
- Review is linked to correct book.
- Book average_rating is updated corr_
