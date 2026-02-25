# Feature Spec: View Expenses

## Goal
- Display all expenses in a list, sorted by date descending.

## Scope
- In: List of all expenses with amount, category, description, date
- Out: Pagination, export to CSV

## Requirements
- `GET /expenses` returns all expenses as a JSON array
- Each expense includes: id, amount, category, description, date, created_at
- Frontend renders the expense list on load
- Empty state shown when no expenses exist
- Each expense shows a formatted amount (e.g. $12.50) and category badge

## Acceptance Criteria
- [x] All expenses are displayed on page load sorted by date descending
- [x] Each expense shows amount, category badge, description, and date
- [x] Empty state message shown when there are no expenses
- [x] API returns 200 with an empty array when no expenses exist
- [x] Expenses persist after page refresh

