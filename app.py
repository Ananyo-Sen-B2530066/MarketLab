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


# -----------------------------
# APP CONFIGURATION
# -----------------------------
setup_app()

# SIDEBAR TOGGLE
if "sidebar_open" not in st.session_state:
    st.session_state["sidebar_open"] = False

toggle_label = (
    "✕  Close Menu"
    if st.session_state["sidebar_open"]
    else "☰  Open Menu"
)

if st.button(toggle_label, key="sidebar_toggle"):
    st.session_state["sidebar_open"] = not st.session_state["sidebar_open"]
    st.rerun()

if st.session_state["sidebar_open"]:
    st.markdown("""
    <style>
    section[data-testid="stSidebar"] {
        display: block !important;
        visibility: visible !important;
        opacity: 1 !important;
        width: 300px !important;
        min-width: 300px !important;
        max-width: 300px !important;
        transform: translateX(0) !important;
        position: relative !important;
        flex-shrink: 0 !important;
    }
    section[data-testid="stSidebar"] > div {
        width: 300px !important;
    }
    </style>
    """, unsafe_allow_html=True)
else:
    st.markdown("""
    <style>
    section[data-testid="stSidebar"] {
        display: none !important;
    }
    </style>
    """, unsafe_allow_html=True)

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


