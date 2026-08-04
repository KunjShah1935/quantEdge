from datetime import date, datetime
from pydantic import BaseModel, Field, ConfigDict

class HistoricalPriceResponse(BaseModel):
    """Pydantic model for outbound serialization of stock price records."""
    id: int = Field(..., description="Internal price record primary key", examples=[101])
    stock_id: int = Field(..., description="Stock primary key association", examples=[1])
    trading_date: date = Field(..., description="Date of market trading close", examples=["2023-05-15"])
    open: float = Field(..., description="Opening price", examples=[172.56])
    high: float = Field(..., description="Session maximum price", examples=[174.12])
    low: float = Field(..., description="Session minimum price", examples=[171.88])
    close: float = Field(..., description="Unadjusted closing price", examples=[173.80])
    adjusted_close: float = Field(..., description="Corporate action split/dividend adjusted close", examples=[173.50])
    volume: int = Field(..., description="Aggregate volume traded", examples=[52430000])
    created_at: datetime = Field(..., description="Record insertion timestamp")
    updated_at: datetime = Field(..., description="Record last modification timestamp")

    model_config = ConfigDict(from_attributes=True)
