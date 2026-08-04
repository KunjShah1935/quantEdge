from datetime import date
from sqlalchemy import ForeignKey, Integer, Float, Date, BigInteger, UniqueConstraint, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.database import Base
from app.models.base import TimestampMixin

class HistoricalPrice(Base, TimestampMixin):
    """Represents historical price data for a registered stock at a specific trading date."""
    __tablename__ = "historical_prices"

    id: Mapped[int] = mapped_column(primary_key=True)
    stock_id: Mapped[int] = mapped_column(
        Integer, 
        ForeignKey("stocks.id", ondelete="CASCADE"), 
        nullable=False
    )
    
    trading_date: Mapped[date] = mapped_column(Date, nullable=False)
    
    # OHLC Prices
    open: Mapped[float] = mapped_column(Float, nullable=False)
    high: Mapped[float] = mapped_column(Float, nullable=False)
    low: Mapped[float] = mapped_column(Float, nullable=False)
    close: Mapped[float] = mapped_column(Float, nullable=False)
    adjusted_close: Mapped[float] = mapped_column(Float, nullable=False)
    
    # Volume
    volume: Mapped[int] = mapped_column(BigInteger, nullable=False)

    # Relationships
    stock: Mapped["Stock"] = relationship("Stock", back_populates="prices")

    # Table constraints and performance-optimized indexes
    __table_args__ = (
        UniqueConstraint("stock_id", "trading_date", name="uq_stock_date"),
        Index("idx_stock_date", "stock_id", "trading_date"),
        Index("idx_trading_date", "trading_date"),
    )

    def __repr__(self) -> str:
        return f"<HistoricalPrice stock_id={self.stock_id} date={self.trading_date} close={self.close}>"
