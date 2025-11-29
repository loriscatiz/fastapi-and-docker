import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models import Base

# Load environment variables from .env file
load_dotenv()

# Get the database URL from environment
DATABASE_URL = os.getenv("DATABASE_URL") or ""

# Create engine with the URL from env
engine = create_engine(DATABASE_URL, echo=True)

SessionLocal = sessionmaker(bind=engine)


def init_db():
    Base.metadata.create_all(engine)
