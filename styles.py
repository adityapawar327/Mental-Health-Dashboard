# CSS styles for the Mental Health Dashboard

from config import GRADIENT_COLORS

def get_custom_css():
    """Return custom CSS styles"""
    return f"""
<style>
    /* Main header styling */
    .main-header {{
        font-size: 2.5rem;
        font-weight: bold;
        background: {GRADIENT_COLORS['primary']};
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 2rem;
        padding: 1rem 0;
    }}
    
    /* Metric cards */
    .metric-card {{
        background: {GRADIENT_COLORS['secondary']};
        padding: 1.5rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin: 0.5rem 0;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        transition: transform 0.2s ease;
    }}
    
    .metric-card:hover {{
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(0, 0, 0, 0.15);
    }}
    
    .metric-card h3 {{
        margin: 0;
        font-size: 2rem;
        font-weight: bold;
    }}
    
    .metric-card p {{
        margin: 0.5rem 0 0 0;
        font-size: 0.9rem;
        opacity: 0.9;
    }}
    
    /* Section headers */
    .section-header {{
        background: {GRADIENT_COLORS['accent']};
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: bold;
        font-size: 1.3rem;
        margin: 2rem 0 1rem 0;
    }}
    
    /* Sidebar styling */
    .css-1d391kg {{
        background: linear-gradient(180deg, #f8f9fa 0%, #e9ecef 100%);
    }}
    
    /* Info boxes */
    .info-box {{
        background: linear-gradient(135deg, #e3f2fd 0%, #bbdefb 100%);
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #2196f3;
        margin: 1rem 0;
    }}
    
    .warning-box {{
        background: linear-gradient(135deg, #fff3e0 0%, #ffcc02 100%);
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #ff9800;
        margin: 1rem 0;
    }}
    
    .error-box {{
        background: linear-gradient(135deg, #ffebee 0%, #ffcdd2 100%);
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #f44336;
        margin: 1rem 0;
    }}
    
    /* Chart containers */
    .chart-container {{
        background: white;
        padding: 1rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
        margin: 1rem 0;
    }}
    
    /* Download buttons */
    .download-section {{
        background: linear-gradient(135deg, #f5f5f5 0%, #eeeeee 100%);
        padding: 1.5rem;
        border-radius: 10px;
        margin: 2rem 0;
        text-align: center;
    }}
    
    /* Performance indicator */
    .performance-indicator {{
        background: {GRADIENT_COLORS['accent']};
        color: white;
        padding: 0.5rem 1rem;
        border-radius: 20px;
        font-size: 0.8rem;
        display: inline-block;
        margin: 0.5rem 0;
    }}
    
    /* Data validation alerts */
    .validation-alert {{
        background: #fff3cd;
        border: 1px solid #ffeaa7;
        color: #856404;
        padding: 1rem;
        border-radius: 5px;
        margin: 1rem 0;
    }}
    
    /* Loading spinner */
    .loading-spinner {{
        display: inline-block;
        width: 20px;
        height: 20px;
        border: 3px solid #f3f3f3;
        border-top: 3px solid #667eea;
        border-radius: 50%;
        animation: spin 1s linear infinite;
    }}
    
    @keyframes spin {{
        0% {{ transform: rotate(0deg); }}
        100% {{ transform: rotate(360deg); }}
    }}
    
    /* Responsive adjustments */
    @media (max-width: 768px) {{
        .main-header {{
            font-size: 2rem;
        }}
        
        .metric-card {{
            padding: 1rem;
        }}
        
        .metric-card h3 {{
            font-size: 1.5rem;
        }}
    }}
    
    /* Hide Streamlit default elements */
    #MainMenu {{visibility: hidden;}}
    footer {{visibility: hidden;}}
    header {{visibility: hidden;}}
    
    /* Custom scrollbar */
    ::-webkit-scrollbar {{
        width: 8px;
    }}
    
    ::-webkit-scrollbar-track {{
        background: #f1f1f1;
        border-radius: 10px;
    }}
    
    ::-webkit-scrollbar-thumb {{
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
    }}
    
    ::-webkit-scrollbar-thumb:hover {{
        background: linear-gradient(180deg, #5a6fd8 0%, #6a4190 100%);
    }}
</style>
"""

def get_loading_html():
    """Return loading spinner HTML"""
    return """
    <div style="text-align: center; padding: 2rem;">
        <div class="loading-spinner"></div>
        <p style="margin-top: 1rem;">Loading data...</p>
    </div>
    """

def get_metric_card_html(value, title, format_str="{:.1f}", icon="📊"):
    """Generate metric card HTML"""
    formatted_value = format_str.format(value) if isinstance(value, (int, float)) else str(value)
    return f"""
    <div class="metric-card">
        <div style="font-size: 1.5rem; margin-bottom: 0.5rem;">{icon}</div>
        <h3>{formatted_value}</h3>
        <p>{title}</p>
    </div>
    """

def get_info_box_html(message, box_type="info"):
    """Generate info box HTML"""
    icons = {
        "info": "ℹ️",
        "warning": "⚠️", 
        "error": "❌",
        "success": "✅"
    }
    
    icon = icons.get(box_type, "ℹ️")
    css_class = f"{box_type}-box"
    
    return f"""
    <div class="{css_class}">
        <strong>{icon} {message}</strong>
    </div>
    """