import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

from hmmlearn.hmm import GaussianHMM

from data_loader import load_market_data, get_available_assets


def show():
    st.title("Regime Detection")
    st.caption("Hidden Markov Models — Market Regime Analysis")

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
        "Date": df.loc[returns.index, "Date"].values,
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
    st.subheader("2-State Hidden Markov Model")

    hmm_2 = GaussianHMM(
        n_components=2,
        covariance_type="full",
        n_iter=1000,
        random_state=42
    )

    hmm_2.fit(returns.values.reshape(-1, 1))

    states_2 = hmm_2.predict(returns.values.reshape(-1, 1))

    st.write("2-state HMM fitted successfully.")

    regime_2_stats = pd.DataFrame({
        "Regime": ["State 0", "State 1"],
        "Mean Return (%)": hmm_2.means_.flatten(),
        "Volatility (%)": np.sqrt(hmm_2.covars_.flatten())
    })

    st.table(
        regime_2_stats.round(4),
        width="stretch",
        hide_index=True
    )

    regime_2_df = pd.DataFrame({
        "Date": df.loc[returns.index, "Date"].values,
        "Log Return (%)": returns.values,
        "Regime": states_2.astype(str)
    })

    regime_2_fig = px.scatter(
        regime_2_df,
        x="Date",
        y="Log Return (%)",
        color="Regime",
        title=f"{asset} — 2-State HMM Regimes"
    )

    regime_2_fig.update_layout(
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
        legend=dict(
            title="Regime",
            font=dict(size=13, color="#C9D4E5")
        ),
        hovermode="x unified",
        margin=dict(l=20, r=20, t=60, b=20)
    )

    st.plotly_chart(regime_2_fig, width="stretch", config={"displayModeBar": True})

    st.subheader("2-State Transition Matrix")
    
    transition_2 = pd.DataFrame(
        hmm_2.transmat_,
        index=["State 0", "State 1"],
        columns=["State 0", "State 1"]
    )

    st.table(
        transition_2.round(4),
        width="stretch"
    )

    st.divider()
    st.subheader("3-State Hidden Markov Model")

    hmm_3 = GaussianHMM(
        n_components=3,
        covariance_type="full",
        n_iter=1000,
        random_state=42
    )

    hmm_3.fit(returns.values.reshape(-1, 1))

    states_3 = hmm_3.predict(returns.values.reshape(-1, 1))

    st.write("3-state HMM fitted successfully.")

    regime_3_stats = pd.DataFrame({
        "Regime": ["State 0", "State 1", "State 2"],
        "Mean Return (%)": hmm_3.means_.flatten(),
        "Volatility (%)": np.sqrt(hmm_3.covars_.flatten())
    })

    st.table(
        regime_3_stats.round(4),
        width="stretch",
        hide_index=True
    )

    regime_3_df = pd.DataFrame({
        "Date": df.loc[returns.index, "Date"].values,
        "Log Return (%)": returns.values,
        "Regime": states_3.astype(str)
    })

    regime_3_fig = px.scatter(
        regime_3_df,
        x="Date",
        y="Log Return (%)",
        color="Regime",
        title=f"{asset} — 3-State HMM Regimes"
    )

    regime_3_fig.update_layout(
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
        legend=dict(
            title="Regime",
            font=dict(size=13, color="#C9D4E5")
        ),
        hovermode="x unified",
        margin=dict(l=20, r=20, t=60, b=20)
    )

    st.plotly_chart(regime_3_fig, width="stretch", config={"displayModeBar": True})

    st.subheader("3-State Transition Matrix")

    transition_3 = pd.DataFrame(
        hmm_3.transmat_,
        index=["State 0", "State 1", "State 2"],
        columns=["State 0", "State 1", "State 2"]
    )

    st.table(
        transition_3.round(4),
        width="stretch"
    )

    st.divider()
    st.subheader("HMM Model Comparison")

    model_comparison = pd.DataFrame({
        "Model": ["2-State HMM", "3-State HMM"],
        "AIC": [
            hmm_2.aic(returns.values.reshape(-1, 1)),
            hmm_3.aic(returns.values.reshape(-1, 1))
        ],
        "BIC": [
            hmm_2.bic(returns.values.reshape(-1, 1)),
            hmm_3.bic(returns.values.reshape(-1, 1))
        ]
    })

    st.table(
        model_comparison.round(2),
        width="stretch",
        hide_index=True
    )