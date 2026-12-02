import streamlit as st
import streamlit.components.v1 as components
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
    width: 100% !important;
}

/* DRAGGABLE SIDEBAR HANDLE (injected by the script near the bottom of this file) */
.oreo-resize-handle {
    position: absolute;
    top: 0;
    right: 0;
    width: 9px;
    height: 100%;
    cursor: col-resize;
    z-index: 999999;
    background: transparent;
    transition: background 150ms ease;
}
.oreo-resize-handle::after {
    content: "";
    position: absolute;
    top: 50%;
    right: 3px;
    width: 3px;
    height: 46px;
    margin-top: -23px;
    border-radius: 3px;
    background: rgba(253, 186, 116, 0.65);
}
.oreo-resize-handle:hover,
body.oreo-resizing .oreo-resize-handle {
    background: rgba(251, 146, 60, 0.35);
}
body.oreo-resizing {
    user-select: none !important;
    cursor: col-resize !important;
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

/* LEFT EDGE: display OREO (light orange) instead of the collapsed-sidebar chevrons.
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
    background: linear-gradient(135deg, #fed7aa, #fdba74) !important;
    border: 1px solid #fb923c !important;
    box-shadow: 0 3px 12px rgba(251, 146, 60, 0.35) !important;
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
    color: #7c2d12 !important;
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
    padding-top: 0.15rem !important;
    padding-bottom: 0.15rem !important;
    padding-left: 1.35rem !important;
    padding-right: 1.35rem !important;
}
.st-key-kpi_cards [data-testid="stMetric"] {
    padding: 10px 13px !important;
    min-height: 78px !important;
}
[data-testid="stMetricLabel"] { font-size: 0.78rem !important; }
[data-testid="stMetricValue"] { font-size: 1.45rem !important; }
div[data-testid="stVerticalBlockBorderWrapper"] { padding: 7px !important; }
[data-testid="stDataFrame"] { font-size: 0.78rem !important; }
.stPlotlyChart { margin-bottom: -18px; }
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
    color: #7c2d12 !important;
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

/* MAIN PAGE HEADING — light green fill with shadow effects */
.ai-heading-wrap {
    display: flex;
    justify-content: center;
    margin: 4px 0 10px 0;
}
.ai-heading {
    width: 100%;
    text-align: center;
    padding: 12px 20px;
    border-radius: 16px;
    background: linear-gradient(135deg, #d9f99d 0%, #86efac 100%);
    color: #14532d;
    font-size: 27px;
    font-weight: 850;
    letter-spacing: 0.4px;
    text-shadow: 0 2px 4px rgba(255, 255, 255, 0.55);
    border: 1px solid rgba(255, 255, 255, 0.55);
    box-shadow:
        0 12px 28px rgba(74, 222, 128, 0.35),
        0 6px 12px rgba(0, 0, 0, 0.35),
        inset 0 2px 0 rgba(255, 255, 255, 0.65),
        inset 0 -3px 6px rgba(22, 101, 52, 0.18);
}

</style>
""")


# ==========================================================
# 3b. DIFFERENT COLOUR FOR EACH FILTER DROPDOWN
# ==========================================================

# container key -> (fill colour, border colour)
FILTER_COLORS = {
    "flt_utility":        ("#7c3aed", "#c4b5fd"),   # purple
    "flt_type":           ("#0284c7", "#7dd3fc"),   # sky blue
    "flt_division":       ("#ea580c", "#fdba74"),   # orange
    "flt_vendor_type":    ("#059669", "#6ee7b7"),   # emerald
    "flt_vendor_manager": ("#db2777", "#f9a8d4"),   # pink
    "flt_from":           ("#ca8a04", "#fde047"),   # amber
    "flt_to":             ("#0d9488", "#5eead4"),   # teal
}

_filter_css = ""
for _k, (_fill, _border) in FILTER_COLORS.items():
    _filter_css += f"""
.st-key-{_k} label p {{
    color: {_border} !important;
    font-weight: 700 !important;
}}
.st-key-{_k} div[data-baseweb="select"] > div,
.st-key-{_k} div[data-baseweb="input"],
.st-key-{_k} div[data-baseweb="input"] > div,
.st-key-{_k} .stDateInput input {{
    background: {_fill} !important;
    border-color: {_border} !important;
    color: #ffffff !important;
    border-radius: 10px !important;
}}
.st-key-{_k} div[data-baseweb="select"] *,
.st-key-{_k} .stDateInput input {{
    color: #ffffff !important;
}}
.st-key-{_k} div[data-baseweb="select"] svg {{
    fill: #ffffff !important;
}}
"""

html(f"<style>{_filter_css}</style>")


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

def create_filter(label, key, values, color_key):
    clean_values = sorted({
        str(value).strip()
        for value in values
        if value is not None and str(value).strip()
    })
    # The keyed container gives each dropdown its own CSS class (st-key-<color_key>)
    with st.container(key=color_key):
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

# Single heading: "AI Analytics Platform" (light green fill + shadow)
st.markdown(
    """
    <div class="ai-heading-wrap">
      <div class="ai-heading">AI Analytics Platform</div>
    </div>
    """,
    unsafe_allow_html=True
)

total_divisions = division_data["division_name"].nunique() if not division_data.empty else 0

# Dashboard filters sit directly above the Divisions KPI (far-right column).
_filter_spacer1, _filter_spacer2, _filter_spacer3, _filter_col = st.columns(4)
with _filter_col:
    with st.popover("⚙ Dashboard Filters", use_container_width=True):
        st.markdown("### Dashboard Filters")
        utility = create_filter("Utility", "utility_filter", options["utility"], "flt_utility")
        installation_type = create_filter("Installation Type", "type_filter", options["installation_type"], "flt_type")
        division = create_filter("Division", "division_filter", options["division_name"], "flt_division")
        vendor_type = create_filter("Vendor Type", "vendor_type_filter", options["vendor_type"], "flt_vendor_type")
        vendor_manager = create_filter("Vendor Manager", "vendor_manager_filter", options["vendor_manager"], "flt_vendor_manager")
        st.markdown("**Installation Date**")
        with st.container(key="flt_from"):
            start_date = st.date_input(
                "From",
                min_value=min_date, max_value=max_date, key="from_date_filter"
            )
        with st.container(key="flt_to"):
            end_date = st.date_input(
                "To",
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
                plot_bgcolor="rgba(0,0,0,0)", height=195,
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
                height=205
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
                height=205,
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
    st.caption("Ask questions about MI, NMI, divisions, vendors and field-worker productivity. Drag the right edge of this panel to resize it.")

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


# ==========================================================
# 12b. DRAGGABLE / HORIZONTALLY RESIZABLE OREO SIDEBAR
# ==========================================================
# st.html() does not run <script>, so a zero-height component iframe injects the
# resize script into the parent Streamlit page (same origin). The script lives in
# the parent document, so it survives Streamlit reruns.

components.html(
    """
    <script>
    (function () {
        var P = window.parent;
        var D = P.document;
        if (D.getElementById("oreo-resize-script")) { return; }

        var code = `
        (function () {
            var MIN = 260, MAX = 900;
            var width = parseInt(sessionStorage.getItem("oreoSidebarWidth") || "0", 10) || null;
            var dragging = false;

            function sidebar() {
                return document.querySelector('section[data-testid="stSidebar"]');
            }

            function apply() {
                var el = sidebar();
                if (!el) { return; }
                var expanded = el.getAttribute("aria-expanded") !== "false";
                ["width", "min-width", "max-width"].forEach(function (p) {
                    if (expanded && width) {
                        el.style.setProperty(p, width + "px", "important");
                    } else {
                        el.style.removeProperty(p);
                    }
                });
                if (!el.querySelector(".oreo-resize-handle")) {
                    var h = document.createElement("div");
                    h.className = "oreo-resize-handle";
                    h.title = "Drag to resize Oreo";
                    h.addEventListener("mousedown", function (e) {
                        e.preventDefault();
                        dragging = true;
                        document.body.classList.add("oreo-resizing");
                    });
                    h.addEventListener("touchstart", function () {
                        dragging = true;
                        document.body.classList.add("oreo-resizing");
                    }, { passive: true });
                    el.appendChild(h);
                }
            }

            function move(x) {
                var el = sidebar();
                if (!dragging || !el) { return; }
                var left = el.getBoundingClientRect().left;
                width = Math.min(MAX, Math.max(MIN, Math.round(x - left)));
                apply();
            }

            function stop() {
                if (!dragging) { return; }
                dragging = false;
                document.body.classList.remove("oreo-resizing");
                if (width) { sessionStorage.setItem("oreoSidebarWidth", String(width)); }
            }

            document.addEventListener("mousemove", function (e) { move(e.clientX); });
            document.addEventListener("mouseup", stop);
            document.addEventListener("touchmove", function (e) {
                if (dragging && e.touches.length) { move(e.touches[0].clientX); }
            }, { passive: true });
            document.addEventListener("touchend", stop);

            apply();
            setInterval(apply, 400);
        })();
        `;

        var s = D.createElement("script");
        s.id = "oreo-resize-script";
        s.textContent = code;
        D.head.appendChild(s);
    })();
    </script>
    """,
    height=0
)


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
