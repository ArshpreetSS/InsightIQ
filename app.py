"""InsightIQ — interactive Global Superstore sales dashboard."""

from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="InsightIQ | Business Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "notebooks" / "Global_Superstore_Cleaned.csv"

st.markdown(
    """
    <style>
    .stApp {background: #080c14; color: #edf4f8;}
    [data-testid="stSidebar"] {background: #101824;}
    h1, h2, h3 {letter-spacing: -0.045em;}
    h1 {font-size: 3.1rem !important; font-weight: 800;}
    [data-testid="stMetric"] {
      background: #121d2b;
      border: 1px solid #27394b;
      border-radius: 12px;
      padding: 16px 18px;
    }
    [data-testid="stMetricLabel"] {color: #9eafc1;}
    [data-testid="stMetricValue"] {color: #eaf9f7; font-weight: 760;}
    div[data-testid="stPlotlyChart"] {border-radius: 12px;}
    .subtle {color: #9aacba; font-size: .95rem;}
    .eyebrow {color: #36d6bd; letter-spacing: .22em;
      font-size: .78rem; font-weight: 700; margin-bottom: .3rem;}
    .footer {color: #8597a9; font-size: .84rem; padding: 1.25rem 0;}
    </style>
    """,
    unsafe_allow_html=True,
)

@st.cache_data(show_spinner="Loading sales analytics…")
def load_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path, low_memory=False)
    required = {
        "Order Date", "Order ID", "Customer ID", "Category",
        "Region", "Sales", "Profit", "Quantity",
    }
    missing = sorted(required.difference(df.columns))
    if missing:
        raise ValueError(f"Missing required dataset columns: {', '.join(missing)}")

    df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
    df = df.dropna(subset=["Order Date"]).copy()
    for col in ("Sales", "Profit", "Quantity"):
        df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)
    df["Year"] = df["Order Date"].dt.year
    df["Month"] = df["Order Date"].dt.to_period("M").dt.to_timestamp()
    return df

if not DATA_FILE.is_file():
    st.error("Sales dataset not found at notebooks/Global_Superstore_Cleaned.csv.")
    st.info("Clone the full repository, including its cleaned dataset, before running the app.")
    st.stop()

try:
    data = load_data(str(DATA_FILE))
except (OSError, ValueError, pd.errors.ParserError) as exc:
    st.error(f"Unable to load the dataset: {exc}")
    st.stop()

st.sidebar.markdown("### ◈ INSIGHTIQ")
st.sidebar.caption("BUSINESS INTELLIGENCE / 2011—2014")
st.sidebar.divider()

years = sorted(data["Year"].dropna().unique().tolist())
regions = sorted(data["Region"].dropna().astype(str).unique().tolist())
categories = sorted(data["Category"].dropna().astype(str).unique().tolist())

selected_years = st.sidebar.multiselect("Year", years, default=years)
selected_regions = st.sidebar.multiselect("Region", regions, default=regions)
selected_categories = st.sidebar.multiselect("Category", categories, default=categories)

filtered = data[
    data["Year"].isin(selected_years)
    & data["Region"].isin(selected_regions)
    & data["Category"].isin(selected_categories)
].copy()

st.sidebar.divider()
st.sidebar.caption("Source: Global Superstore · Kaggle")
st.sidebar.caption("Historical data · 2011–2014")
st.sidebar.markdown("[Source dataset](https://www.kaggle.com/datasets/apoorvaappz/global-super-store-dataset)")
st.sidebar.markdown("[View GitHub project](https://github.com/ArshpreetSS/InsightIQ)")

st.markdown('<div class="eyebrow">RETAIL ANALYTICS / INSIGHTIQ</div>', unsafe_allow_html=True)
st.title("Sales intelligence, simplified.")
st.markdown(
    '<div class="subtle">A decision-focused view of revenue, profitability, customers, '
    'and geographical performance.</div>',
    unsafe_allow_html=True,
)
st.write("")

if filtered.empty:
    st.warning("No data matches the selected filters. Change your selection in the sidebar.")
    st.stop()

total_sales = filtered["Sales"].sum()
total_profit = filtered["Profit"].sum()
total_orders = filtered["Order ID"].nunique()
total_customers = filtered["Customer ID"].nunique()
average_order_value = total_sales / total_orders if total_orders else 0.0
profit_margin = 100 * total_profit / total_sales if total_sales else 0.0

kpis = st.columns(5)
with kpis[0]:
    st.metric("TOTAL SALES", f"{total_sales:,.2f}")
with kpis[1]:
    st.metric("TOTAL PROFIT", f"{total_profit:,.2f}")
with kpis[2]:
    st.metric("TOTAL ORDERS", f"{total_orders:,}")
with kpis[3]:
    st.metric("CUSTOMERS", f"{total_customers:,}")
with kpis[4]:
    st.metric("AVG. ORDER VALUE", f"{average_order_value:,.2f}")

st.caption(
    f"{len(filtered):,} order-line records  ·  "
    f"{profit_margin:.1f}% profit margin  ·  "
    "Monetary values shown in dataset units (currency not verified)"
)
st.divider()

PLOT_TEMPLATE = "plotly_dark"
COLORS = ["#31cbb6", "#8aa5ef", "#efba79", "#9edbd5", "#c2a4e8"]

def style_chart(fig, *, horizontal=False):
    fig.update_layout(
        template=PLOT_TEMPLATE,
        paper_bgcolor="#080c14",
        plot_bgcolor="#0d1521",
        font=dict(color="#d7e4ed", family="Arial"),
        margin=dict(l=8, r=12, t=15, b=8),
        height=370,
        hovermode="closest" if horizontal else "x unified",
        showlegend=False,
    )
    fig.update_xaxes(showgrid=not horizontal, gridcolor="#253349", zeroline=False)
    fig.update_yaxes(showgrid=horizontal, gridcolor="#253349", zeroline=False)
    return fig

monthly = (
    filtered.groupby("Month", as_index=False)["Sales"]
    .sum()
    .sort_values("Month")
)
category = (
    filtered.groupby("Category", as_index=False)["Sales"]
    .sum()
    .sort_values("Sales", ascending=False)
)
region = (
    filtered.groupby("Region", as_index=False)["Sales"]
    .sum()
    .sort_values("Sales", ascending=True)
)

left, right = st.columns([1.6, 1], gap="large")
with left:
    st.subheader("Sales over time")
    st.caption("Monthly revenue trend · reflects active filters")
    trend = px.line(monthly, x="Month", y="Sales", markers=True)
    trend.update_traces(
        line=dict(color="#31cbb6", width=3),
        marker=dict(size=5, color="#65e4d2"),
        hovertemplate="%{x|%b %Y}<br>Sales: %{y:,.2f}<extra></extra>",
    )
    st.plotly_chart(style_chart(trend), use_container_width=True)
with right:
    st.subheader("Category performance")
    st.caption("Sales by product category")
    cat_chart = px.bar(
        category, x="Category", y="Sales", color="Category",
        color_discrete_sequence=COLORS,
    )
    cat_chart.update_traces(hovertemplate="%{x}<br>Sales: %{y:,.2f}<extra></extra>")
    st.plotly_chart(style_chart(cat_chart), use_container_width=True)

left, right = st.columns([1.6, 1], gap="large")
with left:
    st.subheader("Regional performance")
    st.caption("Sales contribution across available regions")
    region_chart = px.bar(
        region, x="Sales", y="Region", orientation="h",
        color_discrete_sequence=["#31cbb6"],
    )
    region_chart.update_layout(height=440)
    region_chart.update_traces(hovertemplate="%{y}<br>Sales: %{x:,.2f}<extra></extra>")
    st.plotly_chart(style_chart(region_chart, horizontal=True), use_container_width=True)
with right:
    st.subheader("Profitability")
    st.caption("Sales versus profit by category")
    profitability = (
        filtered.groupby("Category", as_index=False)[["Sales", "Profit"]].sum()
    )
    profit_chart = px.bar(
        profitability, x="Category", y="Profit",
        color="Category", color_discrete_sequence=COLORS,
    )
    profit_chart.update_traces(hovertemplate="%{x}<br>Profit: %{y:,.2f}<extra></extra>")
    st.plotly_chart(style_chart(profit_chart), use_container_width=True)
    st.caption("Loss-making transactions are intentionally retained.")

st.divider()
st.subheader("Explore the underlying data")
with st.expander("Preview filtered transactions"):
    display_cols = [
        col for col in [
            "Order Date", "Order ID", "Customer ID", "Region", "Category",
            "Sub-Category", "Sales", "Profit", "Quantity",
        ] if col in filtered.columns
    ]
    st.dataframe(
        filtered[display_cols].head(300),
        use_container_width=True,
        hide_index=True,
    )

csv_export = filtered.to_csv(index=False).encode("utf-8")
st.download_button(
    "Download filtered records (CSV)",
    data=csv_export,
    file_name="InsightIQ_Filtered_Transactions.csv",
    mime="text/csv",
)

st.markdown(
    '<div class="footer">INSIGHTIQ  /  ReadyNest Winter Internship 2026–27  /  '
    'Built with Python, Pandas, Plotly & Streamlit</div>',
    unsafe_allow_html=True,
)
