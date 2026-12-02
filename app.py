
import streamlit as st
import plotly.express as px
import textwrap
import pandas as pd
import os

from analytics.dashboard_engine import get_dashboard_data


# ==========================================================
# 1. PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="Oreo | AI Analytics Platform",
    page_icon="🍪",
    layout="wide",
    initial_sidebar_state="collapsed"
)



# ==========================================================
# 2. HTML RENDERING - IMPORTANT FIX
# ==========================================================

def html(content):
    """
    Render actual HTML directly.
    Do not use st.markdown for custom HTML.
    """

    st.html(textwrap.dedent(content).strip())


# ==========================================================
# 3. CUSTOM DARK THEME
# ==========================================================

html("""
<style>

.stApp {
    background: #0b1020;
    color: #f1f5f9;
}

/* OREO ASSISTANT SIDEBAR — translucent orange glass styling */
section[data-testid="stSidebar"] {
    background: rgba(249, 115, 22, 0.12) !important;
    border-right: 1px solid rgba(251, 146, 60, 0.30) !important;
    backdrop-filter: blur(14px) !important;
    -webkit-backdrop-filter: blur(14px) !important;
}

section[data-testid="stSidebar"] > div {
    background: rgba(249, 115, 22, 0.08) !important;
    backdrop-filter: blur(14px) !important;
    -webkit-backdrop-filter: blur(14px) !important;
}

/* Light orange tint for the chat form and suggestion container */
section[data-testid="stSidebar"] [data-testid="stForm"],
section[data-testid="stSidebar"] [data-testid="stExpander"] {
    background: rgba(249, 115, 22, 0.07) !important;
    border: 1px solid rgba(251, 146, 60, 0.26) !important;
    border-radius: 13px !important;
}

/* Sidebar text input */
section[data-testid="stSidebar"] textarea,
section[data-testid="stSidebar"] input {
    background: rgba(255, 255, 255, 0.07) !important;
    color: #fff7ed !important;
    border: 1px solid rgba(251, 146, 60, 0.38) !important;
    border-radius: 10px !important;
}

/* Orange Ask Oreo and suggested-question buttons */
section[data-testid="stSidebar"] .stButton button,
section[data-testid="stSidebar"] [data-testid="stFormSubmitButton"] button {
    background: rgba(234, 88, 12, 0.78) !important;
    color: #fff !important;
    border: 1px solid rgba(251, 146, 60, 0.62) !important;
    border-radius: 10px !important;
}

section[data-testid="stSidebar"] .stButton button:hover,
section[data-testid="stSidebar"] [data-testid="stFormSubmitButton"] button:hover {
    background: rgba(249, 115, 22, 0.94) !important;
    border-color: #fdba74 !important;
}

header[data-testid="stHeader"] {
    background: #0b1020;
}

/* LEFT EDGE: display OREO instead of the collapsed-sidebar chevrons.
   The native Streamlit control remains clickable. */
[data-testid="stSidebarCollapsedControl"],
[data-testid="collapsedControl"],
button[data-testid="stSidebarCollapsedControl"],
button[data-testid="collapsedControl"],
[data-testid="stHeader"] button[aria-label*="sidebar" i],
[data-testid="stHeader"] button[title*="sidebar" i] {
    width: 88px !important;
    min-width: 88px !important;
    height: 40px !important;
    padding: 0 !important;
    border-radius: 0 0 14px 0 !important;
    background: linear-gradient(135deg, #ffedd5 0%, #fdba74 55%, #fb923c 100%) !important;
    border: 1px solid #ffedd5 !important;
    box-shadow: 0 5px 18px rgba(249,115,22,.34), 0 2px 5px rgba(0,0,0,.18) !important;
    position: relative !important;
}
[data-testid="stSidebarCollapsedControl"] svg,
[data-testid="collapsedControl"] svg,
button[data-testid="stSidebarCollapsedControl"] svg,
button[data-testid="collapsedControl"] svg,
[data-testid="stHeader"] button[aria-label*="sidebar" i] svg,
[data-testid="stHeader"] button[title*="sidebar" i] svg {
    display: none !important;
}
[data-testid="stSidebarCollapsedControl"]::after,
[data-testid="collapsedControl"]::after,
button[data-testid="stSidebarCollapsedControl"]::after,
button[data-testid="collapsedControl"]::after,
[data-testid="stHeader"] button[aria-label*="sidebar" i]::after,
[data-testid="stHeader"] button[title*="sidebar" i]::after {
    content: "🍪 Oreo" !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    color: #fff !important;
    font-size: 14px !important;
    font-weight: 800 !important;
    white-space: nowrap !important;
}


.block-container {
    padding-top: 2rem;
    padding-bottom: 1rem;
    max-width: 100%;
}

/* Base KPI card styling: filled colors, rounded corners and soft shadows */
.st-key-kpi_cards [data-testid="stMetric"] {
    border-radius: 15px !important;
    padding: 13px 15px !important;
    min-height: 82px !important;
    border: 1px solid rgba(255, 255, 255, 0.20) !important;
    box-shadow:
        0 7px 18px rgba(0, 0, 0, 0.24),
        0 2px 5px rgba(0, 0, 0, 0.16),
        inset 0 1px 0 rgba(255, 255, 255, 0.13) !important;
    transition: transform 160ms ease, box-shadow 160ms ease !important;
}
.st-key-kpi_cards [data-testid="stMetric"]:hover {
    transform: translateY(-3px) !important;
    box-shadow:
        0 12px 24px rgba(0, 0, 0, 0.30),
        0 0 14px rgba(255, 255, 255, 0.08),
        inset 0 1px 0 rgba(255, 255, 255, 0.18) !important;
}

/* Four distinct KPI card fills */
.st-key-kpi_cards [data-testid="stHorizontalBlock"] > div:nth-child(1) [data-testid="stMetric"] {
    background: linear-gradient(135deg, #7c3aed 0%, #4c1d95 100%) !important;
}
.st-key-kpi_cards [data-testid="stHorizontalBlock"] > div:nth-child(2) [data-testid="stMetric"] {
    background: linear-gradient(135deg, #0284c7 0%, #075985 100%) !important;
}
.st-key-kpi_cards [data-testid="stHorizontalBlock"] > div:nth-child(3) [data-testid="stMetric"] {
    background: linear-gradient(135deg, #ea580c 0%, #9a3412 100%) !important;
}
.st-key-kpi_cards [data-testid="stHorizontalBlock"] > div:nth-child(4) [data-testid="stMetric"] {
    background: linear-gradient(135deg, #0f9f83 0%, #065f46 100%) !important;
}

[data-testid="stMetricLabel"] {
    color: rgba(255, 255, 255, 0.88) !important;
    font-weight: 600 !important;
}

[data-testid="stMetricValue"] {
    color: #ffffff !important;
    font-weight: 750 !important;
    text-shadow: 0 1px 8px rgba(0, 0, 0, 0.12);
}

[data-testid="stMetricDelta"] {
    color: #34d399 !important;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #141d33;
    border: 1px solid #293753;
    border-radius: 13px;
    padding: 12px;
}

[data-testid="stMain"] {
    background: #0b1020;
}

[data-testid="stSelectbox"] label,
[data-testid="stDateInput"] label {
    color: #cbd5e1 !important;
}

.stSelectbox div[data-baseweb="select"] > div,
.stDateInput input,
.stTextInput input {
    background: #18233c !important;
    color: white !important;
    border-color: #354767 !important;
}

.stButton button {
    background: #4f46e5;
    color: white;
    border: 1px solid #6366f1;
    border-radius: 9px;
    width: 100%;
    font-weight: 600;
}

.stButton button:hover {
    background: #6366f1;
    color: white;
}

h1, h2, h3, h4 {
    color: #f8fafc !important;
}

p, label {
    color: #cbd5e1;
}

[data-testid="stCaptionContainer"] {
    color: #94a3b8;
}

hr {
    border-color: #293753;
}

/* Compact single-screen dashboard */
.block-container {
    padding-top: 0.35rem !important;
    padding-bottom: 0.35rem !important;
    padding-left: clamp(0.55rem, 1.2vw, 1.1rem) !important;
    padding-right: clamp(0.55rem, 1.2vw, 1.1rem) !important;
}
.st-key-kpi_cards [data-testid="stMetric"] {
    padding: 7px 10px !important;
    min-height: 66px !important;
}
[data-testid="stMetricLabel"] { font-size: 0.72rem !important; }
[data-testid="stMetricValue"] { font-size: clamp(1.05rem, 1.35vw, 1.3rem) !important; }
div[data-testid="stVerticalBlockBorderWrapper"] { padding: 6px !important; }
[data-testid="stDataFrame"] { font-size: 0.78rem !important; }
.stPlotlyChart { margin-bottom: -22px; }
section[data-testid="stMain"] > div { max-width: 100% !important; }


/* Make the dashboard filter popover easy to find. */
[data-testid="stPopover"] > button,
[data-testid="stPopover"] button[kind="secondary"] {
    background: linear-gradient(135deg, #4f46e5, #2563eb) !important;
    color: #ffffff !important;
    border: 1px solid #6475ff !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    min-height: 40px !important;
}
/* Additional selector fallback for Streamlit's collapsed sidebar button. */
[data-testid="stHeader"] [data-testid="stSidebarCollapsedControl"] button svg,
[data-testid="stHeader"] [data-testid="collapsedControl"] button svg {
    display: none !important;
}
[data-testid="stHeader"] [data-testid="stSidebarCollapsedControl"] button::after,
[data-testid="stHeader"] [data-testid="collapsedControl"] button::after {
    content: "Oreo" !important;
    color: white !important;
    font-weight: 800 !important;
    font-size: 15px !important;
}






/* Filters button placed above the Divisions KPI. */
div[data-testid="stPopover"] > button {
    width: 100% !important;
    min-height: 40px !important;
    background: linear-gradient(135deg, #4f46e5, #2563eb) !important;
    color: #fff !important;
    border: 1px solid #6475ff !important;
    border-radius: 10px !important;
    font-weight: 750 !important;
    visibility: visible !important;
    opacity: 1 !important;
}


/* Dashboard Filters: light-grey gradient with a soft floating shadow */
div[data-testid="stPopover"] > button {
    background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 58%, #cbd5e1 100%) !important;
    color: #1e293b !important;
    border: 1px solid #cbd5e1 !important;
    border-radius: 11px !important;
    box-shadow: 0 5px 16px rgba(148, 163, 184, 0.25),
                0 2px 5px rgba(0, 0, 0, 0.20) !important;
    font-weight: 750 !important;
    transition: transform 160ms ease, box-shadow 160ms ease !important;
}
div[data-testid="stPopover"] > button:hover {
    background: linear-gradient(135deg, #ffffff 0%, #e2e8f0 58%, #cbd5e1 100%) !important;
    box-shadow: 0 8px 22px rgba(148, 163, 184, 0.34),
                0 3px 7px rgba(0, 0, 0, 0.22) !important;
    transform: translateY(-2px) !important;
}


/* FILTER POPOVER: glass panel with layered shadow */
div[data-testid="stPopoverBody"],
div[data-testid="stPopover"] [data-testid="stPopoverBody"] {
    background: rgba(20, 28, 48, 0.88) !important;
    border: 1px solid rgba(203, 213, 225, 0.22) !important;
    border-radius: 18px !important;
    box-shadow:
        0 18px 42px rgba(0, 0, 0, 0.42),
        0 4px 12px rgba(0, 0, 0, 0.25),
        inset 0 1px 0 rgba(255, 255, 255, 0.10) !important;
    backdrop-filter: blur(18px) saturate(145%) !important;
    -webkit-backdrop-filter: blur(18px) saturate(145%) !important;
    padding: 14px !important;
}

/* Each filter dropdown gets a distinct translucent accent colour.
   The controls remain native Streamlit selectboxes. */
div[data-testid="stPopoverBody"] [data-testid="stSelectbox"] {
    padding: 9px 10px 7px !important;
    margin: 7px 0 !important;
    border-radius: 13px !important;
    border: 1px solid rgba(255, 255, 255, 0.16) !important;
    box-shadow:
        0 6px 15px rgba(0, 0, 0, 0.20),
        inset 0 1px 0 rgba(255, 255, 255, 0.10) !important;
    backdrop-filter: blur(12px) !important;
    -webkit-backdrop-filter: blur(12px) !important;
}
div[data-testid="stPopoverBody"] [data-testid="stSelectbox"]:nth-of-type(1) {
    background: linear-gradient(120deg, rgba(59,130,246,.25), rgba(30,64,175,.17)) !important;
    border-left: 3px solid #60a5fa !important;
}
div[data-testid="stPopoverBody"] [data-testid="stSelectbox"]:nth-of-type(2) {
    background: linear-gradient(120deg, rgba(20,184,166,.24), rgba(13,148,136,.15)) !important;
    border-left: 3px solid #2dd4bf !important;
}
div[data-testid="stPopoverBody"] [data-testid="stSelectbox"]:nth-of-type(3) {
    background: linear-gradient(120deg, rgba(167,139,250,.25), rgba(109,40,217,.15)) !important;
    border-left: 3px solid #a78bfa !important;
}
div[data-testid="stPopoverBody"] [data-testid="stSelectbox"]:nth-of-type(4) {
    background: linear-gradient(120deg, rgba(251,146,60,.24), rgba(194,65,12,.15)) !important;
    border-left: 3px solid #fb923c !important;
}
div[data-testid="stPopoverBody"] [data-testid="stSelectbox"]:nth-of-type(5) {
    background: linear-gradient(120deg, rgba(236,72,153,.23), rgba(190,24,93,.15)) !important;
    border-left: 3px solid #f472b6 !important;
}

/* Dropdown fields and date controls: translucent dark glass */
div[data-testid="stPopoverBody"] [data-baseweb="select"] > div,
div[data-testid="stPopoverBody"] [data-testid="stDateInput"] input {
    background: rgba(255, 255, 255, 0.09) !important;
    color: #f8fafc !important;
    border: 1px solid rgba(203, 213, 225, 0.25) !important;
    border-radius: 9px !important;
    box-shadow: inset 0 1px 3px rgba(0, 0, 0, 0.16) !important;
}
div[data-testid="stPopoverBody"] label,
div[data-testid="stPopoverBody"] p,
div[data-testid="stPopoverBody"] [data-testid="stMarkdownContainer"] {
    color: #e2e8f0 !important;
}
div[data-testid="stPopoverBody"] [data-testid="stDateInput"] {
    background: linear-gradient(120deg, rgba(250,204,21,.12), rgba(234,179,8,.07)) !important;
    border: 1px solid rgba(250,204,21,.20) !important;
    border-radius: 12px !important;
    padding: 7px !important;
    box-shadow: 0 5px 13px rgba(0,0,0,.18) !important;
}

/* Reset button inside the glass panel */
div[data-testid="stPopoverBody"] .stButton button {
    background: linear-gradient(135deg, #e2e8f0, #94a3b8) !important;
    color: #172033 !important;
    border: 1px solid rgba(255,255,255,.45) !important;
    border-radius: 10px !important;
    box-shadow: 0 5px 13px rgba(0,0,0,.22) !important;
    font-weight: 700 !important;
}
div[data-testid="stPopoverBody"] .stButton button:hover {
    transform: translateY(-1px);
    box-shadow: 0 8px 17px rgba(0,0,0,.28) !important;
}


/* Sidebar width and collapse/reflow are left to Streamlit's native layout. */


/* Each dropdown card gets a distinct, clearly visible glass colour */
div[data-testid="stPopoverBody"] .st-key-filter_utility_card {
    background: linear-gradient(135deg, rgba(37, 99, 235, .42), rgba(30, 64, 175, .28)) !important;
    border: 1px solid rgba(96, 165, 250, .62) !important;
    border-left: 4px solid #60a5fa !important;
}
div[data-testid="stPopoverBody"] .st-key-filter_installation_type_card {
    background: linear-gradient(135deg, rgba(13, 148, 136, .42), rgba(15, 118, 110, .27)) !important;
    border: 1px solid rgba(45, 212, 191, .60) !important;
    border-left: 4px solid #2dd4bf !important;
}
div[data-testid="stPopoverBody"] .st-key-filter_division_card {
    background: linear-gradient(135deg, rgba(124, 58, 237, .43), rgba(91, 33, 182, .28)) !important;
    border: 1px solid rgba(167, 139, 250, .62) !important;
    border-left: 4px solid #a78bfa !important;
}
div[data-testid="stPopoverBody"] .st-key-filter_vendor_type_card {
    background: linear-gradient(135deg, rgba(234, 88, 12, .43), rgba(154, 52, 18, .28)) !important;
    border: 1px solid rgba(251, 146, 60, .62) !important;
    border-left: 4px solid #fb923c !important;
}
div[data-testid="stPopoverBody"] .st-key-filter_vendor_manager_card {
    background: linear-gradient(135deg, rgba(219, 39, 119, .42), rgba(157, 23, 77, .28)) !important;
    border: 1px solid rgba(244, 114, 182, .62) !important;
    border-left: 4px solid #f472b6 !important;
}

/* Shared glass-card surface */
div[data-testid="stPopoverBody"] .st-key-filter_utility_card,
div[data-testid="stPopoverBody"] .st-key-filter_installation_type_card,
div[data-testid="stPopoverBody"] .st-key-filter_division_card,
div[data-testid="stPopoverBody"] .st-key-filter_vendor_type_card,
div[data-testid="stPopoverBody"] .st-key-filter_vendor_manager_card {
    padding: 10px 12px 7px !important;
    margin: 8px 0 !important;
    border-radius: 14px !important;
    box-shadow:
        0 8px 18px rgba(0, 0, 0, .24),
        inset 0 1px 0 rgba(255, 255, 255, .16) !important;
    backdrop-filter: blur(16px) saturate(150%) !important;
    -webkit-backdrop-filter: blur(16px) saturate(150%) !important;
    transition: transform 160ms ease, box-shadow 160ms ease !important;
}
div[data-testid="stPopoverBody"] .st-key-filter_utility_card:hover,
div[data-testid="stPopoverBody"] .st-key-filter_installation_type_card:hover,
div[data-testid="stPopoverBody"] .st-key-filter_division_card:hover,
div[data-testid="stPopoverBody"] .st-key-filter_vendor_type_card:hover,
div[data-testid="stPopoverBody"] .st-key-filter_vendor_manager_card:hover {
    transform: translateY(-2px);
    box-shadow: 0 11px 23px rgba(0, 0, 0, .30),
                inset 0 1px 0 rgba(255, 255, 255, .20) !important;
}

/* Keep each dropdown itself readable while retaining its coloured glass card */
div[data-testid="stPopoverBody"] .st-key-filter_utility_card [data-baseweb="select"] > div,
div[data-testid="stPopoverBody"] .st-key-filter_installation_type_card [data-baseweb="select"] > div,
div[data-testid="stPopoverBody"] .st-key-filter_division_card [data-baseweb="select"] > div,
div[data-testid="stPopoverBody"] .st-key-filter_vendor_type_card [data-baseweb="select"] > div,
div[data-testid="stPopoverBody"] .st-key-filter_vendor_manager_card [data-baseweb="select"] > div {
    background: rgba(10, 18, 34, .48) !important;
    color: #ffffff !important;
    border: 1px solid rgba(255, 255, 255, .25) !important;
    border-radius: 10px !important;
    box-shadow: inset 0 1px 3px rgba(0, 0, 0, .22) !important;
}
div[data-testid="stPopoverBody"] .st-key-filter_utility_card label,
div[data-testid="stPopoverBody"] .st-key-filter_installation_type_card label,
div[data-testid="stPopoverBody"] .st-key-filter_division_card label,
div[data-testid="stPopoverBody"] .st-key-filter_vendor_type_card label,
div[data-testid="stPopoverBody"] .st-key-filter_vendor_manager_card label {
    color: #ffffff !important;
    font-weight: 650 !important;
}


/* Long AI answers should wrap cleanly inside a wider Oreo sidebar. */
section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"],
section[data-testid="stSidebar"] [data-testid="stText"],
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] li {
    overflow-wrap: anywhere !important;
    word-break: normal !important;
}
section[data-testid="stSidebar"] [data-testid="stDataFrame"] {
    width: 100% !important;
    max-width: 100% !important;
}

/* Prevent the filter popover from being cut off by the viewport. */
div[data-testid="stPopover"] { position: relative !important; z-index: 1000 !important; }
div[data-testid="stPopoverBody"] {
    width: min(360px, calc(100vw - 24px)) !important;
    max-width: calc(100vw - 24px) !important;
    max-height: 70vh !important;
    overflow-y: auto !important;
    overflow-x: hidden !important;
}
div[data-testid="stPopoverBody"] > div { min-width: 0 !important; }

/* Keep the sidebar content usable while its width is being adjusted. */
section[data-testid="stSidebar"] { min-width: 0; }
section[data-testid="stSidebar"] [data-testid="stVerticalBlock"] { min-width: 0; }


/* Responsive dashboard sizing when Oreo is expanded or viewport is narrow. */
@media (max-width: 1100px) {
    .st-key-kpi_cards [data-testid="stHorizontalBlock"] {
        gap: 0.45rem !important;
    }
    .st-key-kpi_cards [data-testid="stMetric"] {
        padding: 6px 7px !important;
        min-height: 60px !important;
    }
    .st-key-kpi_cards [data-testid="stMetricLabel"] {
        font-size: 0.66rem !important;
    }
    .st-key-kpi_cards [data-testid="stMetricValue"] {
        font-size: 1rem !important;
    }
}
@media (max-width: 760px) {
    .block-container {
        padding-left: 0.45rem !important;
        padding-right: 0.45rem !important;
    }
}
\n
/* Pin the dashboard filter control to the left and keep its width compact. */
div[data-testid="stPopover"] {
    width: 100% !important;
    max-width: 340px !important;
    margin-left: 0 !important;
}
div[data-testid="stPopover"] > button {
    width: 100% !important;
    min-width: 230px !important;
    max-width: 340px !important;
}
\n
/* Right-align the dashboard filter popover in the heading row. */
div[data-testid="stPopover"] {
    width: 100% !important;
    max-width: 340px !important;
    margin-left: auto !important;
    margin-right: 0 !important;
}
div[data-testid="stPopover"] > button {
    width: 100% !important;
    min-width: 210px !important;
    max-width: 340px !important;
}
\n</style>
""")


# ==========================================================
# 4. LOAD DATA
# ==========================================================

@st.cache_data(ttl=60, show_spinner=False)
def load_dashboard(filters):
    return get_dashboard_data(filters)


with st.spinner("Loading installation intelligence..."):

    initial_data = load_dashboard({})

options = initial_data["filter_options"]

min_date = options["date_range"]["start"]
max_date = options["date_range"]["end"]


# ==========================================================
# 5. SESSION STATE
# ==========================================================

FILTER_KEYS = [
    "source_filter",
    "utility_filter",
    "type_filter",
    "division_filter",
    "vendor_type_filter",
    "vendor_manager_filter"
]


def reset_all_filters():

    for key in FILTER_KEYS:
        st.session_state[key] = "All"

    st.session_state["from_date_filter"] = min_date
    st.session_state["to_date_filter"] = max_date


for key in FILTER_KEYS:

    if key not in st.session_state:
        st.session_state[key] = "All"


if "from_date_filter" not in st.session_state:
    st.session_state["from_date_filter"] = min_date

if "to_date_filter" not in st.session_state:
    st.session_state["to_date_filter"] = max_date


# ==========================================================
# 7. FILTER CONTROL HELPERS
# ==========================================================

source = None

def create_filter(label, key, values):
    clean_values = sorted({
        str(value).strip()
        for value in values
        if value is not None and str(value).strip()
    })
    selected = st.selectbox(label, options=["All"] + clean_values, key=key)
    return None if selected == "All" else selected


# Read saved filter values even while the popup is closed.
utility = None if st.session_state["utility_filter"] == "All" else st.session_state["utility_filter"]
installation_type = None if st.session_state["type_filter"] == "All" else st.session_state["type_filter"]
division = None if st.session_state["division_filter"] == "All" else st.session_state["division_filter"]
vendor_type = None if st.session_state["vendor_type_filter"] == "All" else st.session_state["vendor_type_filter"]
vendor_manager = None if st.session_state["vendor_manager_filter"] == "All" else st.session_state["vendor_manager_filter"]
start_date = st.session_state["from_date_filter"]
end_date = st.session_state["to_date_filter"]

if start_date > end_date:
    start_date, end_date = end_date, start_date

filters = {
    "source": source,
    "utility": utility,
    "installation_type": installation_type,
    "division_name": division,
    "vendor_type": vendor_type,
    "vendor_manager": vendor_manager,
    "start_date": start_date,
    "end_date": end_date
}


# ==========================================================
# 10. LOAD FILTERED DASHBOARD
# ==========================================================

with st.spinner("Analysing installation data..."):

    results = load_dashboard(filters)


kpis = results["kpis"].iloc[0]

daily = results["daily_trend"]

monthly = results["monthly_trend"]

division_data = results["division"]



# ==========================================================
# 11. COMPACT ONE-SCREEN DASHBOARD
# ==========================================================

total_divisions = division_data["division_name"].nunique() if not division_data.empty else 0

# Put the title in the wide left area and Dashboard Filters at the far right.
# Both controls share one row so the title uses the space previously occupied
# by the filter button.
_heading_col, _filter_col = st.columns([3.25, 1.15], gap="medium")

with _heading_col:
    st.markdown(
        """
        <div style="
            display:inline-block !important;
            width:fit-content !important;
            max-width:100% !important;
            box-sizing:border-box !important;
            background:linear-gradient(135deg,#d9f99d 0%,#bbf7d0 100%) !important;
            color:#12351f !important;
            padding:9px 18px !important;
            margin:2px 0 6px 0 !important;
            border:1px solid #bbf7d0 !important;
            border-radius:11px !important;
            font-size:24px !important;
            font-weight:850 !important;
            line-height:1.25 !important;
            visibility:visible !important;
            opacity:1 !important;
        ">
            AI Analytics Platform
        </div>
        <div style="font-size:11px;color:#94a3b8;margin:0 0 8px 1px;">
            Latest installation performance overview
        </div>
        """,
        unsafe_allow_html=True
    )

with _filter_col:
    with st.container():
        st.markdown(
            "<div style='height:5px'></div>",
            unsafe_allow_html=True
        )
        with st.popover("⚙ Dashboard Filters", use_container_width=True):
            st.markdown("### Dashboard Filters")
            with st.container(key="filter_utility_card"):
                utility = create_filter("Utility", "utility_filter", options["utility"])

            with st.container(key="filter_installation_type_card"):
                installation_type = create_filter("Installation Type", "type_filter", options["installation_type"])

            with st.container(key="filter_division_card"):
                division = create_filter("Division", "division_filter", options["division_name"])

            with st.container(key="filter_vendor_type_card"):
                vendor_type = create_filter("Vendor Type", "vendor_type_filter", options["vendor_type"])

            with st.container(key="filter_vendor_manager_card"):
                vendor_manager = create_filter("Vendor Manager", "vendor_manager_filter", options["vendor_manager"])
            st.markdown("**Installation Date**")
            start_date = st.date_input(
                "From", value=st.session_state["from_date_filter"],
                min_value=min_date, max_value=max_date, key="from_date_filter"
            )
            end_date = st.date_input(
                "To", value=st.session_state["to_date_filter"],
                min_value=min_date, max_value=max_date, key="to_date_filter"
            )
            if start_date > end_date:
                st.warning("From date is later than To date; dates have been reversed.")
                start_date, end_date = end_date, start_date
            st.button("↻ Reset All Filters", on_click=reset_all_filters, use_container_width=True)


# Apply the latest selections from the filter popup to the data query.
utility = None if st.session_state["utility_filter"] == "All" else st.session_state["utility_filter"]
installation_type = None if st.session_state["type_filter"] == "All" else st.session_state["type_filter"]
division = None if st.session_state["division_filter"] == "All" else st.session_state["division_filter"]
vendor_type = None if st.session_state["vendor_type_filter"] == "All" else st.session_state["vendor_type_filter"]
vendor_manager = None if st.session_state["vendor_manager_filter"] == "All" else st.session_state["vendor_manager_filter"]
start_date = st.session_state["from_date_filter"]
end_date = st.session_state["to_date_filter"]
if start_date > end_date:
    start_date, end_date = end_date, start_date

filters = {
    "source": source,
    "utility": utility,
    "installation_type": installation_type,
    "division_name": division,
    "vendor_type": vendor_type,
    "vendor_manager": vendor_manager,
    "start_date": start_date,
    "end_date": end_date
}

with st.container(key="kpi_cards"):
    c1, c2, c3, c4 = st.columns(4, gap="medium")
    c1.metric("⚡ Total Installations", f"{int(kpis['total_records']):,}")
    c2.metric("📊 MI Records", f"{int(kpis['mi_records']):,}")
    c3.metric("🟠 NMI Records", f"{int(kpis['nmi_records']):,}")
    c4.metric("🏢 Divisions", f"{total_divisions:,}")

# Latest date summary and monthly trend share one row.
left_top, right_top = st.columns([0.92, 2.08], gap="small")
with left_top:
    with st.container(border=True):
        latest_date_kpis = results["latest_date_kpis"]
        if not latest_date_kpis.empty and latest_date_kpis.iloc[0]["latest_date"] is not None:
            latest_row = latest_date_kpis.iloc[0]
            latest_date = pd.to_datetime(latest_row["latest_date"]).strftime("%d %b %Y")
            st.markdown(f"**Latest Installation Date**  \n{latest_date}")
            m1, m2 = st.columns(2)
            m1.metric("MI", f"{int(latest_row['mi_records']):,}")
            m2.metric("NMI", f"{int(latest_row['nmi_records']):,}")
        else:
            st.info("No installation records for selected filters.")

with right_top:
    with st.container(border=True):
        st.markdown("**Monthly Installation Trend**")
        if not monthly.empty:
            monthly_chart = monthly.sort_values("month").copy()
            monthly_chart["month_label"] = pd.to_datetime(monthly_chart["month"]).dt.strftime("%b %Y")
            fig_monthly = px.bar(
                monthly_chart, x="month_label", y=["mi_records", "nmi_records"],
                barmode="group", text_auto=True,
                color_discrete_map={"mi_records": "#3b9cff", "nmi_records": "#F97316"},
                labels={"month_label": "Month", "value": "Records", "variable": "Type"}
            )
            fig_monthly.update_traces(
                texttemplate="%{y:,}", textposition="inside",
                insidetextanchor="middle", textfont=dict(color="white", size=10),
                cliponaxis=False
            )
            fig_monthly.update_layout(
                template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)", height=165,
                margin=dict(l=5, r=5, t=5, b=5),
                xaxis_title="", yaxis_title="Records", legend_title_text=""
            )
            fig_monthly.update_xaxes(type="category", showgrid=False)
            st.plotly_chart(fig_monthly, use_container_width=True, config={"displayModeBar": False})
        else:
            st.info("No monthly data available.")

# Both operational tables are shown side-by-side.
left_table, right_table = st.columns([1.08, 1.0], gap="small")
with left_table:
    with st.container(border=True):
        st.markdown("**Utility-wise Division Performance**")
        if not division_data.empty:
            division_table = division_data[[
                "utility", "division_name", "mi_records", "nmi_records",
                "total_records", "manpower"
            ]].copy()
            division_table.columns = ["Utility", "Division", "MI", "NMI", "Total", "Manpower"]
            for col in ["MI", "NMI", "Total", "Manpower"]:
                division_table[col] = division_table[col].fillna(0).astype(int)
            st.dataframe(
                division_table, hide_index=True, use_container_width=True,
                height=175
            )
        else:
            st.info("Division performance data is unavailable.")

with right_table:
    with st.container(border=True):
        st.markdown("**Field Worker Productivity**")
        productivity_data = results["field_worker_productivity"]
        if not productivity_data.empty:
            productivity_table = productivity_data.rename(
                columns={"field_worker_id": "Field Worker ID"}
            ).copy()
            for col in ["MI", "NMI", "MI + NMI"]:
                productivity_table[col] = productivity_table[col].fillna(0).astype(int)
            st.dataframe(
                productivity_table, hide_index=True, use_container_width=True,
                height=175,
                column_config={
                    "Field Worker ID": st.column_config.TextColumn("Field Worker ID"),
                    "MI": st.column_config.NumberColumn("MI", format="%d"),
                    "NMI": st.column_config.NumberColumn("NMI", format="%d"),
                    "MI + NMI": st.column_config.NumberColumn("MI + NMI", format="%d")
                }
            )
            st.caption(f"{len(productivity_table):,} unique field workers • current filters applied")
        else:
            st.info("No field worker productivity data available.")


# ==========================================================
# 12. OREO AI ASSISTANT - SIDEBAR ONLY (NO SEPARATE PAGE)
# ==========================================================

try:
    from ai_assistant import ask_data_question
    gemini_ready = bool(os.getenv("GEMINI_API_KEY"))
    if not gemini_ready:
        try:
            gemini_ready = bool(st.secrets.get("GEMINI_API_KEY"))
        except Exception:
            gemini_ready = False
except Exception as import_error:
    ask_data_question = None
    gemini_ready = False
    st.sidebar.error(f"Oreo could not be loaded: {import_error}")

with st.sidebar:
    st.markdown(
        """
        <div style="display:flex;align-items:center;gap:12px;padding:8px 2px 14px 2px;">
          <div style="width:48px;height:48px;min-width:48px;border-radius:50%;
                      display:flex;align-items:center;justify-content:center;
                      background:linear-gradient(135deg,#fbbf24,#f97316);
                      border:2px solid #fff3c4;box-shadow:0 0 14px #f59e0b66;
                      font-size:27px;">🍪</div>
          <div>
            <div style="font-size:21px;font-weight:800;color:#f8fafc;">Oreo</div>
            <div style="font-size:11px;color:#94a3b8;">Your installation data assistant</div>
          </div>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.caption("Ask questions about MI, NMI, divisions, vendors and field-worker productivity.")
    st.caption("Need more room for a long report? Drag the orange handle on the right edge of Oreo.")

    if not gemini_ready:
        st.warning("Gemini API key not detected. Configure GEMINI_API_KEY to chat with Oreo.")

    with st.form("oreo_sidebar_chat", clear_on_submit=False):
        question = st.text_area(
            "Your question",
            key="oreo_question_input",
            placeholder="e.g. Which division has the highest installations?",
            height=110,
            label_visibility="collapsed"
        )
        ask_clicked = st.form_submit_button(
            "➤ Ask Oreo",
            use_container_width=True,
            disabled=(not gemini_ready or ask_data_question is None)
        )

    with st.expander("Try a suggested question"):
        suggested_questions = [
            "Which division has the highest number of installations?",
            "Show the top 10 field workers by total MI and NMI installations.",
            "Compare MI and NMI installation counts by utility.",
            "Which vendors have completed the most installations?",
            "Show monthly installation trends for the last 3 months."
        ]
        for index, suggested_question in enumerate(suggested_questions):
            if st.button(
                suggested_question,
                key=f"oreo_suggestion_{index}",
                use_container_width=True
            ):
                st.session_state["oreo_question_input"] = suggested_question
                st.rerun()

    if ask_clicked and question.strip():
        current_ai_filters = {
            "utility": utility,
            "installation_type": installation_type,
            "division_name": division,
            "vendor_type": vendor_type,
            "vendor_manager": vendor_manager,
            "start_date": start_date,
            "end_date": end_date
        }
        with st.spinner("Oreo is analysing your data..."):
            try:
                response = ask_data_question(question, filters=current_ai_filters)
                with st.container(border=True):
                    st.markdown("### Oreo's Answer")
                    st.markdown(response["answer"])

                if not response["data"].empty:
                    st.markdown("### Query Results")
                    st.dataframe(
                        response["data"],
                        hide_index=True,
                        use_container_width=True
                    )

                with st.expander("View generated SQL"):
                    st.code(response["sql"], language="sql")

            except Exception as exc:
                st.error(f"Oreo couldn't answer this question: {exc}")
                st.caption("Check your internet connection, Gemini API quota and data paths.")



st.html(r'''
<script>
(() => {
  const installOreoResizer = () => {
    const doc = window.parent.document;
    const sidebar = doc.querySelector('section[data-testid="stSidebar"]');
    if (!sidebar) return;

    let handle = sidebar.querySelector('#oreo-sidebar-drag-handle');
    if (!handle) {
      handle = doc.createElement('div');
      handle.id = 'oreo-sidebar-drag-handle';
      handle.title = 'Drag horizontally to expand or shrink Oreo';
      handle.innerHTML = '<span>⋮</span>';
      sidebar.appendChild(handle);
    }

    if (!doc.getElementById('oreo-sidebar-resize-style')) {
      const style = doc.createElement('style');
      style.id = 'oreo-sidebar-resize-style';
      style.textContent = `
        section[data-testid="stSidebar"] {
          position: relative !important;
          overflow: visible !important;
          flex-shrink: 0 !important;
        }
        #oreo-sidebar-drag-handle {
          position: absolute; top: 0; right: -6px; width: 13px; height: 100%;
          z-index: 999999; cursor: col-resize; display: flex;
          align-items: center; justify-content: center;
          background: transparent; touch-action: none;
        }
        #oreo-sidebar-drag-handle span {
          width: 7px; height: 72px; border-radius: 8px;
          display: flex; align-items: center; justify-content: center;
          color: transparent; background: transparent; font-size: 19px;
          font-weight: 900; transition: all .15s ease; pointer-events: none;
        }
        #oreo-sidebar-drag-handle:hover span,
        #oreo-sidebar-drag-handle.dragging span {
          color: #fff7ed; background: rgba(249,115,22,.98);
          box-shadow: 0 0 15px rgba(249,115,22,.5);
        }
        body.oreo-resizing, body.oreo-resizing * { cursor: col-resize !important; user-select: none !important; }
      `;
      doc.head.appendChild(style);
    }

    const isOpen = () => {
      const r = sidebar.getBoundingClientRect();
      return r.width > 100 && r.right > 0;
    };
    handle.style.display = isOpen() ? 'flex' : 'none';
    if (handle.dataset.bound === '1') return;
    handle.dataset.bound = '1';

    let dragging = false, startX = 0, startWidth = 0;
    const applyWidth = (width) => {
      const w = Math.max(280, Math.min(760, Math.min(width, window.parent.innerWidth - 320)));
      sidebar.style.setProperty('width', w + 'px', 'important');
      sidebar.style.setProperty('min-width', w + 'px', 'important');
      sidebar.style.setProperty('max-width', w + 'px', 'important');
      sidebar.style.setProperty('flex', '0 0 ' + w + 'px', 'important');
      const layoutParent = sidebar.parentElement;
      if (layoutParent) {
        layoutParent.style.setProperty('display', 'flex', 'important');
        layoutParent.style.setProperty('align-items', 'stretch', 'important');
      }
      const main = doc.querySelector('[data-testid="stMain"]');
      if (main) {
        main.style.setProperty('min-width', '0', 'important');
        main.style.setProperty('flex', '1 1 0%', 'important');
        main.style.setProperty('width', '0', 'important');
      }
      try { window.parent.localStorage.setItem('oreo_sidebar_width', String(w)); } catch (e) {}
    };

    handle.addEventListener('pointerdown', (event) => {
      if (!isOpen()) return;
      dragging = true;
      startX = event.clientX;
      startWidth = sidebar.getBoundingClientRect().width;
      handle.classList.add('dragging');
      doc.body.classList.add('oreo-resizing');
      handle.setPointerCapture(event.pointerId);
      event.preventDefault();
      event.stopPropagation();
    });
    handle.addEventListener('pointermove', (event) => {
      if (!dragging) return;
      applyWidth(startWidth + event.clientX - startX);
    });
    const stopDragging = () => {
      if (!dragging) return;
      dragging = false;
      handle.classList.remove('dragging');
      doc.body.classList.remove('oreo-resizing');
    };
    handle.addEventListener('pointerup', stopDragging);
    handle.addEventListener('pointercancel', stopDragging);

    try {
      const saved = Number(window.parent.localStorage.getItem('oreo_sidebar_width'));
      if (saved >= 280 && saved <= 760 && isOpen()) applyWidth(saved);
    } catch (e) {}

    const observer = new MutationObserver(() => {
      handle.style.display = isOpen() ? 'flex' : 'none';
    });
    observer.observe(sidebar, { attributes: true, attributeFilter: ['style', 'class'] });
  };

  installOreoResizer();
  const observer = new MutationObserver(() => installOreoResizer());
  observer.observe(window.parent.document.body, { childList: true, subtree: true });
  setTimeout(installOreoResizer, 400);
  setTimeout(installOreoResizer, 1200);
})();
</script>
''', unsafe_allow_javascript=True)


# ==========================================================
# 13. FOOTER
# ==========================================================

st.divider()

html("""
<div style="
    text-align:center;
    color:#64748b;
    font-size:11px;
    padding:12px;
">
    Oreo AI Analytics Platform |
    Python • DuckDB • Parquet • Streamlit
</div>
""")
