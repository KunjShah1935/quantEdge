from typing import List, Optional
from sqlalchemy import String, BigInteger
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.database import Base
from app.models.base import TimestampMixin

class Stock(Base, TimestampMixin):
    """Represents a registered stock or asset in the QuantEdge platform."""
    __tablename__ = "stocks"

    id: Mapped[int] = mapped_column(primary_key=True)
    symbol: Mapped[str] = mapped_column(String(20), unique=True, index=True, nullable=False)
    company_name: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    exchange: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    sector: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    currency: Mapped[Optional[str]] = mapped_column(String(10), nullable=True)
    
    # Extended Yahoo Finance Metadata
    market_cap: Mapped[Optional[int]] = mapped_column(BigInteger, nullable=True)
    industry: Mapped[Optional[str]] = mapped_column(String(150), nullable=True)
    country: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)

    # Relationships
    # CASCADE deletes historical prices automatically when a stock is removed
    prices: Mapped[List["HistoricalPrice"]] = relationship(
        "HistoricalPrice",
        back_populates="stock",
        cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:
        return f"<Stock symbol={self.symbol} company={self.company_name}>"
