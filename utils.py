# Utility functions for the Mental Health Dashboard

import polars as pl
import pandas as pd
import sqlite3
import streamlit as st
from datetime import datetime
from typing import Optional, List, Tuple
import logging
from config import DATABASE_PATH, DATABASE_TABLE

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DataLoader:
    """Handles data loading and caching operations"""
    
    @staticmethod
    @st.cache_data(ttl=3600)
    def load_data() -> Optional[pl.DataFrame]:
        """Load data using Polars with error handling"""
        try:
            # Check if database exists
            if not DATABASE_PATH or not pd.io.common.file_exists(DATABASE_PATH):
                logger.error(f"Database file {DATABASE_PATH} not found")
                return None
            
            # Define expected columns explicitly
            expected_cols = [
                'patient_id', 'age', 'gender', 'primary_condition', 
                'anxiety_score', 'depression_score', 'stress_level', 
                'therapy_sessions', 'medication', 'exercise_hours_week', 
                'sleep_hours_avg', 'quality_of_life', 'assessment_date'
            ]
            
            # Use explicit column selection to avoid any duplicate issues
            conn = sqlite3.connect(DATABASE_PATH)
            col_list = ', '.join(expected_cols)
            pd_df = pd.read_sql_query(f"SELECT {col_list} FROM {DATABASE_TABLE}", conn)
            conn.close()
            
            if pd_df.empty:
                logger.warning("Database table is empty")
                return None
            
            # Ensure no duplicate columns (shouldn't happen with explicit selection)
            if pd_df.columns.duplicated().any():
                logger.warning("Duplicate columns detected, removing duplicates")
                pd_df = pd_df.loc[:, ~pd_df.columns.duplicated()]
            
            # Reset index to avoid any index issues
            pd_df = pd_df.reset_index(drop=True)
            
            # Convert to Polars with explicit column mapping to avoid any conversion issues
            try:
                # Create Polars DataFrame with explicit schema
                df = pl.DataFrame({
                    'patient_id': pd_df['patient_id'].astype(str),
                    'age': pd_df['age'].astype(int),
                    'gender': pd_df['gender'].astype(str),
                    'primary_condition': pd_df['primary_condition'].astype(str),
                    'anxiety_score': pd_df['anxiety_score'].astype(int),
                    'depression_score': pd_df['depression_score'].astype(int),
                    'stress_level': pd_df['stress_level'].astype(int),
                    'therapy_sessions': pd_df['therapy_sessions'].astype(int),
                    'medication': pd_df['medication'].astype(str),
                    'exercise_hours_week': pd_df['exercise_hours_week'].astype(float),
                    'sleep_hours_avg': pd_df['sleep_hours_avg'].astype(float),
                    'quality_of_life': pd_df['quality_of_life'].astype(int),
                    'assessment_date': pd_df['assessment_date'].astype(str)
                })
            except Exception as conversion_error:
                logger.error(f"Explicit Polars creation failed: {conversion_error}")
                # Fallback to from_pandas
                df = pl.from_pandas(pd_df)
            
            if df.height == 0:
                logger.warning("Database table is empty")
                return None
            
            # Convert date column with error handling
            if "assessment_date" in df.columns:
                try:
                    df = df.with_columns(
                        pl.col("assessment_date").str.to_date()
                    )
                except Exception as date_error:
                    logger.warning(f"Date conversion failed: {date_error}")
                    # Keep as string if conversion fails
            
            logger.info(f"Successfully loaded {df.height} rows with columns: {df.columns}")
            return df
            
        except Exception as e:
            logger.error(f"Error loading data: {e}")
            return None
    
    @staticmethod
    def get_filter_options(df: pl.DataFrame) -> dict:
        """Extract filter options from dataframe"""
        try:
            return {
                'age_range': (
                    int(df.select(pl.col("age").min()).item()),
                    int(df.select(pl.col("age").max()).item())
                ),
                'genders': df.select(pl.col("gender").unique()).to_series().to_list(),
                'conditions': df.select(pl.col("primary_condition").unique()).to_series().to_list()
            }
        except Exception as e:
            logger.error(f"Error getting filter options: {e}")
            return {
                'age_range': (18, 80),
                'genders': ['Male', 'Female'],
                'conditions': ['None']
            }

class DataProcessor:
    """Handles data processing and analysis operations"""
    
    @staticmethod
    def apply_filters(df: pl.DataFrame, age_range: Tuple[int, int], 
                     genders: List[str], conditions: List[str]) -> pl.DataFrame:
        """Apply filters to dataframe with validation"""
        try:
            filtered_df = df.filter(
                (pl.col("age") >= age_range[0]) & 
                (pl.col("age") <= age_range[1]) &
                (pl.col("gender").is_in(genders)) &
                (pl.col("primary_condition").is_in(conditions))
            )
            logger.info(f"Filtered data: {filtered_df.height} rows remaining")
            return filtered_df
        except Exception as e:
            logger.error(f"Error applying filters: {e}")
            return df
    
    @staticmethod
    def calculate_key_metrics(df: pl.DataFrame) -> dict:
        """Calculate key metrics with error handling"""
        try:
            total_patients = df.height
            if total_patients == 0:
                return {
                    'total_patients': 0,
                    'avg_anxiety': 0,
                    'avg_depression': 0,
                    'avg_qol': 0,
                    'therapy_rate': 0
                }
            
            metrics = {
                'total_patients': total_patients,
                'avg_anxiety': float(df.select(pl.col("anxiety_score").mean()).item()),
                'avg_depression': float(df.select(pl.col("depression_score").mean()).item()),
                'avg_qol': float(df.select(pl.col("quality_of_life").mean()).item()),
                'therapy_rate': float(df.filter(pl.col("therapy_sessions") > 0).height / total_patients * 100)
            }
            return metrics
        except Exception as e:
            logger.error(f"Error calculating metrics: {e}")
            return {
                'total_patients': 0,
                'avg_anxiety': 0,
                'avg_depression': 0,
                'avg_qol': 0,
                'therapy_rate': 0
            }
    
    @staticmethod
    def get_condition_distribution(df: pl.DataFrame) -> pl.DataFrame:
        """Get condition distribution data"""
        try:
            return (
                df
                .group_by("primary_condition")
                .agg(pl.count().alias("count"))
                .sort("count", descending=True)
            )
        except Exception as e:
            logger.error(f"Error getting condition distribution: {e}")
            return pl.DataFrame({"primary_condition": ["None"], "count": [0]})
    
    @staticmethod
    def get_treatment_analysis(df: pl.DataFrame) -> pl.DataFrame:
        """Get treatment effectiveness analysis"""
        try:
            return (
                df
                .group_by(["medication", "primary_condition"])
                .agg([
                    pl.col("quality_of_life").mean().alias("avg_qol"),
                    pl.count().alias("count")
                ])
                .filter(pl.col("count") >= 3)  # Only show conditions with enough data
            )
        except Exception as e:
            logger.error(f"Error in treatment analysis: {e}")
            return pl.DataFrame()
    
    @staticmethod
    def get_exercise_analysis(df: pl.DataFrame) -> pl.DataFrame:
        """Get exercise impact analysis"""
        try:
            return (
                df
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
            )
        except Exception as e:
            logger.error(f"Error in exercise analysis: {e}")
            return pl.DataFrame()
    
    @staticmethod
    def get_monthly_trends(df: pl.DataFrame) -> pl.DataFrame:
        """Get monthly trend analysis"""
        try:
            return (
                df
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
            )
        except Exception as e:
            logger.error(f"Error in monthly trends: {e}")
            return pl.DataFrame()

class UIHelpers:
    """UI helper functions"""
    
    @staticmethod
    def format_metric_card(value: float, title: str, format_str: str = "{:.1f}") -> str:
        """Format metric card HTML"""
        formatted_value = format_str.format(value) if isinstance(value, (int, float)) else str(value)
        return f'''
        <div class="metric-card">
            <h3>{formatted_value}</h3>
            <p>{title}</p>
        </div>
        '''
    
    @staticmethod
    def show_error_message(message: str, error_type: str = "error"):
        """Show formatted error message"""
        if error_type == "error":
            st.error(f"❌ {message}")
        elif error_type == "warning":
            st.warning(f"⚠️ {message}")
        elif error_type == "info":
            st.info(f"ℹ️ {message}")
    
    @staticmethod
    def generate_download_filename(prefix: str = "mental_health_data") -> str:
        """Generate timestamped filename for downloads"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        return f"{prefix}_{timestamp}.csv"

def validate_data_integrity(df: pl.DataFrame) -> List[str]:
    """Validate data integrity and return list of issues"""
    issues = []
    
    try:
        # Check for duplicate columns
        column_counts = {}
        for col in df.columns:
            column_counts[col] = column_counts.get(col, 0) + 1
        
        duplicate_cols = [col for col, count in column_counts.items() if count > 1]
        if duplicate_cols:
            issues.append(f"Duplicate columns detected: {duplicate_cols}")
            return issues  # Skip other checks if duplicates exist
        
        # Check for required columns
        required_cols = ['patient_id', 'age', 'gender', 'primary_condition', 
                        'anxiety_score', 'depression_score', 'quality_of_life']
        
        missing_cols = [col for col in required_cols if col not in df.columns]
        if missing_cols:
            issues.append(f"Missing required columns: {missing_cols}")
        
        # Convert to pandas for validation to avoid Polars version issues
        try:
            pd_df = df.to_pandas()
            
            # Check for null values in critical columns
            for col in required_cols:
                if col in pd_df.columns:
                    null_count = pd_df[col].isnull().sum()
                    if null_count > 0:
                        issues.append(f"Column '{col}' has {null_count} null values")
            
            # Check data ranges
            if 'age' in pd_df.columns:
                min_age, max_age = pd_df['age'].min(), pd_df['age'].max()
                if min_age < 0 or max_age > 120:
                    issues.append(f"Age values out of reasonable range: {min_age}-{max_age}")
            
            # Check score ranges (should be 1-10)
            score_cols = ['anxiety_score', 'depression_score', 'stress_level', 'quality_of_life']
            for col in score_cols:
                if col in pd_df.columns:
                    min_val, max_val = pd_df[col].min(), pd_df[col].max()
                    if min_val < 1 or max_val > 10:
                        issues.append(f"Score '{col}' out of range 1-10: {min_val}-{max_val}")
                        
        except Exception as pandas_error:
            # Fallback to basic checks without detailed validation
            issues.append(f"Could not perform detailed validation: {pandas_error}")
            if df.height == 0:
                issues.append("DataFrame is empty")
        
    except Exception as e:
        issues.append(f"Error during validation: {e}")
    
    return issues