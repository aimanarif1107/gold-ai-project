import yfinance as yf
import pandas as pd

def get_gold_data():
    df = yf.download("GC=F", period="7d")
    df = df[['Close']]
    return df

def get_trend_summary(df):
    latest = df.tail(5)
    trend = latest['Close'].pct_change().mean()

    if trend > 0:
        return "upward trend"
    elif trend < 0:
        return "downward trend"
    else:
        return "sideways"