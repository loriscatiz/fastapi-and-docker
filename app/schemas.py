from pydantic import BaseModel

# What you ACCEPT when creating a book (no ID - database will generate it)
class BookCreate(BaseModel):
    title: str
    author: int  # author_id
    year: int

# What you RETURN (includes the ID)
class BookResponse(BaseModel):
    id: int
    title: str
    author: int
    year: int
    
    class Config:
        from_attributes = True  # Allows Pydantic to read from SQLAlchemy models
