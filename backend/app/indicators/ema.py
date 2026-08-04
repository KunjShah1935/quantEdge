import pandas as pd

def calculate(df: pd.DataFrame, **kwargs) -> pd.DataFrame:
    """Calculates Exponential Moving Average (EMA) over a rolling period.
    
    Mathematical Formula:
        EMA_t = Close_t * alpha + EMA_{t-1} * (1 - alpha)
        where:
            alpha = 2 / (N + 1)
            N is the lookback period.
        
    Business Interpretation:
        EMA is a trend indicator that reacts quicker to recent price movements than SMA.
        - Reduces lag, helping traders spot breakouts and trend changes early.
        - Frequently used in crossovers (e.g., 9 EMA crossing 21 EMA) to identify trigger points.
        
    Expected Inputs:
        df (pd.DataFrame): Must contain a 'close' column.
        kwargs:
            period (int): Lookback window window size. Defaults to 20.
            
    Expected Outputs:
        pd.DataFrame: Contains a single column 'ema' representing exponential moving average close.
                      Maintains matching row index with input df.
    """
    period = int(kwargs.get("period", 20))
    
    if "close" not in df.columns:
        raise ValueError("DataFrame must contain a 'close' column to calculate EMA.")
        
    if period <= 0:
        raise ValueError(f"EMA period must be a positive integer. Received: {period}")

    # Vectorized exponential weighted moving mean using pandas ewm
    ema = df["close"].ewm(span=period, adjust=False).mean()
    
    return pd.DataFrame({"ema": ema}, index=df.index)
