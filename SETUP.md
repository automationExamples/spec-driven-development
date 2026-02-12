# Setup and Usage Guide - Recipe Management API

This document explains how to set up and run the Recipe Management API built with FastAPI.

> **Note:** This is the user documentation. See `README.md` for assessment details.

---

## Prerequisites

- **Python 3.12.0 installed on your system
- **pip** package installer
- **Git** (for cloning the repository)

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/automationExamples/spec-driven-development.git
cd spec-driven-development
```

### 2. Create Virtual Environment

**Windows:**
```powershell
python -m venv venv
.\venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

Key dependencies:
- FastAPI 0.115.0
- Uvicorn[standard] 0.32.0
- Pydantic 2.9.0
- pytest 8.3.4
- httpx 0.27.2

---

## Running the Application

### Start the Server

```bash
python app.py
```

Or use uvicorn directly:

```bash
uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

Expected output:
```
============================================================
🍳 Recipe Management API Starting
============================================================
📋 Specification: SPECS/recipe-api.md
📝 Sample recipes loaded: 2
🌐 Server: http://localhost:8000
💚 Health check: http://localhost:8000/health
📚 API Documentation: http://localhost:8000/docs
📖 Alternative docs: http://localhost:8000/redoc
============================================================
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

The API will be available at **http://localhost:8000**

### Verify It's Running

Open a browser or use curl:

```bash
curl http://localhost:8000/health
```

Expected response:
```json
{
  "status": "healthy",
  "message": "Recipe API is running",
  "version": "1.0.0"
}
```

---

## Interactive API Documentation

FastAPI provides **automatic interactive API documentation**!

### Swagger UI (Recommended)

Open your browser to:
```
http://localhost:8000/docs
```

Features:
- Browse all endpoints
- See request/response schemas
- **Try out API calls directly in the browser**
- View automatic validation rules

### ReDoc (Alternative)

Open your browser to:
```
http://localhost:8000/redoc
```

Features:
- Clean, professional documentation
- Better for reading and printing
- Shows all models and schemas

---

## Running Tests

### Run All Tests

```bash
pytest test_app.py -v
```

Expected output:
```
========================================== test session starts ==========================================
platform win32 -- Python 3.12.0, pytest-8.3.4, pluggy-1.6.0 -- C:\Users\anjul\spec-driven-development\venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\anjul\spec-driven-development
plugins: anyio-4.12.1
collected 32 items                                                                                       

test_app.py::TestHealthCheck::test_health_check PASSED                                             [  3%]
test_app.py::TestCreateRecipe::test_create_recipe_success PASSED                                   [  6%]
test_app.py::TestCreateRecipe::test_create_recipe_missing_name PASSED                              [  9%]
test_app.py::TestCreateRecipe::test_create_recipe_invalid_difficulty PASSED                        [ 12%]
test_app.py::TestCreateRecipe::test_create_recipe_empty_ingredients PASSED                         [ 15%] 
test_app.py::TestCreateRecipe::test_create_recipe_empty_instructions PASSED                        [ 18%]
test_app.py::TestCreateRecipe::test_create_recipe_negative_prep_time PASSED                        [ 21%] 
test_app.py::TestCreateRecipe::test_create_recipe_zero_servings PASSED                             [ 25%]
test_app.py::TestGetRecipes::test_get_recipes_empty PASSED                                         [ 28%]
test_app.py::TestGetRecipes::test_get_recipes_with_data PASSED                                     [ 31%]
test_app.py::TestFilterRecipes::test_filter_by_cuisine PASSED                                      [ 34%]
test_app.py::TestFilterRecipes::test_filter_by_difficulty PASSED                                   [ 37%]
test_app.py::TestFilterRecipes::test_filter_by_max_prep_time PASSED                                [ 40%]
test_app.py::TestGetSingleRecipe::test_get_existing_recipe PASSED                                  [ 43%]
test_app.py::TestGetSingleRecipe::test_get_nonexistent_recipe PASSED                               [ 46%] 
test_app.py::TestUpdateRecipe::test_update_recipe_success PASSED                                   [ 50%]
test_app.py::TestUpdateRecipe::test_update_recipe_timestamp PASSED                                 [ 53%]
test_app.py::TestUpdateRecipe::test_update_nonexistent_recipe PASSED                               [ 56%]
test_app.py::TestUpdateRecipe::test_update_invalid_difficulty PASSED                               [ 59%]
test_app.py::TestDeleteRecipe::test_delete_recipe_success PASSED                                   [ 62%]
test_app.py::TestDeleteRecipe::test_delete_nonexistent_recipe PASSED                               [ 65%]
test_app.py::TestRateRecipe::test_rate_recipe_success PASSED                                       [ 68%]
test_app.py::TestRateRecipe::test_rate_recipe_multiple_ratings PASSED                              [ 71%]
test_app.py::TestRateRecipe::test_rate_recipe_invalid_rating_high PASSED                           [ 75%] 
test_app.py::TestRateRecipe::test_rate_recipe_invalid_rating_low PASSED                            [ 78%] 
test_app.py::TestRateRecipe::test_rate_nonexistent_recipe PASSED                                   [ 81%] 
test_app.py::TestSearchRecipes::test_search_recipes_case_insensitive PASSED                        [ 84%] 
test_app.py::TestSearchRecipes::test_search_recipes_partial_match PASSED                           [ 87%] 
test_app.py::TestSearchRecipes::test_search_recipes_no_results PASSED                              [ 90%] 
test_app.py::TestStatistics::test_stats_empty PASSED                                               [ 93%] 
test_app.py::TestStatistics::test_stats_with_recipes PASSED                                        [ 96%] 
test_app.py::TestStatistics::test_stats_average_rating PASSED                                      [100%] 

========================================== 32 passed in 1.84s ===========================================
```

### Run Specific Test Class

```bash
pytest test_app.py::TestCreateRecipe -v
```

### Run with Coverage Report

```bash
pytest test_app.py -v --cov=app --cov-report=term-missing
```

---

## API Usage Examples

### Using curl

**Get all recipes:**
```bash
curl http://localhost:8000/recipes
```

**Filter by cuisine:**
```bash
curl http://localhost:8000/recipes?cuisine=Italian
```

**Filter by difficulty:**
```bash
curl http://localhost:8000/recipes?difficulty=easy
```

**Get single recipe:**
```bash
curl http://localhost:8000/recipes/1
```

**Create a recipe:**
```bash
curl -X POST http://localhost:8000/recipes \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Pancakes",
    "description": "Fluffy breakfast pancakes",
    "cuisine": "American",
    "difficulty": "easy",
    "prep_time_minutes": 10,
    "cook_time_minutes": 15,
    "servings": 4,
    "ingredients": [
      {"name": "flour", "quantity": 2, "unit": "cup"},
      {"name": "milk", "quantity": 1.5, "unit": "cup"},
      {"name": "eggs", "quantity": 2, "unit": "piece"}
    ],
    "instructions": [
      "Mix dry ingredients",
      "Add wet ingredients",
      "Cook on griddle until golden"
    ]
  }'
```

**Update a recipe:**
```bash
curl -X PUT http://localhost:8000/recipes/1 \
  -H "Content-Type: application/json" \
  -d '{"difficulty": "medium"}'
```

**Delete a recipe:**
```bash
curl -X DELETE http://localhost:8000/recipes/1
```

**Rate a recipe:**
```bash
curl -X POST http://localhost:8000/recipes/1/rate \
  -H "Content-Type: application/json" \
  -d '{"rating": 5}'
```

**Search recipes:**
```bash
curl http://localhost:8000/recipes/search?q=pasta
```

**Get statistics:**
```bash
curl http://localhost:8000/recipes/stats
```

---

### Using Python requests

```python
import requests

BASE_URL = "http://localhost:8000"

# Get all recipes
response = requests.get(f"{BASE_URL}/recipes")
print(response.json())

# Create a recipe
new_recipe = {
    "name": "Chocolate Cake",
    "cuisine": "American",
    "difficulty": "medium",
    "prep_time_minutes": 20,
    "cook_time_minutes": 30,
    "servings": 8,
    "ingredients": [
        {"name": "flour", "quantity": 2, "unit": "cup"},
        {"name": "cocoa powder", "quantity": 0.75, "unit": "cup"}
    ],
    "instructions": [
        "Preheat oven to 350°F",
        "Mix dry ingredients",
        "Add wet ingredients",
        "Bake for 30 minutes"
    ]
}
response = requests.post(f"{BASE_URL}/recipes", json=new_recipe)
recipe_id = response.json()["id"]
print(f"Created recipe with ID: {recipe_id}")

# Rate the recipe
requests.post(f"{BASE_URL}/recipes/{recipe_id}/rate", json={"rating": 5})

# Get statistics
stats = requests.get(f"{BASE_URL}/recipes/stats").json()
print(f"Total recipes: {stats['total_recipes']}")
```

---

### Using the Swagger UI (Easiest!)

1. Go to http://localhost:8000/docs
2. Click on any endpoint (e.g., "POST /recipes")
3. Click "Try it out"
4. Fill in the example data
5. Click "Execute"
6. See the response!

---

## API Endpoints Summary

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Health check |
| GET | `/recipes` | List all recipes (with filters) |
| GET | `/recipes/{id}` | Get single recipe |
| POST | `/recipes` | Create new recipe |
| PUT | `/recipes/{id}` | Update recipe |
| DELETE | `/recipes/{id}` | Delete recipe |
| POST | `/recipes/{id}/rate` | Rate a recipe (1-5) |
| GET | `/recipes/search` | Search recipes by name |
| GET | `/recipes/stats` | Get statistics |

For detailed endpoint specifications, see `SPECS/recipe-api.md`

---

## Project Structure

```
spec-driven-development/
├── SPECS/
│   └── recipe-api.md          # Feature specification
├── app.py                      # FastAPI application
├── test_app.py                 # Test suite (32 tests)
├── requirements.txt            # Python dependencies
├── TODO.md                     # Implementation tracking
├── SETUP.md                    # This file
├── README.md                   # Assessment documentation
└── RULES.md                    # Development rules
```

---

## Development Workflow

This project follows **spec-driven development**:

1. **Specification First** - Feature defined in SPECS/ before coding
2. **Implementation** - Code written using FastAPI and Pydantic
3. **Testing** - Tests validate all acceptance criteria
4. **Documentation** - Auto-generated with FastAPI

See `RULES.md` for the complete workflow.

---

## Troubleshooting

### Port 8000 Already in Use

**Error:** `Address already in use`

**Solution:**
```bash
# Find process using port 8000
# Windows:
netstat -ano | findstr :8000

# Linux/Mac:
lsof -i :8000

# Kill the process or change port in app.py
```

### Module Not Found

**Error:** `ModuleNotFoundError: No module named 'fastapi'`

**Solution:**
```bash
# Make sure virtual environment is activated
# Windows:
.\venv\Scripts\activate

# Linux/Mac:
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

### Pydantic Validation Errors

FastAPI uses Pydantic for automatic validation. If you get 422 errors:

1. Check the error response - it shows exactly which field is invalid
2. Refer to SPECS/recipe-api.md for validation rules
3. Use the Swagger UI at /docs to see required schema

### Tests Failing

**Issue:** Tests fail with import errors

**Solution:**
```bash
# Make sure you're using the test file name
pytest test_app.py -v

# If imports fail, run from project root
cd /path/to/spec-driven-development
pytest test_app.py -v
```

---

## FastAPI-Specific Features

### Automatic Request Validation

FastAPI validates all requests automatically using Pydantic models:

- Missing required fields → 422 error
- Wrong data types → 422 error  
- Invalid enum values → 422 error
- Out-of-range values → 422 error

### Type Hints

The entire codebase uses Python type hints for better code quality and IDE support.

### Async Support

FastAPI supports async/await (though this project uses synchronous endpoints for simplicity).

### OpenAPI Schema

Automatic OpenAPI 3.0 schema generation at:
- JSON: http://localhost:8000/openapi.json

---

## Sample Data

The application starts with 2 sample recipes:

1. **Spaghetti Carbonara** (Italian, medium difficulty)
2. **Chocolate Chip Cookies** (American, easy difficulty)

Sample data is loaded automatically when you run `python app.py`

---

## Stopping the Application

Press `Ctrl + C` in the terminal where the server is running.

---

## Deactivating Virtual Environment

```bash
deactivate
```

---

## Additional Resources

- **FastAPI Documentation:** https://fastapi.tiangolo.com/
- **Pydantic Documentation:** https://docs.pydantic.dev/
- **pytest Documentation:** https://docs.pytest.org/
- **Uvicorn Documentation:** https://www.uvicorn.org/

---

## Support

For issues or questions about this assessment project, refer to:
- Feature specification: `SPECS/recipe-api.md`
- Development rules: `RULES.md`
- Assessment requirements: `README.md`

---

**Last Updated:** 2026-02-12  
**Version:** 1.0.0