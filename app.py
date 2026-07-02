import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px
import os

# Set page configuration
st.set_page_config(page_title="E-Commerce Analytics", page_icon="📈", layout="wide")

# Custom CSS for styling
st.markdown("""
<style>
    .metric-card {
        background-color: #1E1E1E;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #00f5d4;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        text-align: center;
    }
    .metric-value {
        font-size: 2rem;
        font-weight: bold;
        color: #00f5d4;
    }
    .metric-label {
        font-size: 1rem;
        color: #A0A0A0;
    }
</style>
""", unsafe_allow_html=True)

# Database connection
DB_PATH = 'ecommerce_db.sqlite'

@st.cache_data
def load_data():
    if not os.path.exists(DB_PATH):
        return None
    
    conn = sqlite3.connect(DB_PATH)
    # Using SQL to fetch data (Data Engineer approach!)
    query = "SELECT * FROM sales_data"
    df = pd.read_sql(query, conn)
    conn.close()
    
    # Ensure order_date is datetime
    df['order_date'] = pd.to_datetime(df['order_date'])
    return df

df = load_data()

if df is None:
    st.error("Database not found! Please run the ETL Pipeline first.")
    st.stop()

# Sidebar Filters
st.sidebar.title("📊 Filter Data")
st.sidebar.markdown("---")

# Category Filter
categories = ["All"] + list(df['product_category'].unique())
selected_category = st.sidebar.selectbox("Select Product Category", categories)

# Payment Method Filter
payments = ["All"] + list(df['payment_method'].unique())
selected_payment = st.sidebar.selectbox("Select Payment Method", payments)

# Apply Filters
filtered_df = df.copy()
if selected_category != "All":
    filtered_df = filtered_df[filtered_df['product_category'] == selected_category]
if selected_payment != "All":
    filtered_df = filtered_df[filtered_df['payment_method'] == selected_payment]

# Main Dashboard
st.title("🚀 E-Commerce Real-Time Sales Dashboard")
st.markdown("A data-driven analytics engine built with Python, SQL, and Streamlit.")
st.markdown("---")

# Key Performance Indicators (KPIs)
total_revenue = filtered_df['total_revenue'].sum()
total_orders = filtered_df['order_id'].nunique()
avg_order_value = total_revenue / total_orders if total_orders > 0 else 0
total_items = filtered_df['quantity'].sum()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f'<div class="metric-card"><div class="metric-label">Total Revenue</div><div class="metric-value">₹{total_revenue:,.2f}</div></div>', unsafe_allow_html=True)
with col2:
    st.markdown(f'<div class="metric-card"><div class="metric-label">Total Orders</div><div class="metric-value">{total_orders:,}</div></div>', unsafe_allow_html=True)
with col3:
    st.markdown(f'<div class="metric-card"><div class="metric-label">Avg Order Value</div><div class="metric-value">₹{avg_order_value:,.2f}</div></div>', unsafe_allow_html=True)
with col4:
    st.markdown(f'<div class="metric-card"><div class="metric-label">Items Sold</div><div class="metric-value">{total_items:,}</div></div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Visualizations
chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.subheader("📈 Revenue Trend Over Time")
    # Group by Date
    daily_revenue = filtered_df.groupby(filtered_df['order_date'].dt.date)['total_revenue'].sum().reset_index()
    fig1 = px.line(daily_revenue, x='order_date', y='total_revenue', 
                   labels={'order_date': 'Date', 'total_revenue': 'Revenue (₹)'},
                   color_discrete_sequence=['#00f5d4'])
    fig1.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig1, use_container_width=True)

with chart_col2:
    st.subheader("🛍️ Revenue by Category")
    cat_revenue = filtered_df.groupby('product_category')['total_revenue'].sum().reset_index()
    fig2 = px.bar(cat_revenue, x='product_category', y='total_revenue',
                  labels={'product_category': 'Category', 'total_revenue': 'Revenue (₹)'},
                  color='total_revenue', color_continuous_scale='Teal')
    fig2.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig2, use_container_width=True)

st.markdown("---")
st.subheader("💳 Top Payment Methods")
pay_dist = filtered_df['payment_method'].value_counts().reset_index()
pay_dist.columns = ['payment_method', 'count']
fig3 = px.pie(pay_dist, values='count', names='payment_method', 
              color_discrete_sequence=px.colors.sequential.Teal)
st.plotly_chart(fig3, use_container_width=True)

st.markdown("---")
st.subheader("🗄️ Raw Data View (SQL Fetched)")
st.dataframe(filtered_df.head(100), use_container_width=True)
