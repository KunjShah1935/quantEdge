import time
import logging
from datetime import date
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from sqlalchemy import select, desc, asc
from app.database.database import get_db
from app.models.stock import Stock
from app.models.historical_price import HistoricalPrice
from app.schemas.stock import StockResponse, DownloadRequest
from app.schemas.price import HistoricalPriceResponse
from app.schemas.response import ApiResponse
from app.services.market_data import MarketDataService

logger = logging.getLogger("app")
router = APIRouter(prefix="/stocks", tags=["Securities & Market Data"])
market_service = MarketDataService()

@router.get(
    "/",
    response_model=ApiResponse[List[StockResponse]],
    summary="Retrieve Registered Securities",
    description="Returns a paginated list of all stocks registered on the QuantEdge platform database.",
    responses={
        200: {
            "description": "Successfully retrieved registered securities",
            "model": ApiResponse[List[StockResponse]],
            "content": {
                "application/json": {
                    "example": {
                        "success": True,
                        "message": "Stocks retrieved successfully.",
                        "data": [
                            {
                                "id": 1,
                                "symbol": "AAPL",
                                "company_name": "Apple Inc.",
                                "exchange": "NASDAQ",
                                "sector": "Technology",
                                "currency": "USD",
                                "market_cap": 2850000000000,
                                "industry": "Consumer Electronics",
                                "country": "United States",
                                "created_at": "2026-08-04T13:46:12Z",
                                "updated_at": "2026-08-04T13:46:12Z"
                            }
                        ]
                    }
                }
            }
        }
    }
)
def get_stocks(
    limit: int = Query(20, ge=1, le=100, description="Items limit per page"),
    offset: int = Query(0, ge=0, description="Items offset index"),
    db: Session = Depends(get_db)
):
    start_time = time.time()
    logger.info(f"GET /stocks request started. limit={limit}, offset={offset}")
    
    try:
        stocks = db.query(Stock).offset(offset).limit(limit).all()
        duration_ms = int((time.time() - start_time) * 1000)
        logger.info(f"GET /stocks request completed in {duration_ms}ms. Found {len(stocks)} stocks.")
        
        return ApiResponse(
            success=True,
            message="Stocks retrieved successfully.",
            data=stocks
        )
    except Exception as e:
        logger.error(f"GET /stocks failed with error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to retrieve stocks list."
        )


@router.get(
    "/{symbol}",
    response_model=ApiResponse[StockResponse],
    summary="Retrieve Stock Details",
    description="Returns metadata details for a registered stock ticker. Returns 404 if ticker is not registered.",
    responses={
        200: {
            "description": "Stock details found",
            "model": ApiResponse[StockResponse]
        },
        404: {
            "description": "Stock symbol not registered",
            "content": {
                "application/json": {
                    "example": {
                        "status": "error",
                        "detail": "Stock ticker symbol 'MSFT' is not registered.",
                        "error_type": "HTTPException"
                    }
                }
            }
        }
    }
)
def get_stock(symbol: str, db: Session = Depends(get_db)):
    start_time = time.time()
    symbol_upper = symbol.strip().upper()
    logger.info(f"GET /stocks/{symbol_upper} request started.")
    
    stock = db.query(Stock).filter(Stock.symbol == symbol_upper).first()
    if not stock:
        logger.warning(f"GET /stocks/{symbol_upper} failed: Symbol not registered in database.")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Stock ticker symbol '{symbol_upper}' is not registered."
        )
        
    duration_ms = int((time.time() - start_time) * 1000)
    logger.info(f"GET /stocks/{symbol_upper} request completed in {duration_ms}ms.")
    
    return ApiResponse(
        success=True,
        message=f"Stock {symbol_upper} found.",
        data=stock
    )


@router.post(
    "/download",
    response_model=ApiResponse[dict],
    summary="Download Historical Prices",
    description="Triggers historical data download from Yahoo Finance. Registers stock if unlisted, filters duplicates, and bulk inserts ticks.",
    responses={
        200: {
            "description": "Stock data synchronized successfully",
            "content": {
                "application/json": {
                    "example": {
                        "success": True,
                        "message": "Sync successful for ticker 'SPY'.",
                        "data": {
                            "stock": "SPY",
                            "inserted_rows": 252,
                            "skipped_rows": 0,
                            "execution_time_ms": 1420
                        }
                    }
                }
            }
        },
        400: {
            "description": "Invalid dates or symbol ticker",
            "content": {
                "application/json": {
                    "example": {
                        "status": "error",
                        "detail": "start_date must be less than or equal to end_date",
                        "error_type": "ValidationError"
                    }
                }
            }
        }
    }
)
def download_stock_data(request: DownloadRequest, db: Session = Depends(get_db)):
    start_time = time.time()
    logger.info(f"POST /stocks/download request started for {request.symbol}")
    
    # Safe synchronization using MarketDataService
    result = market_service.download_and_sync(
        db=db,
        symbol=request.symbol,
        start_date=request.start_date,
        end_date=request.end_date
    )
    
    duration_ms = int((time.time() - start_time) * 1000)
    logger.info(f"POST /stocks/download request completed in {duration_ms}ms.")
    
    return ApiResponse(
        success=True,
        message=f"Sync successful for ticker '{request.symbol}'.",
        data=result
    )


@router.get(
    "/{symbol}/history",
    response_model=ApiResponse[List[HistoricalPriceResponse]],
    summary="Retrieve Historical Price Series",
    description="Retrieves historical OHLCV data series for a registered stock ticker, supporting date filter, limit/offset pagination, and date sorting.",
    responses={
        200: {
            "description": "Historical prices successfully retrieved",
            "model": ApiResponse[List[HistoricalPriceResponse]]
        },
        404: {
            "description": "Stock symbol not registered"
        }
    }
)
def get_stock_history(
    symbol: str,
    start_date: Optional[date] = Query(None, description="Start date filter (YYYY-MM-DD)"),
    end_date: Optional[date] = Query(None, description="End date filter (YYYY-MM-DD)"),
    limit: int = Query(100, ge=1, le=1000, description="Items limit per page"),
    offset: int = Query(0, ge=0, description="Items offset index"),
    sort: str = Query("asc", enum=["asc", "desc"], description="Sort direction by trading_date"),
    db: Session = Depends(get_db)
):
    start_time = time.time()
    symbol_upper = symbol.strip().upper()
    logger.info(f"GET /stocks/{symbol_upper}/history started. start={start_date}, end={end_date}, sort={sort}")
    
    # 1. Verify Stock Exists
    stock = db.query(Stock).filter(Stock.symbol == symbol_upper).first()
    if not stock:
        logger.warning(f"GET /stocks/{symbol_upper}/history failed: Ticker symbol '{symbol_upper}' is not registered.")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Stock ticker symbol '{symbol_upper}' is not registered."
        )

    # 2. Build Query
    query = select(HistoricalPrice).filter(HistoricalPrice.stock_id == stock.id)
    
    if start_date:
        query = query.filter(HistoricalPrice.trading_date >= start_date)
    if end_date:
        query = query.filter(HistoricalPrice.trading_date <= end_date)
        
    if sort == "desc":
        query = query.order_by(desc(HistoricalPrice.trading_date))
    else:
        query = query.order_by(asc(HistoricalPrice.trading_date))
        
    query = query.offset(offset).limit(limit)
    
    # Execute query
    prices = db.execute(query).scalars().all()
    duration_ms = int((time.time() - start_time) * 1000)
    logger.info(f"GET /stocks/{symbol_upper}/history completed in {duration_ms}ms. Returned {len(prices)} rows.")
    
    return ApiResponse(
        success=True,
        message=f"Retrieved {len(prices)} historical prices for '{symbol_upper}'.",
        data=prices
    )
