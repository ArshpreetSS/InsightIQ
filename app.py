"""InsightIQ — interactive Global Superstore sales dashboard."""

from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="InsightIQ | Business Intelligence",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded",
)

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "notebooks" / "Global_Superstore_Cleaned.csv"

st.markdown(
    """
    <style>
    /* InsightIQ / monochrome editorial interface */
    :root { color-scheme: dark; }
    .stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
        background: #000000 !important;
        color: #f4f4f4 !important;
    }
    [data-testid="stHeader"] { background: rgba(0,0,0,.92) !important; }
    [data-testid="stSidebar"], [data-testid="stSidebarContent"] {
        background: #090909 !important;
        border-right: 1px solid #292929;
    }
    .block-container { max-width: 1560px; padding-top: 2.5rem; padding-bottom: 2rem; }
    h1, h2, h3 { letter-spacing: -.065em !important; color: #fff !important; }
    h1 { font-size: clamp(2.7rem, 5vw, 5rem) !important; font-weight: 800 !important; line-height: 1.04 !important; }
    h3 {font-size: 1.32rem !important; font-weight: 700 !important;}
    [data-testid="stMetric"] {
        background: #090909;
        border: 1px solid #2c2c2c;
        border-radius: 0;
        padding: 24px 20px 26px;
        min-height: 134px;
    }
    [data-testid="stMetricLabel"] {
        color: #8e8e8e !important;
        letter-spacing: .13em;
        font-size: .69rem;
        text-transform: uppercase;
        font-weight: 700;
    }
    [data-testid="stMetricValue"] {
        color: #fff !important;
        font-size: clamp(1.45rem, 2.2vw, 2.2rem) !important;
        letter-spacing: -.07em;
        font-weight: 750;
    }
    [data-testid="stVerticalBlockBorderWrapper"] { border-color: #242424 !important; }
    [data-testid="stPlotlyChart"] { border: 1px solid #242424; background: #070707; }
    [data-testid="stWidgetLabel"] p {font-size: .77rem; color: #b3b3b3;}
    [data-baseweb="select"] > div {background: #101010 !important; border-color: #303030 !important;}
    [data-testid="stSidebar"] h3 {font-weight: 850; letter-spacing: -.045em !important;}
    [data-testid="stSidebar"] hr, hr {border-color: #252525 !important;}
    [data-testid="stSidebar"] a {color: #e2e2e2 !important; text-decoration-color: #555 !important;}
    [data-testid="stDownloadButton"] button {
        border: 1px solid #f0f0f0 !important; border-radius: 0 !important;
        color: #000 !important; background: #f2f2f2 !important; font-weight: 700;
    }
    [data-testid="stDataFrame"] {border: 1px solid #272727;}
    .brand-kicker {
        font-size: .72rem; font-weight: 800; color: #bcbcbc;
        letter-spacing: .19em; margin: 0 0 1.25rem;
        text-transform: uppercase;
    }
    .brand-kicker span { color:#fff; }
    .hero-subtitle {color: #989898; max-width: 740px; font-size: 1.05rem; line-height: 1.8;}
    .editorial-line {height: 1px; background: #303030; margin: 1rem 0 2rem;}
    .section-kicker {color:#888; font-size:.7rem; font-weight:700; letter-spacing:.18em;}
    .footer {color:#777; font-size:.74rem; letter-spacing:.10em; padding:1.6rem 0 0; border-top:1px solid #272727;}
    @media(max-width:700px) {
        .block-container{padding:1rem;}
        [data-testid="stMetric"]{min-height:112px; padding:14px;}
    }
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

st.sidebar.markdown("### INSIGHTIQ<span style=\"color:#777\">®</span>", unsafe_allow_html=True)
st.sidebar.caption("ANALYTICS SYSTEM  /  001")
st.sidebar.divider()

years = sorted(data["Year"].dropna().unique().tolist())
regions = sorted(data["Region"].dropna().astype(str).unique().tolist())
categories = sorted(data["Category"].dropna().astype(str).unique().tolist())

selected_years = st.sidebar.multiselect("01 / YEAR", years, default=years)
selected_regions = st.sidebar.multiselect("02 / REGION", regions, default=regions)
selected_categories = st.sidebar.multiselect("03 / CATEGORY", categories, default=categories)

filtered = data[
    data["Year"].isin(selected_years)
    & data["Region"].isin(selected_regions)
    & data["Category"].isin(selected_categories)
].copy()

st.sidebar.divider()
st.sidebar.caption("DATA / GLOBAL SUPERSTORE")
st.sidebar.caption("Historical data · 2011–2014")
st.sidebar.markdown("[Source dataset](https://www.kaggle.com/datasets/apoorvaappz/global-super-store-dataset)")
st.sidebar.markdown("[View GitHub project](https://github.com/ArshpreetSS/InsightIQ)")

st.markdown('<div class="brand-kicker">INSIGHTIQ <span>©</span> &nbsp; / &nbsp; GLOBAL RETAIL INTELLIGENCE &nbsp; / &nbsp; 2011—2014</div>', unsafe_allow_html=True)
st.title("Clarity in every number.")
st.markdown(
    '<div class="hero-subtitle">An analytical perspective on revenue, profitability, '
    'customers and regional performance. Explore the data. Find the signal.</div>',
    unsafe_allow_html=True,
)
st.markdown('<div class="editorial-line"></div>', unsafe_allow_html=True)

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
COLORS = ["#ffffff", "#b0b0b0", "#626262", "#a4a4a4", "#d4d4d4"]

def style_chart(fig, *, horizontal=False):
    fig.update_layout(
        template=PLOT_TEMPLATE,
        paper_bgcolor="#070707",
        plot_bgcolor="#070707",
        font=dict(color="#d4d4d4", family="Arial"),
        margin=dict(l=8, r=12, t=15, b=8),
        height=370,
        hovermode="closest" if horizontal else "x unified",
        showlegend=False,
    )
    fig.update_xaxes(showgrid=not horizontal, gridcolor="#252525", zeroline=False)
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
    st.subheader("Revenue trajectory")
    st.caption("01 / MONTHLY REVENUE · FILTER-AWARE")
    trend = px.line(monthly, x="Month", y="Sales", markers=True)
    trend.update_traces(
        line=dict(color="#ffffff", width=2.5),
        marker=dict(size=4, color="#ffffff"),
        hovertemplate="%{x|%b %Y}<br>Sales: %{y:,.2f}<extra></extra>",
    )
    st.plotly_chart(style_chart(trend), use_container_width=True)
with right:
    st.subheader("Product categories")
    st.caption("02 / PRODUCT MIX")
    cat_chart = px.bar(
        category, x="Category", y="Sales", color="Category",
        color_discrete_sequence=COLORS,
    )
    cat_chart.update_traces(hovertemplate="%{x}<br>Sales: %{y:,.2f}<extra></extra>")
    st.plotly_chart(style_chart(cat_chart), use_container_width=True)

left, right = st.columns([1.6, 1], gap="large")
with left:
    st.subheader("Geographic footprint")
    st.caption("03 / MARKET DISTRIBUTION")
    region_chart = px.bar(
        region, x="Sales", y="Region", orientation="h",
        color_discrete_sequence=["#d8d8d8"],
    )
    region_chart.update_layout(height=440)
    region_chart.update_traces(hovertemplate="%{y}<br>Sales: %{x:,.2f}<extra></extra>")
    st.plotly_chart(style_chart(region_chart, horizontal=True), use_container_width=True)
with right:
    st.subheader("Profit distribution")
    st.caption("04 / CATEGORY PROFIT")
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
st.subheader("Behind the numbers")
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
    '<div class="footer">INSIGHTIQ © 2026  /  READYNEST WINTER INTERNSHIP 2026–27  /  '
    'Built with Python, Pandas, Plotly & Streamlit</div>',
    unsafe_allow_html=True,
)
