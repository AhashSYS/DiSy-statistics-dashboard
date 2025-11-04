from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from typing import Generator

from app.core.config import get_database_settings

# Get database settings
db_settings = get_database_settings()

# Create base class for models
Base = declarative_base()

# Create engine and session factory
engine = create_engine(db_settings.url)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db() -> Generator[Session, None, None]:
    """Database dependency that provides a SQLAlchemy session"""
    db = SessionLocal()
    yield db
    db.close()
