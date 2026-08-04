import logging
import sys
from app.core.config import settings

def setup_logging():
    log_level = logging.DEBUG if settings.DEBUG else logging.INFO
    
    # Institutional dashboard clean log format
    log_format = (
        "[%(asctime)s] %(levelname)s [%(name)s] %(message)s"
    )
    
    logging.basicConfig(
        level=log_level,
        format=log_format,
        handlers=[
            logging.StreamHandler(sys.stdout)
        ],
        force=True # Override default configurations
    )
    
    # Set logger levels for clarity
    logging.getLogger("uvicorn").setLevel(logging.INFO)
    logging.getLogger("sqlalchemy.engine").setLevel(logging.WARNING if not settings.DEBUG else logging.INFO)
    
    logger = logging.getLogger("app")
    logger.info("Logging system initialized.")
