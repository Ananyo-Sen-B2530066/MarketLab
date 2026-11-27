import yfinance as yf
import pandas as pd
import streamlit as st


@st.cache_data(ttl=3600)
def fetch_live_data(ticker, period="5y", interval="1d"):
    """
    Fetch historical market data from Yahoo Finance.
    """

    data = yf.download(
        ticker,
        period=period,
        interval=interval,
        auto_adjust=True,
        progress=False
    )

    if data.empty:
        raise ValueError(f"No data received for {ticker}")

    # Handle multi-level columns returned by yfinance
    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)

    data = data.dropna()

    return data