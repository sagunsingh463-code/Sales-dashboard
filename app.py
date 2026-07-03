"""
Sales Dashboard
A Streamlit + Plotly interactive sales analytics dashboard.

Run with:
    streamlit run app.py
"""

import pandas as pd
import plotly.express as px
import streamlit as st

# --------------------------------------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------------------------------------
st.set_page_config(
    page_title="Sales Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --------------------------------------------------------------------------------
# DATA LOADING (cached so it only runs once per session / file change)
# --------------------------------------------------------------------------------
@st.cache_data
def load_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path, parse_dates=["Order_Date"])
    df["Year"] = df["Order_Date"].dt.year
    df["Month"] = df["Order_Date"].dt.month
    df["Month_Name"] = df["Order_Date"].dt.strftime("%b %Y")
    df["Month_Period"] = df["Order_Date"].dt.to_period("M").dt.to_timestamp()
    return df


DATA_PATH = "data/sales_data.csv"
df = load_data(DATA_PATH)

# --------------------------------------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------------------------------------
st.sidebar.header("🔎 Filters")

min_date, max_date = df["Order_Date"].min(), df["Order_Date"].max()
date_range = st.sidebar.date_input(
    "Order Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date,
)

regions = sorted(df["Region"].unique())
selected_regions = st.sidebar.multiselect("Region", regions, default=regions)

categories = sorted(df["Category"].unique())
selected_categories = st.sidebar.multiselect("Category", categories, default=categories)

products = sorted(df["Product"].unique())
selected_products = st.sidebar.multiselect("Product (optional)", products, default=[])

st.sidebar.markdown("---")
st.sidebar.caption("Built with Streamlit + Plotly")

# --------------------------------------------------------------------------------
# APPLY FILTERS
# --------------------------------------------------------------------------------
if len(date_range) == 2:
    start_date, end_date = pd.to_datetime(date_range[0]), pd.to_datetime(date_range[1])
else:
    start_date, end_date = min_date, max_date

filtered_df = df[
    (df["Order_Date"] >= start_date)
    & (df["Order_Date"] <= end_date)
    & (df["Region"].isin(selected_regions))
    & (df["Category"].isin(selected_categories))
]

if selected_products:
    filtered_df = filtered_df[filtered_df["Product"].isin(selected_products)]

if filtered_df.empty:
    st.warning("No data available for the selected filters. Please adjust your filters.")
    st.stop()

# --------------------------------------------------------------------------------
# HEADER
# --------------------------------------------------------------------------------
st.title("📊 Sales Performance Dashboard")
st.markdown(
    f"Showing data from **{start_date.date()}** to **{end_date.date()}** "
    f"across **{len(selected_regions)}** region(s) and **{len(selected_categories)}** categories."
)

# --------------------------------------------------------------------------------
# KPI METRICS
# --------------------------------------------------------------------------------
total_revenue = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order_ID"].nunique()
profit_margin = (total_profit / total_revenue * 100) if total_revenue else 0
avg_order_value = total_revenue / total_orders if total_orders else 0

kpi1, kpi2, kpi3, kpi4, kpi5 = st.columns(5)
kpi1.metric("💰 Total Revenue", f"${total_revenue:,.0f}")
kpi2.metric("📈 Total Profit", f"${total_profit:,.0f}")
kpi3.metric("🧾 Total Orders", f"{total_orders:,}")
kpi4.metric("🎯 Profit Margin", f"{profit_margin:.1f}%")
kpi5.metric("🛒 Avg Order Value", f"${avg_order_value:,.0f}")

st.markdown("---")

# --------------------------------------------------------------------------------
# ROW 1: Sales by Region | Sales by Category
# --------------------------------------------------------------------------------
col1, col2 = st.columns(2)

with col1:
    st.subheader("Sales by Region")
    region_df = (
        filtered_df.groupby("Region", as_index=False)[["Sales", "Profit"]]
        .sum()
        .sort_values("Sales", ascending=False)
    )
    fig_region = px.bar(
        region_df,
        x="Region",
        y="Sales",
        color="Region",
        text_auto=".2s",
        title="Revenue by Region",
    )
    fig_region.update_layout(showlegend=False, yaxis_title="Revenue ($)")
    st.plotly_chart(fig_region, use_container_width=True)

with col2:
    st.subheader("Sales by Category")
    category_df = (
        filtered_df.groupby("Category", as_index=False)[["Sales", "Profit"]]
        .sum()
        .sort_values("Sales", ascending=False)
    )
    fig_category = px.pie(
        category_df,
        names="Category",
        values="Sales",
        hole=0.45,
        title="Revenue Share by Category",
    )
    fig_category.update_traces(textinfo="percent+label")
    st.plotly_chart(fig_category, use_container_width=True)

# --------------------------------------------------------------------------------
# ROW 2: Monthly Trend
# --------------------------------------------------------------------------------
st.subheader("Monthly Sales & Profit Trend")
trend_df = (
    filtered_df.groupby("Month_Period", as_index=False)[["Sales", "Profit"]]
    .sum()
    .sort_values("Month_Period")
)
fig_trend = px.line(
    trend_df,
    x="Month_Period",
    y=["Sales", "Profit"],
    markers=True,
    title="Monthly Revenue vs Profit Trend",
)
fig_trend.update_layout(xaxis_title="Month", yaxis_title="Amount ($)", legend_title="Metric")
st.plotly_chart(fig_trend, use_container_width=True)

# --------------------------------------------------------------------------------
# ROW 3: Top Products | Region-Category Heatmap
# --------------------------------------------------------------------------------
col3, col4 = st.columns(2)

with col3:
    st.subheader("Top 10 Products by Revenue")
    top_products = (
        filtered_df.groupby("Product", as_index=False)["Sales"]
        .sum()
        .sort_values("Sales", ascending=False)
        .head(10)
    )
    fig_top = px.bar(
        top_products,
        x="Sales",
        y="Product",
        orientation="h",
        text_auto=".2s",
        title="Top Products",
        color="Sales",
        color_continuous_scale="Blues",
    )
    fig_top.update_layout(yaxis={"categoryorder": "total ascending"}, coloraxis_showscale=False)
    st.plotly_chart(fig_top, use_container_width=True)

with col4:
    st.subheader("Region vs Category Revenue Heatmap")
    heatmap_df = filtered_df.pivot_table(
        index="Region", columns="Category", values="Sales", aggfunc="sum", fill_value=0
    )
    fig_heat = px.imshow(
        heatmap_df,
        text_auto=".2s",
        aspect="auto",
        color_continuous_scale="Viridis",
        title="Revenue Heatmap: Region x Category",
    )
    st.plotly_chart(fig_heat, use_container_width=True)

# --------------------------------------------------------------------------------
# RAW DATA TABLE
# --------------------------------------------------------------------------------
st.markdown("---")
with st.expander("📄 View Filtered Raw Data"):
    st.dataframe(filtered_df.sort_values("Order_Date", ascending=False), use_container_width=True)
    csv = filtered_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        "⬇️ Download Filtered Data as CSV",
        data=csv,
        file_name="filtered_sales_data.csv",
        mime="text/csv",
    )

st.caption("Sales Dashboard • Built with Streamlit & Plotly")
