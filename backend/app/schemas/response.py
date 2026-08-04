from typing import Generic, TypeVar, Optional
from pydantic import BaseModel

T = TypeVar('T')

class ApiResponse(BaseModel, Generic[T]):
    """Standardized institutional API envelope for all QuantEdge routes."""
    success: bool
    message: str
    data: Optional[T] = None
