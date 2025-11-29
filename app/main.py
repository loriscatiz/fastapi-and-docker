from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from app import repository
from app.models import Book
from app.database import SessionLocal, init_db
from app.repository import get_all_books
from app.schemas import BookCreate, BookResponse

init_db()
app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db  # Give the session to whoever needs it
    finally:
        db.close()  # Always close it, even if there's an error


@app.get("/books")
async def get_books(db: Session = Depends(get_db)):
    return get_all_books(db)


@app.get("/books/{id:int}")
async def get_book_by_id(id: int, db: Session = Depends(get_db)):
    return repository.get_book_by_id(db, id)


@app.post("/books", response_model=BookResponse)
async def create_book(book_data: BookCreate, db: Session = Depends(get_db)):

    return repository.create_book(db, book_data)
