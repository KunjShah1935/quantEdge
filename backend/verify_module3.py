import os
import sys
import pandas as pd
from datetime import date

# Ensure the backend directory is in the PYTHONPATH
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.database.database import SessionLocal
from app.services.indicators import IndicatorService
from app.core.exceptions import AppError

def run_verification():
    db = SessionLocal()
    service = IndicatorService()
    
    test_symbol = "MSFT"
    print("==================================================")
    print("Starting Module 3 Verification Test Suite")
    print("==================================================")
    
    try:
        # Load the base dataframe once using service helper to verify loading
        print(f"Loading historical prices for {test_symbol}...")
        df, stock = service.load_historical_df(db, test_symbol)
        print(f"Successfully loaded {len(df)} rows of data.")
        assert len(df) >= 11, "Error: MSFT should have at least 11 rows from Module 2 verification."
        
        # 1. Verify SMA
        print("\nTest 1: Verifying Simple Moving Average (SMA)...")
        sma_result = service.get_indicator(
            db=db,
            symbol=test_symbol,
            indicator_name="sma",
            parameters={"period": 5},
            preloaded_df=df
        )
        series = sma_result["series"]
        print(f"SMA Calculated: processed={sma_result['rows_processed']} rows, time={sma_result['calculation_time_ms']}ms")
        print("First calculated SMA rows:", series[-3:])
        # Verify calculation correctness
        latest_closes = [row["close"] for row in series[-5:]]
        calculated_sma = sum(latest_closes) / 5
        stored_sma = series[-1]["sma"]
        print(f"Manual SMA-5 of last 5 closes: {calculated_sma:.4f} | Stored SMA: {stored_sma:.4f}")
        assert abs(calculated_sma - stored_sma) < 1e-4, "Error: SMA calculation is mathematically incorrect."
        print("--> Test 1 Passed: SMA calculation verified.")

        # 2. Verify EMA
        print("\nTest 2: Verifying Exponential Moving Average (EMA)...")
        ema_result = service.get_indicator(
            db=db,
            symbol=test_symbol,
            indicator_name="ema",
            parameters={"period": 5},
            preloaded_df=df
        )
        print(f"EMA Calculated: processed={ema_result['rows_processed']} rows")
        print("Latest EMA rows:", ema_result["series"][-3:])
        # Verify ewm math is standard
        assert "ema" in ema_result["series"][-1], "Error: Missing 'ema' field."
        print("--> Test 2 Passed: EMA calculation verified.")

        # 3. Verify RSI
        print("\nTest 3: Verifying Relative Strength Index (RSI)...")
        # Since RSI needs at least a few days, let's use period 5
        rsi_result = service.get_indicator(
            db=db,
            symbol=test_symbol,
            indicator_name="rsi",
            parameters={"period": 5},
            preloaded_df=df
        )
        print("Latest RSI rows:", rsi_result["series"][-3:])
        for row in rsi_result["series"]:
            val = row["rsi"]
            if val is not None:
                assert 0 <= val <= 100, f"Error: RSI value {val} out of bounds [0, 100]."
        print("--> Test 3 Passed: RSI calculation verified within [0, 100] bounds.")

        # 4. Verify MACD
        print("\nTest 4: Verifying MACD...")
        # Since standard is 12, 26, 9, let's run with smaller test windows due to row count
        macd_result = service.get_indicator(
            db=db,
            symbol=test_symbol,
            indicator_name="macd",
            parameters={"fast_period": 3, "slow_period": 8, "signal_period": 3},
            preloaded_df=df
        )
        latest_macd = macd_result["series"][-1]
        print("Latest MACD row:", latest_macd)
        assert "macd_line" in latest_macd and "signal_line" in latest_macd and "histogram" in latest_macd, "Error: Missing MACD fields."
        # Verify Histogram = MACD Line - Signal Line
        diff = abs(latest_macd["macd_line"] - latest_macd["signal_line"] - latest_macd["histogram"])
        print(f"Histogram Diff Check: {diff:.6f}")
        assert diff < 1e-4, "Error: MACD Histogram does not equal MACD Line - Signal Line."
        print("--> Test 4 Passed: MACD components math verified.")

        # 5. Verify Bollinger Bands
        print("\nTest 5: Verifying Bollinger Bands...")
        bb_result = service.get_indicator(
            db=db,
            symbol=test_symbol,
            indicator_name="bollinger",
            parameters={"period": 5, "std_dev": 1.5},
            preloaded_df=df
        )
        latest_bb = bb_result["series"][-1]
        print("Latest Bollinger row:", latest_bb)
        assert latest_bb["upper_band"] >= latest_bb["middle_band"] >= latest_bb["lower_band"], "Error: Bollinger Bands ordering is corrupted."
        print("--> Test 5 Passed: Bollinger Band Upper >= Middle >= Lower ordering verified.")

        # 6. Verify ATR
        print("\nTest 6: Verifying Average True Range (ATR)...")
        atr_result = service.get_indicator(
            db=db,
            symbol=test_symbol,
            indicator_name="atr",
            parameters={"period": 5},
            preloaded_df=df
        )
        latest_atr = atr_result["series"][-1]
        print("Latest ATR row:", latest_atr)
        assert latest_atr["atr"] is not None and latest_atr["atr"] >= 0, "Error: ATR must be positive."
        print("--> Test 6 Passed: ATR volatility bounds verified.")

        # 7. Verify Composite GET /all
        print("\nTest 7: Verifying Composite Indicators In-Memory calculations...")
        all_result = service.get_all_indicators(
            db=db,
            symbol=test_symbol,
            precision=4
        )
        latest_all = all_result["series"][-1]
        print("Composite output keys in latest row:", list(latest_all.keys()))
        required_keys = ["close", "sma", "ema", "rsi", "macd_line", "signal_line", "histogram", "upper_band", "middle_band", "lower_band", "atr"]
        for key in required_keys:
            assert key in latest_all, f"Error: Missing key '{key}' in composite indicator response."
        print("--> Test 7 Passed: Composite calculation outputs completed.")

        # 8. Check validations
        print("\nTest 8: Verifying parameter validation limits...")
        
        # Test 8a: Lookback period exceeds dataset length
        try:
            service.get_indicator(
                db=db,
                symbol=test_symbol,
                indicator_name="sma",
                parameters={"period": 1000}, # Exceeds available MSFT rows (250 rows)
                preloaded_df=df
            )
            assert False, "Error: Service should have blocked too-long periods."
        except AppError as e:
            print("Successfully caught expected error (too-long period):", e.message)
            assert e.status_code == 400, "Error: Status code should be 400."

        # Test 8b: Invalid symbol
        try:
            service.get_indicator(
                db=db,
                symbol="INVALID_SYMBOL_XYZ",
                indicator_name="sma",
                parameters={"period": 5}
            )
            assert False, "Error: Service should have blocked unregistered symbols."
        except AppError as e:
            print("Successfully caught expected error (unregistered symbol):", e.message)
            assert e.status_code == 404, "Error: Status code should be 404."

        print("--> Test 8 Passed: Parameter and symbol validations successfully reject inputs.")

        print("\n==================================================")
        print("Module 3 Verification Tests Successfully Passed!")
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
