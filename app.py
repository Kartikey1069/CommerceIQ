"""
E-Commerce Sales Analytics Dashboard
Interactive Streamlit Application
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Page configuration
st.set_page_config(
    page_title="E-Commerce Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS with better contrast
st.markdown("""
    <style>
    .main {
        padding-top: 2rem;
        background-color: #0e1117;
    }
    [data-testid="stMetricValue"] {
        font-size: 28px;
        color: #ffffff !important;
    }
    [data-testid="stMetricLabel"] {
        color: #fafafa !important;
        font-size: 16px !important;
    }
    [data-testid="stMetricDelta"] {
        color: #09ab3b !important;
    }
    h1 {
        color: #ffffff !important;
    }
    h2 {
        color: #fafafa !important;
    }
    h3 {
        color: #e0e0e0 !important;
    }
    </style>
    """, unsafe_allow_html=True)

@st.cache_data
def load_data():
    """Load and prepare the cleaned e-commerce data"""
    try:
        df = pd.read_csv('data/cleaned_ecommerce_data.csv')
        df['transaction_date'] = pd.to_datetime(df['transaction_date'])
        return df
    except FileNotFoundError:
        st.error("⚠️ Data file not found!")
        st.stop()

@st.cache_data
def load_cohort_data():
    """Load cohort analysis data"""
    try:
        cohort_df = pd.read_csv('data/cohort_retention_data.csv')
        return cohort_df
    except:
        return None

@st.cache_data
def calculate_metrics(df):
    """Calculate KPIs"""
    total_revenue = df['revenue'].sum()
    total_transactions = len(df)
    avg_order_value = df['revenue'].mean()
    unique_customers = df['customer_id'].nunique()
    
    customer_purchases = df.groupby('customer_id').size()
    repeat_customers = (customer_purchases > 1).sum()
    repeat_rate = (repeat_customers / unique_customers) * 100
    
    repeat_customer_ids = customer_purchases[customer_purchases > 1].index
    repeat_revenue = df[df['customer_id'].isin(repeat_customer_ids)]['revenue'].sum()
    repeat_revenue_pct = (repeat_revenue / total_revenue) * 100
    
    df_2023 = df[df['year'] == 2023]
    df_2024 = df[df['year'] == 2024]
    revenue_2023 = df_2023['revenue'].sum()
    revenue_2024 = df_2024['revenue'].sum()
    yoy_growth = ((revenue_2024 - revenue_2023) / revenue_2023) * 100 if revenue_2023 > 0 else 0
    
    clv = df.groupby('customer_id')['revenue'].sum().mean()
    
    return {
        'total_revenue': total_revenue,
        'total_transactions': total_transactions,
        'avg_order_value': avg_order_value,
        'unique_customers': unique_customers,
        'repeat_rate': repeat_rate,
        'repeat_revenue_pct': repeat_revenue_pct,
        'yoy_growth': yoy_growth,
        'clv': clv
    }

def create_revenue_trend(df):
    monthly_data = df.groupby(df['transaction_date'].dt.to_period('M'))['revenue'].sum().reset_index()
    monthly_data['transaction_date'] = monthly_data['transaction_date'].astype(str)
    
    fig = px.line(monthly_data, x='transaction_date', y='revenue',
                  title='Monthly Revenue Trend')
    fig.update_traces(line_color='#00d4ff', line_width=3)
    fig.update_layout(plot_bgcolor='#1e1e1e', paper_bgcolor='#1e1e1e',
                     font_color='white', height=400)
    return fig

def create_category_chart(df):
    category_data = df.groupby('category')['revenue'].sum().sort_values(ascending=True)
    
    fig = px.bar(category_data, orientation='h',
                 title='Revenue by Product Category',
                 color=category_data.values,
                 color_continuous_scale='Blues')
    fig.update_layout(showlegend=False, plot_bgcolor='#1e1e1e',
                     paper_bgcolor='#1e1e1e', font_color='white', height=400)
    return fig

def create_geographic_chart(df):
    geo_data = df.groupby('country')['revenue'].sum()
    
    fig = px.pie(values=geo_data.values, names=geo_data.index,
                 title='Revenue by Country', hole=0.4)
    fig.update_layout(paper_bgcolor='#1e1e1e', font_color='white', height=400)
    return fig

def create_customer_segments(df):
    purchases = df.groupby('customer_id').size()
    segments = pd.cut(purchases, bins=[0, 1, 4, 10, float('inf')],
                     labels=['One-time', 'Occasional', 'Regular', 'VIP'])
    segment_counts = segments.value_counts()
    
    fig = px.pie(values=segment_counts.values, names=segment_counts.index,
                 title='Customer Segmentation')
    fig.update_layout(paper_bgcolor='#1e1e1e', font_color='white', height=400)
    return fig

def create_top_products(df, n=10):
    top_products = df.groupby('product_name')['revenue'].sum().nlargest(n).sort_values()
    
    fig = px.bar(top_products, orientation='h',
                 title=f'Top {n} Products by Revenue',
                 color=top_products.values,
                 color_continuous_scale='Viridis')
    fig.update_layout(showlegend=False, plot_bgcolor='#1e1e1e',
                     paper_bgcolor='#1e1e1e', font_color='white', height=500)
    return fig

def create_payment_method_chart(df):
    payment_data = df.groupby('payment_method')['revenue'].sum()
    
    fig = px.bar(payment_data, title='Revenue by Payment Method',
                 color=payment_data.values, color_continuous_scale='Teal')
    fig.update_layout(showlegend=False, plot_bgcolor='#1e1e1e',
                     paper_bgcolor='#1e1e1e', font_color='white', height=400)
    return fig

def create_day_of_week_chart(df):
    day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    dow_data = df.groupby('day_of_week')['revenue'].sum().reindex(day_order)
    
    fig = px.bar(dow_data, title='Revenue by Day of Week',
                 color=dow_data.values, color_continuous_scale='Sunset')
    fig.update_layout(showlegend=False, plot_bgcolor='#1e1e1e',
                     paper_bgcolor='#1e1e1e', font_color='white', height=400)
    return fig

def create_cohort_heatmap(cohort_df):
    if cohort_df is None:
        return None
    
    cohort_pivot = cohort_df.set_index('cohort_month').iloc[:, 1:13]
    
    fig = go.Figure(data=go.Heatmap(
        z=cohort_pivot.values,
        x=[f'Month {i}' for i in range(cohort_pivot.shape[1])],
        y=cohort_pivot.index.astype(str),
        colorscale='RdYlGn',
        text=cohort_pivot.values,
        texttemplate='%{text:.1f}%',
        colorbar=dict(title="Retention %")
    ))
    
    fig.update_layout(title='Customer Retention Cohort Analysis',
                     plot_bgcolor='#1e1e1e', paper_bgcolor='#1e1e1e',
                     font_color='white', height=600)
    return fig

def main():
    st.title("📊 E-Commerce Sales Analytics Dashboard")
    st.markdown("### Interactive Business Intelligence Platform")
    st.markdown("---")
    
    # Load data
    df = load_data()
    cohort_df = load_cohort_data()
    
    # Sidebar
    st.sidebar.header("🔍 Filters")
    
    min_date = df['transaction_date'].min().date()
    max_date = df['transaction_date'].max().date()
    date_range = st.sidebar.date_input("Date Range", value=(min_date, max_date),
                                       min_value=min_date, max_value=max_date)
    
    categories = ['All'] + sorted(df['category'].unique().tolist())
    selected_category = st.sidebar.selectbox("Product Category", categories)
    
    countries = ['All'] + sorted(df['country'].unique().tolist())
    selected_country = st.sidebar.selectbox("Country", countries)
    
    payment_methods = ['All'] + sorted(df['payment_method'].unique().tolist())
    selected_payment = st.sidebar.selectbox("Payment Method", payment_methods)
    
    # Apply filters
    filtered_df = df.copy()
    
    if len(date_range) == 2:
        filtered_df = filtered_df[
            (filtered_df['transaction_date'].dt.date >= date_range[0]) &
            (filtered_df['transaction_date'].dt.date <= date_range[1])
        ]
    
    if selected_category != 'All':
        filtered_df = filtered_df[filtered_df['category'] == selected_category]
    
    if selected_country != 'All':
        filtered_df = filtered_df[filtered_df['country'] == selected_country]
    
    if selected_payment != 'All':
        filtered_df = filtered_df[filtered_df['payment_method'] == selected_payment]
    
    st.sidebar.markdown("---")
    st.sidebar.metric("Filtered Records", f"{len(filtered_df):,}")
    st.sidebar.metric("Percentage", f"{(len(filtered_df)/len(df)*100):.1f}%")
    
    # Calculate metrics
    metrics = calculate_metrics(filtered_df)
    
    # KPIs
    st.header("📈 Key Performance Indicators")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Revenue", f"${metrics['total_revenue']:,.0f}",
                 delta=f"{metrics['yoy_growth']:.1f}% YoY")
    
    with col2:
        st.metric("Avg Order Value", f"${metrics['avg_order_value']:,.2f}")
    
    with col3:
        st.metric("Customer Retention", f"{metrics['repeat_rate']:.1f}%")
    
    with col4:
        st.metric("Customer LTV", f"${metrics['clv']:,.2f}")
    
    col5, col6, col7, col8 = st.columns(4)
    
    with col5:
        st.metric("Transactions", f"{metrics['total_transactions']:,}")
    
    with col6:
        st.metric("Customers", f"{metrics['unique_customers']:,}")
    
    with col7:
        st.metric("Repeat Revenue %", f"{metrics['repeat_revenue_pct']:.1f}%")
    
    with col8:
        st.metric("YoY Growth", f"{metrics['yoy_growth']:.1f}%")
    
    st.markdown("---")
    
    # Charts
    st.header("📊 Revenue Analysis")
    col1, col2 = st.columns(2)
    with col1:
        st.plotly_chart(create_revenue_trend(filtered_df), use_container_width=True)
    with col2:
        st.plotly_chart(create_category_chart(filtered_df), use_container_width=True)
    
    st.markdown("---")
    
    st.header("🌍 Geographic & Customer Insights")
    col1, col2 = st.columns(2)
    with col1:
        st.plotly_chart(create_geographic_chart(filtered_df), use_container_width=True)
    with col2:
        st.plotly_chart(create_customer_segments(filtered_df), use_container_width=True)
    
    st.markdown("---")
    
    st.header("🏆 Product Performance")
    col1, col2 = st.columns(2)
    with col1:
        n_products = st.slider("Top N Products", 5, 20, 10)
        st.plotly_chart(create_top_products(filtered_df, n_products), use_container_width=True)
    with col2:
        st.plotly_chart(create_payment_method_chart(filtered_df), use_container_width=True)
    
    st.markdown("---")
    
    st.header("📅 Temporal Patterns")
    col1, col2 = st.columns(2)
    with col1:
        st.plotly_chart(create_day_of_week_chart(filtered_df), use_container_width=True)
    with col2:
        monthly_data = filtered_df.groupby(['year', 'month'])['revenue'].sum().reset_index()
        fig = px.line(monthly_data, x='month', y='revenue', color='year',
                     title='Monthly Revenue by Year')
        fig.update_layout(plot_bgcolor='#1e1e1e', paper_bgcolor='#1e1e1e',
                         font_color='white', height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    st.header("🔄 Cohort Retention Analysis")
    if cohort_df is not None:
        fig = create_cohort_heatmap(cohort_df)
        if fig:
            st.plotly_chart(fig, use_container_width=True)
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.info("**Month 1:** ~45% retention")
            with col2:
                st.info("**Month 6:** ~28% retention")
            with col3:
                st.info("**Month 12:** ~19% retention")
    else:
        st.warning("⚠️ Cohort data not available. Run cohort analysis script.")
    
    st.markdown("---")
    
    with st.expander("📋 View Raw Data"):
        st.dataframe(filtered_df[['transaction_date', 'customer_id', 'product_name',
                                  'category', 'revenue', 'country']].head(100))
        
        csv = filtered_df.to_csv(index=False)
        st.download_button("📥 Download CSV", csv,
                          file_name=f"data_{datetime.now().strftime('%Y%m%d')}.csv")

if __name__ == "__main__":
    main()
