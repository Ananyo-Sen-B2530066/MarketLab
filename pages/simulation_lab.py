import streamlit as st
import plotly.express as px

from analytics.simulation import simulate_brownian_motion, simulate_gbm



def show():
    st.title("Simulation Lab")
    st.caption("Brownian Motion, Geometric Brownian Motion & Monte Carlo Simulation")

    st.subheader("Brownian Motion")

    n_steps = st.slider(
        "Simulation horizon (trading days)",
        min_value=63,
        max_value=504,
        value=252,
        step=21
    )

    n_paths = st.slider(
        "Number of simulated paths",
        min_value=5,
        max_value=50,
        value=10,
        step=5
    )

    paths = simulate_brownian_motion(
        n_steps=n_steps,
        n_paths=n_paths
    )

    fig = px.line(
        paths,
        labels={
            "index": "Time (Years)",
            "value": "Brownian Motion Value",
            "variable": "Simulation Path"
        },
        title="Brownian Motion — Simulated Paths"
    )

    fig.update_layout(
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
            title=dict(text="Time (Years)", font=dict(size=16, color="#AAB8CC")),
            tickfont=dict(size=13, color="#8FA1BA"),
            gridcolor="rgba(148,163,184,0.10)",
            zerolinecolor="rgba(148,163,184,0.15)"
        ),

        yaxis=dict(
            title=dict(text="W(t)", font=dict(size=16, color="#AAB8CC")),
            tickfont=dict(size=13, color="#8FA1BA"),
            gridcolor="rgba(148,163,184,0.10)",
            zerolinecolor="rgba(148,163,184,0.15)"
        ),
        legend=dict(
            font=dict(size=13, color="#C9D4E5")
        ),
        legend_title="Paths",
        hovermode="x unified",
        margin=dict(l=20, r=20, t=60, b=20),
    )

    st.plotly_chart(fig, width="stretch", config={"displayModeBar": True})

    st.divider()
    st.subheader("Geometric Brownian Motion (GBM)")

    initial_price = st.number_input(
        "Initial Asset Price",
        min_value=1.0,
        value=100.0,
        step=10.0
    )

    mu = st.slider(
        "Annual Drift (μ)",
        min_value=-0.20,
        max_value=0.50,
        value=0.10,
        step=0.01
    )

    sigma = st.slider(
        "Annual Volatility (σ)",
        min_value=0.01,
        max_value=1.00,
        value=0.20,
        step=0.01
    )

    gbm_paths = simulate_gbm(
        n_steps=n_steps,
        n_paths=n_paths,
        initial_price=initial_price,
        mu=mu,
        sigma=sigma
    )

    gbm_fig = px.line(
        gbm_paths,
        labels={
            "index": "Time (Years)",
            "value": "Asset Price",
            "variable": "Simulation Path"
        },
        title="Geometric Brownian Motion — Simulated Price Paths"
    )

    gbm_fig.update_layout(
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
            title=dict(text="Time (Years)", font=dict(size=16, color="#AAB8CC")),
            tickfont=dict(size=13, color="#8FA1BA"),
            gridcolor="rgba(148,163,184,0.10)",
            zerolinecolor="rgba(148,163,184,0.15)"
        ),
        yaxis=dict(
            title=dict(text="Simulated Price", font=dict(size=16, color="#AAB8CC")),
            tickfont=dict(size=13, color="#8FA1BA"),
            gridcolor="rgba(148,163,184,0.10)",
            zerolinecolor="rgba(148,163,184,0.15)"
        ),
        legend=dict(
            title="Paths",
            font=dict(size=13, color="#C9D4E5")
        ),
        hovermode="x unified",
        margin=dict(l=20, r=20, t=60, b=20)
    )

    st.plotly_chart(gbm_fig, width="stretch", config={"displayModeBar": True})

    st.subheader("Monte Carlo Terminal Price Distribution")

    mc_paths = simulate_gbm(
        n_steps=n_steps,
        n_paths=1000,
        initial_price=initial_price,
        mu=mu,
        sigma=sigma
    )

    terminal_prices = mc_paths.iloc[-1]

    mc_fig = px.histogram(
        terminal_prices,
        nbins=30,
        title="Distribution of Simulated Ending Prices"
    )

    mc_fig.update_layout(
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
            title=dict(text="Ending Asset Price", font=dict(size=16, color="#AAB8CC")),
            tickfont=dict(size=13, color="#8FA1BA"),
            gridcolor="rgba(148,163,184,0.10)"
        ),
        yaxis=dict(
            title=dict(text="Frequency", font=dict(size=16, color="#AAB8CC")),
            tickfont=dict(size=13, color="#8FA1BA"),
            gridcolor="rgba(148,163,184,0.10)"
        ),
        legend=dict(
            title="Variables",
            font=dict(size=13, color="#C9D4E5")
        ),
        hovermode="x",
        margin=dict(l=20, r=20, t=60, b=20)
    )

    st.plotly_chart(mc_fig, width="stretch", config={"displayModeBar": True})

    st.subheader("Monte Carlo Summary")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Mean Terminal Price", f"{terminal_prices.mean():.2f}")
    col2.metric("Median Terminal Price", f"{terminal_prices.median():.2f}")
    col3.metric("5th Percentile", f"{terminal_prices.quantile(0.05):.2f}")
    col4.metric("95th Percentile", f"{terminal_prices.quantile(0.95):.2f}")