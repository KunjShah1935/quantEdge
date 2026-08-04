import logging
import time
from datetime import date
from typing import Dict, Any, List, Optional, Tuple
import pandas as pd
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.stock import Stock
from app.models.historical_price import HistoricalPrice
from app.indicators import INDICATORS_MAP
from app.core.exceptions import AppError, DatabaseError

logger = logging.getLogger("app")

class IndicatorService:
    """Core engine to load pricing data and compute vectorized technical indicators in memory."""

    def load_historical_df(
        self, 
        db: Session, 
        symbol: str, 
        end_date: Optional[date] = None
    ) -> Tuple[pd.DataFrame, Stock]:
        """Loads historical timeseries from PostgreSQL once and compiles a clean sorted DataFrame.
        
        This prevents cold starts for EMA and RSI, loading all records up to end_date.
        """
        symbol_upper = symbol.strip().upper()
        
        # 1. Find Stock Entity
        stock = db.query(Stock).filter(Stock.symbol == symbol_upper).first()
        if not stock:
            raise AppError(f"Stock ticker symbol '{symbol_upper}' is not registered.", status_code=404)

        # 2. Build Query for pricing records
        query = select(HistoricalPrice).filter(HistoricalPrice.stock_id == stock.id)
        if end_date:
            query = query.filter(HistoricalPrice.trading_date <= end_date)
            
        # Ensure chronological ordering
        query = query.order_by(HistoricalPrice.trading_date.asc())
        
        prices = db.execute(query).scalars().all()
        if not prices:
            raise AppError(f"No historical prices available for ticker '{symbol_upper}'.", status_code=400)

        # 3. Load to Pandas DataFrame
        data = [{
            "trading_date": p.trading_date,
            "open": float(p.open),
            "high": float(p.high),
            "low": float(p.low),
            "close": float(p.close),
            "volume": int(p.volume)
        } for p in prices]
        
        df = pd.DataFrame(data)
        
        # 4. Check for duplicates in date index and raise if any
        if df["trading_date"].duplicated().any():
            logger.warning(f"Duplicate trading dates detected for {symbol_upper} in database.")
            df = df.drop_duplicates(subset=["trading_date"], keep="first")
            
        # Ensure index is set to trading_date for clean joining
        df = df.set_index("trading_date")
        
        # Check required columns are present
        required_cols = ["open", "high", "low", "close", "volume"]
        for col in required_cols:
            if col not in df.columns:
                raise AppError(f"Data corruption error: Missing '{col}' column in price records.", status_code=500)

        # Manage any missing values by drop or interpolation
        df = df.dropna()
        if df.empty:
            raise AppError(f"No valid price records available for '{symbol_upper}' after filtering NaN values.", status_code=400)
            
        return df, stock

    def get_indicator(
        self,
        db: Session,
        symbol: str,
        indicator_name: str,
        parameters: Dict[str, Any],
        start_date: Optional[date] = None,
        end_date: Optional[date] = None,
        precision: int = 4,
        preloaded_df: Optional[pd.DataFrame] = None
    ) -> Dict[str, Any]:
        """Calculates a specific indicator for a stock, supporting cached DataFrames.
        
        Designed for Module 4 Strategy Engine compatibility.
        """
        start_time = time.time()
        indicator_name_lower = indicator_name.strip().lower()

        if indicator_name_lower not in INDICATORS_MAP:
            raise AppError(f"Unsupported indicator requested: '{indicator_name}'", status_code=400)

        # 1. Load DataFrame (reuse cache if provided)
        if preloaded_df is not None:
            df = preloaded_df
            rows_loaded = len(df)
            logger.info(f"Reusing cached DataFrame with {rows_loaded} rows for {symbol}.")
        else:
            df, _ = self.load_historical_df(db, symbol, end_date)
            rows_loaded = len(df)

        # 2. Check if enough rows are available for lookback window periods
        for param, val in parameters.items():
            if "period" in param and isinstance(val, int):
                if rows_loaded < val:
                    raise AppError(
                        f"Insufficient pricing rows. Period parameter '{param}'={val} "
                        f"exceeds available records in database ({rows_loaded}).", 
                        status_code=400
                    )

        # 3. Trigger Pure In-Memory Calculation
        calculate_func = INDICATORS_MAP[indicator_name_lower]
        try:
            results_df = calculate_func(df, **parameters)
        except ValueError as val_err:
            # Catch validations raised in indicator functions and map to HTTP 400
            raise AppError(str(val_err), status_code=400)
        except Exception as err:
            logger.exception(f"Unexpected error in calculation for {indicator_name}: {str(err)}")
            raise AppError(f"Calculation failed for {indicator_name}: {str(err)}", status_code=500)

        # 4. Round numerical values
        results_df = results_df.round(precision)

        # Merge close price for client convenience
        results_df["close"] = df["close"]

        # 5. Filter outputs to requested date range
        if start_date:
            filtered_df = results_df.loc[results_df.index >= start_date]
        else:
            filtered_df = results_df

        # Compile list of dicts with ISO dates
        series: List[Dict[str, Any]] = []
        for idx_date, row in filtered_df.iterrows():
            row_dict = {"trading_date": idx_date.isoformat()}
            for col in filtered_df.columns:
                val = row[col]
                # Replace pandas NaN with None for valid JSON serialization
                row_dict[col] = None if pd.isna(val) else val
            series.append(row_dict)

        calculation_time_ms = int((time.time() - start_time) * 1000)
        
        return {
            "symbol": symbol.strip().upper(),
            "rows_processed": rows_loaded,
            "calculation_time_ms": calculation_time_ms,
            "indicator_parameters": parameters,
            "series": series
        }

    def get_all_indicators(
        self,
        db: Session,
        symbol: str,
        start_date: Optional[date] = None,
        end_date: Optional[date] = None,
        precision: int = 4
    ) -> Dict[str, Any]:
        """Composite endpoint loading the DataFrame ONCE and calculating all indicators.
        
        Calculates: SMA, EMA, RSI, MACD, Bollinger, and ATR in a single pass.
        """
        start_time = time.time()
        symbol_upper = symbol.strip().upper()

        # 1. Load DataFrame ONCE (Caching step)
        df, _ = self.load_historical_df(db, symbol, end_date)
        rows_loaded = len(df)

        # 2. Setup indicator parameter dicts
        sma_params = {"period": 20}
        ema_params = {"period": 20}
        rsi_params = {"period": 14}
        macd_params = {"fast_period": 12, "slow_period": 26, "signal_period": 9}
        bollinger_params = {"period": 20, "std_dev": 2.0}
        atr_params = {"period": 14}

        # 3. Calculate each indicator in memory reusing 'df'
        sma_df = INDICATORS_MAP["sma"](df, **sma_params)
        ema_df = INDICATORS_MAP["ema"](df, **ema_params)
        rsi_df = INDICATORS_MAP["rsi"](df, **rsi_params)
        macd_df = INDICATORS_MAP["macd"](df, **macd_params)
        bollinger_df = INDICATORS_MAP["bollinger"](df, **bollinger_params)
        atr_df = INDICATORS_MAP["atr"](df, **atr_params)

        # 4. Join all calculated indicator dataframes together
        merged_df = pd.concat([
            df["close"],
            sma_df,
            ema_df,
            rsi_df,
            macd_df,
            bollinger_df,
            atr_df
        ], axis=1)

        # Apply rounding
        merged_df = merged_df.round(precision)

        # 5. Filter outputs to requested date range
        if start_date:
            filtered_df = merged_df.loc[merged_df.index >= start_date]
        else:
            filtered_df = merged_df

        # Compile list of dicts
        series: List[Dict[str, Any]] = []
        for idx_date, row in filtered_df.iterrows():
            row_dict = {"trading_date": idx_date.isoformat()}
            for col in filtered_df.columns:
                val = row[col]
                row_dict[col] = None if pd.isna(val) else val
            series.append(row_dict)

        calculation_time_ms = int((time.time() - start_time) * 1000)

        # Unified parameters documentation
        all_params = {
            "sma": sma_params,
            "ema": ema_params,
            "rsi": rsi_params,
            "macd": macd_params,
            "bollinger": bollinger_params,
            "atr": atr_params
        }

        return {
            "symbol": symbol_upper,
            "rows_processed": rows_loaded,
            "calculation_time_ms": calculation_time_ms,
            "indicator_parameters": all_params,
            "series": series
        }
