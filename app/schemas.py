from pydantic import BaseModel, validator
from datetime import datetime


class BookCreate(BaseModel):
    title: str
    author: str
    published_year: int
    genre: str
    description: str

    @validator("title", "author", "genre", "description")
    def not_empty(cls, v):
        if not v.strip():
            raise ValueError("Field must not be empty")
        return v

    @validator("published_year")
    def valid_year(cls, v):
        current_year = datetime.now().year
        if v <= 0 or v > current_year:
            raise ValueError("Invalid published year")
        return v


class BookResponse(BaseModel):
    id: int
    title: str
    author: str
    published_year: int
    genre: str
    description: str
    average_rating: float
    review_count: int


class ReviewCreate(BaseModel):
    rating: int
    comment: str

    @validator("rating")
    def rating_range(cls, v):
        if v < 1 or v > 5:
            raise ValueError("Rating must be between 1 and 5")
        return v

    @validator("comment")
    def comment_not_empty(cls, v):
        if not v.strip():
            raise ValueError("Comment must not be empty")
        return v


class ReviewResponse(BaseModel):
    id: int
    book_id: int
    rating: int
    comment: str
