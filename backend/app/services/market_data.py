import logging
import time
from datetime import date, timedelta
from typing import Tuple, Dict, Any, List
import pandas as pd
import yfinance as yf
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.stock import Stock
from app.models.historical_price import HistoricalPrice
from app.core.exceptions import AppError, DatabaseError

logger = logging.getLogger("app")

class MarketDataService:
    """Ingestion engine for securities list and historical prices from Yahoo Finance."""

    def download_and_sync(
        self, 
        db: Session, 
        symbol: str, 
        start_date: date, 
        end_date: date
    ) -> Dict[str, Any]:
        """Public orchestrator to sync stock and history.
        
        Validates the ticker, registers/updates the stock details, and inserts
        non-duplicate historical ticks inside safe transactions.
        """
        start_time = time.time()
        symbol_upper = symbol.strip().upper()
        
        logger.info(f"Market data sync started for {symbol_upper} from {start_date} to {end_date}")

        # 1. Validate Symbol
        if not self._validate_symbol(symbol_upper):
            logger.warning(f"Validation failed for symbol: {symbol_upper}")
            raise AppError(f"Invalid stock ticker symbol or no history available: '{symbol_upper}'", status_code=400)

        # 2. Fetch stock metadata
        metadata = self._fetch_stock_metadata(symbol_upper)

        # 3. Retrieve or Create Stock
        try:
            stock = db.query(Stock).filter(Stock.symbol == symbol_upper).first()
            if stock:
                logger.info(f"Stock {symbol_upper} already registered. Updating metadata.")
                stock = self._update_existing_stock(db, stock, metadata)
            else:
                logger.info(f"Registering new stock: {symbol_upper}")
                stock = self._save_stock(db, symbol_upper, metadata)
        except Exception as e:
            logger.error(f"Database error during stock upsert for {symbol_upper}: {str(e)}")
            raise DatabaseError(f"Failed to upsert stock entity: {str(e)}")

        # 4. Fetch historical data
        df = self._fetch_historical_data(symbol_upper, start_date, end_date)
        if df.empty:
            logger.info(f"No historical prices returned for {symbol_upper} in date range.")
            return {
                "stock": symbol_upper,
                "inserted_rows": 0,
                "skipped_rows": 0,
                "execution_time_ms": int((time.time() - start_time) * 1000)
            }

        # 5. Insert historical prices (with duplicate checks)
        try:
            inserted, skipped = self._save_historical_prices(db, stock.id, df, start_date, end_date)
        except Exception as e:
            logger.error(f"Database error during price insertion for {symbol_upper}: {str(e)}")
            raise DatabaseError(f"Failed to save historical price records: {str(e)}")

        duration_ms = int((time.time() - start_time) * 1000)
        logger.info(
            f"Market data sync completed for {symbol_upper}. "
            f"Inserted: {inserted}, Skipped: {skipped}, Duration: {duration_ms}ms"
        )

        return {
            "stock": symbol_upper,
            "inserted_rows": inserted,
            "skipped_rows": skipped,
            "execution_time_ms": duration_ms
        }

    # ==========================================
    # Private Helper Ingestion Operations
    # ==========================================

    def _validate_symbol(self, symbol: str) -> bool:
        """Validates symbol presence and checks if historical ticks exist."""
        try:
            ticker = yf.Ticker(symbol)
            # Try fetching a tiny sample to confirm existence
            hist = ticker.history(period="1d")
            return not hist.empty
        except Exception as e:
            logger.error(f"Error checking symbol validity for {symbol}: {str(e)}")
            return False

    def _fetch_stock_metadata(self, symbol: str) -> Dict[str, Any]:
        """Downloads profile information for stock from Yahoo Finance."""
        defaults = {
            "company_name": symbol,
            "exchange": "Unknown",
            "sector": "Unknown",
            "currency": "USD",
            "market_cap": None,
            "industry": "Unknown",
            "country": "Unknown"
        }
        
        try:
            ticker = yf.Ticker(symbol)
            info = ticker.info
            if not info or not isinstance(info, dict):
                return defaults

            return {
                "company_name": info.get("longName") or info.get("shortName") or symbol,
                "exchange": info.get("exchange") or "Unknown",
                "sector": info.get("sector") or "Unknown",
                "currency": info.get("currency") or "USD",
                "market_cap": info.get("marketCap"),
                "industry": info.get("industry") or "Unknown",
                "country": info.get("country") or "Unknown"
            }
        except Exception as e:
            logger.warning(f"Could not retrieve ticker info metadata for {symbol}: {str(e)}. Using defaults.")
            return defaults

    def _fetch_historical_data(self, symbol: str, start_date: date, end_date: date) -> pd.DataFrame:
        """Downloads dataframe from yfinance. Inclusive of end_date."""
        try:
            ticker = yf.Ticker(symbol)
            # yfinance end_date is exclusive, add 1 day to make it inclusive
            inclusive_end = end_date + timedelta(days=1)
            
            # Fetch unadjusted and adjusted prices by disabling auto_adjust
            df = ticker.history(
                start=start_date.isoformat(),
                end=inclusive_end.isoformat(),
                auto_adjust=False
            )
            return df
        except Exception as e:
            logger.error(f"Error pulling historical data for {symbol} from yfinance: {str(e)}")
            return pd.DataFrame()

    def _save_stock(self, db: Session, symbol: str, metadata: Dict[str, Any]) -> Stock:
        """Saves a new Stock entity in the database within a transaction."""
        stock = Stock(
            symbol=symbol,
            company_name=metadata["company_name"],
            exchange=metadata["exchange"],
            sector=metadata["sector"],
            currency=metadata["currency"],
            market_cap=metadata["market_cap"],
            industry=metadata["industry"],
            country=metadata["country"]
        )
        
        try:
            db.add(stock)
            db.commit()
            db.refresh(stock)
            return stock
        except Exception as e:
            db.rollback()
            logger.error(f"Transaction failed during Stock save: {str(e)}")
            raise e

    def _update_existing_stock(self, db: Session, stock: Stock, metadata: Dict[str, Any]) -> Stock:
        """Updates metadata profile fields of a registered stock within a transaction."""
        try:
            stock.company_name = metadata["company_name"]
            stock.exchange = metadata["exchange"]
            stock.sector = metadata["sector"]
            stock.currency = metadata["currency"]
            stock.market_cap = metadata["market_cap"]
            stock.industry = metadata["industry"]
            stock.country = metadata["country"]
            
            db.commit()
            db.refresh(stock)
            return stock
        except Exception as e:
            db.rollback()
            logger.error(f"Transaction failed during Stock update: {str(e)}")
            raise e

    def _save_historical_prices(
        self, 
        db: Session, 
        stock_id: int, 
        df: pd.DataFrame, 
        start_date: date, 
        end_date: date
    ) -> Tuple[int, int]:
        """Filters duplicates and bulk inserts price records in a transaction."""
        # 1. Fetch dates already recorded in the DB in this range to avoid duplicates
        existing_price_dates = db.execute(
            select(HistoricalPrice.trading_date)
            .filter(HistoricalPrice.stock_id == stock_id)
            .filter(HistoricalPrice.trading_date.between(start_date, end_date))
        ).scalars().all()
        
        existing_set = set(existing_price_dates)
        
        inserted_count = 0
        skipped_count = 0
        price_mappings: List[Dict[str, Any]] = []

        # 2. Iterate DataFrame rows
        for timestamp, row in df.iterrows():
            # Extract date from index timestamp
            trading_date = timestamp.date()
            
            if trading_date in existing_set:
                skipped_count += 1
                continue

            # In some cases, volume or prices could be missing. Skip invalid rows.
            if pd.isna(row['Close']) or pd.isna(row['Open']):
                continue

            # Populate mapped bulk dictionary
            price_mappings.append({
                "stock_id": stock_id,
                "trading_date": trading_date,
                "open": float(row['Open']),
                "high": float(row['High']),
                "low": float(row['Low']),
                "close": float(row['Close']),
                "adjusted_close": float(row.get('Adj Close', row['Close'])),
                "volume": int(row['Volume'])
            })
            inserted_count += 1

        # 3. Bulk insert to optimize speed
        if price_mappings:
            try:
                db.bulk_insert_mappings(HistoricalPrice, price_mappings)
                db.commit()
            except Exception as e:
                db.rollback()
                logger.error(f"Transaction failed during bulk Price insert: {str(e)}")
                raise e

        return inserted_count, skipped_count
