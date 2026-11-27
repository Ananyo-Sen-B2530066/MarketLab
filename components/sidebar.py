import streamlit as st


def render_sidebar():
    st.sidebar.markdown("""
    <div class="ml-brand">
        <div class="ml-brand-mark">M<span>•</span></div>
        <div class="ml-brand-copy">
            <div class="ml-brand-name">MarketLab</div>
            <div class="ml-brand-sub">QUANT RESEARCH</div>
        </div>
    </div>
    <div class="ml-sidebar-context">
        <div class="ml-context-label">WORKSPACE</div>
        <div class="ml-context-title">Research Workspace</div>
        <div class="ml-context-sub">MSc Finance · Data Science</div>
    </div>
    """, unsafe_allow_html=True)

    st.sidebar.markdown("---")
    st.sidebar.markdown("**DATA SOURCE**")

    data_source = st.sidebar.selectbox(
        "Choose data source",
        ["Saved CSV", "Live Market Data"],
        key="data_source"
    )

    page = st.sidebar.selectbox(
        "Navigation",
        [
            "Overview",
            "Market Explorer",
            "Statistical Lab",
            "Simulation Lab",
            "Volatility Lab",
            "Regime Detection",
            "Forecast Evaluation",
            "Research Insights"
        ]
    )

    st.sidebar.markdown("---")
    return page
