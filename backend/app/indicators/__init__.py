from app.indicators.sma import calculate as calculate_sma
from app.indicators.ema import calculate as calculate_ema
from app.indicators.rsi import calculate as calculate_rsi
from app.indicators.macd import calculate as calculate_macd
from app.indicators.bollinger import calculate as calculate_bollinger
from app.indicators.atr import calculate as calculate_atr

# Define mapping for dynamic indicator lookups (useful for Strategy Engine in Module 4)
INDICATORS_MAP = {
    "sma": calculate_sma,
    "ema": calculate_ema,
    "rsi": calculate_rsi,
    "macd": calculate_macd,
    "bollinger": calculate_bollinger,
    "atr": calculate_atr
}
