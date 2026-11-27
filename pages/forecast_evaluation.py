import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

import plotly.graph_objects as go
from forecast_model import generate_price_forecast

from arch import arch_model

from data_loader import load_market_data, get_available_assets


def show():
    st.title("Forecast Evaluation")
    st.caption("Out-of-Sample Volatility Forecasting & Model Comparison")

    assets = get_available_assets()

    asset = st.selectbox(
        "Select Asset",
        assets,
        index=0
    )

    df = load_market_data(asset)

    returns = df["Log_Return"].dropna() * 100

    st.write(f"Selected Asset: **{asset}**")
    st.write(f"Observations: **{len(returns)}**")

    split_index = int(len(returns) * 0.80)

    train_returns = returns.iloc[:split_index]
    test_returns = returns.iloc[split_index:]

    st.subheader("Train-Test Split")

    st.write(f"Training observations (80%): **{len(train_returns)}**")
    st.write(f"Testing observations (20%): **{len(test_returns)}**")

    benchmark_forecasts = []

    for i in range(len(test_returns)):
        historical_window = returns.iloc[
            split_index + i - 20 : split_index + i
        ]

        benchmark_forecasts.append(
            historical_window.var()
        )

    benchmark_forecasts = np.array(benchmark_forecasts)

    benchmark_forecasts = np.maximum(
        benchmark_forecasts, 1e-8
    )

    st.subheader("Benchmark Forecast")
    st.write("20-day Rolling Historical Variance")

    actual_variance = test_returns ** 2

    st.subheader("Actual Variance")
    st.write("Squared daily returns used as the realized variance proxy.")

    mse = np.mean((benchmark_forecasts - actual_variance) ** 2)

    mae = np.mean(
        np.abs(benchmark_forecasts - actual_variance)
    )

    qlike = np.mean(
        np.log(benchmark_forecasts) +
        actual_variance / benchmark_forecasts
    )

    benchmark_metrics = pd.DataFrame({
        "Metric": ["MSE", "MAE", "QLIKE"],
        "20-Day Historical Variance": [mse, mae, qlike]
    })

    st.subheader("Benchmark Performance")

    st.table(
        benchmark_metrics.round(6),
        width="stretch",
        hide_index=True
    )

    garch_constant = arch_model(
        train_returns,
        mean="Constant",
        vol="GARCH",
        p=1,
        q=1,
        dist="t"
    )

    garch_constant_fit = garch_constant.fit(disp="off")

    st.subheader("Student-t GARCH(1,1) — Constant Mean")

    st.write(garch_constant_fit.summary())

    constant_forecasts = []

    forecast_model = arch_model(
        returns,
        mean="Constant",
        vol="GARCH",
        p=1,
        q=1,
        dist="t"
    )

    for i in range(len(test_returns)):
        forecast = forecast_model.forecast(
            params=garch_constant_fit.params,
            horizon=1,
            start=split_index + i - 1,
            reindex=False
        )

        constant_forecasts.append(
            forecast.variance.iloc[0, 0]
        )

    constant_forecasts = np.array(constant_forecasts)

    constant_forecasts = np.maximum(
        constant_forecasts, 1e-8
    )

    st.write("Fixed-parameter one-step-ahead forecasts generated.")

    garch_ar1 = arch_model(
        train_returns,
        mean="AR",
        lags=1,
        vol="GARCH",
        p=1,
        q=1,
        dist="t"
    )

    garch_ar1_fit = garch_ar1.fit(disp="off")

    st.subheader("Student-t GARCH(1,1) — AR(1) Mean")

    st.write(garch_ar1_fit.summary())

    ar1_forecasts = []

    forecast_model_ar1 = arch_model(
        returns,
        mean="AR",
        lags=1,
        vol="GARCH",
        p=1,
        q=1,
        dist="t"
    )

    for i in range(len(test_returns)):
        forecast = forecast_model_ar1.forecast(
            params=garch_ar1_fit.params,
            horizon=1,
            start=split_index + i - 1,
            reindex=False
        )

        ar1_forecasts.append(
            forecast.variance.iloc[0, 0]
        )

    ar1_forecasts = np.array(ar1_forecasts)

    ar1_forecasts = np.maximum(
        ar1_forecasts, 1e-8
    )

    st.write("Fixed-parameter AR(1) forecasts generated.")

    garch_ar5 = arch_model(
        train_returns,
        mean="AR",
        lags=5,
        vol="GARCH",
        p=1,
        q=1,
        dist="t"
    )

    garch_ar5_fit = garch_ar5.fit(disp="off")

    st.subheader("Student-t GARCH(1,1) — AR(5) Mean")

    st.write(garch_ar5_fit.summary())

    ar5_forecasts = []

    forecast_model_ar5 = arch_model(
        returns,
        mean="AR",
        lags=5,
        vol="GARCH",
        p=1,
        q=1,
        dist="t"
    )

    for i in range(len(test_returns)):
        forecast = forecast_model_ar5.forecast(
            params=garch_ar5_fit.params,
            horizon=1,
            start=split_index + i - 1,
            reindex=False
        )

        ar5_forecasts.append(
            forecast.variance.iloc[0, 0]
        )

    ar5_forecasts = np.array(ar5_forecasts)

    ar5_forecasts = np.maximum(
        ar5_forecasts, 1e-8
    )

    st.write("Fixed-parameter AR(5) forecasts generated.")

    def calculate_metrics(forecasts, actual):
        mse = np.mean((forecasts - actual) ** 2)
        mae = np.mean(np.abs(forecasts - actual))
        qlike = np.mean(
            np.log(forecasts) + actual / forecasts
        )

        return [mse, mae, qlike]


    comparison = pd.DataFrame({
        "Model": [
            "20-Day Historical Variance",
            "GARCH Constant Mean",
            "GARCH AR(1)",
            "GARCH AR(5)"
        ],
        "MSE": [
            *calculate_metrics(benchmark_forecasts, actual_variance)[0:1],
            calculate_metrics(constant_forecasts, actual_variance)[0],
            calculate_metrics(ar1_forecasts, actual_variance)[0],
            calculate_metrics(ar5_forecasts, actual_variance)[0]
        ],
        "MAE": [
            calculate_metrics(benchmark_forecasts, actual_variance)[1],
            calculate_metrics(constant_forecasts, actual_variance)[1],
            calculate_metrics(ar1_forecasts, actual_variance)[1],
            calculate_metrics(ar5_forecasts, actual_variance)[1]
        ],
        "QLIKE": [
            calculate_metrics(benchmark_forecasts, actual_variance)[2],
            calculate_metrics(constant_forecasts, actual_variance)[2],
            calculate_metrics(ar1_forecasts, actual_variance)[2],
            calculate_metrics(ar5_forecasts, actual_variance)[2]
        ]
    })

    st.subheader("Out-of-Sample Model Comparison")

    st.table(
        comparison.round(6),
        width="stretch",
        hide_index=True
    )

    st.markdown("---")
    st.subheader("Future Price Forecast")
    st.caption("Price projection using the AR(1)-GARCH(1,1) model")

    forecast_horizon = st.selectbox(
        "Forecast Horizon (Trading Days)",
        [20, 60, 120, 180, 252],
        index=0,
        format_func=lambda x: {
            20: "1 Month",
            60: "3 Months",
            120: "6 Months",
            180: "9 Months",
            252: "1 Year"
        }[x],
        key="price_forecast_horizon"
    )

    # Prepare historical returns
    forecast_returns = df.set_index(pd.to_datetime(df["Date"]))["Log_Return"].dropna() * 100

    # Latest observed closing price
    last_price = df["Close"].iloc[-1]

    # Generate forecast
    forecast_df = generate_price_forecast(
        returns=forecast_returns,
        last_price=last_price,
        horizon=forecast_horizon
    )

    # Historical price series
    historical_prices = df["Close"]
    historical_dates = pd.to_datetime(df["Date"])

    # Display only the recent history to create a 60/40 chart balance
    forecast_start = forecast_df.index[0]

    history_days_to_display = forecast_horizon * 1.5

    display_start = historical_dates.iloc[-1] - pd.Timedelta(
        days=history_days_to_display
    )

    history_mask = historical_dates >= display_start

    historical_prices = historical_prices[history_mask]
    historical_dates = historical_dates[history_mask]

    fig_forecast = go.Figure()

    # Actual historical prices
    fig_forecast.add_trace(go.Scatter(
        x=historical_dates,
        y=historical_prices,
        mode="lines",
        name="Historical Price",
        line=dict(color="#38BDF8", width=2)
    ))

    # Forecasted prices
    fig_forecast.add_trace(go.Scatter(
        x=forecast_df.index,
        y=forecast_df["Forecast"],
        mode="lines",
        name="Forecast (AR-GARCH)",
        line=dict(color="#A78BFA", width=2, dash="dash")
    ))

    # Upper confidence bound
    fig_forecast.add_trace(go.Scatter(
        x=forecast_df.index,
        y=forecast_df["Upper_Bound"],
        mode="lines",
        line=dict(width=0),
        showlegend=False
    ))

    # Lower confidence bound and shaded region
    fig_forecast.add_trace(go.Scatter(
        x=forecast_df.index,
        y=forecast_df["Lower_Bound"],
        mode="lines",
        line=dict(width=0),
        fill="tonexty",
        fillcolor="rgba(167,139,250,0.15)",
        name="Forecast Uncertainty"
    ))

    # Forecast chart styling
    fig_forecast.update_layout(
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
            text=f"{asset} — Historical & Forecasted Price",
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
        legend=dict(
            orientation="h",
            y=1.02,
            x=0,
            font=dict(size=13, color="#C9D4E5")
        ),
        margin=dict(l=20, r=20, t=60, b=20)
    )

    st.plotly_chart(
        fig_forecast,
        use_container_width=True
    )