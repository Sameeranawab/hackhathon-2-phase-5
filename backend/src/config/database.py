"""
Database configuration for Neon PostgreSQL
"""
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from urllib.parse import quote_plus


# Get database URL from environment variable
DATABASE_URL = os.getenv("DATABASE_URL")

# For Neon PostgreSQL, we need to encode special characters in the URL
if DATABASE_URL and "postgresql" in DATABASE_URL:
    # Decode and re-encode the URL to handle special characters properly
    encoded_url = quote_plus(DATABASE_URL)
    engine = create_engine(
        f"postgresql+asyncpg://{encoded_url}",
        pool_size=10,
        max_overflow=20,
        pool_pre_ping=True,
        pool_recycle=300,
    )
else:
    # Fallback to a local SQLite database for development
    engine = create_engine("sqlite+aiosqlite:///./todo_chatbot.db")


SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    """Dependency to get database session."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()