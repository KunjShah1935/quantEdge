import time
import logging
from datetime import date
from typing import Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.database.database import get_db
from app.schemas.indicator import IndicatorResponse
from app.schemas.response import ApiResponse
from app.services.indicators import IndicatorService

logger = logging.getLogger("app")
router = APIRouter(prefix="/indicators", tags=["Technical Indicators"])
indicator_service = IndicatorService()

@router.get(
    "/sma",
    response_model=ApiResponse[IndicatorResponse],
    summary="Simple Moving Average (SMA)",
    description="Calculates SMA on closing prices. Smoothes trend variations.",
    responses={
        200: {
            "description": "SMA calculated successfully",
            "model": ApiResponse[IndicatorResponse],
            "content": {
                "application/json": {
                    "example": {
                        "success": True,
                        "message": "SMA computed successfully.",
                        "data": {
                            "symbol": "AAPL",
                            "rows_processed": 120,
                            "calculation_time_ms": 3,
                            "indicator_parameters": {"period": 20},
                            "series": [
                                {"trading_date": "2023-06-01", "close": 175.4, "sma": 172.85}
                            ]
                        }
                    }
                }
            }
        }
    }
)
def get_sma(
    symbol: str = Query(..., description="Stock ticker symbol"),
    period: int = Query(20, ge=1, description="Lookback window size"),
    start_date: Optional[date] = Query(None, description="Start date of returned range"),
    end_date: Optional[date] = Query(None, description="End date of returned range"),
    precision: int = Query(4, ge=1, le=10, description="Rounding precision"),
    db: Session = Depends(get_db)
):
    start_time = time.time()
    logger.info(f"GET /indicators/sma started. Ticker: {symbol}, Period: {period}")
    
    result = indicator_service.get_indicator(
        db=db,
        symbol=symbol,
        indicator_name="sma",
        parameters={"period": period},
        start_date=start_date,
        end_date=end_date,
        precision=precision
    )
    
    duration_ms = int((time.time() - start_time) * 1000)
    logger.info(f"GET /indicators/sma finished in {duration_ms}ms.")
    return ApiResponse(
        success=True,
        message="SMA computed successfully.",
        data=result
    )


@router.get(
    "/ema",
    response_model=ApiResponse[IndicatorResponse],
    summary="Exponential Moving Average (EMA)",
    description="Calculates EMA on closing prices, placing higher weight on recent data.",
    responses={
        200: {
            "description": "EMA calculated successfully",
            "model": ApiResponse[IndicatorResponse]
        }
    }
)
def get_ema(
    symbol: str = Query(..., description="Stock ticker symbol"),
    period: int = Query(20, ge=1, description="Lookback window size"),
    start_date: Optional[date] = Query(None, description="Start date of returned range"),
    end_date: Optional[date] = Query(None, description="End date of returned range"),
    precision: int = Query(4, ge=1, le=10, description="Rounding precision"),
    db: Session = Depends(get_db)
):
    start_time = time.time()
    logger.info(f"GET /indicators/ema started. Ticker: {symbol}, Period: {period}")
    
    result = indicator_service.get_indicator(
        db=db,
        symbol=symbol,
        indicator_name="ema",
        parameters={"period": period},
        start_date=start_date,
        end_date=end_date,
        precision=precision
    )
    
    duration_ms = int((time.time() - start_time) * 1000)
    logger.info(f"GET /indicators/ema finished in {duration_ms}ms.")
    return ApiResponse(
        success=True,
        message="EMA computed successfully.",
        data=result
    )


@router.get(
    "/rsi",
    response_model=ApiResponse[IndicatorResponse],
    summary="Relative Strength Index (RSI)",
    description="Calculates RSI momentum oscillator using Wilder's smoothing method.",
    responses={
        200: {
            "description": "RSI calculated successfully",
            "model": ApiResponse[IndicatorResponse]
        }
    }
)
def get_rsi(
    symbol: str = Query(..., description="Stock ticker symbol"),
    period: int = Query(14, ge=1, description="Wilder's smoothing window size"),
    start_date: Optional[date] = Query(None, description="Start date of returned range"),
    end_date: Optional[date] = Query(None, description="End date of returned range"),
    precision: int = Query(4, ge=1, le=10, description="Rounding precision"),
    db: Session = Depends(get_db)
):
    start_time = time.time()
    logger.info(f"GET /indicators/rsi started. Ticker: {symbol}, Period: {period}")
    
    result = indicator_service.get_indicator(
        db=db,
        symbol=symbol,
        indicator_name="rsi",
        parameters={"period": period},
        start_date=start_date,
        end_date=end_date,
        precision=precision
    )
    
    duration_ms = int((time.time() - start_time) * 1000)
    logger.info(f"GET /indicators/rsi finished in {duration_ms}ms.")
    return ApiResponse(
        success=True,
        message="RSI computed successfully.",
        data=result
    )


@router.get(
    "/macd",
    response_model=ApiResponse[IndicatorResponse],
    summary="Moving Average Convergence Divergence (MACD)",
    description="Calculates MACD Line, Signal Line, and Histograms using fast and slow exponential averages.",
    responses={
        200: {
            "description": "MACD calculated successfully",
            "model": ApiResponse[IndicatorResponse]
        }
    }
)
def get_macd(
    symbol: str = Query(..., description="Stock ticker symbol"),
    fast_period: int = Query(12, ge=1, description="Fast EMA lookback window"),
    slow_period: int = Query(26, ge=1, description="Slow EMA lookback window"),
    signal_period: int = Query(9, ge=1, description="Signal smoothing window"),
    start_date: Optional[date] = Query(None, description="Start date of returned range"),
    end_date: Optional[date] = Query(None, description="End date of returned range"),
    precision: int = Query(4, ge=1, le=10, description="Rounding precision"),
    db: Session = Depends(get_db)
):
    start_time = time.time()
    logger.info(f"GET /indicators/macd started. Ticker: {symbol}")
    
    result = indicator_service.get_indicator(
        db=db,
        symbol=symbol,
        indicator_name="macd",
        parameters={
            "fast_period": fast_period,
            "slow_period": slow_period,
            "signal_period": signal_period
        },
        start_date=start_date,
        end_date=end_date,
        precision=precision
    )
    
    duration_ms = int((time.time() - start_time) * 1000)
    logger.info(f"GET /indicators/macd finished in {duration_ms}ms.")
    return ApiResponse(
        success=True,
        message="MACD computed successfully.",
        data=result
    )


@router.get(
    "/bollinger",
    response_model=ApiResponse[IndicatorResponse],
    summary="Bollinger Bands",
    description="Calculates Bollinger Upper, Middle, and Lower volatility bands.",
    responses={
        200: {
            "description": "Bollinger Bands calculated successfully",
            "model": ApiResponse[IndicatorResponse]
        }
    }
)
def get_bollinger(
    symbol: str = Query(..., description="Stock ticker symbol"),
    period: int = Query(20, ge=1, description="Lookback rolling SMA period"),
    std_dev: float = Query(2.0, ge=0.1, description="Standard deviations multiplier"),
    start_date: Optional[date] = Query(None, description="Start date of returned range"),
    end_date: Optional[date] = Query(None, description="End date of returned range"),
    precision: int = Query(4, ge=1, le=10, description="Rounding precision"),
    db: Session = Depends(get_db)
):
    start_time = time.time()
    logger.info(f"GET /indicators/bollinger started. Ticker: {symbol}")
    
    result = indicator_service.get_indicator(
        db=db,
        symbol=symbol,
        indicator_name="bollinger",
        parameters={
            "period": period,
            "std_dev": std_dev
        },
        start_date=start_date,
        end_date=end_date,
        precision=precision
    )
    
    duration_ms = int((time.time() - start_time) * 1000)
    logger.info(f"GET /indicators/bollinger finished in {duration_ms}ms.")
    return ApiResponse(
        success=True,
        message="Bollinger Bands computed successfully.",
        data=result
    )


@router.get(
    "/atr",
    response_model=ApiResponse[IndicatorResponse],
    summary="Average True Range (ATR)",
    description="Calculates Wilder's Average True Range to measure price volatility.",
    responses={
        200: {
            "description": "ATR calculated successfully",
            "model": ApiResponse[IndicatorResponse]
        }
    }
)
def get_atr(
    symbol: str = Query(..., description="Stock ticker symbol"),
    period: int = Query(14, ge=1, description="Volatility lookback window size"),
    start_date: Optional[date] = Query(None, description="Start date of returned range"),
    end_date: Optional[date] = Query(None, description="End date of returned range"),
    precision: int = Query(4, ge=1, le=10, description="Rounding precision"),
    db: Session = Depends(get_db)
):
    start_time = time.time()
    logger.info(f"GET /indicators/atr started. Ticker: {symbol}, Period: {period}")
    
    result = indicator_service.get_indicator(
        db=db,
        symbol=symbol,
        indicator_name="atr",
        parameters={"period": period},
        start_date=start_date,
        end_date=end_date,
        precision=precision
    )
    
    duration_ms = int((time.time() - start_time) * 1000)
    logger.info(f"GET /indicators/atr finished in {duration_ms}ms.")
    return ApiResponse(
        success=True,
        message="ATR computed successfully.",
        data=result
    )


@router.get(
    "/all",
    response_model=ApiResponse[IndicatorResponse],
    summary="All Indicators (Composite)",
    description="One-pass calculation of all indicators (SMA, EMA, RSI, MACD, Bollinger, ATR) using cached data queries.",
    responses={
        200: {
            "description": "All indicators calculated successfully",
            "model": ApiResponse[IndicatorResponse],
            "content": {
                "application/json": {
                    "example": {
                        "success": True,
                        "message": "All indicators calculated successfully.",
                        "data": {
                            "symbol": "AAPL",
                            "rows_processed": 150,
                            "calculation_time_ms": 12,
                            "indicator_parameters": {
                                "sma": {"period": 20},
                                "ema": {"period": 20},
                                "rsi": {"period": 14},
                                "macd": {"fast_period": 12, "slow_period": 26, "signal_period": 9},
                                "bollinger": {"period": 20, "std_dev": 2.0},
                                "atr": {"period": 14}
                            },
                            "series": [
                                {
                                    "trading_date": "2023-06-01",
                                    "close": 175.4,
                                    "sma": 172.85,
                                    "ema": 173.12,
                                    "rsi": 58.42,
                                    "macd_line": 1.25,
                                    "signal_line": 0.98,
                                    "histogram": 0.27,
                                    "upper_band": 178.45,
                                    "middle_band": 172.85,
                                    "lower_band": 167.25,
                                    "atr": 2.45
                                }
                            ]
                        }
                    }
                }
            }
        }
    }
)
def get_all_indicators(
    symbol: str = Query(..., description="Stock ticker symbol"),
    start_date: Optional[date] = Query(None, description="Start date of returned range"),
    end_date: Optional[date] = Query(None, description="End date of returned range"),
    precision: int = Query(4, ge=1, le=10, description="Rounding precision"),
    db: Session = Depends(get_db)
):
    start_time = time.time()
    logger.info(f"GET /indicators/all composite request started for {symbol}")
    
    result = indicator_service.get_all_indicators(
        db=db,
        symbol=symbol,
        start_date=start_date,
        end_date=end_date,
        precision=precision
    )
    
    duration_ms = int((time.time() - start_time) * 1000)
    logger.info(f"GET /indicators/all finished in {duration_ms}ms.")
    return ApiResponse(
        success=True,
        message="All indicators calculated successfully.",
        data=result
    )
