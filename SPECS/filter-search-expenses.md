# Feature Spec: Filter and Search Expenses

## Goal
- Allow a user to filter expenses by category and search by description keyword.

## Scope
- In: Filter by category, search by keyword in description
- Out: Date range filter, multi-category filter

## Requirements
- `GET /expenses?category=food` filters by category
- `GET /expenses?search=keyword` searches description (case-insensitive)
- Filters can be combined: `GET /expenses?category=food&search=lunch`
- Frontend shows category filter tabs: All | Food | Transport | Entertainment | Shopping | Health | Bills | Other
- Frontend shows a search input field with debounced updates

## Acceptance Criteria
- [x] Clicking a category tab shows only expenses in that category
- [x] Clicking "All" restores full list
- [x] Search returns expenses whose description contains the keyword
- [x] Search is case-insensitive
- [x] Search and category filter work together
- [x] No results shows empty state message
- [x] Clearing search restores the filtered or full list

