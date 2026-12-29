"""InsightIQ — Global Superstore dashboard inspired by the Power BI reference."""

from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(
    page_title="InsightIQ | Sales Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

TEAL = "#1FB59E"
INK = "#303C54"
MUTED = "#7E8898"
PAPER = "#F6F6F6"
BASE = Path(__file__).resolve().parent
DATA = BASE / "notebooks" / "Global_Superstore_Cleaned.csv"

st.markdown(
    """
<style>
  .stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
    background: #F6F6F6 !important;
    color: #303C54 !important;
  }
  [data-testid="stHeader"] {background: transparent !important;}
  .block-container {
    max-width: 1440px;
    padding-top: 1.25rem;
    padding-bottom: 2rem;
  }
  h1, h2, h3, p, label {color: #303C54;}
  h1 {font-size: clamp(2.4rem,3.1vw,3.3rem) !important; font-weight: 820 !important;
      letter-spacing: -.045em !important; line-height: 1.1 !important;}
  h3 {font-size: 1.5rem !important; font-weight: 750 !important;}
  [data-testid="stWidgetLabel"] p {font-weight: 700; color:#303C54 !important; font-size:.96rem;}
  [data-baseweb="select"] > div {
    background: #FFFFFF !important; border: 1px solid #D9DFE3 !important;
    border-radius: 3px !important; color: #19A994 !important;
    min-height: 36px !important;
  }
  [data-baseweb="select"] svg {fill:#1FB59E !important;}
  [data-baseweb="select"] span {color:#1AA994 !important;}
  [data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #E5E7E8;
    border-radius: 4px;
    min-height: 88px;
    padding: 13px 12px 15px;
    box-shadow: 0px 1px 2px rgba(0,0,0,.025);
  }
  [data-testid="stMetricLabel"] p {
    font-size: .73rem !important; font-weight: 400 !important;
    color: #606977 !important; letter-spacing: 0 !important;
  }
  [data-testid="stMetricValue"] {
    font-size: clamp(1.15rem,1.7vw,1.6rem) !important;
    font-weight: 750 !important; color:#1FB59E !important;
    letter-spacing: -.035em;
  }
  [data-testid="stPlotlyChart"] {
    background:#FFFFFF !important; border:1px solid #EAECED;
    border-radius:4px; padding: 1px;
  }
  .app-subtitle {font-size: .95rem; font-style:italic; color:#4C566B; margin-top:-.65rem;}
  .viz-heading {color:#303C54; font-size:1.05rem; font-weight:750;
                padding-top: .25rem; margin-bottom:.45rem;}
  .viz-heading-large {font-size:1.55rem; font-weight:800; margin-bottom:.35rem;}
  .section-note {font-size: .78rem; color:#8A94A0;}
  .footnote {font-size:.73rem; color:#84909C; padding-top:1rem;}
  div[data-testid="stButton"] button, [data-testid="stDownloadButton"] button {
    background:#1FB59E !important; color:#fff !important; border:0; border-radius:4px;
  }
  @media(max-width: 900px) {.block-container{padding:.9rem;}}
</style>
    """,
    unsafe_allow_html=True,
)

@st.cache_data(show_spinner="Loading sales data…")
def load_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path, low_memory=False)
    required = {"Order Date", "Order ID", "Customer ID", "Category", "Region", "Sales", "Profit"}
    missing = sorted(required - set(df.columns))
    if missing:
        raise ValueError("Missing required fields: " + ", ".join(missing))
    df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
    df = df.dropna(subset=["Order Date"]).copy()
    for col in ["Sales", "Profit"]:
        df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)
    df["Year"] = df["Order Date"].dt.year
    df["Month"] = df["Order Date"].dt.to_period("M").dt.to_timestamp()
    return df

if not DATA.exists():
    st.error("Cleaned dataset not found: notebooks/Global_Superstore_Cleaned.csv")
    st.stop()
try:
    data = load_data(str(DATA))
except (OSError, ValueError, pd.errors.ParserError) as exc:
    st.error(f"Unable to load data: {exc}")
    st.stop()

st.title("INSIGHTIQ")
st.markdown('<div class="app-subtitle">Business Intelligence &amp; Sales Analytics Platform</div>', unsafe_allow_html=True)

a, b, c = st.columns(3, gap="medium")
with a:
    category_filter = st.selectbox(
        "Category", ["All"] + sorted(data["Category"].dropna().unique().tolist())
    )
with b:
    region_filter = st.selectbox(
        "Region", ["All"] + sorted(data["Region"].dropna().unique().tolist())
    )
with c:
    year_filter = st.selectbox(
        "Year", ["All"] + sorted(data["Year"].dropna().unique().tolist())
    )

filtered = data.copy()
if category_filter != "All":
    filtered = filtered[filtered["Category"] == category_filter]
if region_filter != "All":
    filtered = filtered[filtered["Region"] == region_filter]
forecast_history = filtered
if year_filter != "All":
    filtered = filtered[filtered["Year"] == year_filter]

if filtered.empty:
    st.warning("No sales transactions match the selected filters.")
    st.stop()

def short_num(value: float) -> str:
    if abs(value) >= 1_000_000:
        return f"{value / 1_000_000:.2f}M"
    if abs(value) >= 10_000:
        return f"{value / 1_000:.0f}K"
    return f"{value:,.2f}"

def chart_style(fig: go.Figure, height: int, left: int = 35) -> go.Figure:
    fig.update_layout(
        height=height,
        margin=dict(t=14, b=20, l=left, r=16),
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(color=MUTED, family="Arial", size=11),
        showlegend=False,
        hoverlabel=dict(bgcolor="#FFFFFF", font_color=INK),
    )
    fig.update_xaxes(showline=False, zeroline=False, showgrid=False, ticks="")
    fig.update_yaxes(showline=False, zeroline=False, showgrid=True,
                     gridcolor="#F1F2F3", ticks="")
    return fig

def project_sales(history):
    projection = history.iloc[-12:-6].copy()
    if len(history) >= 24 and history.iloc[-24:-12].sum() > 0:
        projection *= history.iloc[-12:].sum() / history.iloc[-24:-12].sum()
    projection.index = pd.date_range(history.index[-1] + pd.offsets.MonthBegin(), periods=6, freq="MS")
    return projection


main, side = st.columns([2.35, 1], gap="medium")

with main:
    kpis = st.columns(5, gap="small")
    values = [
        ("Total Sales", short_num(filtered["Sales"].sum())),
        ("Total Profit", short_num(filtered["Profit"].sum())),
        ("Total Customers", f'{filtered["Customer ID"].nunique():,}'),
        ("Total Orders", short_num(filtered["Order ID"].nunique())),
        ("Average Order Value", f'{filtered["Sales"].sum() / filtered["Order ID"].nunique():,.2f}'),
    ]
    for col, (label, value) in zip(kpis, values):
        with col:
            st.metric(label, value)

    st.markdown('<div class="viz-heading viz-heading-large">Monthly Sales Trend</div>', unsafe_allow_html=True)
    monthly = filtered.groupby("Month")["Sales"].sum().sort_index()
    trend = go.Figure()
    trend.add_trace(go.Scatter(
        x=monthly.index, y=monthly.values,
        mode="lines", line=dict(color=TEAL, width=2.4, shape="spline", smoothing=.45),
        name="Sales", hovertemplate="%{x|%b %Y}<br>Sales: %{y:,.2f}<extra></extra>",
    ))
    trend.update_xaxes(tickformat="%b %Y", nticks=9)
    trend.update_yaxes(tickformat="~s")
    chart_style(trend, 500, 52)
    if st.checkbox("Show six-month sales forecast", value=True):
        cutoff = data["Month"].max() if year_filter == "All" else data.loc[data["Year"] == year_filter, "Month"].max()
        months = pd.date_range(data["Month"].min(), cutoff, freq="MS")
        history = forecast_history.groupby("Month")["Sales"].sum().reindex(months, fill_value=0)
        if len(history) >= 12:
            projection = project_sales(history)
            blocks = [project_sales(history.iloc[:end]) for end in range(24, len(history) - 5, 6)]
            if blocks:
                previous = pd.concat(blocks)
                visible = previous[previous.index.year == year_filter] if year_filter != "All" else previous
                trend.add_scatter(x=visible.index, y=visible.values, name="Historical forecast",
                                  mode="lines", line=dict(color="#92649D", dash="dot"))
                actual = history.loc[previous.index]
                errors = (previous - actual).abs()
                if actual.sum() > 0:
                    st.caption(f"Six-month backtests covered {len(actual)} months. "
                               f"Total absolute error was {errors.sum() / actual.sum():.1%} of observed sales.")
                if len(errors) >= 12:
                    width = errors.quantile(.9)
                    trend.add_scatter(x=projection.index, y=(projection - width).clip(lower=0),
                                      mode="lines", line_width=0, showlegend=False, hoverinfo="skip")
                    trend.add_scatter(x=projection.index, y=projection + width, mode="lines", line_width=0,
                                      fill="tonexty", fillcolor="rgba(60,92,148,.16)",
                                      name="Historical error range", hoverinfo="skip")
            trend.add_vline(x=cutoff, line_width=1, line_dash="dot", line_color=MUTED)
            trend.add_scatter(x=projection.index, y=projection.values, name="Forecast",
                              mode="lines+markers", line=dict(color=INK, dash="dash"),
                              hovertemplate="%{x|%b %Y}<br>Forecast: %{y:,.2f}<extra></extra>")
            trend.update_layout(showlegend=True, legend=dict(orientation="h", y=1.02, yanchor="bottom", x=0),
                                margin_t=60, hovermode="x unified")
            st.caption(f"{projection.index[0]:%b %Y}–{projection.index[-1]:%b %Y} projected sales · "
                       f"{projection.sum():,.0f}")
        else:
            st.caption("The forecast needs 12 months of sales history.")
    st.plotly_chart(trend, use_container_width=True, config={"displayModeBar": False})

with side:
    st.markdown('<div class="viz-heading">Sales by Category</div>', unsafe_allow_html=True)
    category_sales = filtered.groupby("Category")["Sales"].sum().sort_values(ascending=False)
    bar = go.Figure(go.Bar(
        x=category_sales.index, y=category_sales.values,
        marker_color=TEAL,
        hovertemplate="%{x}<br>Sales: %{y:,.2f}<extra></extra>",
    ))
    bar.update_yaxes(tickformat="~s")
    bar.update_xaxes(tickfont=dict(size=10))
    st.plotly_chart(chart_style(bar, 266, 45), use_container_width=True, config={"displayModeBar": False})

    st.markdown('<div class="viz-heading">Sales by Region</div>', unsafe_allow_html=True)
    region_sales = filtered.groupby("Region")["Sales"].sum().sort_values(ascending=True)
    region_chart = go.Figure(go.Bar(
        y=region_sales.index, x=region_sales.values, orientation="h",
        marker_color=TEAL,
        hovertemplate="%{y}<br>Sales: %{x:,.2f}<extra></extra>",
    ))
    region_chart.update_xaxes(tickformat="~s", showgrid=True, gridcolor="#F1F2F3")
    region_chart.update_yaxes(showgrid=False, tickfont=dict(size=10))
    st.plotly_chart(chart_style(region_chart, 311, 98), use_container_width=True, config={"displayModeBar": False})

with st.expander("View filtered transaction data"):
    st.dataframe(
        filtered.drop(columns=["Month", "Year"], errors="ignore").head(500),
        use_container_width=True, hide_index=True,
    )
    st.download_button(
        "Download filtered records (CSV)",
        filtered.drop(columns=["Month", "Year"], errors="ignore").to_csv(index=False).encode("utf-8"),
        "InsightIQ_Filtered_Transactions.csv",
        "text/csv",
    )

st.markdown(
    '<div class="footnote">Global Superstore · Historical sales data (2011–2014). '
    'Sales and profit amounts are displayed in dataset units; currency is unverified.</div>',
    unsafe_allow_html=True,
)
