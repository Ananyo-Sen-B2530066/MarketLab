import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

from scipy import stats
from analytics.descriptive import calculate_return_statistics
from analytics.tests import run_normality_tests
from analytics.tests import run_ljung_box_tests
from analytics.random_walk import run_random_walk_analysis

from data_loader import load_market_data, get_available_assets


def show():
    st.title("📊 Statistical Lab")
    st.caption("Statistical investigation of financial return properties")
    st.divider()

    # -----------------------------
    # INSTRUMENT SELECTOR
    # -----------------------------
    st.subheader("Descriptive Statistics")

    stat_asset = st.selectbox(
        "Select Instrument",
        get_available_assets(),
        key="stat_asset"
    )

    stat_df = load_market_data(stat_asset)
    stat_returns = stat_df["Log_Return"].dropna()
    random_walk_results = run_random_walk_analysis(
        stat_df["Close"],
        stat_returns
    )

    # -----------------------------
    # CALCULATE STATISTICS
    # -----------------------------
    statistics = calculate_return_statistics(stat_returns)

    mean_return = statistics["mean_daily_return"]
    std_return = statistics["daily_volatility"]
    annual_volatility = statistics["annualized_volatility"]
    skewness = statistics["skewness"]
    kurtosis = statistics["excess_kurtosis"]

    median_return = stat_returns.median()
    min_return = stat_returns.min()
    max_return = stat_returns.max()

    # -----------------------------
    # KPI METRICS
    # -----------------------------
    c1, c2, c3 = st.columns(3)

    c1.metric("Mean Daily Return", f"{mean_return:.4%}")
    c2.metric("Median Daily Return", f"{median_return:.4%}")
    c3.metric("Daily Std. Deviation", f"{std_return:.4%}")

    c4, c5, c6 = st.columns(3)

    c4.metric("Annualized Volatility", f"{annual_volatility:.2%}")
    c5.metric("Skewness", f"{skewness:.3f}")
    c6.metric("Excess Kurtosis", f"{kurtosis:.3f}")

    st.divider()

    # -----------------------------
    # STATISTICAL SUMMARY TABLE
    # -----------------------------
    stats_table = pd.DataFrame({
        "Statistic": [
            "Observations",
            "Mean",
            "Median",
            "Standard Deviation",
            "Minimum",
            "Maximum",
            "Skewness",
            "Excess Kurtosis",
            "Annualized Volatility"
        ],
        "Value": [
            f"{len(stat_returns):,}",
            f"{mean_return:.6f}",
            f"{median_return:.6f}",
            f"{std_return:.6f}",
            f"{min_return:.6f}",
            f"{max_return:.6f}",
            f"{skewness:.4f}",
            f"{kurtosis:.4f}",
            f"{annual_volatility:.4%}"
        ]
    })

    st.subheader("Full Statistical Summary")
    st.table(stats_table)

    # -----------------------------
    # RETURN DISTRIBUTION
    # -----------------------------
    st.divider()
    st.subheader("Return Distribution")
    st.caption(
        "Empirical daily log returns compared with a normal distribution "
        "using the sample mean and standard deviation."
    )

    # Empirical histogram
    fig_dist = px.histogram(
        stat_returns,
        nbins=80,
        histnorm="probability density",
        opacity=0.75,
        title=f"{stat_asset} — Daily Log Return Distribution"
    )

    # Normal reference curve
    x_values = np.linspace(
        stat_returns.min(),
        stat_returns.max(),
        400
    )

    normal_density = (
        1 / (std_return * np.sqrt(2 * np.pi))
    ) * np.exp(
        -0.5 * ((x_values - mean_return) / std_return) ** 2
    )

    fig_dist.add_scatter(
        x=x_values,
        y=normal_density,
        mode="lines",
        name="Normal Reference",
        line=dict(width=3, color="#22D3EE")
    )

    fig_dist.update_layout(
        template="plotly_dark",
        height=450,
        paper_bgcolor="#0B1120",
        plot_bgcolor="#0B1120",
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
            title=dict(text="Daily Log Return", font=dict(size=16, color="#AAB8CC")),
            tickfont=dict(size=13, color="#8FA1BA"),
            gridcolor="rgba(148,163,184,0.10)"
        ),
        yaxis=dict(
            title=dict(text="Density", font=dict(size=16, color="#AAB8CC")),
            tickfont=dict(size=13, color="#8FA1BA"),
            gridcolor="rgba(148,163,184,0.10)"
        ),
        legend=dict(
            title="Distribution",
            font=dict(size=13, color="#C9D4E5")
        ),
        hovermode="x",
        margin=dict(l=20, r=20, t=60, b=20)
    )

    st.plotly_chart(fig_dist, width="stretch", config={"displayModeBar": True})

    # -----------------------------
    # FORMAL NORMALITY TESTS
    # -----------------------------
    st.divider()
    st.subheader("Formal Normality Tests")

    normality = run_normality_tests(stat_returns)

    jb_stat = normality["jarque_bera_stat"]
    jb_p = normality["jarque_bera_pvalue"]

    dagostino_stat = normality["dagostino_stat"]
    dagostino_p = normality["dagostino_pvalue"]

    normality_results = pd.DataFrame({
        "Test": [
            "Jarque–Bera",
            "D’Agostino–Pearson"
        ],
        "Statistic": [
            jb_stat,
            dagostino_stat
        ],
        "P-value": [
            f"{jb_p:.3f}",
            f"{dagostino_p:.3f}"
        ],
        "Conclusion (5% level)": [
            "Reject Normality" if jb_p < 0.05 else "Fail to Reject",
            "Reject Normality" if dagostino_p < 0.05 else "Fail to Reject"
        ]
    })

    st.table(
        normality_results,
        width="stretch",
        hide_index=True
    )

    if jb_p < 0.05 and dagostino_p < 0.05:
        st.warning(
            "Both tests reject the null hypothesis of normality at the 5% level. "
            "The return distribution exhibits statistically significant departures "
            "from normality."
        )
    else:
        st.info(
            "At least one test does not reject normality at the 5% significance level."
        )

    st.caption(
        "H₀: Returns follow a normal distribution. "
        "A p-value below 0.05 leads to rejection of H₀. "
        "Large samples may detect even modest departures from normality."
    )

    # -----------------------------
    # AUTOCORRELATION DIAGNOSTICS
    # -----------------------------
    st.divider()
    st.subheader("Autocorrelation Diagnostics")

    ljung_box = run_ljung_box_tests(stat_returns)

    lb_returns = ljung_box["returns"]
    lb_squared = ljung_box["squared_returns"]

    # Prepare results table
    autocorrelation_results = pd.DataFrame({
        "Series": ["Returns", "Returns", "Squared Returns", "Squared Returns"],
        "Lag": [10, 20, 10, 20],
        "LB Statistic": [
            lb_returns["lb_stat"].iloc[0],
            lb_returns["lb_stat"].iloc[1],
            lb_squared["lb_stat"].iloc[0],
            lb_squared["lb_stat"].iloc[1]
        ],
        "P-value": [
            lb_returns["lb_pvalue"].iloc[0],
            lb_returns["lb_pvalue"].iloc[1],
            lb_squared["lb_pvalue"].iloc[0],
            lb_squared["lb_pvalue"].iloc[1]
        ]
    })

    autocorrelation_results["Conclusion (5% level)"] = (
        autocorrelation_results["P-value"].apply(
            lambda p: "Significant autocorrelation"
            if p < 0.05
            else "No significant autocorrelation"
        )
    )

    st.table(
        autocorrelation_results,
        width="stretch",
        hide_index=True
    )

    st.caption(
        "The Ljung–Box test evaluates whether autocorrelation is jointly absent "
        "up to the specified lag. Applied to squared returns, it helps detect "
        "dependence in return magnitude and potential volatility clustering."
    )

    st.caption(
        "Statistics are calculated from observed daily log returns. "
        "Annualized volatility uses the conventional 252 trading-day factor."
    )

    # -----------------------------
    # RANDOM WALK — VARIANCE RATIO
    # -----------------------------
    st.divider()
    st.subheader("Random Walk — Variance Ratio Analysis")

    vr_results = random_walk_results["variance_ratios"]

    vr_table = pd.DataFrame({
        "Horizon (Days)": list(vr_results.keys()),
        "Variance Ratio": list(vr_results.values())
    })

    vr_table["Interpretation"] = vr_table["Variance Ratio"].apply(
        lambda vr: (
            "Positive dependence tendency" if vr > 1
            else "Negative dependence tendency" if vr < 1
            else "Random-walk-like variance scaling"
        )
    )

    st.table(
        vr_table,
        width="stretch",
        hide_index=True
    )

    st.caption(
        "Variance ratios compare multi-period return variance with the "
        "variance expected under random-walk scaling. Values near 1 are "
        "consistent with variance scaling proportional to the horizon. "
        "These are descriptive estimates, not formal significance tests."
    )

    return