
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
    background: linear-gradient(135deg,#4f46e5,#2563eb) !important;
    border: 1px solid #6475ff !important;
    box-shadow: 0 3px 12px rgba(0,0,0,.25) !important;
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

[data-testid="stMetric"] {
    background: linear-gradient(135deg, #172747, #19233d);
    border: 1px solid #30466b;
    border-radius: 13px;
    padding: 16px;
    min-height: 105px;
}

[data-testid="stMetricLabel"] {
    color: #b8c7e2 !important;
}

[data-testid="stMetricValue"] {
    color: white !important;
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
[data-testid="stMetric"] {
    padding: 8px 11px !important;
    min-height: 76px !important;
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

</style>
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

st.markdown(
    """
    <div style="display:flex;align-items:center;justify-content:space-between;gap:16px;
                margin:0 0 7px 0;padding:2px 0 7px 0;border-bottom:1px solid #263653;">
      <div style="display:flex;align-items:center;gap:11px;">
        <div style="width:38px;height:38px;min-width:38px;border-radius:11px;
                    display:flex;align-items:center;justify-content:center;
                    background:linear-gradient(135deg,#4f46e5,#2563eb);
                    box-shadow:0 4px 14px #2563eb44;font-size:21px;">⚡</div>
        <div>
          <div style="font-size:23px;font-weight:850;line-height:1.12;color:#f8fafc;">
            AI Analytics Platform
          </div>
          <div style="font-size:11px;color:#94a3b8;margin-top:3px;">
            MI + NMI Installation Intelligence
          </div>
        </div>
      </div>
      <div style="padding:6px 11px;border:1px solid #30466b;border-radius:9px;
                  background:#141d33;color:#a5b4fc;font-size:11px;font-weight:650;
                  white-space:nowrap;">
        LIVE ANALYTICS WORKSPACE
      </div>
    </div>
    <div style="font-size:17px;font-weight:750;color:#f8fafc;line-height:1.15;margin:5px 0 4px 0;">
      Installation Dashboard
    </div>
    <div style="font-size:11px;color:#94a3b8;margin-bottom:2px;">
      Latest installation performance overview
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
        utility = create_filter("Utility", "utility_filter", options["utility"])
        installation_type = create_filter("Installation Type", "type_filter", options["installation_type"])
        division = create_filter("Division", "division_filter", options["division_name"])
        vendor_type = create_filter("Vendor Type", "vendor_type_filter", options["vendor_type"])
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

c1, c2, c3, c4 = st.columns(4)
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
    st.caption("Ask questions about MI, NMI, divisions, vendors and field-worker productivity.")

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
    background: linear-gradient(135deg,#4f46e5,#2563eb) !important;
    border: 1px solid #6475ff !important;
    box-shadow: 0 3px 12px rgba(0,0,0,.25) !important;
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

[data-testid="stMetric"] {
    background: linear-gradient(135deg, #172747, #19233d);
    border: 1px solid #30466b;
    border-radius: 13px;
    padding: 16px;
    min-height: 105px;
}

[data-testid="stMetricLabel"] {
    color: #b8c7e2 !important;
}

[data-testid="stMetricValue"] {
    color: white !important;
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
[data-testid="stMetric"] {
    padding: 8px 11px !important;
    min-height: 76px !important;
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

</style>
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
    "vendor_type_filter"
]


def reset_all_filters():

    for key in FILTER_KEYS:
        st.session_state[key] = "All"

    st.session_state["from_date_filter"] = min_date
    st.session_state["to_date_filter"] = max_date


for key in FILTER_KEYS:

    if key not in st.session_state:
        st.session_state[key] = "All"


# Vendor Manager supports searchable multi-selection.
if "vendor_manager_multi" not in st.session_state:
    st.session_state["vendor_manager_multi"] = []

if "vendor_manager_select_all" not in st.session_state:
    st.session_state["vendor_manager_select_all"] = False


if "from_date_filter" not in st.session_state:
    st.session_state["from_date_filter"] = min_date

if "to_date_filter" not in st.session_state:
    st.session_state["to_date_filter"] = max_date


# ==========================================================
# 7. FILTER CONTROL HELPERS
# ==========================================================

source = None


def update_vendor_manager_select_all():
    """Select or clear every Vendor Manager option."""
    if st.session_state.get("vendor_manager_select_all", False):
        st.session_state["vendor_manager_multi"] = sorted({
            str(value).strip()
            for value in options["vendor_manager"]
            if value is not None and str(value).strip()
        })
    else:
        st.session_state["vendor_manager_multi"] = []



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
vendor_manager = (
    sorted({
        str(value).strip().casefold()
        for value in st.session_state["vendor_manager_multi"]
        if str(value).strip()
    }) or None
)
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

st.markdown(
    """
    <div style="display:flex;align-items:center;justify-content:space-between;gap:16px;
                margin:0 0 7px 0;padding:2px 0 7px 0;border-bottom:1px solid #263653;">
      <div style="display:flex;align-items:center;gap:11px;">
        <div style="width:38px;height:38px;min-width:38px;border-radius:11px;
                    display:flex;align-items:center;justify-content:center;
                    background:linear-gradient(135deg,#4f46e5,#2563eb);
                    box-shadow:0 4px 14px #2563eb44;font-size:21px;">⚡</div>
        <div>
          <div style="font-size:23px;font-weight:850;line-height:1.12;color:#f8fafc;">
            AI Analytics Platform
          </div>
          <div style="font-size:11px;color:#94a3b8;margin-top:3px;">
            MI + NMI Installation Intelligence
          </div>
        </div>
      </div>
      <div style="padding:6px 11px;border:1px solid #30466b;border-radius:9px;
                  background:#141d33;color:#a5b4fc;font-size:11px;font-weight:650;
                  white-space:nowrap;">
        LIVE ANALYTICS WORKSPACE
      </div>
    </div>
    <div style="font-size:17px;font-weight:750;color:#f8fafc;line-height:1.15;margin:5px 0 4px 0;">
      Installation Dashboard
    </div>
    <div style="font-size:11px;color:#94a3b8;margin-bottom:2px;">
      Latest installation performance overview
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
        utility = create_filter("Utility", "utility_filter", options["utility"])
        installation_type = create_filter("Installation Type", "type_filter", options["installation_type"])
        division = create_filter("Division", "division_filter", options["division_name"])
        vendor_type = create_filter("Vendor Type", "vendor_type_filter", options["vendor_type"])
        st.markdown("**Vendor Manager**")
        vendor_manager_options = sorted({
            str(value).strip()
            for value in options["vendor_manager"]
            if value is not None and str(value).strip()
        })

        st.checkbox(
            "Select all Vendor Managers",
            key="vendor_manager_select_all",
            on_change=update_vendor_manager_select_all
        )

        selected_vendor_managers = st.multiselect(
            "Search and select Vendor Manager",
            options=vendor_manager_options,
            key="vendor_manager_multi",
            placeholder="Type EDF to search, then select one or more",
            help="Type in this field to search. Use the checkbox above to select all."
        )
        # Pass only the exact selected Vendor Manager labels to the engine.
        # The engine must apply these values with Series.isin(), not str.contains().
        vendor_manager = (
            sorted({str(value).strip().casefold() for value in selected_vendor_managers})
            if selected_vendor_managers else None
        )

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
vendor_manager = st.session_state["vendor_manager_multi"] or None
start_date = st.session_state["from_date_filter"]
end_date = st.session_state["to_date_filter"]
if start_date > end_date:
    start_date, end_date = end_date, start_date

# vendor_manager is a list of exact selected names (e.g. ["edf", "ssi"]).
# dashboard_engine.py must filter with normalized .isin(vendor_manager),
# never .str.contains(), to avoid partial matches such as "EDF North".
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

c1, c2, c3, c4 = st.columns(4)
c1.metric("⚡ Total Installations", f"{int(kpis['total_records']):,}")
c2.metric("📊 MI Records", f"{int(kpis['mi_records']):,}")
c3.metric("🟠 NMI Records", f"{int(kpis['nmi_records']):,}")
c4.metric("🏢 Divisions", f"{total_divisions:,}")

# Latest date summary and monthly trend share one row.
left_top, right_top = st.columns([0.92, 2.08], gap="small")
with left_top:
    with st.container(border=True):
        latest_date_kpis = results["latest_date_kpis"]
        latest_row = latest_date_kpis.iloc[0] if not latest_date_kpis.empty else None
        latest_date_value = (
            pd.to_datetime(latest_row["latest_date"], errors="coerce")
            if latest_row is not None else pd.NaT
        )

        # pd.NaT is not None; validate the parsed timestamp before strftime.
        if pd.notna(latest_date_value):
            latest_date = latest_date_value.strftime("%d %b %Y")
            st.markdown(f"**Latest Installation Date**  \\n{latest_date}")
            m1, m2 = st.columns(2)

            mi_count = pd.to_numeric(latest_row["mi_records"], errors="coerce")
            nmi_count = pd.to_numeric(latest_row["nmi_records"], errors="coerce")
            m1.metric("MI", f"{int(0 if pd.isna(mi_count) else mi_count):,}")
            m2.metric("NMI", f"{int(0 if pd.isna(nmi_count) else nmi_count):,}")
        else:
            st.markdown("**Latest Installation Date**")
            st.info("No valid installation date is available for the selected filters.")

with right_top:
    with st.container(border=True):
        st.markdown("**Monthly Installation Trend**")
        if not monthly.empty:
            monthly_chart = monthly.copy()
            monthly_chart["month"] = pd.to_datetime(
                monthly_chart["month"], errors="coerce"
            )
            monthly_chart = monthly_chart.dropna(subset=["month"]).sort_values("month")

            if not monthly_chart.empty:
                monthly_chart["month_label"] = monthly_chart["month"].dt.strftime("%b %Y")
                fig_monthly = px.bar(
                    monthly_chart,
                    x="month_label",
                    y=["mi_records", "nmi_records"],
                    barmode="group",
                    text_auto=True,
                    color_discrete_map={
                        "mi_records": "#3b9cff",
                        "nmi_records": "#F97316"
                    },
                    labels={
                        "month_label": "Month",
                        "value": "Records",
                        "variable": "Type"
                    }
                )
                fig_monthly.update_traces(
                    texttemplate="%{y:,}",
                    textposition="inside",
                    insidetextanchor="middle",
                    textfont=dict(color="white", size=10),
                    cliponaxis=False
                )
                fig_monthly.update_layout(
                    template="plotly_dark",
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    height=195,
                    margin=dict(l=5, r=5, t=5, b=5),
                    xaxis_title="",
                    yaxis_title="Records",
                    legend_title_text=""
                )
                fig_monthly.update_xaxes(type="category", showgrid=False)
                st.plotly_chart(
                    fig_monthly,
                    use_container_width=True,
                    config={"displayModeBar": False}
                )
            else:
                st.info("No valid monthly installation dates are available.")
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
    st.caption("Ask questions about MI, NMI, divisions, vendors and field-worker productivity.")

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
