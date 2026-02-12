# API Spec: Transaction Categorizer API

## Endpoints

### POST /transactions

- Description: Create a new transaction with auto-categorization
- Request Body (application/json):
  - description: string (1-500 chars, required)
  - amount: float (positive, required)
  - date: string (YYYY-MM-DD, required)
- Response 201 (application/json):
  - id: string (UUID)
  - description: string
  - amount: float
  - date: string (YYYY-MM-DD)
  - category: string (one of: dining, groceries, transportation, entertainment, utilities, other)
  - created_at: string (ISO 8601 datetime)
- Response 422: Validation error

### GET /transactions

- Description: List all transactions, optionally filter by category
- Query Params:
  - category: string (optional, one of the 6 categories)
- Response 200 (application/json):
  - transactions: array of transaction objects (sorted by date desc)

### GET /transactions/{id}

- Description: Get a transaction by UUID
- Response 200 (application/json):
  - transaction object
- Response 404: Not found

### DELETE /transactions/{id}

- Description: Delete a transaction by UUID
- Response 204: No content
- Response 404: Not found

### GET /transactions/summary

- Description: Get spending totals by category
- Response 200 (application/json):
  - summary: object {category: total_amount}

## Status Codes

- 201 Created
- 200 OK
- 204 No Content
- 400 Bad Request
- 404 Not Found
- 422 Unprocessable Entity

## Error Response Format

- application/json:
  - detail: string (error message)
