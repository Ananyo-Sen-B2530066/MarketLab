import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

from data_loader import load_market_data, get_available_assets


def show():
    asset = st.sidebar.selectbox(
        "Select Instrument",
        ["NIFTY 50", "Bank NIFTY", "NIFTY IT", "NIFTY Pharma", "Reliance", "HDFC Bank", "ICICI Bank", "Infosys", "ITC", "TCS"]
    )

    period = st.sidebar.selectbox(
        "Select Period",
        ["1 Year", "3 Years", "5 Years", "Full Sample"]
    )

    # -----------------------------
    # LOAD REAL MARKET DATA
    # -----------------------------
    df = load_market_data(asset)

    # Use adjusted closing prices where available
    df["Price"] = df["Adj_Close"] if "Adj_Close" in df.columns else df["Close"]

    # Use actual log returns from the dataset
    df["Returns"] = df["Log_Return"]

    # Remove rows where required values are missing
    df = df.dropna(subset=["Date", "Price", "Returns"]).copy()

    # Apply selected time period
    latest_date = df["Date"].max()

    if period == "1 Year":
        start_date = latest_date - pd.DateOffset(years=1)
    elif period == "3 Years":
        start_date = latest_date - pd.DateOffset(years=3)
    elif period == "5 Years":
        start_date = latest_date - pd.DateOffset(years=5)
    else:
        start_date = df["Date"].min()

    df = df[df["Date"] >= start_date].copy()
    df = df.sort_values("Date").reset_index(drop=True)

    st.sidebar.markdown("---")

    # -----------------------------
    # KPI CARDS — REAL DATA
    # -----------------------------
    daily_returns = df["Returns"].dropna()

    mean_daily_return = daily_returns.mean()
    annualized_volatility = daily_returns.std() * np.sqrt(252)
    excess_kurtosis = daily_returns.kurt()
    skewness = daily_returns.skew()

    
    kpi1, kpi2, kpi3, kpi4 = st.columns(4, gap="medium")

    with kpi1:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">MEAN DAILY RETURN</div>
            <div class="metric-value">{:.3%}</div>
            <div class="metric-note">Daily performance</div>
        </div>
        """.format(mean_daily_return), unsafe_allow_html=True)

    with kpi2:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">ANNUALIZED VOLATILITY</div>
            <div class="metric-value">{:.2%}</div>
            <div class="metric-note">Annualized risk</div>
        </div>
        """.format(annualized_volatility), unsafe_allow_html=True)

    with kpi3:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">EXCESS KURTOSIS</div>
            <div class="metric-value">{:.2f}</div>
            <div class="metric-note">Tail heaviness</div>
        </div>
        """.format(excess_kurtosis), unsafe_allow_html=True)

    with kpi4:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">SKEWNESS</div>
            <div class="metric-value">{:.2f}</div>
            <div class="metric-note">Return asymmetry</div>
        </div>
        """.format(skewness), unsafe_allow_html=True)


    st.divider()

    # -----------------------------
    # PRICE CHART — REAL DATA
    # -----------------------------
    st.subheader(f"{asset} — Price History")

    fig_price = px.line(
        df,
        x="Date",
        y="Price",
        title=f"{asset} Historical Price"
    )

    fig_price.update_layout(
        template="plotly_dark",
        height=480,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="Inter, sans-serif",
            size=15,
            color="#C9D4E5"
        ),
        title=dict(
            font=dict(size=20, color="#EAF2FF"),
            x=0.02
        ),
        xaxis=dict(
            title=dict(text="Date", font=dict(size=16, color="#AAB8CC")),
            tickfont=dict(size=13, color="#8FA1BA"),
            gridcolor="rgba(148,163,184,0.10)"
        ),
        yaxis=dict(
            title=dict(text="Price", font=dict(size=16, color="#AAB8CC")),
            tickfont=dict(size=13, color="#8FA1BA"),
            gridcolor="rgba(148,163,184,0.10)"
        ),
        hovermode="x unified",
        margin=dict(l=20, r=20, t=60, b=20)
    )

    fig_price.update_traces(
        line=dict(color="#22D3EE", width=2)
    )

    st.plotly_chart(fig_price, width="stretch", config={"displayModeBar": True})

    # -----------------------------
    # RETURNS CHART — REAL DATA
    # -----------------------------
    st.subheader("Daily Returns")

    fig_returns = px.line(
        df,
        x="Date",
        y="Returns",
        title=f"{asset} Daily Log Returns"
    )

    fig_returns.update_layout(
        template="plotly_dark",
        height=380,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="Inter, sans-serif",
            size=15,
            color="#C9D4E5"
        ),
        title=dict(
            font=dict(size=20, color="#EAF2FF"),
            x=0.02
        ),
        xaxis=dict(
            title=dict(text="Date", font=dict(size=16, color="#AAB8CC")),
            tickfont=dict(size=13, color="#8FA1BA"),
            gridcolor="rgba(148,163,184,0.10)"
        ),
        yaxis=dict(
            title=dict(text="Daily Log Returns", font=dict(size=16, color="#AAB8CC")),
            tickfont=dict(size=13, color="#8FA1BA"),
            gridcolor="rgba(148,163,184,0.10)"
        ),
        hovermode="x unified",
        margin=dict(l=20, r=20, t=60, b=20)
    )

    fig_returns.update_traces(
        line=dict(color="#A78BFA", width=1)
    )

    st.plotly_chart(fig_returns, width="stretch", config={"displayModeBar": True})

    # -----------------------------
    # VOLATILITY CHART — REAL DATA
    # -----------------------------
    df["Rolling Volatility"] = (
        df["Returns"].rolling(20).std() * np.sqrt(252)
    )

    st.subheader("20-Day Rolling Volatility")

    fig_vol = px.line(
        df,
        x="Date",
        y="Rolling Volatility",
        title=f"{asset} — 20-Day Annualized Rolling Volatility"
    )

    fig_vol.update_layout(
        template="plotly_dark",
        height=380,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="Inter, sans-serif",
            size=15,
            color="#C9D4E5"
        ),
        title=dict(
            font=dict(size=20, color="#EAF2FF"),
            x=0.02
        ),
        xaxis=dict(
            title=dict(text="Date", font=dict(size=16, color="#AAB8CC")),
            tickfont=dict(size=13, color="#8FA1BA"),
            gridcolor="rgba(148,163,184,0.10)"
        ),
        yaxis=dict(
            title=dict(text="Annualized Volatility", font=dict(size=16, color="#AAB8CC")),
            tickfont=dict(size=13, color="#8FA1BA"),
            gridcolor="rgba(148,163,184,0.10)"
        ),
        hovermode="x unified",
        margin=dict(l=20, r=20, t=60, b=20)
    )

    fig_vol.update_traces(
        line=dict(color="#F59E0B", width=2)
    )

    st.plotly_chart(fig_vol, width="stretch", config={"displayModeBar": True})