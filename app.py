import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="Kenya Inflation Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CUSTOM CSS ---
st.markdown("""
<style>
    .main { background-color: #0d1117; }
    .block-container { padding-top: 1rem; }
    .metric-card {
        background: linear-gradient(135deg, #1a1f2e, #252b3b);
        border: 1px solid #30363d;
        border-radius: 12px;
        padding: 20px;
        text-align: center;
        margin-bottom: 10px;
    }
    .metric-title { color: #8b949e; font-size: 13px; text-transform: uppercase; letter-spacing: 1px; }
    .metric-value { color: #f0f6fc; font-size: 32px; font-weight: 700; }
    .metric-delta-up { color: #f85149; font-size: 13px; }
    .metric-delta-down { color: #3fb950; font-size: 13px; }
    h1, h2, h3 { color: #f0f6fc !important; }
    .stSelectbox label { color: #8b949e !important; }
    .sidebar .sidebar-content { background-color: #161b22; }
</style>
""", unsafe_allow_html=True)

# --- DATA: Kenya Monthly Inflation (KNBS) ---
data = {
    "Month": [
        "Jan 2022","Feb 2022","Mar 2022","Apr 2022","May 2022","Jun 2022",
        "Jul 2022","Aug 2022","Sep 2022","Oct 2022","Nov 2022","Dec 2022",
        "Jan 2023","Feb 2023","Mar 2023","Apr 2023","May 2023","Jun 2023",
        "Jul 2023","Aug 2023","Sep 2023","Oct 2023","Nov 2023","Dec 2023",
        "Jan 2024","Feb 2024","Mar 2024","Apr 2024","May 2024","Jun 2024",
        "Jul 2024","Aug 2024","Sep 2024","Oct 2024","Nov 2024","Dec 2024",
        "Jan 2025","Feb 2025","Mar 2025","Apr 2025"
    ],
    "Inflation_Rate": [
        5.4, 5.1, 5.6, 6.5, 7.1, 7.9,
        8.3, 8.5, 9.2, 9.6, 9.5, 9.1,
        9.0, 9.2, 9.2, 7.9, 8.0, 7.9,
        7.3, 6.7, 6.8, 6.8, 6.8, 6.6,
        5.7, 5.0, 5.7, 5.0, 5.1, 4.6,
        4.3, 4.4, 3.6, 2.7, 2.8, 3.0,
        3.3, 3.5, 4.2, 5.6
    ],
    "Food_Inflation": [
        7.0, 6.9, 7.5, 9.8, 12.4, 13.8,
        14.4, 14.8, 15.3, 15.8, 14.9, 13.8,
        13.2, 12.7, 12.0, 9.1, 9.0, 8.6,
        7.5, 6.4, 6.8, 6.7, 6.9, 6.7,
        6.0, 5.3, 5.8, 6.2, 6.2, 5.0,
        4.9, 5.3, 4.1, 2.5, 2.3, 2.7,
        3.1, 3.8, 7.3, 8.8
    ],
    "Transport_Inflation": [
        4.1, 3.8, 4.2, 5.3, 5.9, 6.1,
        7.2, 7.8, 9.1, 9.9, 10.1, 9.8,
        9.7, 10.1, 10.3, 8.6, 8.3, 8.1,
        7.8, 7.2, 6.9, 6.5, 6.4, 6.3,
        5.9, 5.4, 4.8, 4.5, 8.1, 5.5,
        5.1, 3.9, 4.0, 2.1, 2.0, 2.3,
        2.5, 2.8, 4.0, 10.0
    ],
    "Housing_Inflation": [
        3.2, 3.0, 3.4, 3.8, 4.1, 4.3,
        4.5, 4.6, 4.9, 5.1, 5.0, 4.9,
        4.8, 5.0, 5.1, 4.4, 4.3, 4.2,
        4.1, 3.9, 3.8, 3.7, 3.6, 3.5,
        3.3, 3.1, 2.9, 2.8, 4.4, 3.5,
        3.3, 4.2, 3.6, 2.5, 2.4, 2.6,
        2.8, 3.0, 2.0, 2.4
    ]
}

df = pd.DataFrame(data)
df["Date"] = pd.to_datetime(df["Month"], format="%b %Y")
df = df.sort_values("Date").reset_index(drop=True)

# CBK target band
CBK_LOWER = 2.5
CBK_UPPER = 7.5

# --- SIDEBAR ---
st.sidebar.image("https://upload.wikimedia.org/wikipedia/commons/thumb/4/49/Flag_of_Kenya.svg/320px-Flag_of_Kenya.svg.png", width=80)
st.sidebar.title("Kenya Inflation Dashboard")
st.sidebar.markdown("**Source:** KNBS | CBK")
st.sidebar.markdown("---")

year_filter = st.sidebar.multiselect(
    "Filter by Year",
    options=[2022, 2023, 2024, 2025],
    default=[2022, 2023, 2024, 2025]
)

category = st.sidebar.selectbox(
    "Inflation Category",
    options=["Headline", "Food", "Transport", "Housing"],
    index=0
)

st.sidebar.markdown("---")
st.sidebar.markdown("**CBK Target Band:** 2.5% - 7.5%")
st.sidebar.markdown("**Dashboard by:** OUK Module 6 Assignment")

# --- FILTER DATA ---
df_filtered = df[df["Date"].dt.year.isin(year_filter)]

cat_map = {
    "Headline": "Inflation_Rate",
    "Food": "Food_Inflation",
    "Transport": "Transport_Inflation",
    "Housing": "Housing_Inflation"
}
col_name = cat_map[category]

# --- TITLE ---
st.title("🇰🇪 Kenya Inflation Dashboard")
st.markdown("##### Consumer Price Index Analysis | 2022 - 2025 | Source: KNBS & CBK")
st.markdown("---")

# --- KPI METRICS ---
latest = df_filtered.iloc[-1]
prev = df_filtered.iloc[-2] if len(df_filtered) > 1 else df_filtered.iloc[-1]
current_rate = latest[col_name]
prev_rate = prev[col_name]
delta = round(current_rate - prev_rate, 1)
in_band = CBK_LOWER <= current_rate <= CBK_UPPER

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label=f"Current {category} Inflation",
        value=f"{current_rate}%",
        delta=f"{delta:+.1f}% from prev month"
    )
with col2:
    avg = round(df_filtered[col_name].mean(), 2)
    st.metric(label="Period Average", value=f"{avg}%")
with col3:
    peak = df_filtered[col_name].max()
    peak_month = df_filtered.loc[df_filtered[col_name].idxmax(), "Month"]
    st.metric(label="Peak Rate", value=f"{peak}%", delta=peak_month)
with col4:
    status = "Within CBK Band" if in_band else "Outside CBK Band"
    st.metric(label="CBK Band Status (2.5-7.5%)", value=status)

st.markdown("---")

# --- MAIN LINE CHART ---
fig_line = go.Figure()

fig_line.add_trace(go.Scatter(
    x=df_filtered["Month"],
    y=df_filtered[col_name],
    mode="lines+markers",
    name=f"{category} Inflation",
    line=dict(color="#58a6ff", width=3),
    marker=dict(size=6, color="#58a6ff"),
    fill="tozeroy",
    fillcolor="rgba(88,166,255,0.1)"
))

# CBK band
fig_line.add_hrect(y0=CBK_LOWER, y1=CBK_UPPER,
    fillcolor="rgba(63,185,80,0.08)",
    line_width=0,
    annotation_text="CBK Target Band",
    annotation_position="top left",
    annotation_font_color="#3fb950"
)
fig_line.add_hline(y=CBK_UPPER, line_dash="dash", line_color="#3fb950", line_width=1)
fig_line.add_hline(y=CBK_LOWER, line_dash="dash", line_color="#3fb950", line_width=1)

fig_line.update_layout(
    title=f"{category} Inflation Rate (%) - Kenya",
    plot_bgcolor="#0d1117",
    paper_bgcolor="#0d1117",
    font=dict(color="#8b949e"),
    xaxis=dict(showgrid=False, color="#8b949e"),
    yaxis=dict(showgrid=True, gridcolor="#21262d", color="#8b949e", ticksuffix="%"),
    hovermode="x unified",
    legend=dict(bgcolor="#161b22", bordercolor="#30363d"),
    height=400
)

st.plotly_chart(fig_line, use_container_width=True)

# --- CATEGORY COMPARISON ---
st.subheader("Inflation by Category")

fig_multi = go.Figure()

colors = {"Headline": "#58a6ff", "Food": "#f85149", "Transport": "#d29922", "Housing": "#3fb950"}

for cat, col in cat_map.items():
    fig_multi.add_trace(go.Scatter(
        x=df_filtered["Month"],
        y=df_filtered[col],
        mode="lines",
        name=cat,
        line=dict(color=colors[cat], width=2)
    ))

fig_multi.update_layout(
    plot_bgcolor="#0d1117",
    paper_bgcolor="#0d1117",
    font=dict(color="#8b949e"),
    xaxis=dict(showgrid=False, color="#8b949e"),
    yaxis=dict(showgrid=True, gridcolor="#21262d", color="#8b949e", ticksuffix="%"),
    hovermode="x unified",
    legend=dict(bgcolor="#161b22", bordercolor="#30363d"),
    height=380
)

st.plotly_chart(fig_multi, use_container_width=True)

# --- BAR + TABLE ROW ---
col_left, col_right = st.columns([1, 1])

with col_left:
    st.subheader("Annual Average Inflation")
    annual = df.groupby(df["Date"].dt.year)[col_name].mean().reset_index()
    annual.columns = ["Year", "Avg Inflation"]
    annual["Avg Inflation"] = annual["Avg Inflation"].round(2)

    fig_bar = px.bar(
        annual, x="Year", y="Avg Inflation",
        color="Avg Inflation",
        color_continuous_scale=["#3fb950", "#d29922", "#f85149"],
        text="Avg Inflation",
        labels={"Avg Inflation": "Avg Rate (%)"}
    )
    fig_bar.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
    fig_bar.update_layout(
        plot_bgcolor="#0d1117",
        paper_bgcolor="#0d1117",
        font=dict(color="#8b949e"),
        xaxis=dict(showgrid=False, color="#8b949e"),
        yaxis=dict(showgrid=True, gridcolor="#21262d", color="#8b949e", ticksuffix="%"),
        coloraxis_showscale=False,
        height=350
    )
    st.plotly_chart(fig_bar, use_container_width=True)

with col_right:
    st.subheader("Recent Monthly Data")
    display_df = df_filtered[["Month", "Inflation_Rate", "Food_Inflation", "Transport_Inflation", "Housing_Inflation"]].tail(12).copy()
    display_df.columns = ["Month", "Headline %", "Food %", "Transport %", "Housing %"]
    display_df = display_df.sort_values("Month", ascending=False).reset_index(drop=True)
    st.dataframe(display_df, use_container_width=True, height=350)

st.markdown("---")
st.caption("Data: Kenya National Bureau of Statistics (KNBS) | Central Bank of Kenya (CBK) | Dashboard built with Streamlit & Plotly")
