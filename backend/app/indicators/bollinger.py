import pandas as pd

def calculate(df: pd.DataFrame, **kwargs) -> pd.DataFrame:
    """Calculates Bollinger Bands (Upper, Middle, Lower).
    
    Mathematical Formula:
        Middle Band_t = SMA_N(Close_t)
        Upper Band_t = Middle Band_t + (K * StdDev_N(Close_t))
        Lower Band_t = Middle Band_t - (K * StdDev_N(Close_t))
        where:
            N is the lookback period.
            K is the standard deviation multiplier.
        
    Business Interpretation:
        Bollinger Bands track market volatility relative to price levels.
        - Bands expand during high volatility and contract during consolidation (the squeeze).
        - Price touch/cross of the Upper Band suggests overbought indicators.
        - Price touch/cross of the Lower Band suggests oversold indicators.
        
    Expected Inputs:
        df (pd.DataFrame): Must contain a 'close' column.
        kwargs:
            period (int): Lookback SMA window. Defaults to 20.
            std_dev (float): Standard deviation width scale. Defaults to 2.0.
            
    Expected Outputs:
        pd.DataFrame: Contains three columns:
                      - 'upper_band'
                      - 'middle_band'
                      - 'lower_band'
                      Maintains matching row index with input df.
    """
    period = int(kwargs.get("period", 20))
    std_dev = float(kwargs.get("std_dev", 2.0))
    
    if "close" not in df.columns:
        raise ValueError("DataFrame must contain a 'close' column to calculate Bollinger Bands.")
        
    if period <= 0:
        raise ValueError(f"Bollinger period must be a positive integer. Received: {period}")
        
    if std_dev <= 0:
        raise ValueError(f"Bollinger std_dev must be a positive number. Received: {std_dev}")

    # Vectorized rolling mean and standard deviation
    middle_band = df["close"].rolling(window=period).mean()
    rolling_std = df["close"].rolling(window=period).std()
    
    upper_band = middle_band + (std_dev * rolling_std)
    lower_band = middle_band - (std_dev * rolling_std)

    return pd.DataFrame({
        "upper_band": upper_band,
        "middle_band": middle_band,
        "lower_band": lower_band
    }, index=df.index)
