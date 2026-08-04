import pandas as pd

def calculate(df: pd.DataFrame, **kwargs) -> pd.DataFrame:
    """Calculates Average True Range (ATR) over a rolling period.
    
    Mathematical Formula:
        TR_t = max(High_t - Low_t, abs(High_t - Close_{t-1}), abs(Low_t - Close_{t-1}))
        ATR_t = (ATR_{t-1} * (N - 1) + TR_t) / N
        (Equivalent to Wilder's EMA smoothing with alpha = 1 / N)
        
    Business Interpretation:
        ATR measures market volatility, indicating price dispersion.
        - High ATR indicates wide swings (high volatility, require wider stop-losses).
        - Low ATR indicates tight price ranges (quiet market conditions).
        - Extremely valuable for volatility-adjusted position sizing and trailing stops.
        
    Expected Inputs:
        df (pd.DataFrame): Must contain 'high', 'low', and 'close' columns.
        kwargs:
            period (int): Lookback smoothing period. Defaults to 14.
            
    Expected Outputs:
        pd.DataFrame: Contains a single column 'atr' representing rolling volatility range.
                      Maintains matching row index with input df.
    """
    period = int(kwargs.get("period", 14))
    
    required_cols = ["high", "low", "close"]
    for col in required_cols:
        if col not in df.columns:
            raise ValueError(f"DataFrame must contain a '{col}' column to calculate ATR.")
            
    if period <= 0:
        raise ValueError(f"ATR period must be a positive integer. Received: {period}")

    # Calculate True Range (TR)
    high_low = df["high"] - df["low"]
    high_close = (df["high"] - df["close"].shift(1)).abs()
    low_close = (df["low"] - df["close"].shift(1)).abs()
    
    # Vectorized max across high_low, high_close, and low_close
    tr = pd.concat([high_low, high_close, low_close], axis=1).max(axis=1)
    
    # Smooth TR using Wilder's EMA style (alpha = 1 / N)
    alpha = 1.0 / period
    atr = tr.ewm(alpha=alpha, adjust=False).mean()
    
    return pd.DataFrame({"atr": atr}, index=df.index)
