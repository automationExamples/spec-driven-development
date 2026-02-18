from statistics import mean

books = []
reviews = []

book_id_counter = 1
review_id_counter = 1


def reset_storage():
    global books, reviews, book_id_counter, review_id_counter
    books = []
    reviews = []
    book_id_counter = 1
    review_id_counter = 1


def create_book(book_data):
    global book_id_counter

    book = {
        "id": book_id_counter,
        "title": book_data.title,
        "author": book_data.author,
        "published_year": book_data.published_year,
        "genre": book_data.genre,
        "description": book_data.description,
        "average_rating": 0.0,
        "review_count": 0,
    }

    books.append(book)
    book_id_counter += 1
    return book


def add_review(book_id, review_data):
    global review_id_counter

    book = next((b for b in books if b["id"] == book_id), None)
    if not book:
        return None

    review = {
        "id": review_id_counter,
        "book_id": book_id,
        "rating": review_data.rating,
        "comment": review_data.comment,
    }

    reviews.append(review)
    review_id_counter += 1

    book_reviews = [r["rating"] for r in reviews if r["book_id"] == book_id]
    book["average_rating"] = mean(book_reviews)
    book["review_count"] = len(book_reviews)

    return review


def list_books(min_rating=None):
    result = books
    if min_rating is not None:
        result = [b for b in books if b["average_rating"] >= min_rating]
    return result


def get_book(book_id):
    return next((b for b in books if b["id"] == book_id), None)


def list_reviews(book_id):
    book = get_book(book_id)
    if not book:
        return None
    return [r for r in reviews if r["book_id"] == book_id]
