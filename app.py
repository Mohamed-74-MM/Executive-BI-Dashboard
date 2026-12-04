
import pandas as pd
import streamlit as st
import plotly.express as px

#  Page Configuration
st.set_page_config(
    page_title="Executive BI Dashboard",
    page_icon="📊",
    layout="wide"
)

#  Custom CSS
st.markdown("""
<style>
    .main {
        background-color: #F5F7FA;
    }
    div[data-testid="stMetric"] {
        background-color: white;
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #E0E0E0;
    }
</style>
""", unsafe_allow_html=True)

# Dashboard Title
st.title("Executive BI Dashboard")
st.subheader("Online Retail Business Performance")

# Load Cleaned Dataset
@st.cache_data
def load_data():
    data = pd.read_csv(
        "data/cleaned_online_retail.csv",
        low_memory=False
    )
    data["InvoiceDate"] = pd.to_datetime(data["InvoiceDate"])
    return data

df = load_data()

#  Sidebar Filters
st.sidebar.header("Dashboard Filters")

# Country Filter
countries = sorted(df["Country"].unique())

selected_countries = st.sidebar.multiselect(
    "Select Countries",
    options=countries,
    default=countries
)

# Date Range Filter
min_date = df["InvoiceDate"].min().date()
max_date = df["InvoiceDate"].max().date()

selected_dates = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

# Product Search
product_search = st.sidebar.text_input(
    "Search Product",
    placeholder="Enter product name..."
)

# Apply Filters
filtered_df = df.copy()

filtered_df = filtered_df[
    filtered_df["Country"].isin(selected_countries)
]

if len(selected_dates) == 2:
    start_date, end_date = selected_dates

    filtered_df = filtered_df[
        (filtered_df["InvoiceDate"].dt.date >= start_date) &
        (filtered_df["InvoiceDate"].dt.date <= end_date)
    ]

if product_search:
    filtered_df = filtered_df[
        filtered_df["Description"].str.contains(
            product_search,
            case=False,
            na=False,
            regex=False
        )
    ]

#  Empty State Handling
if filtered_df.empty:
    st.warning("No data found. Please adjust your filters.")
    st.stop()


# KPI Calculations
total_revenue = filtered_df["Revenue"].sum()
total_orders = filtered_df["InvoiceNo"].nunique()
total_quantity = filtered_df["Quantity"].sum()

average_order_value = (
    total_revenue / total_orders
    if total_orders > 0 else 0
)

# KPI Cards
st.write("### Business Performance KPIs")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Revenue",
    f"£{total_revenue:,.2f}"
)

col2.metric(
    "Total Orders",
    f"{total_orders:,}"
)

col3.metric(
    "Total Quantity Sold",
    f"{total_quantity:,}"
)

col4.metric(
    "Average Order Value",
    f"£{average_order_value:,.2f}"
)


# Dataset Overview
st.write("### Dataset Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Records", f"{len(filtered_df):,}")
col2.metric("Countries", filtered_df["Country"].nunique())
col3.metric("Unique Products", filtered_df["StockCode"].nunique())

#  Data Preview
st.write("### Filtered Data Preview")

st.dataframe(
    filtered_df.head(10),
    width="stretch"
)

st.caption(f"Showing {len(filtered_df):,} records after applying filters.")


# Monthly Sales Analysis
monthly_sales = (
    filtered_df
    .set_index("InvoiceDate")
    .resample("ME")["Revenue"]
    .sum()
    .reset_index()
)

monthly_sales["Month"] = monthly_sales["InvoiceDate"].dt.strftime("%b %Y")
# Sales Trend Chart
st.write("### Monthly Sales Trend")

fig = px.line(
    monthly_sales,
    x="Month",
    y="Revenue",
    markers=True,
    title="Monthly Revenue Trend",
    labels={
        "Month": "Month",
        "Revenue": "Total Revenue (£)"
    }
)

fig.update_layout(
    xaxis_title="Month",
    yaxis_title="Revenue (£)",
    hovermode="x unified"
)

st.plotly_chart(fig, use_container_width=True)

# Sales by Country Analysis
country_sales = (
    filtered_df
    .groupby("Country")["Revenue"]
    .sum()
    .reset_index()
)

country_sales = country_sales.sort_values(
    by="Revenue",
    ascending=False
).head(10)
# Sales by Country Chart
st.write("### Sales by Country")

fig_country = px.bar(
    country_sales,
    x="Revenue",
    y="Country",
    orientation="h",
    title="Top 10 Countries by Revenue",
    labels={
        "Revenue": "Total Revenue (£)",
        "Country": "Country"
    },
    text_auto=".2s"
)

fig_country.update_layout(
    yaxis={"categoryorder": "total ascending"},
    xaxis_title="Revenue (£)",
    yaxis_title="Country"
)

st.plotly_chart(
    fig_country,
    use_container_width=True
)

# Product Performance Analysis
product_sales = (
    filtered_df
    .groupby(["StockCode", "Description"])
    .agg(
        Revenue=("Revenue", "sum"),
        Quantity=("Quantity", "sum")
    )
    .reset_index()
)

product_sales = product_sales.nlargest(30, "Revenue")
# Product Performance Chart
st.write("### Product Performance Analysis")

fig_product = px.scatter(
    product_sales,
    x="Quantity",
    y="Revenue",
    hover_name="Description",
    hover_data=["StockCode"],
    title="Product Revenue vs Quantity Sold",
    labels={
        "Quantity": "Quantity Sold",
        "Revenue": "Revenue (£)"
    }
)

st.plotly_chart(
    fig_product,
    use_container_width=True
)


# Automated Business Insights

# Best Performing Country
best_country = country_sales.loc[
    country_sales["Revenue"].idxmax()
]

# Best Performing Product
best_product = product_sales.loc[
    product_sales["Revenue"].idxmax()
]

# Best Sales Month
best_month = monthly_sales.loc[
    monthly_sales["Revenue"].idxmax()
]
# Display Business Insights
st.write("### Automated Business Insights")

st.info(
    f"""
    **Key Business Findings:**

    - Top Country: {best_country['Country']}
      with revenue of £{best_country['Revenue']:,.2f}

    - Top Product: {best_product['Description']}
      with revenue of £{best_product['Revenue']:,.2f}

    - Best Sales Month: {best_month['Month']}
      with revenue of £{best_month['Revenue']:,.2f}
    """
)


# CSV Download
st.write("### Download Filtered Data")

csv_data = filtered_df.to_csv(index=False).encode("utf-8-sig")

st.download_button(
    label="Download Filtered Data as CSV",
    data=csv_data,
    file_name="filtered_retail_data.csv",
    mime="text/csv"
)


