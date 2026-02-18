from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def create_book_with_rating(rating):
    book = client.post("/books", json={
        "title": "Book",
        "author": "Author",
        "published_year": 2020,
        "genre": "Genre",
        "description": "Desc"
    }).json()

    client.post(f"/books/{book['id']}/reviews",
                json={"rating": rating, "comment": "Review"})

    return book


def test_filter_min_rating():
    create_book_with_rating(5)
    create_book_with_rating(2)

    response = client.get("/books?min_rating=4")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_filter_edge_zero():
    response = client.get("/books?min_rating=0")
    assert response.status_code == 200


def test_invalid_min_rating():
    response = client.get("/books?min_rating=10")
    assert response.status_code == 400
