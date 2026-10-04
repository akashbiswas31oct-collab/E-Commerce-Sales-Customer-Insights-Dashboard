import streamlit as st
import pandas as pd
import plotly.express as px

from src.cleaning import clean_all_data
from src.kpis import calculate_kpis
from src.sales_analysis import monthly_sales_analysis
from src.customer_analysis import (
    customer_purchase_summary,
    segment_customers,
    customer_kpis,
    get_top_customers
)
from src.product_analysis import (
    product_performance,
    category_performance,
    get_top_products,
    get_highest_refund_products
)


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="E-Commerce Sales Dashboard",
    page_icon="🛒",
    layout="wide"
)


# =========================================================
# TITLE
# =========================================================

st.title("🛒 E-Commerce Sales & Customer Insights Dashboard")

st.markdown(
    """
    Analyze sales performance, customer behavior,
    product performance, and refunds.
    """
)


# =========================================================
# LOAD DATA
# =========================================================

@st.cache_data
def load_project_data():

    (
        orders,
        customers,
        products,
        locations,
        months
    ) = clean_all_data()

    return (
        orders,
        customers,
        products,
        locations,
        months
    )


orders, customers, products, locations, months = (
    load_project_data()
)


# =========================================================
# SIDEBAR FILTERS
# =========================================================

st.sidebar.header("🔎 Filters")


# ---------------------------------------------------------
# Month Filter
# ---------------------------------------------------------

month_options = (
    months
    .sort_values("month_idx")
    ["month_label"]
    .tolist()
)

selected_months = st.sidebar.multiselect(
    "Select Month",
    options=month_options,
    default=month_options
)


# ---------------------------------------------------------
# Category Filter
# ---------------------------------------------------------

category_options = sorted(
    products["category"]
    .dropna()
    .unique()
    .tolist()
)

selected_categories = st.sidebar.multiselect(
    "Select Category",
    options=category_options,
    default=category_options
)


# ---------------------------------------------------------
# Region Filter
# ---------------------------------------------------------

region_options = sorted(
    customers["region"]
    .dropna()
    .unique()
    .tolist()
)

selected_regions = st.sidebar.multiselect(
    "Select Region",
    options=region_options,
    default=region_options
)


# =========================================================
# FILTER DATA
# =========================================================

# Get selected month indexes

selected_month_idx = (
    months[
        months["month_label"].isin(
            selected_months
        )
    ]["month_idx"]
    .tolist()
)


# Filter orders by month

filtered_orders = orders[
    orders["month_idx"].isin(
        selected_month_idx
    )
].copy()


# Add category information

filtered_orders = filtered_orders.merge(
    products[
        [
            "product_id",
            "product_name",
            "category"
        ]
    ],
    on="product_id",
    how="left"
)


# Filter category

filtered_orders = filtered_orders[
    filtered_orders["category"].isin(
        selected_categories
    )
]


# Add customer region

filtered_orders = filtered_orders.merge(
    customers[
        [
            "customer_id",
            "region"
        ]
    ],
    on="customer_id",
    how="left"
)


# Filter region

filtered_orders = filtered_orders[
    filtered_orders["region"].isin(
        selected_regions
    )
]


# =========================================================
# BUSINESS KPIs
# =========================================================

st.header("📊 Business KPIs")


kpis = calculate_kpis(
    filtered_orders
)


col1, col2, col3, col4 = st.columns(4)


with col1:
    st.metric(
        "Net Revenue",
        f"₹{kpis['net_revenue']:,.2f}"
    )


with col2:
    st.metric(
        "Total Orders",
        f"{kpis['total_orders']:,}"
    )


with col3:
    st.metric(
        "Customers",
        f"{kpis['total_customers']:,}"
    )


with col4:
    st.metric(
        "Average Order Value",
        f"₹{kpis['average_order_value']:,.2f}"
    )


col5, col6, col7, col8 = st.columns(4)


with col5:
    st.metric(
        "Gross Revenue",
        f"₹{kpis['gross_revenue']:,.2f}"
    )


with col6:
    st.metric(
        "Refund Amount",
        f"₹{kpis['refund_amount']:,.2f}"
    )


with col7:
    st.metric(
        "Refund Rate",
        f"{kpis['refund_rate']:.2f}%"
    )


with col8:
    st.metric(
        "Repeat Customer Rate",
        f"{kpis['repeat_customer_rate']:.2f}%"
    )


# =========================================================
# SALES ANALYSIS
# =========================================================

st.header("📈 Sales Performance")


# Monthly sales

monthly_data = monthly_sales_analysis(
    filtered_orders.drop(
        columns=[
            "product_name",
            "category",
            "region"
        ],
        errors="ignore"
    ),
    months
)


# ---------------------------------------------------------
# Revenue Trend
# ---------------------------------------------------------

fig_revenue = px.line(
    monthly_data,
    x="month_label",
    y="net_revenue",
    markers=True,
    title="Monthly Net Revenue"
)

fig_revenue.update_layout(
    xaxis_title="Month",
    yaxis_title="Net Revenue"
)

st.plotly_chart(
    fig_revenue,
    use_container_width=True
)


# ---------------------------------------------------------
# Sales Charts
# ---------------------------------------------------------

col1, col2 = st.columns(2)


with col1:

    fig_orders = px.bar(
        monthly_data,
        x="month_label",
        y="orders",
        title="Monthly Orders"
    )

    st.plotly_chart(
        fig_orders,
        use_container_width=True
    )


with col2:

    fig_aov = px.line(
        monthly_data,
        x="month_label",
        y="aov",
        markers=True,
        title="Monthly Average Order Value"
    )

    st.plotly_chart(
        fig_aov,
        use_container_width=True
    )


# =========================================================
# CATEGORY ANALYSIS
# =========================================================

st.header("📦 Category Performance")


filtered_products = product_performance(
    filtered_orders[
        [
            "order_id",
            "customer_id",
            "product_id",
            "quantity",
            "revenue",
            "refunded"
        ]
    ],
    products
)


category_data = category_performance(
    filtered_products,
    products
)


col1, col2 = st.columns(2)


with col1:

    fig_category_revenue = px.bar(
        category_data.sort_values(
            "revenue",
            ascending=False
        ),
        x="category",
        y="revenue",
        title="Revenue by Category"
    )

    st.plotly_chart(
        fig_category_revenue,
        use_container_width=True
    )


with col2:

    fig_category_units = px.bar(
        category_data.sort_values(
            "units_sold",
            ascending=False
        ),
        x="category",
        y="units_sold",
        title="Units Sold by Category"
    )

    st.plotly_chart(
        fig_category_units,
        use_container_width=True
    )


# =========================================================
# PRODUCT ANALYSIS
# =========================================================

st.header("🏆 Product Performance")


top_products = get_top_products(
    filtered_products,
    n=10
)


fig_products = px.bar(
    top_products.sort_values(
        "revenue"
    ),
    x="revenue",
    y="product_name",
    orientation="h",
    title="Top 10 Products by Revenue"
)

st.plotly_chart(
    fig_products,
    use_container_width=True
)


# =========================================================
# REFUND ANALYSIS
# =========================================================

st.header("↩️ Refund Analysis")


refund_products = get_highest_refund_products(
    filtered_products,
    n=10
)


fig_refunds = px.bar(
    refund_products.sort_values(
        "refund_rate"
    ),
    x="refund_rate",
    y="product_name",
    orientation="h",
    title="Products with Highest Refund Rate"
)

fig_refunds.update_layout(
    xaxis_title="Refund Rate (%)",
    yaxis_title="Product"
)

st.plotly_chart(
    fig_refunds,
    use_container_width=True
)


# =========================================================
# CUSTOMER ANALYSIS
# =========================================================

st.header("👥 Customer Insights")


customer_summary = customer_purchase_summary(
    filtered_orders[
        [
            "order_id",
            "customer_id",
            "product_id",
            "quantity",
            "revenue",
            "refunded"
        ]
    ],
    customers
)


customer_summary = segment_customers(
    customer_summary
)


customer_summary_kpis = customer_kpis(
    customer_summary
)


col1, col2, col3 = st.columns(3)


with col1:

    st.metric(
        "Purchasing Customers",
        f"{customer_summary_kpis['total_customers']:,}"
    )


with col2:

    st.metric(
        "Repeat Customers",
        f"{customer_summary_kpis['repeat_customers']:,}"
    )


with col3:

    st.metric(
        "Repeat Revenue Share",
        f"{customer_summary_kpis['repeat_revenue_share']:.2f}%"
    )


# ---------------------------------------------------------
# Customer Segments
# ---------------------------------------------------------

segment_data = (
    customer_summary
    .groupby("customer_segment")
    .agg(
        customers=("customer_id", "count"),
        revenue=("total_revenue", "sum")
    )
    .reset_index()
)


col1, col2 = st.columns(2)


with col1:

    fig_segments = px.bar(
        segment_data,
        x="customer_segment",
        y="customers",
        title="Customers by Segment"
    )

    st.plotly_chart(
        fig_segments,
        use_container_width=True
    )


with col2:

    fig_segment_revenue = px.bar(
        segment_data,
        x="customer_segment",
        y="revenue",
        title="Revenue by Customer Segment"
    )

    st.plotly_chart(
        fig_segment_revenue,
        use_container_width=True
    )


# =========================================================
# TOP CUSTOMERS
# =========================================================

st.subheader("💰 Top Customers")


top_customers = get_top_customers(
    customer_summary,
    n=10
)


st.dataframe(
    top_customers[
        [
            "customer_id",
            "orders",
            "total_units",
            "total_revenue",
            "average_order_value",
            "customer_type",
            "customer_segment"
        ]
    ],
    use_container_width=True,
    hide_index=True
)


# =========================================================
# RAW DATA
# =========================================================

with st.expander("🔍 View Filtered Order Data"):

    st.dataframe(
        filtered_orders,
        use_container_width=True,
        hide_index=True
    )


# =========================================================
# FOOTER
# =========================================================

st.markdown("---")

st.caption(
    "E-Commerce Sales & Customer Insights Dashboard | "
    "Built with Python, Pandas, Plotly and Streamlit"
)