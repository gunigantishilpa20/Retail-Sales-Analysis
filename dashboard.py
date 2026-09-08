import streamlit as st
import pandas as pd
import plotly.express as px

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Retail Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

df = pd.read_csv("retail_sales.csv")

# Convert Order_Date to date format
df["Order_Date"] = pd.to_datetime(df["Order_Date"])


# --------------------------------------------------
# DASHBOARD TITLE
# --------------------------------------------------

st.title("📊 Retail Sales Dashboard")

st.write(
    "Analyze sales performance, profit, products, categories, "
    "regions, and monthly sales trends."
)

st.divider()


# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.header("🔎 Filters")

selected_region = st.sidebar.multiselect(
    "Select Region",
    options=sorted(df["Region"].unique()),
    default=sorted(df["Region"].unique())
)

selected_category = st.sidebar.multiselect(
    "Select Category",
    options=sorted(df["Category"].unique()),
    default=sorted(df["Category"].unique())
)


# --------------------------------------------------
# FILTER DATA
# --------------------------------------------------

filtered_df = df[
    (df["Region"].isin(selected_region)) &
    (df["Category"].isin(selected_category))
]


# --------------------------------------------------
# CHECK FOR EMPTY RESULTS
# --------------------------------------------------

if filtered_df.empty:
    st.warning("No data available for the selected filters.")
    st.stop()


# --------------------------------------------------
# KPI CALCULATIONS
# --------------------------------------------------

total_sales = filtered_df["Sales"].sum()

total_profit = filtered_df["Profit"].sum()

total_orders = filtered_df["Order_ID"].nunique()


# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="💰 Total Sales",
        value=f"₹{total_sales:,.2f}"
    )

with col2:
    st.metric(
        label="📈 Total Profit",
        value=f"₹{total_profit:,.2f}"
    )

with col3:
    st.metric(
        label="🛒 Total Orders",
        value=f"{total_orders:,}"
    )

st.divider()


# --------------------------------------------------
# SALES BY CATEGORY
# --------------------------------------------------

category_sales = (
    filtered_df
    .groupby("Category", as_index=False)["Sales"]
    .sum()
    .sort_values("Sales", ascending=False)
)

fig_category = px.bar(
    category_sales,
    x="Category",
    y="Sales",
    title="Sales by Category",
    labels={
        "Sales": "Total Sales",
        "Category": "Category"
    }
)


# --------------------------------------------------
# SALES BY REGION
# --------------------------------------------------

region_sales = (
    filtered_df
    .groupby("Region", as_index=False)["Sales"]
    .sum()
    .sort_values("Sales", ascending=False)
)

fig_region = px.bar(
    region_sales,
    x="Region",
    y="Sales",
    title="Sales by Region",
    labels={
        "Sales": "Total Sales",
        "Region": "Region"
    }
)


# --------------------------------------------------
# DISPLAY CATEGORY + REGION
# --------------------------------------------------

chart1, chart2 = st.columns(2)

with chart1:
    st.plotly_chart(
        fig_category,
        use_container_width=True
    )

with chart2:
    st.plotly_chart(
        fig_region,
        use_container_width=True
    )


# --------------------------------------------------
# MONTHLY SALES
# --------------------------------------------------

monthly_sales = (
    filtered_df
    .set_index("Order_Date")
    .resample("ME")["Sales"]
    .sum()
    .reset_index()
)

fig_monthly = px.line(
    monthly_sales,
    x="Order_Date",
    y="Sales",
    markers=True,
    title="Monthly Sales Trend",
    labels={
        "Order_Date": "Month",
        "Sales": "Total Sales"
    }
)


# --------------------------------------------------
# TOP 5 PRODUCTS BY SALES
# --------------------------------------------------

top_products = (
    filtered_df
    .groupby("Product", as_index=False)["Sales"]
    .sum()
    .sort_values("Sales", ascending=False)
    .head(5)
)

fig_products = px.bar(
    top_products,
    x="Sales",
    y="Product",
    orientation="h",
    title="Top 5 Products by Sales",
    labels={
        "Sales": "Total Sales",
        "Product": "Product"
    }
)

# Put highest product at top
fig_products.update_layout(
    yaxis={"categoryorder": "total ascending"}
)


# --------------------------------------------------
# DISPLAY MONTHLY + TOP PRODUCTS
# --------------------------------------------------

chart3, chart4 = st.columns(2)

with chart3:
    st.plotly_chart(
        fig_monthly,
        use_container_width=True
    )

with chart4:
    st.plotly_chart(
        fig_products,
        use_container_width=True
    )


# --------------------------------------------------
# TOP 5 PRODUCTS BY PROFIT
# --------------------------------------------------

st.divider()

st.subheader("🏆 Top 5 Most Profitable Products")

top_profit_products = (
    filtered_df
    .groupby("Product", as_index=False)["Profit"]
    .sum()
    .sort_values("Profit", ascending=False)
    .head(5)
)

fig_profit = px.bar(
    top_profit_products,
    x="Product",
    y="Profit",
    title="Top 5 Products by Profit",
    labels={
        "Product": "Product",
        "Profit": "Total Profit"
    }
)

st.plotly_chart(
    fig_profit,
    use_container_width=True
)


# --------------------------------------------------
# DATA TABLE
# --------------------------------------------------

st.divider()

st.subheader("📋 Sales Data")

st.dataframe(
    filtered_df,
    use_container_width=True
)


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Retail Sales Data Analysis Project | "
    "Python • Pandas • SQL • Streamlit • Plotly"
)