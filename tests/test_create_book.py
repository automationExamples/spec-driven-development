from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_create_book_success():
    response = client.post("/books", json={
        "title": "Clean Code",
        "author": "Robert C. Martin",
        "published_year": 2008,
        "genre": "Software Engineering",
        "description": "A handbook of agile software craftsmanship."
    })

    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Clean Code"
    assert data["average_rating"] == 0.0


def test_create_book_missing_field():
    response = client.post("/books", json={
        "title": "Book",
        "author": "Author",
        "published_year": 2020,
        "genre": "Genre"
    })

    assert response.status_code == 422


def test_create_book_invalid_year():
    response = client.post("/books", json={
        "title": "Future Book",
        "author": "Author",
        "published_year": 3000,
        "genre": "Genre",
        "description": "Desc"
    })

    assert response.status_code == 422


def test_create_book_empty_field():
    response = client.post("/books", json={
        "title": "",
        "author": "Author",
        "published_year": 2020,
        "genre": "Genre",
        "description": "Desc"
    })

    assert response.status_code == 422
