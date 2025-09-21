import streamlit as st
import polars as pl
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from datetime import datetime
import logging

# Import our custom modules
from config import APP_TITLE, APP_ICON, PAGE_LAYOUT
from utils import DataLoader, DataProcessor, UIHelpers, validate_data_integrity
from styles import get_custom_css, get_metric_card_html, get_info_box_html

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Page config
st.set_page_config(
    page_title=APP_TITLE,
    page_icon=APP_ICON,
    layout=PAGE_LAYOUT,
    initial_sidebar_state="expanded"
)

# Apply custom CSS
st.markdown(get_custom_css(), unsafe_allow_html=True)

def load_and_validate_data():
    """Load and validate data with comprehensive error handling"""
    with st.spinner("Loading data..."):
        df = DataLoader.load_data()
        
        if df is None:
            st.error("❌ Failed to load data. Please ensure the database exists.")
            st.info("💡 Run `python generate_data.py` to create the database.")
            return None, None
        
        # Validate data integrity
        validation_issues = validate_data_integrity(df)
        
        if validation_issues:
            st.warning("⚠️ Data validation issues detected:")
            for issue in validation_issues:
                st.write(f"• {issue}")
        
        # Get filter options
        filter_options = DataLoader.get_filter_options(df)
        
        return df, filter_options

def main():
    st.markdown('<h1 class="main-header">🧠 Mental Health Analytics Dashboard</h1>', unsafe_allow_html=True)
    
    # Load and validate data
    df, filter_options = load_and_validate_data()
    
    if df is None:
        return
    
    # Sidebar filters
    st.sidebar.header("🔍 Data Filters")
    
    # Age filter
    age_range = st.sidebar.slider(
        "Age Range",
        min_value=filter_options['age_range'][0],
        max_value=filter_options['age_range'][1],
        value=filter_options['age_range']
    )
    
    # Gender filter
    selected_genders = st.sidebar.multiselect(
        "Gender",
        options=filter_options['genders'],
        default=filter_options['genders']
    )
    
    # Condition filter
    selected_conditions = st.sidebar.multiselect(
        "Primary Condition",
        options=filter_options['conditions'],
        default=filter_options['conditions']
    )
    
    # Apply filters
    filtered_df = DataProcessor.apply_filters(df, age_range, selected_genders, selected_conditions)
    
    # Convert to pandas for plotting
    filtered_pd = filtered_df.to_pandas()
    
    if len(filtered_pd) == 0:
        st.warning("No data matches the selected filters.")
        return
    
    # Key Metrics using Polars
    st.subheader("📊 Key Metrics")
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        total_patients = filtered_df.height
        st.markdown(f'<div class="metric-card"><h3>{total_patients}</h3><p>Total Patients</p></div>', unsafe_allow_html=True)
    
    with col2:
        avg_anxiety = filtered_df.select(pl.col("anxiety_score").mean()).item()
        st.markdown(f'<div class="metric-card"><h3>{avg_anxiety:.1f}</h3><p>Avg Anxiety</p></div>', unsafe_allow_html=True)
    
    with col3:
        avg_depression = filtered_df.select(pl.col("depression_score").mean()).item()
        st.markdown(f'<div class="metric-card"><h3>{avg_depression:.1f}</h3><p>Avg Depression</p></div>', unsafe_allow_html=True)
    
    with col4:
        avg_qol = filtered_df.select(pl.col("quality_of_life").mean()).item()
        st.markdown(f'<div class="metric-card"><h3>{avg_qol:.1f}</h3><p>Avg Quality of Life</p></div>', unsafe_allow_html=True)
    
    with col5:
        therapy_rate = (filtered_df.filter(pl.col("therapy_sessions") > 0).height / total_patients * 100) if total_patients > 0 else 0
        st.markdown(f'<div class="metric-card"><h3>{therapy_rate:.1f}%</h3><p>In Therapy</p></div>', unsafe_allow_html=True)
    
    # Visualizations
    col1, col2 = st.columns(2)
    
    with col1:
        # Condition Distribution using Polars
        st.subheader("🎯 Condition Distribution")
        condition_counts = (
            filtered_df
            .group_by("primary_condition")
            .agg(pl.count().alias("count"))
            .sort("count", descending=True)
            .to_pandas()
        )
        
        fig_pie = px.pie(
            condition_counts,
            values='count',
            names='primary_condition',
            title="Mental Health Conditions Distribution"
        )
        st.plotly_chart(fig_pie, use_container_width=True)
    
    with col2:
        # Age Distribution
        st.subheader("👥 Age Distribution by Gender")
        fig_hist = px.histogram(
            filtered_pd,
            x='age',
            color='gender',
            title="Age Distribution by Gender",
            nbins=15
        )
        st.plotly_chart(fig_hist, use_container_width=True)
    
    # Mental Health Analysis
    col1, col2 = st.columns(2)
    
    with col1:
        # Scatter plot
        st.subheader("🧠 Anxiety vs Depression")
        fig_scatter = px.scatter(
            filtered_pd,
            x='anxiety_score',
            y='depression_score',
            color='primary_condition',
            size='quality_of_life',
            title="Mental Health Scores Relationship"
        )
        st.plotly_chart(fig_scatter, use_container_width=True)
    
    with col2:
        # Treatment Analysis using Polars
        st.subheader("💊 Treatment Effectiveness")
        treatment_data = (
            filtered_df
            .group_by(["medication", "primary_condition"])
            .agg([
                pl.col("quality_of_life").mean().alias("avg_qol"),
                pl.count().alias("count")
            ])
            .filter(pl.col("count") >= 3)  # Only show conditions with enough data
            .to_pandas()
        )
        
        if len(treatment_data) > 0:
            fig_treatment = px.bar(
                treatment_data,
                x='primary_condition',
                y='avg_qol',
                color='medication',
                title="Quality of Life by Condition and Medication",
                barmode='group'
            )
            fig_treatment.update_xaxes(tickangle=45)
            st.plotly_chart(fig_treatment, use_container_width=True)
        else:
            st.info("Not enough data for treatment analysis with current filters.")
    
    # Lifestyle Analysis
    col1, col2 = st.columns(2)
    
    with col1:
        # Exercise vs Mental Health using Polars aggregation
        st.subheader("🏃‍♀️ Exercise Impact")
        
        # Create exercise categories using Polars
        exercise_analysis = (
            filtered_df
            .with_columns([
                pl.when(pl.col("exercise_hours_week") >= 10).then(pl.lit("High"))
                .when(pl.col("exercise_hours_week") >= 5).then(pl.lit("Medium"))
                .otherwise(pl.lit("Low")).alias("exercise_category")
            ])
            .group_by("exercise_category")
            .agg([
                pl.col("anxiety_score").mean().alias("avg_anxiety"),
                pl.col("depression_score").mean().alias("avg_depression"),
                pl.col("quality_of_life").mean().alias("avg_qol")
            ])
            .to_pandas()
        )
        
        fig_exercise = px.bar(
            exercise_analysis,
            x='exercise_category',
            y=['avg_anxiety', 'avg_depression', 'avg_qol'],
            title="Mental Health Scores by Exercise Level",
            barmode='group'
        )
        st.plotly_chart(fig_exercise, use_container_width=True)
    
    with col2:
        # Sleep Analysis
        st.subheader("😴 Sleep Quality Impact")
        fig_sleep = px.scatter(
            filtered_pd,
            x='sleep_hours_avg',
            y='quality_of_life',
            color='stress_level',
            title="Sleep vs Quality of Life",
            color_continuous_scale='Viridis'
        )
        st.plotly_chart(fig_sleep, use_container_width=True)
    
    # Time Series Analysis using Polars
    st.subheader("📈 Monthly Trends")
    
    monthly_data = (
        filtered_df
        .with_columns([
            pl.col("assessment_date").dt.strftime("%Y-%m").alias("month_year")
        ])
        .group_by("month_year")
        .agg([
            pl.col("anxiety_score").mean().alias("avg_anxiety"),
            pl.col("depression_score").mean().alias("avg_depression"),
            pl.col("quality_of_life").mean().alias("avg_qol"),
            pl.count().alias("assessments")
        ])
        .sort("month_year")
        .to_pandas()
    )
    
    fig_trends = px.line(
        monthly_data,
        x='month_year',
        y=['avg_anxiety', 'avg_depression', 'avg_qol'],
        title="Mental Health Trends Over Time"
    )
    fig_trends.update_xaxes(tickangle=45)
    st.plotly_chart(fig_trends, use_container_width=True)
    
    # Correlation Analysis
    st.subheader("🔥 Correlation Matrix")
    numeric_cols = ['anxiety_score', 'depression_score', 'stress_level', 
                   'therapy_sessions', 'exercise_hours_week', 'sleep_hours_avg', 'quality_of_life']
    
    # Use Polars to select numeric columns, then convert to pandas for correlation
    corr_data = filtered_df.select(numeric_cols).to_pandas()
    corr_matrix = corr_data.corr()
    
    fig_heatmap = px.imshow(
        corr_matrix,
        text_auto=True,
        aspect="auto",
        title="Correlation Between Mental Health Metrics",
        color_continuous_scale="RdBu_r"
    )
    st.plotly_chart(fig_heatmap, use_container_width=True)
    
    # Summary Statistics using Polars
    st.subheader("📊 Summary Statistics (Powered by Polars)")
    if st.checkbox("Show Polars-generated statistics"):
        # Use Polars describe method
        stats_df = filtered_df.select(numeric_cols).describe().to_pandas()
        st.dataframe(stats_df, use_container_width=True)
    
    # Raw Data
    st.subheader("📋 Raw Data")
    if st.checkbox("Show raw data"):
        st.dataframe(filtered_pd, use_container_width=True)
    
    # Download functionality
    col1, col2 = st.columns(2)
    
    with col1:
        csv = filtered_pd.to_csv(index=False)
        st.download_button(
            label="📥 Download Filtered Data (CSV)",
            data=csv,
            file_name=f'mental_health_polars_{datetime.now().strftime("%Y%m%d")}.csv',
            mime='text/csv'
        )
    
    with col2:
        # Show Polars performance info
        st.info(f"🚀 Processed {total_patients} rows using Polars for fast analytics!")

if __name__ == "__main__":
    main()