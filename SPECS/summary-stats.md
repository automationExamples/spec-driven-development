# Feature Spec: Summary Statistics

## Goal
- Display a summary of total spending per category and an overall grand total.

## Scope
- In: Total per category, grand total across all expenses
- Out: Charts/graphs, monthly breakdowns, budget limits

## Requirements
- `GET /expenses/summary` returns totals per category and grand total
- Response shape: `{ total: number, by_category: { [category]: number } }`
- Frontend displays a summary panel/card above the expense list
- Totals update in real-time when expenses are added, edited, or deleted

## Acceptance Criteria
- [x] Summary panel shows grand total of all expenses
- [x] Summary panel shows total per category
- [x] Totals update immediately when an expense is added
- [x] Totals update immediately when an expense is edited
- [x] Totals update immediately when an expense is deleted
- [x] Zero-spend categories are not shown in the summary
- [x] API returns correct totals matching the stored expenses

