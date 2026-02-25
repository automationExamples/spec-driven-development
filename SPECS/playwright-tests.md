# Feature Spec: Playwright E2E Tests

## Goal
- Validate all key workflows end-to-end using Playwright + TypeScript.

## Scope
- In: Full E2E tests for CRUD, filter, search, and summary workflows
- Out: Unit tests, API-only tests

## Requirements
- Playwright configured with TypeScript
- Tests run against local frontend (port 5173) + backend (port 8000)
- Each test is isolated (cleans up created expenses)
- Tests cover happy paths and key edge cases

## Test Cases

### Add Expense
- [x] Can add an expense with amount, category, and description
- [x] Can add an expense without description
- [x] Shows validation error for missing amount
- [x] Shows validation error for zero or negative amount
- [x] Date defaults to today when not provided
- [x] Expense persists across page reload

### View Expenses
- [x] Expenses appear in the list on page load
- [x] Empty state is shown when no expenses exist
- [x] Expenses are sorted by date descending
- [x] Each expense shows the date field in the list

### Edit Expense
- [x] Can edit the amount of an existing expense
- [x] Can change the category of an expense
- [x] Edited values reflect immediately in the list
- [x] Can cancel editing without saving changes

### Delete Expense
- [x] Can delete an expense
- [x] Deleted expense no longer appears in the list

### API Error Handling
- [x] Editing a non-existent expense returns 404
- [x] Deleting a non-existent expense returns 404
- [x] Invalid amount on edit returns 422

### Filter by Category
- [x] Clicking a category tab shows only that category's expenses
- [x] Clicking "All" restores the full list
- [x] Switching between categories updates the list

### Search
- [x] Search returns matching expenses by description
- [x] Search is case-insensitive
- [x] No results shows empty state
- [x] Clearing search restores the list
- [x] Search and category filter work together

### Summary Stats
- [x] Grand total updates when an expense is added
- [x] Category total updates when an expense is added
- [x] Totals update when an expense is deleted
- [x] Totals update when an expense is edited
- [x] Category row disappears when all expenses in that category are deleted
- [x] Summary shows totals per category for multiple expenses

## Acceptance Criteria
- [x] All tests pass with `npx playwright test`
- [x] HTML test report is generated
- [x] Tests are isolated and do not depend on each other
