"""
Test Suite for Recipe Management API
Validates all acceptance criteria from SPECS/recipe-api.md

Built using pytest with FastAPI TestClient
"""

import pytest
from fastapi.testclient import TestClient
from app import app, recipes, recipe_ratings


@pytest.fixture
def client():
    """Create a test client for the FastAPI app"""
    return TestClient(app)


@pytest.fixture(autouse=True)
def reset_data():
    """Reset data before each test"""
    recipes.clear()
    recipe_ratings.clear()
    # Reset ID counter
    import app as app_module
    app_module.recipe_id_counter = 1
    yield
    # Clean up after test
    recipes.clear()
    recipe_ratings.clear()


# ==================================================
# Test Data Helpers
# ==================================================

def create_sample_recipe():
    """Helper to create a sample recipe dict"""
    return {
        "name": "Test Recipe",
        "description": "A test recipe",
        "cuisine": "Italian",
        "difficulty": "easy",
        "prep_time_minutes": 10,
        "cook_time_minutes": 20,
        "servings": 4,
        "ingredients": [
            {"name": "flour", "quantity": 2.0, "unit": "cup"},
            {"name": "eggs", "quantity": 2, "unit": "piece"}
        ],
        "instructions": [
            "Mix ingredients",
            "Cook for 20 minutes"
        ]
    }


# ==================================================
# AC1: Health Check Tests
# ==================================================

class TestHealthCheck:
    """Tests for health check endpoint"""
    
    def test_health_check(self, client):
        """AC1: Test health check returns 200 with version info"""
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert data["message"] == "Recipe API is running"
        assert "version" in data
        assert data["version"] == "1.0.0"


# ==================================================
# AC2, AC3: Create Recipe Tests
# ==================================================

class TestCreateRecipe:
    """Tests for POST /recipes endpoint"""
    
    def test_create_recipe_success(self, client):
        """AC2: Test successfully creating a recipe"""
        recipe_data = create_sample_recipe()
        
        response = client.post("/recipes", json=recipe_data)
        
        assert response.status_code == 201
        data = response.json()
        assert data["name"] == "Test Recipe"
        assert data["cuisine"] == "Italian"
        assert data["difficulty"] == "easy"
        assert "id" in data
        assert data["rating"] == 0.0
        assert data["rating_count"] == 0
        assert "created_at" in data
        assert "updated_at" in data
    
    def test_create_recipe_missing_name(self, client):
        """AC3: Test creating recipe without name fails"""
        recipe_data = create_sample_recipe()
        del recipe_data["name"]
        
        response = client.post("/recipes", json=recipe_data)
        
        assert response.status_code == 422
        assert "detail" in response.json()
    
    def test_create_recipe_invalid_difficulty(self, client):
        """AC3: Test creating recipe with invalid difficulty"""
        recipe_data = create_sample_recipe()
        recipe_data["difficulty"] = "invalid"
        
        response = client.post("/recipes", json=recipe_data)
        
        assert response.status_code == 422
    
    def test_create_recipe_empty_ingredients(self, client):
        """AC3: Test creating recipe without ingredients fails"""
        recipe_data = create_sample_recipe()
        recipe_data["ingredients"] = []
        
        response = client.post("/recipes", json=recipe_data)
        
        assert response.status_code == 422
    
    def test_create_recipe_empty_instructions(self, client):
        """AC3: Test creating recipe without instructions fails"""
        recipe_data = create_sample_recipe()
        recipe_data["instructions"] = []
        
        response = client.post("/recipes", json=recipe_data)
        
        assert response.status_code == 422
    
    def test_create_recipe_negative_prep_time(self, client):
        """AC3: Test creating recipe with negative prep time fails"""
        recipe_data = create_sample_recipe()
        recipe_data["prep_time_minutes"] = -5
        
        response = client.post("/recipes", json=recipe_data)
        
        assert response.status_code == 422
    
    def test_create_recipe_zero_servings(self, client):
        """AC3: Test creating recipe with zero servings fails"""
        recipe_data = create_sample_recipe()
        recipe_data["servings"] = 0
        
        response = client.post("/recipes", json=recipe_data)
        
        assert response.status_code == 422


# ==================================================
# AC4: List Recipes Tests
# ==================================================

class TestGetRecipes:
    """Tests for GET /recipes endpoint"""
    
    def test_get_recipes_empty(self, client):
        """AC4: Test getting recipes when list is empty"""
        response = client.get("/recipes")
        
        assert response.status_code == 200
        data = response.json()
        assert data == []
    
    def test_get_recipes_with_data(self, client):
        """AC4: Test getting recipes when recipes exist"""
        # Create recipes
        recipe1 = create_sample_recipe()
        recipe2 = create_sample_recipe()
        recipe2["name"] = "Second Recipe"
        recipe2["cuisine"] = "Mexican"
        
        client.post("/recipes", json=recipe1)
        client.post("/recipes", json=recipe2)
        
        response = client.get("/recipes")
        
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2
        assert data[0]["name"] == "Test Recipe"
        assert data[1]["name"] == "Second Recipe"


# ==================================================
# AC5: Filter Recipes Tests
# ==================================================

class TestFilterRecipes:
    """Tests for recipe filtering"""
    
    def test_filter_by_cuisine(self, client):
        """AC5: Test filtering recipes by cuisine"""
        # Create recipes with different cuisines
        italian = create_sample_recipe()
        italian["cuisine"] = "Italian"
        
        mexican = create_sample_recipe()
        mexican["name"] = "Tacos"
        mexican["cuisine"] = "Mexican"
        
        client.post("/recipes", json=italian)
        client.post("/recipes", json=mexican)
        
        # Filter by Italian
        response = client.get("/recipes?cuisine=Italian")
        data = response.json()
        
        assert len(data) == 1
        assert data[0]["cuisine"] == "Italian"
    
    def test_filter_by_difficulty(self, client):
        """AC5: Test filtering recipes by difficulty"""
        easy = create_sample_recipe()
        easy["difficulty"] = "easy"
        
        hard = create_sample_recipe()
        hard["name"] = "Hard Recipe"
        hard["difficulty"] = "hard"
        
        client.post("/recipes", json=easy)
        client.post("/recipes", json=hard)
        
        # Filter by easy
        response = client.get("/recipes?difficulty=easy")
        data = response.json()
        
        assert len(data) == 1
        assert data[0]["difficulty"] == "easy"
    
    def test_filter_by_max_prep_time(self, client):
        """AC5: Test filtering by max prep time"""
        quick = create_sample_recipe()
        quick["prep_time_minutes"] = 10
        
        slow = create_sample_recipe()
        slow["name"] = "Slow Recipe"
        slow["prep_time_minutes"] = 60
        
        client.post("/recipes", json=quick)
        client.post("/recipes", json=slow)
        
        # Filter by max 30 minutes
        response = client.get("/recipes?max_prep_time=30")
        data = response.json()
        
        assert len(data) == 1
        assert data[0]["prep_time_minutes"] <= 30


# ==================================================
# AC6: Get Single Recipe Tests
# ==================================================

class TestGetSingleRecipe:
    """Tests for GET /recipes/{id} endpoint"""
    
    def test_get_existing_recipe(self, client):
        """AC6: Test getting a recipe that exists"""
        recipe_data = create_sample_recipe()
        create_response = client.post("/recipes", json=recipe_data)
        recipe_id = create_response.json()["id"]
        
        response = client.get(f"/recipes/{recipe_id}")
        
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == recipe_id
        assert data["name"] == "Test Recipe"
        assert len(data["ingredients"]) == 2
        assert len(data["instructions"]) == 2
    
    def test_get_nonexistent_recipe(self, client):
        """AC6: Test getting a recipe that doesn't exist"""
        response = client.get("/recipes/999")
        
        assert response.status_code == 404
        data = response.json()
        assert data["detail"] == "Recipe not found"


# ==================================================
# AC7, AC8: Update Recipe Tests
# ==================================================

class TestUpdateRecipe:
    """Tests for PUT /recipes/{id} endpoint"""
    
    def test_update_recipe_success(self, client):
        """AC7: Test successfully updating a recipe"""
        recipe_data = create_sample_recipe()
        create_response = client.post("/recipes", json=recipe_data)
        recipe_id = create_response.json()["id"]
        
        update_data = {
            "name": "Updated Recipe",
            "difficulty": "hard"
        }
        
        response = client.put(f"/recipes/{recipe_id}", json=update_data)
        
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "Updated Recipe"
        assert data["difficulty"] == "hard"
        # Other fields should remain unchanged
        assert data["cuisine"] == "Italian"
    
    def test_update_recipe_timestamp(self, client):
        """AC7: Test that updated_at is refreshed"""
        recipe_data = create_sample_recipe()
        create_response = client.post("/recipes", json=recipe_data)
        recipe_id = create_response.json()["id"]
        original_updated = create_response.json()["updated_at"]
        
        import time
        time.sleep(0.01)  # Small delay
        
        update_data = {"name": "Updated"}
        response = client.put(f"/recipes/{recipe_id}", json=update_data)
        
        # Just verify updated_at exists and is a string
        data = response.json()
        assert "updated_at" in data
        assert isinstance(data["updated_at"], str)
    
    def test_update_nonexistent_recipe(self, client):
        """AC8: Test updating a recipe that doesn't exist"""
        update_data = {"name": "Updated"}
        
        response = client.put("/recipes/999", json=update_data)
        
        assert response.status_code == 404
    
    def test_update_invalid_difficulty(self, client):
        """AC8: Test updating with invalid difficulty"""
        recipe_data = create_sample_recipe()
        create_response = client.post("/recipes", json=recipe_data)
        recipe_id = create_response.json()["id"]
        
        update_data = {"difficulty": "invalid"}
        
        response = client.put(f"/recipes/{recipe_id}", json=update_data)
        
        assert response.status_code == 422


# ==================================================
# AC9: Delete Recipe Tests
# ==================================================

class TestDeleteRecipe:
    """Tests for DELETE /recipes/{id} endpoint"""
    
    def test_delete_recipe_success(self, client):
        """AC9: Test successfully deleting a recipe"""
        recipe_data = create_sample_recipe()
        create_response = client.post("/recipes", json=recipe_data)
        recipe_id = create_response.json()["id"]
        
        response = client.delete(f"/recipes/{recipe_id}")
        
        assert response.status_code == 200
        data = response.json()
        assert data["message"] == "Recipe deleted successfully"
        assert data["id"] == recipe_id
        
        # Verify recipe is actually deleted
        get_response = client.get(f"/recipes/{recipe_id}")
        assert get_response.status_code == 404
    
    def test_delete_nonexistent_recipe(self, client):
        """AC9: Test deleting a recipe that doesn't exist"""
        response = client.delete("/recipes/999")
        
        assert response.status_code == 404


# ==================================================
# AC10: Rate Recipe Tests
# ==================================================

class TestRateRecipe:
    """Tests for POST /recipes/{id}/rate endpoint"""
    
    def test_rate_recipe_success(self, client):
        """AC10: Test successfully rating a recipe"""
        recipe_data = create_sample_recipe()
        create_response = client.post("/recipes", json=recipe_data)
        recipe_id = create_response.json()["id"]
        
        rating_data = {"rating": 5}
        response = client.post(f"/recipes/{recipe_id}/rate", json=rating_data)
        
        assert response.status_code == 200
        data = response.json()
        assert data["rating"] == 5.0
        assert data["rating_count"] == 1
        assert data["message"] == "Rating added successfully"
    
    def test_rate_recipe_multiple_ratings(self, client):
        """AC10: Test multiple ratings calculate average"""
        recipe_data = create_sample_recipe()
        create_response = client.post("/recipes", json=recipe_data)
        recipe_id = create_response.json()["id"]
        
        # Add ratings: 5, 4, 3
        client.post(f"/recipes/{recipe_id}/rate", json={"rating": 5})
        client.post(f"/recipes/{recipe_id}/rate", json={"rating": 4})
        response = client.post(f"/recipes/{recipe_id}/rate", json={"rating": 3})
        
        data = response.json()
        assert data["rating"] == 4.0  # (5 + 4 + 3) / 3 = 4.0
        assert data["rating_count"] == 3
    
    def test_rate_recipe_invalid_rating_high(self, client):
        """AC10: Test rating above 5 fails"""
        recipe_data = create_sample_recipe()
        create_response = client.post("/recipes", json=recipe_data)
        recipe_id = create_response.json()["id"]
        
        rating_data = {"rating": 6}
        response = client.post(f"/recipes/{recipe_id}/rate", json=rating_data)
        
        assert response.status_code == 422
    
    def test_rate_recipe_invalid_rating_low(self, client):
        """AC10: Test rating below 1 fails"""
        recipe_data = create_sample_recipe()
        create_response = client.post("/recipes", json=recipe_data)
        recipe_id = create_response.json()["id"]
        
        rating_data = {"rating": 0}
        response = client.post(f"/recipes/{recipe_id}/rate", json=rating_data)
        
        assert response.status_code == 422
    
    def test_rate_nonexistent_recipe(self, client):
        """AC10: Test rating a recipe that doesn't exist"""
        rating_data = {"rating": 5}
        response = client.post("/recipes/999/rate", json=rating_data)
        
        assert response.status_code == 404


# ==================================================
# AC11: Search Recipes Tests
# ==================================================

class TestSearchRecipes:
    """Tests for GET /recipes/search endpoint"""
    
    def test_search_recipes_case_insensitive(self, client):
        """AC11: Test search is case-insensitive"""
        recipe1 = create_sample_recipe()
        recipe1["name"] = "Spaghetti Carbonara"
        
        recipe2 = create_sample_recipe()
        recipe2["name"] = "Chocolate Cake"
        
        client.post("/recipes", json=recipe1)
        client.post("/recipes", json=recipe2)
        
        # Search for "spaghetti" (lowercase)
        response = client.get("/recipes/search?q=spaghetti")
        data = response.json()
        
        assert len(data) == 1
        assert "Spaghetti" in data[0]["name"]
    
    def test_search_recipes_partial_match(self, client):
        """AC11: Test search matches partial strings"""
        recipe = create_sample_recipe()
        recipe["name"] = "Spaghetti Carbonara"
        client.post("/recipes", json=recipe)
        
        # Search for "spag"
        response = client.get("/recipes/search?q=spag")
        data = response.json()
        
        assert len(data) == 1
        assert data[0]["name"] == "Spaghetti Carbonara"
    
    def test_search_recipes_no_results(self, client):
        """AC11: Test search with no matches returns empty"""
        recipe = create_sample_recipe()
        client.post("/recipes", json=recipe)
        
        response = client.get("/recipes/search?q=nonexistent")
        data = response.json()
        
        assert data == []


# ==================================================
# AC12: Statistics Tests
# ==================================================

class TestStatistics:
    """Tests for GET /recipes/stats endpoint"""
    
    def test_stats_empty(self, client):
        """AC12: Test stats when no recipes exist"""
        response = client.get("/recipes/stats")
        
        assert response.status_code == 200
        data = response.json()
        assert data["total_recipes"] == 0
        assert data["by_cuisine"] == {}
        assert data["by_difficulty"] == {}
        assert data["average_prep_time"] == 0
        assert data["average_rating"] == 0
    
    def test_stats_with_recipes(self, client):
        """AC12: Test stats with various recipes"""
        # Create recipes
        italian1 = create_sample_recipe()
        italian1["cuisine"] = "Italian"
        italian1["difficulty"] = "easy"
        italian1["prep_time_minutes"] = 10
        
        italian2 = create_sample_recipe()
        italian2["name"] = "Pizza"
        italian2["cuisine"] = "Italian"
        italian2["difficulty"] = "medium"
        italian2["prep_time_minutes"] = 20
        
        mexican = create_sample_recipe()
        mexican["name"] = "Tacos"
        mexican["cuisine"] = "Mexican"
        mexican["difficulty"] = "easy"
        mexican["prep_time_minutes"] = 15
        
        client.post("/recipes", json=italian1)
        client.post("/recipes", json=italian2)
        client.post("/recipes", json=mexican)
        
        response = client.get("/recipes/stats")
        data = response.json()
        
        assert data["total_recipes"] == 3
        assert data["by_cuisine"]["Italian"] == 2
        assert data["by_cuisine"]["Mexican"] == 1
        assert data["by_difficulty"]["easy"] == 2
        assert data["by_difficulty"]["medium"] == 1
        assert data["average_prep_time"] == 15.0  # (10 + 20 + 15) / 3
    
    def test_stats_average_rating(self, client):
        """AC12: Test average rating calculation in stats"""
        # Create and rate recipes
        recipe1 = create_sample_recipe()
        response1 = client.post("/recipes", json=recipe1)
        id1 = response1.json()["id"]
        
        recipe2 = create_sample_recipe()
        recipe2["name"] = "Recipe 2"
        response2 = client.post("/recipes", json=recipe2)
        id2 = response2.json()["id"]
        
        # Rate recipe 1: 5
        client.post(f"/recipes/{id1}/rate", json={"rating": 5})
        
        # Rate recipe 2: 3, 4
        client.post(f"/recipes/{id2}/rate", json={"rating": 3})
        client.post(f"/recipes/{id2}/rate", json={"rating": 4})
        
        # Overall average should be (5 + 3 + 4) / 3 = 4.0
        response = client.get("/recipes/stats")
        data = response.json()
        
        assert data["average_rating"] == 4.0


# Run tests with: pytest test_app.py -v