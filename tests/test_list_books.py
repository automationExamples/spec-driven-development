from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def create_book():
    return client.post("/books", json={
        "title": "Book",
        "author": "Author",
        "published_year": 2020,
        "genre": "Genre",
        "description": "Desc"
    }).json()


def test_empty_books():
    response = client.get("/books")
    assert response.status_code == 200
    assert response.json() == []


def test_single_book():
    create_book()
    response = client.get("/books")

    assert response.status_code == 200
    assert len(response.json()) >= 1


def test_review_count():
    book = create_book()

    client.post(f"/books/{book['id']}/reviews",
                json={"rating": 5, "comment": "Great"})

    response = client.get("/books")
    data = response.json()[0]

    assert data["review_count"] == 1
