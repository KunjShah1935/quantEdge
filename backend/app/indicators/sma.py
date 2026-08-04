import pandas as pd

def calculate(df: pd.DataFrame, **kwargs) -> pd.DataFrame:
    """Calculates Simple Moving Average (SMA) over a rolling period.
    
    Mathematical Formula:
        SMA_t = (1 / N) * sum(Price_{t-i}) for i in range(0, N)
        where N is the lookback period, and Price is the close price.
        
    Business Interpretation:
        SMA is a lagging trend-following indicator that smooths price noise.
        - Price trading above SMA indicates systematic uptrend.
        - Price trading below SMA indicates systematic downtrend.
        - Often serves as dynamic support or resistance levels.
        
    Expected Inputs:
        df (pd.DataFrame): Must contain a 'close' column.
        kwargs:
            period (int): Lookback window window size. Defaults to 20.
            
    Expected Outputs:
        pd.DataFrame: Contains a single column 'sma' representing rolling average close.
                      Maintains matching row index with input df.
    """
    period = int(kwargs.get("period", 20))
    
    if "close" not in df.columns:
        raise ValueError("DataFrame must contain a 'close' column to calculate SMA.")
        
    if period <= 0:
        raise ValueError(f"SMA period must be a positive integer. Received: {period}")

    # Vectorized rolling mean
    sma = df["close"].rolling(window=period).mean()
    
    return pd.DataFrame({"sma": sma}, index=df.index)
