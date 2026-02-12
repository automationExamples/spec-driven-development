# Feature Specification: Recipe Management API

**Status:** In Progress  
**Created:** 2026-02-12  
**Author:** Anjula
**Version:** 1.0

---

## Overview

A RESTful API for managing cooking recipes with ingredients, cooking instructions, ratings, and search functionality. This backend-only application demonstrates spec-driven development using AI code generation tools with FastAPI framework.

---

## Feature Description

### Core Functionality
- Create, read, update, and delete recipes
- Manage ingredients and cooking steps
- Rate recipes (1-5 stars)
- Search recipes by name, cuisine, or difficulty
- Filter recipes by preparation time
- Track recipe collections

### Business Value
- Demonstrates FastAPI best practices
- Shows complex data modeling (nested objects)
- Exhibits effective use of Pydantic validation
- Provides auto-generated API documentation (Swagger/OpenAPI)
- Clean, maintainable code structure

---

## Domain Model

### Recipe Entity

```python
class Recipe:
    id: int                          # Auto-generated, unique identifier
    name: str                        # Required, recipe name
    description: str                 # Optional description
    cuisine: str                     # e.g., "Italian", "Mexican", "Indian"
    difficulty: str                  # "easy" | "medium" | "hard"
    prep_time_minutes: int          # Preparation time
    cook_time_minutes: int          # Cooking time
    servings: int                    # Number of servings
    ingredients: List[Ingredient]    # List of ingredients
    instructions: List[str]          # Step-by-step instructions
    rating: float                    # Average rating (0.0-5.0)
    rating_count: int               # Number of ratings
    created_at: str                  # ISO 8601 datetime
    updated_at: str                  # ISO 8601 datetime
```

### Ingredient Entity

```python
class Ingredient:
    name: str                        # Ingredient name
    quantity: float                  # Amount needed
    unit: str                        # e.g., "cup", "tbsp", "gram"
```

### Difficulty Levels

| Difficulty | Description |
|------------|-------------|
| `easy` | Simple recipes for beginners |
| `medium` | Moderate cooking skills required |
| `hard` | Advanced techniques needed |

### Cuisine Types

- Italian
- Mexican
- Indian
- Chinese
- Japanese
- American
- French
- Thai
- Mediterranean
- Other

---

## API Endpoints

### 1. Health Check

**Endpoint:** `GET /health`

**Purpose:** Verify API availability

**Response:** `200 OK`
```json
{
  "status": "healthy",
  "message": "Recipe API is running",
  "version": "1.0"
}
```

---

### 2. List All Recipes

**Endpoint:** `GET /recipes`

**Purpose:** Retrieve all recipes with optional filtering

**Query Parameters:**
- `cuisine` (optional): Filter by cuisine type
- `difficulty` (optional): Filter by difficulty level
- `max_prep_time` (optional): Filter by maximum prep time in minutes

**Response:** `200 OK`
```json
[
  {
    "id": 1,
    "name": "Spaghetti Carbonara",
    "description": "Classic Italian pasta dish",
    "cuisine": "Italian",
    "difficulty": "medium",
    "prep_time_minutes": 10,
    "cook_time_minutes": 15,
    "servings": 4,
    "ingredients": [
      {"name": "spaghetti", "quantity": 400, "unit": "gram"},
      {"name": "eggs", "quantity": 4, "unit": "piece"}
    ],
    "instructions": [
      "Boil pasta in salted water",
      "Cook pancetta until crispy",
      "Mix eggs with cheese",
      "Combine everything"
    ],
    "rating": 4.5,
    "rating_count": 10,
    "created_at": "2026-02-12T10:00:00",
    "updated_at": "2026-02-12T10:00:00"
  }
]
```

---

### 3. Get Single Recipe

**Endpoint:** `GET /recipes/{id}`

**Purpose:** Retrieve a specific recipe by ID

**Path Parameters:**
- `id` (integer): Recipe identifier

**Success Response:** `200 OK`
```json
{
  "id": 1,
  "name": "Spaghetti Carbonara",
  "description": "Classic Italian pasta dish",
  "cuisine": "Italian",
  "difficulty": "medium",
  "prep_time_minutes": 10,
  "cook_time_minutes": 15,
  "servings": 4,
  "ingredients": [
    {"name": "spaghetti", "quantity": 400, "unit": "gram"}
  ],
  "instructions": ["Boil pasta", "Cook pancetta"],
  "rating": 4.5,
  "rating_count": 10,
  "created_at": "2026-02-12T10:00:00",
  "updated_at": "2026-02-12T10:00:00"
}
```

**Error Response:** `404 Not Found`
```json
{
  "detail": "Recipe not found"
}
```

---

### 4. Create Recipe

**Endpoint:** `POST /recipes`

**Purpose:** Create a new recipe

**Request Body:**
```json
{
  "name": "Chocolate Chip Cookies",
  "description": "Chewy and delicious cookies",
  "cuisine": "American",
  "difficulty": "easy",
  "prep_time_minutes": 15,
  "cook_time_minutes": 12,
  "servings": 24,
  "ingredients": [
    {"name": "flour", "quantity": 2.5, "unit": "cup"},
    {"name": "butter", "quantity": 1, "unit": "cup"},
    {"name": "chocolate chips", "quantity": 2, "unit": "cup"}
  ],
  "instructions": [
    "Cream butter and sugar",
    "Add eggs and vanilla",
    "Mix in dry ingredients",
    "Fold in chocolate chips",
    "Bake at 375°F for 10-12 minutes"
  ]
}
```

**Success Response:** `201 Created`
```json
{
  "id": 5,
  "name": "Chocolate Chip Cookies",
  "rating": 0.0,
  "rating_count": 0,
  "created_at": "2026-02-12T11:00:00",
  "updated_at": "2026-02-12T11:00:00"
}
```

**Error Response:** `422 Unprocessable Entity`
```json
{
  "detail": [
    {
      "loc": ["body", "name"],
      "msg": "field required",
      "type": "value_error.missing"
    }
  ]
}
```

---

### 5. Update Recipe

**Endpoint:** `PUT /recipes/{id}`

**Purpose:** Update an existing recipe

**Path Parameters:**
- `id` (integer): Recipe identifier

**Request Body:** (all fields optional)
```json
{
  "name": "Updated Recipe Name",
  "difficulty": "hard",
  "prep_time_minutes": 20
}
```

**Success Response:** `200 OK`
```json
{
  "id": 1,
  "name": "Updated Recipe Name",
  "difficulty": "hard",
  "updated_at": "2026-02-12T12:00:00"
}
```

**Error Responses:**
- `404 Not Found` - Recipe does not exist
- `422 Unprocessable Entity` - Invalid data

---

### 6. Delete Recipe

**Endpoint:** `DELETE /recipes/{id}`

**Purpose:** Remove a recipe

**Path Parameters:**
- `id` (integer): Recipe identifier

**Success Response:** `200 OK`
```json
{
  "message": "Recipe deleted successfully",
  "id": 1
}
```

**Error Response:** `404 Not Found`

---

### 7. Rate Recipe

**Endpoint:** `POST /recipes/{id}/rate`

**Purpose:** Add a rating to a recipe

**Path Parameters:**
- `id` (integer): Recipe identifier

**Request Body:**
```json
{
  "rating": 5
}
```

**Validation:**
- Rating must be between 1 and 5 (inclusive)
- Only integer ratings allowed

**Success Response:** `200 OK`
```json
{
  "id": 1,
  "name": "Spaghetti Carbonara",
  "rating": 4.6,
  "rating_count": 11,
  "message": "Rating added successfully"
}
```

**Error Responses:**
- `404 Not Found` - Recipe not found
- `422 Unprocessable Entity` - Invalid rating value

---

### 8. Search Recipes

**Endpoint:** `GET /recipes/search`

**Purpose:** Search recipes by name

**Query Parameters:**
- `q` (required): Search query string

**Response:** `200 OK`
```json
[
  {
    "id": 1,
    "name": "Spaghetti Carbonara",
    "cuisine": "Italian",
    "rating": 4.5
  }
]
```

---

### 9. Get Statistics

**Endpoint:** `GET /recipes/stats`

**Purpose:** Get recipe statistics

**Response:** `200 OK`
```json
{
  "total_recipes": 15,
  "by_cuisine": {
    "Italian": 5,
    "Mexican": 3,
    "American": 7
  },
  "by_difficulty": {
    "easy": 8,
    "medium": 5,
    "hard": 2
  },
  "average_prep_time": 18.5,
  "average_rating": 4.2
}
```

---

## Acceptance Criteria

### AC1: Health Check Endpoint
- **Given** the API is running
- **When** I send `GET /health`
- **Then** I receive status 200
- **And** response contains version information

### AC2: Create Recipe
- **Given** I have valid recipe data
- **When** I send `POST /recipes` with recipe details
- **Then** recipe is created with status 201
- **And** response contains auto-generated ID and timestamps
- **And** rating defaults to 0.0 with rating_count 0

### AC3: Create Recipe Validation
- **Given** I send `POST /recipes` without required fields
- **Then** I receive status 422
- **And** error details specify missing fields

**Given** I send invalid difficulty value
- **Then** I receive status 422
- **And** error specifies valid options

### AC4: List All Recipes
- **Given** recipes exist in the system
- **When** I send `GET /recipes`
- **Then** I receive status 200
- **And** response contains array of all recipes

### AC5: Filter Recipes
- **Given** recipes with different cuisines exist
- **When** I send `GET /recipes?cuisine=Italian`
- **Then** I receive only Italian recipes

**Given** recipes with different difficulties exist
- **When** I send `GET /recipes?difficulty=easy`
- **Then** I receive only easy recipes

### AC6: Get Single Recipe
- **Given** a recipe with ID 1 exists
- **When** I send `GET /recipes/1`
- **Then** I receive status 200
- **And** response contains complete recipe details including ingredients and instructions

**Given** recipe with ID 999 does not exist
- **When** I send `GET /recipes/999`
- **Then** I receive status 404

### AC7: Update Recipe
- **Given** a recipe exists
- **When** I send `PUT /recipes/{id}` with updated data
- **Then** I receive status 200
- **And** recipe is updated
- **And** `updated_at` timestamp is refreshed

### AC8: Update Validation
- **Given** I send `PUT /recipes/1` with invalid difficulty
- **Then** I receive status 422

**Given** I send `PUT /recipes/999` (non-existent)
- **Then** I receive status 404

### AC9: Delete Recipe
- **Given** a recipe exists
- **When** I send `DELETE /recipes/{id}`
- **Then** I receive status 200
- **And** recipe is removed from list

**Given** recipe does not exist
- **When** I send `DELETE /recipes/999`
- **Then** I receive status 404

### AC10: Rate Recipe
- **Given** a recipe exists
- **When** I send `POST /recipes/{id}/rate` with rating 5
- **Then** recipe rating is updated
- **And** rating_count is incremented
- **And** average rating is recalculated

**Given** invalid rating (0 or 6)
- **Then** I receive status 422

### AC11: Search Recipes
- **Given** recipes exist with various names
- **When** I send `GET /recipes/search?q=pasta`
- **Then** I receive recipes matching "pasta"
- **And** search is case-insensitive

### AC12: Statistics
- **Given** recipes exist
- **When** I send `GET /recipes/stats`
- **Then** I receive accurate counts by cuisine and difficulty
- **And** average calculations are correct

---

## Validation Rules

### Input Validation

| Field | Rule | Error Message |
|-------|------|---------------|
| name | Required, non-empty, max 200 chars | "Recipe name is required" |
| cuisine | Must be valid cuisine type | "Invalid cuisine type" |
| difficulty | Must be: easy, medium, or hard | "Difficulty must be easy, medium, or hard" |
| prep_time_minutes | Positive integer | "Prep time must be positive" |
| cook_time_minutes | Positive integer | "Cook time must be positive" |
| servings | Positive integer | "Servings must be at least 1" |
| ingredients | Non-empty list | "At least one ingredient required" |
| instructions | Non-empty list | "At least one instruction required" |
| rating | Integer 1-5 | "Rating must be between 1 and 5" |

### Business Rules

1. Recipe IDs are auto-generated and sequential
2. `created_at` is set automatically on creation
3. `updated_at` is refreshed on every update
4. Default rating is 0.0, rating_count is 0
5. Rating average is calculated: sum(ratings) / rating_count
6. Search is case-insensitive and matches partial names

---

## Data Storage

**Type:** In-memory storage  
**Implementation:** Python dictionary with integer keys  
**Persistence:** None (data resets on server restart)

**Structure:**
```python
recipes = {
    1: Recipe(...),
    2: Recipe(...),
    ...
}
```

**Rationale:**
- No external dependencies required
- Fast lookup by ID
- Easy to implement search and filters
- Suitable for assessment demonstration

---

## Error Handling

### FastAPI Automatic Validation

FastAPI with Pydantic provides automatic validation with detailed error messages:

```json
{
  "detail": [
    {
      "loc": ["body", "difficulty"],
      "msg": "value is not a valid enumeration member",
      "type": "type_error.enum",
      "ctx": {"enum_values": ["easy", "medium", "hard"]}
    }
  ]
}
```

### HTTP Status Codes

| Code | Usage |
|------|-------|
| 200 OK | Successful GET, PUT, DELETE, POST (rate) |
| 201 Created | Successful POST (create recipe) |
| 404 Not Found | Recipe does not exist |
| 422 Unprocessable Entity | Validation error |
| 500 Internal Server Error | Unexpected error |

---

## Non-Functional Requirements

### Performance
- All endpoints respond within 100ms
- Support up to 1000 recipes in memory
- Efficient search implementation

### Documentation
- Auto-generated OpenAPI/Swagger docs at `/docs`
- Interactive API testing at `/docs`
- ReDoc alternative documentation at `/redoc`

### Code Quality
- Type hints throughout
- Pydantic models for validation
- Follows PEP 8 style guide
- Clear separation of concerns

---

## Testing Strategy

### Test Coverage Requirements

1. **Endpoint Tests** (20+ tests)
   - All CRUD operations
   - Filtering and search
   - Rating system
   - Error cases

2. **Validation Tests** (10+ tests)
   - Required fields
   - Enum validation
   - Range validation
   - Array validation

3. **Model Tests** (5+ tests)
   - Pydantic model validation
   - Data serialization
   - Rating calculations

### Test Framework
- **Tool:** pytest with FastAPI TestClient
- **Target:** 100% endpoint coverage
- **Assertions:** Status codes, response schemas, data accuracy

---

## Out of Scope

- Database persistence
- User authentication/authorization
- Recipe images/photos
- Nutritional information
- Meal planning features
- Shopping list generation
- Recipe sharing/social features
- Comments or reviews (only ratings)

---

## Dependencies

### Runtime
- Python 3.9+
- FastAPI 0.115+
- Pydantic 2.0+
- Uvicorn 0.32+ (ASGI server)

### Development
- pytest 8.3+
- httpx 0.27+ (for TestClient)

---

## Success Metrics

This feature is considered successful when:

✅ All 9 endpoints are implemented and working  
✅ All 12 acceptance criteria are met  
✅ Test suite passes with 35+ tests  
✅ API runs locally without errors  
✅ Auto-generated documentation works  
✅ Code follows Python best practices  
✅ Pydantic validation works correctly  

---

## Implementation Notes

### AI Code Generation
This feature will be implemented using **Claude AI** as the primary code generation tool.

**AI Usage:**
1. Generate FastAPI application structure
2. Create Pydantic models
3. Implement endpoint handlers
4. Develop comprehensive test suite
5. Produce documentation

### Code Quality Standards
- PEP 8 Python style guide
- Type hints everywhere
- Pydantic models for all data
- Docstrings for all functions
- DRY principle
- Clear error messages

---

## Change Log

| Date | Version | Changes |
|------|---------|---------|
| 2026-02-12 | 1.0 | Initial specification created |

---

**Next Steps:** See TODO.md for implementation tasks