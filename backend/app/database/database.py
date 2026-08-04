import logging
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from app.core.config import settings

logger = logging.getLogger("app")

try:
    engine = create_engine(
        settings.DATABASE_URL,
        pool_pre_ping=True, # Periodically checks db health
        pool_size=10,
        max_overflow=20
    )
    logger.info("SQLAlchemy database engine initialized.")
except Exception as e:
    logger.error(f"Failed to create SQLAlchemy engine: {e}")
    raise e

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

class Base(DeclarativeBase):
    """Declarative Base class for SQLAlchemy 2.0 models."""
    pass

def get_db():
    """Dependency injection yield function for DB sessions.
    
    Ensures that connections are closed after requests complete.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()