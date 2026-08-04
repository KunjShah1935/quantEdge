from pydantic import BaseModel, Field
from typing import List, Dict, Any

class IndicatorResponse(BaseModel):
    """Outbound payload returning technical indicator timeseries along with telemetry metadata."""
    symbol: str = Field(..., description="Stock ticker symbol", examples=["AAPL"])
    rows_processed: int = Field(..., description="Total pricing rows loaded from database", examples=[252])
    calculation_time_ms: int = Field(..., description="Calculations execution duration in milliseconds", examples=[4])
    indicator_parameters: Dict[str, Any] = Field(..., description="Parameters applied for the indicator calculation")
    
    # Timeseries data containing date and indicator keys
    # Example: [{"trading_date": "2023-01-01", "close": 150.0, "sma": 148.5}]
    series: List[Dict[str, Any]] = Field(
        ..., 
        description="Chronological timeseries array containing dates, closing prices, and indicator values."
    )
