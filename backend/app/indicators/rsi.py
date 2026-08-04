import pandas as pd

def calculate(df: pd.DataFrame, **kwargs) -> pd.DataFrame:
    """Calculates Relative Strength Index (RSI) using Wilder's Smoothing.
    
    Mathematical Formula:
        RSI_t = 100 - (100 / (1 + RS_t))
        where:
            RS_t = Average Gain_t / Average Loss_t
            Average Gain_t = (Average Gain_{t-1} * (N-1) + Gain_t) / N
            Average Loss_t = (Average Loss_{t-1} * (N-1) + Loss_t) / N
            (Standardized as exponential moving average with alpha = 1 / N)
        
    Business Interpretation:
        RSI is a momentum oscillator mapping velocity between 0 and 100.
        - RSI > 70 generally signals overbought conditions (potential bearish pullback).
        - RSI < 30 generally signals oversold conditions (potential bullish bounce).
        - Divergences between price swings and RSI swings often signal major trend reversals.
        
    Expected Inputs:
        df (pd.DataFrame): Must contain a 'close' column.
        kwargs:
            period (int): Smoothing window period. Defaults to 14.
            
    Expected Outputs:
        pd.DataFrame: Contains a single column 'rsi' representing momentum index.
                      Maintains matching row index with input df.
    """
    period = int(kwargs.get("period", 14))
    
    if "close" not in df.columns:
        raise ValueError("DataFrame must contain a 'close' column to calculate RSI.")
        
    if period <= 0:
        raise ValueError(f"RSI period must be a positive integer. Received: {period}")

    # Calculate price gains and losses
    delta = df["close"].diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    # Wilder's smoothing alpha is 1 / period
    alpha = 1.0 / period
    
    # Calculate exponential moving averages for gains and losses
    avg_gain = gain.ewm(alpha=alpha, adjust=False).mean()
    avg_loss = loss.ewm(alpha=alpha, adjust=False).mean()
    
    # Avoid zero division issues by using a small epsilon value or handling zero loss
    rs = avg_gain / avg_loss.replace(0, 1e-9)
    rsi = 100.0 - (100.0 / (1.0 + rs))
    
    # If both average gain and loss are 0, set RSI to 50
    rsi = rsi.where((avg_gain > 0) | (avg_loss > 0), 50.0)

    return pd.DataFrame({"rsi": rsi}, index=df.index)
