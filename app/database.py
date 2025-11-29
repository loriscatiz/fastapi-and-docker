from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models import Base

# Create engine once - this lives for the lifetime of your app
engine = create_engine("sqlite:///app/db.sqlite3", echo=True)

# SessionLocal is a factory - it creates sessions when you call it
SessionLocal = sessionmaker(bind=engine)


# This function is still useful for initial setup
def init_db():
    Base.metadata.create_all(engine)
