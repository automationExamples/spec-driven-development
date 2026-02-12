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
- [ ] POST /transactions creates transaction and assigns correct category
- [ ] GET /transactions returns all transactions sorted by date
- [ ] GET /transactions?category=X filters by category
- [ ] GET /transactions/{id} returns specific transaction
- [ ] GET /transactions/{id} returns 404 for non-existent ID
- [ ] DELETE /transactions/{id} removes transaction
- [ ] GET /transactions/summary returns totals by category
- [ ] Invalid inputs return 422 with descriptive errors
- [ ] Empty/whitespace descriptions are rejected
- [ ] Negative amounts are rejected
- [ ] Invalid dates are rejected
- [ ] All tests pass with 100% coverage