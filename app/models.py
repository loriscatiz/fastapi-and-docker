from sqlalchemy import ForeignKey
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

class Base(DeclarativeBase):
    id: Mapped[int] = mapped_column(primary_key=True)


class Author(Base):
    __tablename__ = "author"

    first_name: Mapped[str]
    last_name: Mapped[str]

class Book(Base):
    __tablename__ = "book"

    title: Mapped[str]
    author: Mapped[int] = mapped_column(ForeignKey("author.id"))
    year: Mapped[int]


    def __repr__(self) -> str:
        return f"Book(id={self.id!r}, title={self.title!r}, author={self.author!r}, year={self.year!r})"
