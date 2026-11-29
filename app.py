import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Nassau Candy Business Analytics",
    page_icon="🍬",
    layout="wide"
)

# Project title
st.title("🍬 Nassau Candy Distributor")
st.subheader("Sales Analytics, Product Profitability & Factory Optimization")

st.write(
    "An interactive Business Analytics project developed "
    "to analyse sales performance, product profitability "
    "and factory operations."
)

st.divider()

# Key Performance Indicators
st.header("📊 Business Performance Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Sales", "$141,783.63")
col2.metric("Gross Profit", "$93,442.80")
col3.metric("Total Cost", "$48,340.83")
col4.metric("Units Sold", "38,654")

st.metric("Overall Gross Profit Margin", "65.91%")

st.divider()

# Dataset information
st.header("📁 Dataset Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Records", "10,194")
col2.metric("Total Columns", "18")
col3.metric("Unique Products", "15")

st.write("Dataset: Nassau Candy Distributor")

st.divider()

# Sales analysis
st.header("📈 Sales Analysis")

sales_data = pd.DataFrame({
    "Division": ["Chocolate", "Other Divisions"],
    "Sales Contribution (%)": [92.88, 7.12]
})

st.bar_chart(
    sales_data.set_index("Division")
)

st.write(
    "The Chocolate division contributes approximately "
    "92.88% of total sales and 95.06% of total gross profit."
)

st.divider()

# Product profitability
st.header("💰 Product Profitability")

product_data = pd.DataFrame({
    "Product": [
        "Kazookles",
        "Everlasting Gobstopper"
    ],
    "Profit Margin (%)": [
        7.69,
        80.00
    ]
})

st.dataframe(product_data, use_container_width=True)

st.write(
    "Kazookles requires cost and pricing investigation, "
    "while Everlasting Gobstopper demonstrates a high profit margin."
)

st.divider()

# Product segmentation
st.header("🤖 K-Means Product Segmentation")

cluster_data = pd.DataFrame({
    "Business Segment": [
        "Low Profitability Products",
        "High Demand Products",
        "High Margin Products"
    ],
    "Number of Products": [7, 5, 3]
})

st.bar_chart(
    cluster_data.set_index("Business Segment")
)

st.write("Number of clusters: 3")
st.write("Silhouette Score: 0.595")

st.caption(
    "The clustering is exploratory and is based on 15 unique products."
)

st.divider()

# Recommendations
st.header("💡 Business Recommendations")

st.markdown("""
- Investigate products with low profit margins.
- Review product pricing and production costs.
- Protect the supply of high-demand chocolate products.
- Monitor high-margin products.
- Evaluate factory locations before making allocation decisions.
- Verify shipping date information before drawing delivery conclusions.
""")

st.divider()

# Limitations
st.header("⚠️ Project Limitations")

st.markdown("""
- Customer geographical coordinates were unavailable.
- Factory capacity and operating costs were unavailable.
- Factory distances represent straight-line distances, not road routes.
- Shipping lead times require verification.
- Product clustering is exploratory because only 15 products were analysed.
""")

st.divider()

st.success("Thank you for exploring the Nassau Candy Business Analytics Project!")

st.caption("Developed as part of the Business Analyst Internship Project.")
