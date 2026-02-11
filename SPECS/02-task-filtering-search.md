# Feature Spec: Task Filtering and Search

## Goal
- Enable users to filter and search tasks based on various criteria
- Provide efficient task discovery and organization

## Scope
- In:
  - Filter tasks by completion status (completed/incomplete)
  - Filter tasks by status field (todo/in_progress/done)
  - Search tasks by title (case-insensitive partial match)
  - Combine multiple filters
- Out:
  - Full-text search across all fields
  - Advanced filtering (date ranges, sorting)
  - Pagination (future enhancement)

## Requirements
- Query parameters on GET /tasks endpoint
- Case-insensitive string matching for search
- Support multiple simultaneous filters
- Return empty list when no matches found

## Acceptance Criteria
- [x] GET /tasks?completed=true returns only completed tasks
- [x] GET /tasks?completed=false returns only incomplete tasks
- [x] GET /tasks?status=todo returns only tasks with status "todo"
- [x] GET /tasks?search=keyword returns tasks with keyword in title
- [x] GET /tasks?completed=true&status=done combines filters correctly
- [x] Search is case-insensitive
- [x] Returns 200 with empty array when no tasks match filters
