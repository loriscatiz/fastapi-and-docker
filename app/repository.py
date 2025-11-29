from sqlalchemy.orm import Session
from app.models import Book, Author
from app.schemas import BookCreate


def get_all_books(db: Session):
    return db.query(Book).all()


def get_book_by_id(db: Session, book_id: int):
    return db.query(Book).filter(Book.id == book_id).first()


def create_book(db: Session, book_data: BookCreate):
    book = Book(
        title=book_data.title,
        author=book_data.author,
        year=book_data.year,
    )
    db.add(book)
    db.commit()
    db.refresh(book)
    return book
