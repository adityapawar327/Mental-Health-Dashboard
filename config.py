# Configuration settings for the Mental Health Dashboard

import os
from pathlib import Path

# Database settings
DATABASE_PATH = "mental_health.db"
DATABASE_TABLE = "mental_health_data"

# App settings
APP_TITLE = "Mental Health Analytics Dashboard"
APP_ICON = "🧠"
PAGE_LAYOUT = "wide"

# Data generation settings
DEFAULT_ROWS = 1000
MIN_AGE = 18
MAX_AGE = 80

# Chart settings
DEFAULT_COLOR_PALETTE = "viridis"
CHART_HEIGHT = 400

# Performance settings
CACHE_TTL = 3600  # 1 hour in seconds

# Styling
GRADIENT_COLORS = {
    "primary": "linear-gradient(90deg, #667eea 0%, #764ba2 100%)",
    "secondary": "linear-gradient(135deg, #667eea 0%, #764ba2 100%)",
    "accent": "linear-gradient(45deg, #f093fb 0%, #f5576c 100%)"
}

# Export settings
EXPORT_DATE_FORMAT = "%Y%m%d_%H%M%S"