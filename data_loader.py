from pathlib import Path
import pandas as pd
from live_data import fetch_live_data
import streamlit as st

# Locate the MarketLab data folder
DATA_DIR = Path(__file__).parent / "data"

# Available datasets
DATASETS = {
    "NIFTY 50": "nifty50.csv",
    "Bank NIFTY": "banknifty.csv",
    "NIFTY IT": "niftyit.csv",
    "NIFTY Pharma": "niftypharma.csv",
    "Reliance": "reliance.csv",
    "HDFC Bank": "hdfcbank.csv",
    "ICICI Bank": "icicibank.csv",
    "Infosys": "infosys.csv",
    "ITC": "itc.csv",
    "TCS": "tcs.csv",
}

# Yahoo Finance ticker symbols
LIVE_TICKERS = {
    "NIFTY 50": "^NSEI",
    "Bank NIFTY": "^NSEBANK",
    "NIFTY IT": "^CNXIT",
    "NIFTY Pharma": "^CNXPHARMA",
    "Reliance": "RELIANCE.NS",
    "HDFC Bank": "HDFCBANK.NS",
    "ICICI Bank": "ICICIBANK.NS",
    "Infosys": "INFY.NS",
    "ITC": "ITC.NS",
    "TCS": "TCS.NS",
}

def load_market_data(asset="NIFTY 50", source=None):
    """Load market data from CSV or Live source."""

    if source is None:
        selected_source = st.session_state.get(
            "data_source", "Saved CSV"
        )
        source = "Live" if selected_source == "Live Market Data" else "CSV"

    if asset not in DATASETS:
        raise ValueError(f"Unknown asset: {asset}")

    if source == "Live":
        ticker = LIVE_TICKERS[asset]
        df = fetch_live_data(ticker)

        # Convert the date index into a column
        df = df.reset_index()

        # Standardize column names
        df.columns = df.columns.str.strip()

        # Ensure date column is named Date
        if "Datetime" in df.columns:
            df = df.rename(columns={"Datetime": "Date"})

        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

        # Sort chronologically
        df = df.sort_values("Date").reset_index(drop=True)

        # Calculate returns
        df["Simple_Return"] = df["Close"].pct_change()
        df["Log_Return"] = (
            (df["Close"] / df["Close"].shift(1)).apply(lambda x: __import__("math").log(x))
        )

        return df

    elif source == "CSV":
        file_path = DATA_DIR / DATASETS[asset]

        if not file_path.exists():
            raise FileNotFoundError(f"Dataset not found: {file_path}")

        df = pd.read_csv(file_path)

        # Standardize column names
        df.columns = df.columns.str.strip()

        # Parse dates
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

        # Sort chronologically
        df = df.sort_values("Date").reset_index(drop=True)

        # Ensure numeric columns are numeric
        numeric_columns = [
            "Open", "High", "Low", "Close",
            "Adj_Close", "Volume",
            "Simple_Return", "Log_Return"
        ]

        for column in numeric_columns:
            if column in df.columns:
                df[column] = pd.to_numeric(df[column], errors="coerce")

        return df

    else:
        raise ValueError("Source must be either 'CSV' or 'Live'")


def get_available_assets():
    """Return all supported instruments."""
    return list(DATASETS.keys())