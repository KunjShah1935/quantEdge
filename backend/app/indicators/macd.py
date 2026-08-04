import pandas as pd

def calculate(df: pd.DataFrame, **kwargs) -> pd.DataFrame:
    """Calculates Moving Average Convergence Divergence (MACD).
    
    Mathematical Formula:
        MACD Line_t = EMA_{fast_period}(Close_t) - EMA_{slow_period}(Close_t)
        Signal Line_t = EMA_{signal_period}(MACD Line_t)
        Histogram_t = MACD Line_t - Signal Line_t
        
    Business Interpretation:
        MACD is a trend-following momentum indicator displaying MA relationships.
        - MACD Line crossing above the Signal Line indicates bullish momentum (buy signal).
        - MACD Line crossing below the Signal Line indicates bearish momentum (sell signal).
        - Histogram bars show distance between MACD and Signal; expanding bars indicate accelerating momentum.
        
    Expected Inputs:
        df (pd.DataFrame): Must contain a 'close' column.
        kwargs:
            fast_period (int): Fast EMA window window size. Defaults to 12.
            slow_period (int): Slow EMA window window size. Defaults to 26.
            signal_period (int): Signal EMA window window size. Defaults to 9.
            
    Expected Outputs:
        pd.DataFrame: Contains three columns:
                      - 'macd_line'
                      - 'signal_line'
                      - 'histogram'
                      Maintains matching row index with input df.
    """
    fast_period = int(kwargs.get("fast_period", 12))
    slow_period = int(kwargs.get("slow_period", 26))
    signal_period = int(kwargs.get("signal_period", 9))
    
    if "close" not in df.columns:
        raise ValueError("DataFrame must contain a 'close' column to calculate MACD.")
        
    if fast_period <= 0 or slow_period <= 0 or signal_period <= 0:
        raise ValueError("MACD fast, slow, and signal periods must be positive integers.")
        
    if fast_period >= slow_period:
        raise ValueError(f"MACD fast_period ({fast_period}) must be strictly less than slow_period ({slow_period}).")

    # Vectorized fast and slow EMAs
    ema_fast = df["close"].ewm(span=fast_period, adjust=False).mean()
    ema_slow = df["close"].ewm(span=slow_period, adjust=False).mean()
    
    macd_line = ema_fast - ema_slow
    signal_line = macd_line.ewm(span=signal_period, adjust=False).mean()
    histogram = macd_line - signal_line

    return pd.DataFrame({
        "macd_line": macd_line,
        "signal_line": signal_line,
        "histogram": histogram
    }, index=df.index)
