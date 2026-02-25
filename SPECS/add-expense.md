# Feature Spec: Add Expense

## Goal
- Allow a user to log a new expense with amount, category, description, and date.

## Scope
- In: Amount (required), category (required), description (optional), date (defaults to today)
- Out: Recurring expenses, attachments, currency conversion

## Categories
`food` | `transport` | `entertainment` | `shopping` | `health` | `bills` | `other`

## Requirements
- `POST /expenses` accepts `{ amount, category, description, date }`
- Amount must be a positive number (max 2 decimal places)
- Category must be one of the valid enum values
- Description is optional (max 500 chars)
- Date defaults to today if not provided
- Frontend shows a form with all fields
- On success, the new expense appears in the list immediately

## Acceptance Criteria
- [x] User can fill in the form and submit a new expense
- [x] Expense appears in the list after creation
- [x] Empty or zero amount shows a validation error
- [x] Invalid category returns 422 from API
- [x] Date defaults to today when not provided
- [x] Expense is persisted across page reloads
- [x] Amount accepts at most 2 decimal places

