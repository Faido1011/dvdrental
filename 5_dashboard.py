import streamlit as st
import pandas as pd
import os
from sqlalchemy import create_engine

# 1. Page Configuration Setup
st.set_page_config(
    page_title="dvdrental Warehouse Analytics Dashboard",
    page_icon="🎬",
    layout="wide"
)

# 2. Database Connection Handler (Cached for Performance)
@st.cache_resource
def get_db_engine():
    conn_string = "postgresql://postgres:postgres@localhost:5432/warehouse"
    return create_engine(conn_string)

try:
    engine = get_db_engine()
except Exception as e:
    st.error(f"Database connection error: {e}")

# 3. Sidebar Navigation Control
st.sidebar.title("🎬 Navigation Menu")
page_selection = st.sidebar.radio("Go to Page:", [
    "Overview & KPI Metrics", 
    "Advanced BI & Business Trends",
    "Data Relationships & Correlation",
    "Data Quality & Validation Reports", 
    "Interactive Catalog Explorer"
])

# --- PAGE 1: OVERVIEW & KPI METRICS ---
if page_selection == "Overview & KPI Metrics":
    st.title("🎬 Movie Rental Operations Control Dashboard")
    st.markdown("An interactive analytic web interface monitoring the extracted `dvdrental` transaction data warehouse matrix.")
    st.write("---")
    
    # Live high-level metric gathering using single optimized SQL pulls
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        total_films = pd.read_sql_query("SELECT COUNT(*) FROM film;", engine).iloc[0,0]
        st.metric(label="Total Film Titles", value=f"{total_films:,}")
    with col2:
        total_customers = pd.read_sql_query("SELECT COUNT(*) FROM customer;", engine).iloc[0,0]
        st.metric(label="Active Customers", value=f"{total_customers:,}")
    with col3:
        total_rentals = pd.read_sql_query("SELECT COUNT(*) FROM rental;", engine).iloc[0,0]
        st.metric(label="Processed Transactions", value=f"{total_rentals:,}")
    with col4:
        total_revenue = pd.read_sql_query("SELECT SUM(amount) FROM payment;", engine).iloc[0,0]
        st.metric(label="Total Gross Revenue", value=f"${total_revenue:,.2f}")

    st.write("---")
    st.subheader("📊 Basic Descriptive Data Distributions")
    col_plot1, col_plot2 = st.columns(2)
    with col_plot1:
        st.markdown("**Movie Length Distribution Pattern**")
        if os.path.exists("exports/plots/film_length_distribution.png"):
            st.image("exports/plots/film_length_distribution.png", use_container_width=True)
        else:
            st.warning("Please execute 2_data_exploration.py to pre-render this visual.")
    with col_plot2:
        st.markdown("**Replacement Cost Structural Boxplot**")
        if os.path.exists("exports/plots/replacement_cost_boxplot.png"):
            st.image("exports/plots/replacement_cost_boxplot.png", use_container_width=True)
        else:
            st.warning("Please execute 2_data_exploration.py to pre-render this visual.")

# --- PAGE 2: ADVANCED BI & BUSINESS TRENDS ---
elif page_selection == "Advanced BI & Business Trends":
    st.title("📈 Business Intelligence & Operational Cashflow Trends")
    st.write("---")
    
    st.subheader("Weekly Revenue Velocity Performance Tracking")
    if os.path.exists("exports/plots/weekly_revenue_trends.png"):
        st.image("exports/plots/weekly_revenue_trends.png", use_container_width=True)
    else:
        st.warning("Please execute 4_analysis.py to pre-render this visual trendline.")
        
    st.write("---")
    col_bi1, col_bi2 = st.columns(2)
    with col_bi1:
        st.subheader("🏆 Top Customer Contribution Metrics (CLV)")
        if os.path.exists("exports/plots/customer_clv_ranking.png"):
            st.image("exports/plots/customer_clv_ranking.png", use_container_width=True)
    with col_bi2:
        st.subheader("📋 Top Customer Loyalty Standings Data")
        if os.path.exists("exports/tables/top_customer_clv.csv"):
            st.dataframe(pd.read_csv("exports/tables/top_customer_clv.csv"), use_container_width=True, hide_index=True)

# --- PAGE 3: DATA RELATIONSHIPS & CORRELATION ---
elif page_selection == "Data Relationships & Correlation":
    st.title("🔗 Multi-Table Relationships & Feature Interactions")
    st.write("---")
    col_rel1, col_rel2 = st.columns(2)
    with col_rel1:
        st.subheader("🔥 Feature Correlation Matrix")
        if os.path.exists("exports/plots/film_attributes_correlation.png"):
            st.image("exports/plots/film_attributes_correlation.png", use_container_width=True)
    with col_rel2:
        st.subheader("📈 Rental Demand by Category Genre")
        if os.path.exists("exports/plots/category_demand_relationships.png"):
            st.image("exports/plots/category_demand_relationships.png", use_container_width=True)
            
    st.write("---")
    st.subheader("📋 Complete Categories Category Rental Volume Table")
    if os.path.exists("exports/tables/category_rental_demand.csv"):
        st.dataframe(pd.read_csv("exports/tables/category_rental_demand.csv"), use_container_width=True, hide_index=True)

# --- PAGE 4: DATA QUALITY & VALIDATION REPORTS ---
elif page_selection == "Data Quality & Validation Reports":
    st.title("🛡️ Infrastructure Integrity & Audit Center")
    st.write("---")
    if os.path.exists("exports/tables/database_validation_report.csv"):
        st.subheader("1. Core Database Validation Audit Logs")
        st.dataframe(pd.read_csv("exports/tables/database_validation_report.csv"), use_container_width=True, hide_index=True)
    if os.path.exists("exports/tables/missing_value_analysis.csv"):
        st.subheader("2. Missing Field Structural Profiling Logs")
        st.dataframe(pd.read_csv("exports/tables/missing_value_analysis.csv"), use_container_width=True, hide_index=True)

# --- PAGE 5: INTERACTIVE CATALOG EXPLORER ---
elif page_selection == "Interactive Catalog Explorer":
    st.title("🔍 Interactive Inventory Catalog Search engine")
    st.write("---")
    
    # Dynamic Live DB Selection Extraction Query
    df_catalog = pd.read_sql_query("SELECT title, release_year, rental_duration, rental_rate, replacement_cost, rating FROM film;", engine)
    
    # Adding interactive sidebar/page filtration widgets
    selected_rating = st.selectbox("Select Target Movie Content Rating Filter Code:", ["ALL"] + list(df_catalog['rating'].unique()))
    max_cost = st.slider("Select Maximum Allowable Asset Replacement Cost ($):", min_value=9.99, max_value=29.99, value=29.99, step=1.0)
    
    # Filter the data frame dynamically on user slider interaction
    df_filtered = df_catalog[df_catalog['replacement_cost'] <= max_cost]
    if selected_rating != "ALL":
        df_filtered = df_filtered[df_filtered['rating'] == selected_rating]
        
    st.write(f"Displaying **{len(df_filtered)}** film titles matching your custom search constraints:")
    st.dataframe(df_filtered, use_container_width=True, hide_index=True)