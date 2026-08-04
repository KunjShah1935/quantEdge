import logging
from fastapi import APIRouter, Depends, status
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from sqlalchemy.sql import text
from app.database.database import get_db
from app.core.config import settings

logger = logging.getLogger("app")
router = APIRouter()

@router.get("/", status_code=status.HTTP_200_OK)
def read_root():
    """Returns basic platform metadata."""
    return {
        "project": settings.PROJECT_NAME,
        "version": settings.VERSION,
        "status": "running"
    }

@router.get("/health")
def health_check(db: Session = Depends(get_db)):
    """Verifies API health and checks physical database connectivity."""
    try:
        # Perform query to test DB connection
        db.execute(text("SELECT 1"))
        return {
            "database": "connected",
            "api": "healthy"
        }
    except Exception as e:
        logger.error(f"Health check failed database connectivity: {str(e)}")
        return JSONResponse(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            content={
                "database": "disconnected",
                "api": "healthy"  # The API is running and healthy enough to respond, but DB is down
            }
        )
