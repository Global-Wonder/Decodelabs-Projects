from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

# IN MEMORY DATA STORE (RESETS WHEN SERVER RESTARTS)
books = [
    {"id": 1, "title": "Python Basics", "author": "Real P", "pages": 635},
    {"id": 2, "title": "Breaking the Rules", "author": "Stephen G.", "pages": 115}
]

# REQUEST BODY MODEL
class Book(BaseModel):
    title: str
    author: str
    pages: int

# GET ALL BOOKS
@app.get("/books")
def get_books(limit: int | None = None):
    # Get all books, optionally limited by count
    if limit:
        return {"books": books[:limit]}
    return {"books": books}

# GET SINGLE BOOK
@app.get("/books/{book_id}")
def get_book(book_id: int):
    # Get a specific book ID
    for book in books:
        if book["id"] == book_id:
            return book
        
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Book not found"
    )

# CREATE BOOK
@app.post("/books")
def create_book(book: Book):
    # Create a new book entry
    new_book = {
        "id": len(books) + 1,
        "title": book.title,
        "author": book.author,
        "pages": book.pages
    }
    books.append(new_book)
    return new_book

# UPDATE BOOK
@app.put("/books/{book_id}")
def update_book(book_id: int, updated_book: Book):
    for book in books:
        if book["id"] == book_id:
            book["title"] = updated_book.title
            book["author"] = updated_book.author
            book["pages"] = updated_book.pages
            return book
        
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Book not found"
    )

# DELETE BOOK
@app.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: int):
    for index, book in enumerate(books):
        if book["id"] == book_id:
            books.pop(index)
            return
        
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Book not found"
    )





