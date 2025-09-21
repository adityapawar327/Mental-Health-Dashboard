# Mental Health Analytics Dashboard with Polars 🧠

A modern, high-performance dashboard for analyzing mental health data using **Polars**, Streamlit, and Plotly. This project demonstrates the power of Polars for fast data processing and analysis with a modular, production-ready architecture.

## Why Polars?

I'm testing **Polars** as a faster alternative to Pandas for data processing. Polars offers:

- **Lightning-fast performance** - Up to 10x faster than Pandas
- **Memory efficiency** - Better memory usage for large datasets
- **Lazy evaluation** - Optimized query execution
- **Modern API** - Clean, expressive syntax
- **Multi-threading** - Built-in parallel processing

## Features

- **High-Performance Data Processing**: Powered by Polars for blazing-fast analytics
- **Advanced Visualizations**: Modern charts using Plotly with custom styling
- **Real-time Filtering**: Dynamic filters with instant updates
- **Comprehensive Analysis**:
  - Mental health severity categorization
  - Treatment effectiveness analysis
  - Advanced lifestyle impact scoring
  - Risk assessment matrix
  - Multi-dimensional correlation analysis
- **Synthetic Data**: 1000 rows of realistic mental health data
- **Export Functionality**: Download filtered data and statistics

## Data Schema

The dashboard analyzes 13 columns of mental health data:

- `patient_id`: Unique identifier (P0001-P1000)
- `age`: Patient age (18-80)
- `gender`: Male/Female/Non-binary/Prefer not to say
- `primary_condition`: ADHD/Anxiety/Depression/Bipolar/PTSD/None
- `anxiety_score`: Anxiety level (1-10)
- `depression_score`: Depression level (1-10)
- `stress_level`: Stress level (1-10)
- `therapy_sessions`: Number of therapy sessions per year
- `medication`: Yes/No medication usage
- `exercise_hours_week`: Weekly exercise hours
- `sleep_hours_avg`: Average daily sleep hours
- `quality_of_life`: Quality of life score (1-10)
- `assessment_date`: Date of assessment (2-year range)

## Quick Start

1. **Clone and setup**:

```bash
git clone <repository-url>
cd mental-health-dashboard
```

2. **Install dependencies**:

```bash
pip install -r requirements.txt
```

3. **Generate synthetic data**:

```bash
python generate_data.py
```

4. **Launch the dashboard**:

```bash
streamlit run dashboard.py
```

The dashboard will open in your browser at `http://localhost:8501`

## Dashboard Features

### 📊 Advanced Analytics

- **High Anxiety Rate**: Percentage of patients with severe anxiety
- **Treatment Metrics**: Average therapy sessions and medication rates
- **Quality of Life**: Distribution of life satisfaction scores
- **Risk Assessment**: Automated risk categorization

### 🎯 Advanced Visualizations

- **Treemap**: Mental health severity combinations
- **Sunburst Chart**: Risk level distribution by treatment
- **Multi-metric Scatter**: Lifestyle impact scoring
- **Treatment Effectiveness**: Quality of life by condition and medication

### 🧠 Polars-Powered Analysis

- **Fast Aggregations**: Lightning-fast group-by operations
- **Lazy Evaluation**: Optimized query execution
- **Memory Efficiency**: Handle large datasets efficiently
- **Advanced Filtering**: Complex multi-condition filters

### 📈 Time Series Analysis

- **Multi-panel Dashboard**: Anxiety, depression, QoL, and volume trends
- **Rolling Averages**: Smoothed trend analysis
- **Assessment Volume**: Patient engagement tracking

## Technology Stack

- **Data Processing**: **Polars** (primary), Pandas (for Plotly compatibility)
- **Frontend**: Streamlit with custom CSS gradients and modular components
- **Visualizations**: Plotly Express & Graph Objects
- **Database**: SQLite with optimized queries
- **Data Generation**: Faker library for realistic synthetic data
- **Architecture**: Modular design with separate config, utils, and styles modules
- **Caching**: Streamlit caching for optimal performance

## Polars Performance Benefits

This dashboard showcases Polars advantages:

1. **Fast Filtering**: Multi-condition filters execute instantly
2. **Efficient Aggregations**: Group-by operations are optimized
3. **Memory Usage**: Better handling of the 1000-row dataset
4. **Query Optimization**: Lazy evaluation reduces computation
5. **Type Safety**: Strong typing prevents runtime errors

## Usage Tips

1. **Filters**: Use sidebar filters to slice data by demographics
2. **Interactivity**: Hover over charts for detailed tooltips
3. **Export**: Download both raw data and statistical summaries
4. **Performance**: Notice the fast response times powered by Polars
5. **Analysis**: Explore the advanced risk assessment and lifestyle scoring

## Sample Insights

The Polars-powered analysis reveals:

- **Treatment Patterns**: Medication effectiveness varies by condition
- **Lifestyle Impact**: Exercise and sleep strongly correlate with mental health
- **Risk Factors**: High anxiety/depression combinations identify at-risk patients
- **Temporal Trends**: Seasonal patterns in mental health assessments
- **Demographics**: Age and gender distributions across conditions

## Performance Comparison

While this dataset is small (1000 rows), Polars shows its potential:

- **Faster startup**: Quick data loading and processing
- **Responsive filtering**: Instant filter updates
- **Memory efficiency**: Lower memory footprint
- **Scalability**: Ready for larger datasets (10K+ rows)

## Project Structure

```
├── dashboard.py          # Main Streamlit application
├── generate_data.py      # Synthetic data generation
├── config.py            # Configuration settings
├── utils.py             # Data loading and processing utilities
├── styles.py            # CSS styling and UI components
├── requirements.txt     # Python dependencies
├── mental_health.db     # SQLite database (generated)
└── README.md           # Project documentation
```

## Key Features

- **Modular Architecture**: Clean separation of concerns with dedicated modules
- **Data Validation**: Comprehensive data integrity checks
- **Error Handling**: Robust error handling with user-friendly messages
- **Performance Optimization**: Streamlit caching and Polars efficiency
- **Responsive Design**: Modern UI with gradient themes and hover effects

## Next Steps

Future enhancements could include:

- Larger synthetic datasets (10K+ rows) to showcase Polars performance
- Real-time data streaming capabilities
- Advanced ML predictions using Polars
- Integration with other modern data tools
- Docker containerization for easy deployment
- Unit tests and CI/CD pipeline
