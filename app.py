import streamlit as st

from config import setup_app
from components.sidebar import render_sidebar

from pages.overview import show as show_overview
from pages.market_explorer import show as show_market_explorer
from pages.statistical_lab import show as show_statistical_lab
from pages.simulation_lab import show as show_simulation_lab
from pages.volatility_lab import show as show_volatility_lab
from pages.regime_detection import show as show_regime_detection
from pages.forecast_evaluation import show as show_forecast_evaluation
from pages.research_insights import show as show_research_insights

# -----------------------------
# APP CONFIGURATION
# -----------------------------
setup_app()

st.markdown("""
<style>

/* Hide Streamlit top toolbar */
[data-testid="stToolbar"] {
    display: none !important;
}

/* Hide Streamlit automatic sidebar navigation */
[data-testid="stSidebarNav"] {
    display: none !important;
}

/* Hide deploy button */
[data-testid="stDeployButton"] {
    display: none !important;
}

/* Hide footer */
footer {
    visibility: hidden;
}

/* Hide app menu */
#MainMenu {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# TITLE
# -----------------------------
st.title("📈 MarketLab")
st.caption("Quantitative Financial Research & Volatility Analytics")

st.divider()

# -----------------------------
# SIDEBAR
# -----------------------------
page = render_sidebar()

if page == "Market Explorer":
    show_market_explorer()

elif page == "Statistical Lab":
    show_statistical_lab()

elif page == "Overview":
    show_overview()

elif page == "Simulation Lab":
    show_simulation_lab()

elif page == "Volatility Lab":
    show_volatility_lab()

elif page == "Regime Detection":
    show_regime_detection()

elif page == "Forecast Evaluation":
    show_forecast_evaluation()

else:
    show_research_insights()

