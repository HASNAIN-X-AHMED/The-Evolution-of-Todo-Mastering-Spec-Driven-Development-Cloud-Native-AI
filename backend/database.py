from sqlmodel import create_engine, Session
from contextlib import contextmanager
from models.domain import User, Todo
import os
from dotenv import load_dotenv

# Load environment variables from multiple possible locations
load_dotenv('.env')  # Current directory
load_dotenv('../.env')  # Parent directory

# Get database URL from environment or use default
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./todo_app.db")

# Create the database engine
engine = create_engine(DATABASE_URL, echo=True)


def create_db_and_tables():
    """Create all database tables"""
    from sqlmodel import SQLModel
    SQLModel.metadata.create_all(engine)


@contextmanager
def get_session():
    """Provide a transactional scope around a series of operations."""
    with Session(engine) as session:
        yield session


def get_session_dep():
    """Dependency for FastAPI to get database session"""
    with Session(engine) as session:
        yield session