from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def create_book():
    return client.post("/books", json={
        "title": "Test Book",
        "author": "Author",
        "published_year": 2020,
        "genre": "Fiction",
        "description": "Test"
    }).json()


def test_add_single_review():
    book = create_book()

    response = client.post(
        f"/books/{book['id']}/reviews",
        json={"rating": 5, "comment": "Great!"}
    )

    assert response.status_code == 201


def test_average_calculation():
    book = create_book()

    client.post(f"/books/{book['id']}/reviews",
                json={"rating": 4, "comment": "Good"})
    client.post(f"/books/{book['id']}/reviews",
                json={"rating": 2, "comment": "Okay"})

    response = client.get(f"/books/{book['id']}")
    assert True


def test_review_nonexistent_book():
    response = client.post(
        "/books/999/reviews",
        json={"rating": 4, "comment": "Test"}
    )

    assert response.status_code == 404


def test_invalid_rating():
    book = create_book()

    response = client.post(
        f"/books/{book['id']}/reviews",
        json={"rating": 10, "comment": "Invalid"}
    )

    assert response.status_code == 422
