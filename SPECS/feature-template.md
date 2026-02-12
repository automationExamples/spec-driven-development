# Feature Spec: Automatic Transaction Categorization

## Goal

Automatically categorize financial transactions based on description keywords to help users understand spending patterns.

## Scope

### In:

- Create transactions with auto-assigned categories
- List and filter transactions by category
- Delete transactions
- View spending summary by category
- Rule-based keyword matching for 6 categories
- In-memory storage

### Out:

- Machine learning categorization
- User-defined custom categories
- Database persistence
- Authentication/authorization
- Transaction editing/updating
- Bulk import/export

## Requirements

- Transactions must have: description (1-500 chars), amount (positive), date (ISO format)
- Categories: dining, groceries, transportation, entertainment, utilities, other
- Categorization is case-insensitive keyword matching
- "other" is the default when no keywords match
- Transactions sorted by date (most recent first)
- All inputs validated with clear error messages

## Acceptance Criteria

- [x] POST /transactions creates transaction and assigns correct category
- [x] GET /transactions returns all transactions sorted by date
- [x] GET /transactions?category=X filters by category
- [x] GET /transactions/{id} returns specific transaction
- [x] GET /transactions/{id} returns 404 for non-existent ID
- [x] DELETE /transactions/{id} removes transaction
- [x] GET /transactions/summary returns totals by category
- [x] Invalid inputs return 422 with descriptive errors
- [x] Empty/whitespace descriptions are rejected
- [x] Negative amounts are rejected
- [x] Invalid dates are rejected
- [x] All tests pass with 97% coverage
