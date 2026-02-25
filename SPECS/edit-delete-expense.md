# Feature Spec: Edit and Delete Expense

## Goal
- Allow a user to edit or permanently delete an existing expense.

## Scope
- In: Edit amount, category, description, date. Delete by ID.
- Out: Soft delete, undo, audit history

## Requirements
- `PATCH /expenses/{id}` accepts partial updates: `{ amount?, category?, description?, date? }`
- `DELETE /expenses/{id}` removes the expense permanently
- Both return 404 if expense not found
- DELETE returns 204 No Content on success
- Frontend shows an edit button that opens a pre-filled form
- Frontend shows a delete button with a confirmation step

## Acceptance Criteria
- [x] User can edit any field of an existing expense
- [x] Edited expense reflects changes immediately in the list
- [x] User can delete an expense
- [x] Deleted expense no longer appears after refresh
- [x] Editing a non-existent expense returns 404
- [x] Deleting a non-existent expense returns 404
- [x] Invalid amount or category on edit returns 422

