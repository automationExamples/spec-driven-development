from fastapi import FastAPI, HTTPException, Query
from . import schemas, crud

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Book Review API is running"}


@app.post("/books", response_model=schemas.BookResponse, status_code=201)
def create_book(book: schemas.BookCreate):
    return crud.create_book(book)


@app.post("/books/{book_id}/reviews",
          response_model=schemas.ReviewResponse,
          status_code=201)
def add_review(book_id: int, review: schemas.ReviewCreate):
    result = crud.add_review(book_id, review)
    if not result:
        raise HTTPException(status_code=404, detail="Book not found")
    return result


@app.get("/books", response_model=list[schemas.BookResponse])
def get_books(min_rating: float | None = Query(default=None)):
    if min_rating is not None and (min_rating < 0 or min_rating > 5):
        raise HTTPException(status_code=400,
                            detail="min_rating must be between 0 and 5")
    return crud.list_books(min_rating)


@app.get("/books/{book_id}", response_model=schemas.BookResponse)
def get_book(book_id: int):
    book = crud.get_book(book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


@app.get("/books/{book_id}/reviews",
         response_model=list[schemas.ReviewResponse])
def get_reviews(book_id: int):
    result = crud.list_reviews(book_id)
    if result is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return result
