import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

from statsmodels.stats.diagnostic import het_arch
from arch import arch_model


from data_loader import load_market_data, get_available_assets


def show():
    st.title("Volatility Lab")
    st.caption("ARCH/GARCH Modelling, Volatility Dynamics & Model Comparison")

    st.subheader("Select Asset")

    asset = st.selectbox(
        "Choose market instrument",
        get_available_assets(),
        index=0
    )

    df = load_market_data(asset)

    returns = df["Log_Return"].dropna() * 100

    st.write(f"Selected Asset: **{asset}**")
    st.write(f"Observations: **{len(returns):,}**")

    st.subheader("Daily Log Returns")

    returns_df = pd.DataFrame({
        "Date": df.loc[returns.index, "Date"],
        "Log Return (%)": returns.values
    })

    returns_fig = px.line(
        returns_df,
        x="Date",
        y="Log Return (%)",
        title=f"{asset} — Daily Log Returns"
    )

    returns_fig.update_layout(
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
            title=dict(text="Log Return (%)", font=dict(size=16, color="#AAB8CC")),
            tickfont=dict(size=13, color="#8FA1BA"),
            gridcolor="rgba(148,163,184,0.10)",
            zerolinecolor="rgba(148,163,184,0.18)"
        ),
        hovermode="x unified",
        margin=dict(l=20, r=20, t=60, b=20)
    )

    st.plotly_chart(returns_fig, width="stretch", config={"displayModeBar": True})

    st.divider()
    st.subheader("ARCH Effect Test")

    arch_test = het_arch(returns, nlags=10)

    arch_lm_stat = arch_test[0]
    arch_lm_pvalue = arch_test[1]

    col1, col2 = st.columns(2)

    col1.metric("ARCH LM Statistic", f"{arch_lm_stat:.4f}")
    col2.metric("ARCH LM p-value", f"{arch_lm_pvalue:.6f}")

    if arch_lm_pvalue < 0.05:
        st.success(
            "ARCH effects are statistically significant. "
            "Evidence of volatility clustering is present."
        )
    else:
        st.info(
            "ARCH effects are not statistically significant at the 5% level."
        )

    st.divider()
    st.subheader("Gaussian GARCH(1,1)")

    gaussian_model = arch_model(
        returns,
        mean="Constant",
        vol="GARCH",
        p=1,
        q=1,
        dist="normal"
    )

    gaussian_result = gaussian_model.fit(disp="off")

    # Premium GARCH Model Summary
    summary_text = gaussian_result.summary().as_text()
    st.code(
        gaussian_result.summary().as_text(),
        language=None,
        wrap_lines=False
    )

    gaussian_volatility = gaussian_result.conditional_volatility

    volatility_df = pd.DataFrame({
        "Date": df.loc[returns.index, "Date"].values,
        "Conditional Volatility": gaussian_volatility.values
    })

    volatility_fig = px.line(
        volatility_df,
        x="Date",
        y="Conditional Volatility",
        title=f"{asset} — Gaussian GARCH Conditional Volatility"
    )

    volatility_fig.update_layout(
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
            title=dict(text="Conditional Volatility (%)", font=dict(size=16, color="#AAB8CC")),
            tickfont=dict(size=13, color="#8FA1BA"),
            gridcolor="rgba(148,163,184,0.10)"
        ),
        hovermode="x unified",
        margin=dict(l=20, r=20, t=60, b=20)
    )

    st.plotly_chart(volatility_fig, width="stretch", config={"displayModeBar": True})

    st.divider()
    st.subheader("Student-t GARCH(1,1)")

    student_model = arch_model(
        returns,
        mean="Constant",
        vol="GARCH",
        p=1,
        q=1,
        dist="t"
    )

    student_result = student_model.fit(disp="off")

    st.write(student_result.summary())

    student_volatility = student_result.conditional_volatility

    student_volatility_df = pd.DataFrame({
        "Date": df.loc[returns.index, "Date"].values,
        "Conditional Volatility": student_volatility.values
    })

    student_volatility_fig = px.line(
        student_volatility_df,
        x="Date",
        y="Conditional Volatility",
        title=f"{asset} — Student-t GARCH Conditional Volatility"
    )

    student_volatility_fig.update_layout(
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
            title=dict(text="Conditional Volatility (%)", font=dict(size=16, color="#AAB8CC")),
            tickfont=dict(size=13, color="#8FA1BA"),
            gridcolor="rgba(148,163,184,0.10)"
        ),
        hovermode="x unified",
        margin=dict(l=20, r=20, t=60, b=20)
    )

    st.plotly_chart(
        student_volatility_fig,
        width="stretch",
        config={"displayModeBar": True}
    )

    st.divider()
    st.subheader("Model Comparison")

    comparison_df = pd.DataFrame({
        "Model": ["Gaussian GARCH(1,1)", "Student-t GARCH(1,1)"],
        "AIC": [gaussian_result.aic, student_result.aic],
        "BIC": [gaussian_result.bic, student_result.bic]
    })

    st.table(
        comparison_df.round(4),
        width="stretch",
        hide_index=True
    )