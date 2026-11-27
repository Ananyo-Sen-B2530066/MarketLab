
import streamlit as st


def setup_app():
    st.set_page_config(
        page_title="MarketLab",
        page_icon="📈",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    st.markdown("""
    <style>
    /* =========================================================
       MARKETLAB — DESIGN SYSTEM
       ========================================================= */

    :root {
        --ml-bg: #0B1120;
        --ml-surface: #111B2D;
        --ml-surface-2: #152238;
        --ml-surface-3: #1B2940;
        --ml-border: #263750;
        --ml-border-soft: rgba(148, 163, 184, 0.14);
        --ml-text: #E8EDF5;
        --ml-muted: #91A0B7;
        --ml-cyan: #22D3EE;
        --ml-green: #36D6A0;
        --ml-red: #F07883;
    }

    /* =========================================================
       APP BACKGROUND
       ========================================================= */

    .stApp {
        background:
            radial-gradient(
                ellipse at 15% 0%,
                rgba(34, 211, 238, 0.045),
                transparent 36%
            ),
            var(--ml-bg);
        color: var(--ml-text);
    }

    [data-testid="stHeader"] {
        background: rgba(11, 17, 32, 0.82);
    }

    [data-testid="stMainBlockContainer"] {
        max-width: 1500px;
        padding-top: 2.1rem;
        padding-bottom: 2.4rem;
    }

    /* =========================================================
       SIDEBAR
       ========================================================= */

    [data-testid="stSidebar"] {
        background: linear-gradient(
            180deg,
            #101A2B 0%,
            #0E1726 100%
        );
        border-right: 1px solid #202D42;
    }

    [data-testid="stSidebar"] > div:first-child {
        padding-top: 1.7rem;
    }

    /* Sidebar branding */

    .ml-brand {
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 2px 0 17px;
        border-bottom: 1px solid rgba(148, 163, 184, 0.13);
        margin-bottom: 17px;
    }

    .ml-brand-mark {
        display: flex;
        align-items: center;
        justify-content: center;
        width: 38px;
        height: 38px;
        border-radius: 11px;
        background: linear-gradient(145deg, #18334A, #142238);
        border: 1px solid #31516B;
        color: #EAF7FC;
        font-weight: 800;
        font-size: 19px;
        letter-spacing: -0.06em;
        box-shadow: 0 4px 14px rgba(0, 0, 0, 0.18);
    }

    .ml-brand-mark span {
        color: #22D3EE;
    }

    .ml-brand-name {
        color: #EAF0F7;
        font-weight: 700;
        font-size: 1.08rem;
        letter-spacing: -0.025em;
        line-height: 1.1;
    }

    .ml-brand-sub {
        color: #71839D;
        font-size: 0.64rem;
        font-weight: 700;
        letter-spacing: 0.13em;
        margin-top: 4px;
    }

    .ml-sidebar-context {
        padding: 0 0 15px;
    }

    .ml-context-label {
        color: #6F829D;
        font-size: 0.66rem;
        font-weight: 700;
        letter-spacing: 0.12em;
        margin-bottom: 5px;
    }

    .ml-context-title {
        color: #DCE6F2;
        font-weight: 600;
        font-size: 0.93rem;
    }

    .ml-context-sub {
        color: #8193AC;
        font-size: 0.76rem;
        margin-top: 3px;
    }

    /* =========================================================
       TYPOGRAPHY
       ========================================================= */

    h1 {
        color: #F1F5FA !important;
        font-weight: 700 !important;
        letter-spacing: -0.035em !important;
        line-height: 1.15 !important;
        margin-bottom: 0.25rem !important;
    }

    h2, h3 {
        color: #E3EAF4 !important;
        font-weight: 600 !important;
        letter-spacing: -0.018em !important;
    }

    h2 {
        margin-top: 1.5rem !important;
        margin-bottom: 0.5rem !important;
    }

    h3 {
        margin-top: 1rem !important;
    }

    p, label {
        color: #C7D1E0;
    }

    [data-testid="stCaptionContainer"] p,
    .stCaption {
        color: var(--ml-muted) !important;
    }

    /* =========================================================
       DIVIDERS
       ========================================================= */

    hr {
        border-color: var(--ml-border-soft) !important;
        margin: 1.2rem 0 !important;
    }

    /* =========================================================
       KPI / METRIC CARDS
       ========================================================= */

    [data-testid="stMetric"] {
        background: linear-gradient(
            145deg,
            #172338 0%,
            #111B2D 100%
        );
        border: 1px solid #273850;
        border-radius: 14px;
        padding: 17px 19px;
        box-shadow: 0 8px 22px rgba(0, 0, 0, 0.12);
        transition: border-color 160ms ease, transform 160ms ease;
    }

    [data-testid="stMetric"]:hover {
        border-color: #36516B;
        transform: translateY(-1px);
    }

    [data-testid="stMetricLabel"] {
        color: #91A0B7 !important;
        font-size: 0.78rem !important;
        font-weight: 600 !important;
        letter-spacing: 0.045em !important;
        text-transform: uppercase;
    }

    [data-testid="stMetricValue"] {
        color: #F0F5FA !important;
        font-weight: 650 !important;
    }

    [data-testid="stMetricDelta"] {
        font-weight: 600 !important;
    }

    /* =========================================================
       SELECTBOX — CLEAN SINGLE SOURCE OF STYLING
       Targets the React Aria role=group identified in DevTools
       ========================================================= */

    /* Actual outer dropdown surface */
    [data-testid="stSelectbox"] [role="group"] {
        background: #142238 !important;
        background-color: #142238 !important;
        border: 1px solid #304762 !important;
        border-radius: 11px !important;
        box-shadow: none !important;
        overflow: hidden !important;
    }

    /* Dropdown input */
    [data-testid="stSelectbox"] input[role="combobox"] {
        background: transparent !important;
        background-color: transparent !important;
        color: #EAF1F8 !important;
        -webkit-text-fill-color: #EAF1F8 !important;
        border: none !important;
        box-shadow: none !important;
        font-family: "Inter", sans-serif !important;
        font-size: 14px !important;
    }

    /* Placeholder / selected text */
    [data-testid="stSelectbox"] input[role="combobox"]::placeholder {
        color: #91A0B7 !important;
        -webkit-text-fill-color: #91A0B7 !important;
        opacity: 1 !important;
    }

    /* Dropdown arrow button */
    [data-testid="stSelectbox"] [role="group"] button {
        background: #142238 !important;
        background-color: #142238 !important;
        color: #8FAAC5 !important;
        border: none !important;
        box-shadow: none !important;
    }

    [data-testid="stSelectbox"] [role="group"] button:hover {
        background: #1B2B43 !important;
        background-color: #1B2B43 !important;
    }

    /* Arrow icon */
    [data-testid="stSelectbox"] [role="group"] svg {
        color: #8FAAC5 !important;
        fill: #8FAAC5 !important;
    }

    /* Hover state */
    [data-testid="stSelectbox"] [role="group"]:hover {
        border-color: #466681 !important;
    }

    /* Focus state */
    [data-testid="stSelectbox"] [role="group"]:focus-within {
        border-color: #36C8DF !important;
        box-shadow: 0 0 0 1px rgba(54, 200, 223, 0.18) !important;
    }

    /* =========================================================
       DROPDOWN POPUP / OPTIONS
       ========================================================= */

    div[role="listbox"] {
        background: #131F31 !important;
        background-color: #131F31 !important;
        border: 1px solid #2B4058 !important;
        border-radius: 12px !important;
        padding: 5px !important;
        box-shadow: 0 18px 40px rgba(0, 0, 0, 0.4) !important;
    }

    div[role="option"] {
        background: #131F31 !important;
        background-color: #131F31 !important;
        color: #B9C8DA !important;
        border-radius: 8px !important;
        transition: background 160ms ease !important;
    }

    div[role="option"]:hover {
        background: #1D3048 !important;
        background-color: #1D3048 !important;
        color: #F1F6FC !important;
    }

    div[role="option"][aria-selected="true"] {
        background: #20374E !important;
        background-color: #20374E !important;
        color: #F2F7FC !important;
        border-left: 2px solid #3BC8DC !important;
    }

    /* =========================================================
       SLIDERS
       ========================================================= */

    [data-testid="stSlider"] [role="slider"] {
        border-color: var(--ml-cyan) !important;
        box-shadow: 0 0 0 2px rgba(34, 211, 238, 0.12) !important;
    }

    /* =========================================================
       BUTTONS
       ========================================================= */

    [data-testid="stButton"] button,
    [data-testid="stDownloadButton"] button {
        background: #17243A !important;
        color: #DCE7F4 !important;
        border: 1px solid #30445F !important;
        border-radius: 9px !important;
        transition: all 160ms ease !important;
    }

    [data-testid="stButton"] button:hover,
    [data-testid="stDownloadButton"] button:hover {
        background: #20334D !important;
        border-color: #3C5877 !important;
        color: #F4F8FC !important;
    }

    /* =========================================================
       DATA TABLES
       ========================================================= */

    [data-testid="stDataFrame"],
    [data-testid="stTable"] {
        border: 1px solid #263750 !important;
        border-radius: 11px !important;
        overflow: hidden !important;
    }

    [data-testid="stDataFrame"] [role="grid"],
    [data-testid="stDataFrame"] [role="gridcell"],
    [data-testid="stDataFrame"] [role="columnheader"] {
        background-color: #111B2D !important;
        color: #DCE5F1 !important;
    }

    /* =========================================================
       CHART CONTAINERS
       ========================================================= */

    [data-testid="stPlotlyChart"] {
        background: #111B2D !important;
        border: 1px solid rgba(38, 55, 80, 0.78) !important;
        border-radius: 13px !important;
        padding: 5px 7px !important;
    }

    /* =========================================================
       EXPANDERS
       ========================================================= */

    [data-testid="stExpander"] {
        border: 1px solid #263750 !important;
        border-radius: 11px !important;
        background: rgba(17, 27, 45, 0.45) !important;
    }

    /* =========================================================
       TABS
       ========================================================= */

    [data-testid="stTabs"] button {
        color: #94A5BD !important;
    }

    [data-testid="stTabs"] button[aria-selected="true"] {
        color: #EAF5FC !important;
        border-bottom-color: #22D3EE !important;
    }

    /* =========================================================
       GENERAL SPACING
       ========================================================= */

    div[data-testid="stVerticalBlock"] {
        gap: 0.72rem;
    }

    /* =========================================================
       MOBILE
       ========================================================= */

    @media (max-width: 768px) {
        [data-testid="stMainBlockContainer"] {
            padding-top: 1.2rem;
        }

        h1 {
            font-size: 1.75rem !important;
        }

        [data-testid="stMetric"] {
            padding: 13px 15px;
        }
    }

    /* FORCE SIDEBAR VISIBILITY */
    section[data-testid="stSidebar"] {
        display: block !important;
        visibility: visible !important;
        min-width: 300px !important;
        width: 300px !important;
        flex-shrink: 0 !important;
        transform: none !important;
        opacity: 1 !important;
    }

    /* PREMIUM KPI CARDS */
    .metric-card {
        background: linear-gradient(
            145deg,
            rgba(20, 32, 52, 0.95),
            rgba(12, 19, 33, 0.95)
        );
        border: 1px solid rgba(80, 110, 150, 0.20);
        border-radius: 14px;
        padding: 20px 22px;
        min-height: 125px;
        transition: all 0.2s ease;
    }

    .metric-card:hover {
        border-color: rgba(34, 211, 238, 0.45);
        transform: translateY(-2px);
    }

    .metric-label {
        color: #8FA3BF;
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 1.3px;
        margin-bottom: 12px;
    }

    .metric-value {
        color: #E8F0FC;
        font-size: 27px;
        font-weight: 700;
        letter-spacing: -0.5px;
        margin-bottom: 8px;
    }

    .metric-note {
        color: #71839E;
        font-size: 12px;
    }

    /* Remove Plotly chart enclosure */
    div[data-testid="stPlotlyChart"] {
        border: none !important;
        box-shadow: none !important;
        background: transparent !important;
    }

    div[data-testid="stPlotlyChart"] > div {
        border: none !important;
        box-shadow: none !important;
        background: transparent !important;
    }

    /* PREMIUM STATIC TABLE TYPOGRAPHY */

    [data-testid="stTable"] table {
        font-size: 16px !important;
        font-family: "Inter", "Segoe UI", sans-serif !important;
        color: #E2E8F0 !important;
    }

    [data-testid="stTable"] th {
        color: #67D9EF !important;
        font-size: 16px !important;
        font-weight: 700 !important;
        letter-spacing: 0.4px !important;
    }

    [data-testid="stTable"] td {
        color: #DCE5F1 !important;
        font-size: 16px !important;
        font-weight: 500 !important;
    }

    [data-testid="stTable"] tr {
        border-bottom: 1px solid rgba(148, 163, 184, 0.18) !important;
    }

    /* Dark theme for Streamlit code panels */
    div[data-testid="stCode"] pre {
        background-color: #111827 !important;
        color: #DCE5F1 !important;
        border: 1px solid rgba(103, 217, 239, 0.20) !important;
        border-radius: 12px !important;
        font-size: 15px !important;
        line-height: 1.8 !important;
    }
    </style>
    """, unsafe_allow_html=True)
