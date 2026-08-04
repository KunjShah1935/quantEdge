import os
import sys
from datetime import date

# Ensure the backend directory is in the PYTHONPATH
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.database.database import SessionLocal
from app.models.stock import Stock
from app.models.historical_price import HistoricalPrice
from app.services.market_data import MarketDataService

def run_verification():
    db = SessionLocal()
    service = MarketDataService()
    
    test_symbol = "MSFT"
    start_date = date(2023, 6, 1)
    end_date = date(2023, 6, 15)
    
    print("==================================================")
    print("Starting Module 2 Verification Test Suite")
    print("==================================================")
    
    try:
        # 1. Clean up any previous test data
        print(f"Cleaning previous test data for {test_symbol}...")
        existing_stock = db.query(Stock).filter(Stock.symbol == test_symbol).first()
        if existing_stock:
            db.delete(existing_stock)
            db.commit()
            print("Previous test data cleared successfully.")
            
        # 2. Ingest Data for MSFT
        print(f"\nTest 1: Ingesting new market data for '{test_symbol}'...")
        sync_result = service.download_and_sync(
            db=db,
            symbol=test_symbol,
            start_date=start_date,
            end_date=end_date
        )
        print("Sync result output:", sync_result)
        assert sync_result["inserted_rows"] > 0, "Error: Ingested rows should be greater than zero."
        print("--> Test 1 Passed: Successfully downloaded and saved stock + prices.")
        
        # 3. Check Database Entries
        print("\nTest 2: Verifying records exist in PostgreSQL...")
        stock = db.query(Stock).filter(Stock.symbol == test_symbol).first()
        assert stock is not None, "Error: Stock entity not found in database."
        assert stock.company_name == "Microsoft Corporation", f"Error: Unexpected company name {stock.company_name}"
        assert stock.currency == "USD", f"Error: Unexpected currency {stock.currency}"
        print(f"Stock registered: {stock.company_name} | Exchange: {stock.exchange} | Country: {stock.country}")
        
        prices_count = db.query(HistoricalPrice).filter(HistoricalPrice.stock_id == stock.id).count()
        print(f"Total historical prices stored in DB: {prices_count}")
        assert prices_count == sync_result["inserted_rows"], "Error: Database rows do not match insertion count."
        print("--> Test 2 Passed: Records verified in PostgreSQL tables.")
        
        # 4. Ingest Duplicate/Incremental Run
        print(f"\nTest 3: Checking duplicate prevention & incremental updates...")
        sync_result_dup = service.download_and_sync(
            db=db,
            symbol=test_symbol,
            start_date=start_date,
            end_date=end_date
        )
        print("Duplicate sync result output:", sync_result_dup)
        assert sync_result_dup["inserted_rows"] == 0, "Error: Duplicate run should insert 0 rows."
        assert sync_result_dup["skipped_rows"] == prices_count, "Error: Duplicate run should skip all previously loaded rows."
        print("--> Test 3 Passed: Duplicates successfully detected and skipped.")
        
        # 5. Incremental Expansion
        extended_end = date(2023, 6, 20)
        print(f"\nTest 4: Ingesting incremental extension (to {extended_end})...")
        sync_result_inc = service.download_and_sync(
            db=db,
            symbol=test_symbol,
            start_date=start_date,
            end_date=extended_end
        )
        print("Incremental sync result output:", sync_result_inc)
        assert sync_result_inc["inserted_rows"] > 0, "Error: Incremental run should insert new rows."
        assert sync_result_inc["skipped_rows"] == prices_count, "Error: Incremental run should skip previous rows."
        print("--> Test 4 Passed: Incremental sync updates loaded correctly.")
        
        # 6. Sorting & Pagination checks
        print("\nTest 5: Verifying pagination limits and date sorting...")
        stock = db.query(Stock).filter(Stock.symbol == test_symbol).first()
        
        # Ascending Check
        asc_prices = db.query(HistoricalPrice)\
            .filter(HistoricalPrice.stock_id == stock.id)\
            .order_by(HistoricalPrice.trading_date.asc())\
            .limit(5)\
            .all()
        print("Ascending (First 2 dates):", [p.trading_date.isoformat() for p in asc_prices[:2]])
        assert asc_prices[0].trading_date < asc_prices[1].trading_date, "Error: Dates not sorted ascending."
        
        # Descending Check
        desc_prices = db.query(HistoricalPrice)\
            .filter(HistoricalPrice.stock_id == stock.id)\
            .order_by(HistoricalPrice.trading_date.desc())\
            .limit(5)\
            .all()
        print("Descending (First 2 dates):", [p.trading_date.isoformat() for p in desc_prices[:2]])
        assert desc_prices[0].trading_date > desc_prices[1].trading_date, "Error: Dates not sorted descending."
        
        # Pagination Offset check
        offset_prices = db.query(HistoricalPrice)\
            .filter(HistoricalPrice.stock_id == stock.id)\
            .order_by(HistoricalPrice.trading_date.asc())\
            .offset(2)\
            .limit(3)\
            .all()
        assert offset_prices[0].trading_date == asc_prices[2].trading_date, "Error: Pagination offset is incorrect."
        print("--> Test 5 Passed: Sorting and pagination work flawlessly.")
        
        print("\n==================================================")
        print("Module 2 Integration Tests Successfully Passed!")
        print("==================================================")
        
    except Exception as e:
        print("\n!!! Verification failed with error !!!")
        import traceback
        traceback.print_exc()
        sys.exit(1)
    finally:
        db.close()

if __name__ == "__main__":
    run_verification()
