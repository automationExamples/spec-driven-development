# Feature 001 — Create Book

## Description
Allow clients to create a new Book resource in the system.

All book fields are required.

## Endpoint
POST /books

## Request Body (JSON)

{
  "title": "string",
  "author": "string",
  "published_year": 2024,
  "genre": "string",
  "description": "string"
}

## Validation Rules

- title must not be empty
- author must not be empty
- genre must not be empty
- description must not be empty
- published_year must be:
  - a positive integer
  - not greater than the curren
