from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Optional, Dict
from datetime import datetime
from enum import Enum


# ==================================================
# Models
# ==================================================

class DifficultyEnum(str, Enum):
    easy = "easy"
    medium = "medium"
    hard = "hard"


class Ingredient(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    quantity: float = Field(..., gt=0)
    unit: str = Field(..., min_length=1, max_length=50)


class RecipeBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)
    description: str = Field(default="", max_length=1000)
    cuisine: str = Field(..., min_length=1, max_length=50)
    difficulty: DifficultyEnum
    prep_time_minutes: int = Field(..., gt=0)
    cook_time_minutes: int = Field(..., gt=0)
    servings: int = Field(..., ge=1)
    ingredients: List[Ingredient] = Field(..., min_length=1)
    instructions: List[str] = Field(..., min_length=1)


class RecipeCreate(RecipeBase):
    pass


class RecipeUpdate(BaseModel):
    name: Optional[str] = Field(None)
    description: Optional[str] = None
    cuisine: Optional[str] = None
    difficulty: Optional[DifficultyEnum] = None
    prep_time_minutes: Optional[int] = Field(None, gt=0)
    cook_time_minutes: Optional[int] = Field(None, gt=0)
    servings: Optional[int] = Field(None, ge=1)
    ingredients: Optional[List[Ingredient]] = None
    instructions: Optional[List[str]] = None


class Recipe(RecipeBase):
    id: int
    rating: float
    rating_count: int
    created_at: str
    updated_at: str


class RatingCreate(BaseModel):
    rating: int = Field(..., ge=1, le=5)


# ==================================================
# App Setup
# ==================================================

app = FastAPI(
    title="Recipe Management API",
    description="A RESTful API for managing cooking recipes",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

recipes: Dict[int, dict] = {}
recipe_ratings: Dict[int, List[int]] = {}
recipe_id_counter = 1


# ==================================================
# Helpers
# ==================================================

def get_next_id():
    global recipe_id_counter
    rid = recipe_id_counter
    recipe_id_counter += 1
    return rid


def calculate_average_rating(recipe_id: int):
    ratings = recipe_ratings.get(recipe_id, [])
    if not ratings:
        return 0.0, 0
    avg = sum(ratings) / len(ratings)
    return round(avg, 1), len(ratings)


# ==================================================
# Endpoints
# ==================================================

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "Recipe API is running",
        "version": "1.0.0"
    }


@app.get("/recipes", response_model=List[Recipe])
def get_recipes(
    cuisine: Optional[str] = None,
    difficulty: Optional[DifficultyEnum] = None,
    max_prep_time: Optional[int] = None
):
    result = list(recipes.values())

    if cuisine:
        result = [r for r in result if r["cuisine"].lower() == cuisine.lower()]

    if difficulty:
        result = [r for r in result if r["difficulty"] == difficulty.value]

    if max_prep_time:
        result = [r for r in result if r["prep_time_minutes"] <= max_prep_time]

    return result


# ==================================================
# STATIC ROUTES (MUST COME BEFORE {recipe_id})
# ==================================================

@app.get("/recipes/search", response_model=List[Recipe])
def search_recipes(q: str = Query(..., min_length=1)):
    q_lower = q.lower()
    return [
        r for r in recipes.values()
        if q_lower in r["name"].lower()
    ]


@app.get("/recipes/stats")
def get_statistics():
    if not recipes:
        return {
            "total_recipes": 0,
            "by_cuisine": {},
            "by_difficulty": {},
            "average_prep_time": 0,
            "average_rating": 0
        }

    by_cuisine: Dict[str, int] = {}
    by_difficulty: Dict[str, int] = {}

    for r in recipes.values():
        by_cuisine[r["cuisine"]] = by_cuisine.get(r["cuisine"], 0) + 1
        by_difficulty[r["difficulty"]] = by_difficulty.get(r["difficulty"], 0) + 1

    avg_prep = round(
        sum(r["prep_time_minutes"] for r in recipes.values()) / len(recipes),
        1
    )

    rated = [r for r in recipes.values() if r["rating_count"] > 0]

    if rated:
        total = sum(r["rating"] * r["rating_count"] for r in rated)
        count = sum(r["rating_count"] for r in rated)
        avg_rating = round(total / count, 1)
    else:
        avg_rating = 0.0

    return {
        "total_recipes": len(recipes),
        "by_cuisine": by_cuisine,
        "by_difficulty": by_difficulty,
        "average_prep_time": avg_prep,
        "average_rating": avg_rating
    }


# ==================================================
# DYNAMIC ROUTES
# ==================================================

@app.get("/recipes/{recipe_id}", response_model=Recipe)
def get_recipe(recipe_id: int):
    if recipe_id not in recipes:
        raise HTTPException(status_code=404, detail="Recipe not found")
    return recipes[recipe_id]


@app.post("/recipes", response_model=Recipe, status_code=201)
def create_recipe(recipe: RecipeCreate):
    rid = get_next_id()
    now = datetime.now().isoformat()

    data = {
        "id": rid,
        **recipe.model_dump(),
        "rating": 0.0,
        "rating_count": 0,
        "created_at": now,
        "updated_at": now
    }

    recipes[rid] = data
    recipe_ratings[rid] = []

    return data


@app.put("/recipes/{recipe_id}", response_model=Recipe)
def update_recipe(recipe_id: int, update: RecipeUpdate):
    if recipe_id not in recipes:
        raise HTTPException(status_code=404, detail="Recipe not found")

    data = recipes[recipe_id]

    for k, v in update.model_dump(exclude_unset=True).items():
        data[k] = v

    data["updated_at"] = datetime.now().isoformat()

    return data


@app.delete("/recipes/{recipe_id}")
def delete_recipe(recipe_id: int):
    if recipe_id not in recipes:
        raise HTTPException(status_code=404, detail="Recipe not found")

    del recipes[recipe_id]
    recipe_ratings.pop(recipe_id, None)

    return {
        "message": "Recipe deleted successfully",
        "id": recipe_id
    }


@app.post("/recipes/{recipe_id}/rate")
def rate_recipe(recipe_id: int, rating_data: RatingCreate):
    if recipe_id not in recipes:
        raise HTTPException(status_code=404, detail="Recipe not found")

    recipe_ratings.setdefault(recipe_id, []).append(rating_data.rating)

    avg, count = calculate_average_rating(recipe_id)

    recipes[recipe_id]["rating"] = avg
    recipes[recipe_id]["rating_count"] = count

    return {
        "id": recipe_id,
        "name": recipes[recipe_id]["name"],
        "rating": avg,
        "rating_count": count,
        "message": "Rating added successfully"
    }






# ==================================================
# Application Startup
# ==================================================

if __name__ == "__main__":
    import uvicorn
    
    # Add sample data
    sample_recipe1 = {
        "id": get_next_id(),
        "name": "Spaghetti Carbonara",
        "description": "Classic Italian pasta dish with eggs, cheese, and pancetta",
        "cuisine": "Italian",
        "difficulty": "medium",
        "prep_time_minutes": 10,
        "cook_time_minutes": 15,
        "servings": 4,
        "ingredients": [
            {"name": "spaghetti", "quantity": 400, "unit": "gram"},
            {"name": "eggs", "quantity": 4, "unit": "piece"},
            {"name": "pancetta", "quantity": 200, "unit": "gram"},
            {"name": "parmesan cheese", "quantity": 100, "unit": "gram"}
        ],
        "instructions": [
            "Boil pasta in salted water until al dente",
            "Cook pancetta until crispy",
            "Mix eggs with grated parmesan",
            "Combine hot pasta with pancetta",
            "Add egg mixture off heat, stirring quickly"
        ],
        "rating": 0.0,
        "rating_count": 0,
        "created_at": datetime.now().isoformat(),
        "updated_at": datetime.now().isoformat()
    }
    
    sample_recipe2 = {
        "id": get_next_id(),
        "name": "Chocolate Chip Cookies",
        "description": "Soft and chewy cookies loaded with chocolate chips",
        "cuisine": "American",
        "difficulty": "easy",
        "prep_time_minutes": 15,
        "cook_time_minutes": 12,
        "servings": 24,
        "ingredients": [
            {"name": "flour", "quantity": 2.5, "unit": "cup"},
            {"name": "butter", "quantity": 1, "unit": "cup"},
            {"name": "sugar", "quantity": 1, "unit": "cup"},
            {"name": "chocolate chips", "quantity": 2, "unit": "cup"}
        ],
        "instructions": [
            "Cream butter and sugar together",
            "Add eggs and vanilla",
            "Mix in dry ingredients",
            "Fold in chocolate chips",
            "Bake at 375°F for 10-12 minutes"
        ],
        "rating": 0.0,
        "rating_count": 0,
        "created_at": datetime.now().isoformat(),
        "updated_at": datetime.now().isoformat()
    }
    
    recipes[sample_recipe1["id"]] = sample_recipe1
    recipes[sample_recipe2["id"]] = sample_recipe2
    recipe_ratings[sample_recipe1["id"]] = []
    recipe_ratings[sample_recipe2["id"]] = []
    
    print("=" * 60)
    print("🍳 Recipe Management API Starting")
    print("=" * 60)
    print("📋 Specification: SPECS/recipe-api.md")
    print("📝 Sample recipes loaded: 2")
    print("🌐 Server: http://localhost:8000")
    print("💚 Health check: http://localhost:8000/health")
    print("📚 API Documentation: http://localhost:8000/docs")
    print("📖 Alternative docs: http://localhost:8000/redoc")
    print("=" * 60)
    
    uvicorn.run(app, host="0.0.0.0", port=8000)