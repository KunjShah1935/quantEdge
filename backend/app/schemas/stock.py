from datetime import date, datetime
from typing import Optional
from pydantic import BaseModel, Field, ConfigDict, field_validator, model_validator

class StockBase(BaseModel):
    """Base fields representing stock metadata."""
    symbol: str = Field(..., description="Unique stock ticker symbol (e.g. AAPL)", examples=["AAPL"])
    company_name: Optional[str] = Field(None, description="Full registered corporate name", examples=["Apple Inc."])
    exchange: Optional[str] = Field(None, description="Stock market exchange", examples=["NASDAQ"])
    sector: Optional[str] = Field(None, description="Industrial sector", examples=["Technology"])
    currency: Optional[str] = Field(None, description="Trading currency", examples=["USD"])
    market_cap: Optional[int] = Field(None, description="Market capitalization size in currency denomination", examples=[2850000000000])
    industry: Optional[str] = Field(None, description="Corporate industry classification", examples=["Consumer Electronics"])
    country: Optional[str] = Field(None, description="Country of incorporation", examples=["United States"])

class StockCreate(StockBase):
    """Payload to register a new stock."""
    @field_validator('symbol')
    @classmethod
    def clean_symbol(cls, v: str) -> str:
        s = v.strip().upper()
        if not s:
            raise ValueError("Symbol cannot be empty or whitespace only")
        return s

class StockResponse(StockBase):
    """Serialized stock data with primary key and audit timestamps."""
    id: int = Field(..., description="Internal primary database ID", examples=[1])
    created_at: datetime = Field(..., description="Creation audit timestamp")
    updated_at: datetime = Field(..., description="Last updated audit timestamp")

    model_config = ConfigDict(from_attributes=True)

class DownloadRequest(BaseModel):
    """Payload to trigger historical data downloads."""
    symbol: str = Field(..., description="Securities symbol to fetch from Yahoo Finance", examples=["MSFT"])
    start_date: date = Field(..., description="Start date for simulation records (YYYY-MM-DD)", examples=["2023-01-01"])
    end_date: date = Field(..., description="End date for simulation records (YYYY-MM-DD)", examples=["2023-12-31"])

    @field_validator('symbol')
    @classmethod
    def clean_symbol(cls, v: str) -> str:
        s = v.strip().upper()
        if not s:
            raise ValueError("Symbol cannot be empty")
        return s

    @model_validator(mode='after')
    def validate_dates(self) -> 'DownloadRequest':
        if self.start_date > self.end_date:
            raise ValueError("start_date must be less than or equal to end_date")
        if self.end_date > date.today():
            raise ValueError("end_date cannot be in the future")
        return self
