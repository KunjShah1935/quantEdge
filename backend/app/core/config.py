import os
from typing import List
from pydantic import BaseModel, Field
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Settings(BaseModel):
    PROJECT_NAME: str = Field(default="QuantEdge")
    VERSION: str = Field(default="1.0.0")
    DEBUG: bool = Field(default=False)
    SECRET_KEY: str = Field(default="institutional-grade-trading-secret-key-change-in-production")
    DATABASE_URL: str = Field(default="postgresql://postgres:0209@localhost:5432/quantedge")
    
    # CORS Configuration
    CORS_ORIGINS: List[str] = Field(default=["*"])

    class Config:
        frozen = True

# Instantiate config
# We read values directly from environment or default to values above
settings = Settings(
    PROJECT_NAME=os.getenv("PROJECT_NAME", "QuantEdge"),
    DEBUG=os.getenv("DEBUG", "False").lower() in ("true", "1", "t"),
    SECRET_KEY=os.getenv("SECRET_KEY", "institutional-grade-trading-secret-key-change-in-production"),
    DATABASE_URL=os.getenv("DATABASE_URL", "postgresql://postgres:0209@localhost:5432/quantedge"),
    CORS_ORIGINS=[origin.strip() for origin in os.getenv("CORS_ORIGINS", "*").split(",") if origin.strip()]
)
