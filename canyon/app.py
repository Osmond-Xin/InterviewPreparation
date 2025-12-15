import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
from datetime import datetime, timedelta
import random

# Page configuration
st.set_page_config(
    page_title="Canyon Entertainment Group - Data Monitoring Center",
    page_icon="🎵",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Import data simulation modules
from data_simulator import (
    get_kpi_data, get_realtime_data, get_fan_data, get_content_data,
    get_emotion_data, get_platform_data, get_prediction_data,
    get_opportunity_data, get_global_emotion_data
)

# Sidebar navigation
st.sidebar.title("🎵 Canyon Entertainment")
st.sidebar.markdown("---")

# Page navigation
pages = {
    "🏠 Dashboard": "dashboard",
    "📊 Girl Pow-R Details": "details", 
    "🎯 Opportunity Discovery": "opportunities",
    "📈 Trend Predictions": "predictions",
    "⚖️ Platform Comparison": "platforms",
    "🧠 Emotion Intelligence": "emotions"
}

selected_page = st.sidebar.radio("Select Page", list(pages.keys()))
current_page = pages[selected_page]

# Sidebar filters
st.sidebar.markdown("---")
st.sidebar.subheader("📅 Time Range")
time_range = st.sidebar.selectbox(
    "Select Time Range",
    ["Real-time", "24 Hours", "7 Days", "30 Days", "90 Days"]
)

st.sidebar.subheader("🎪 Platform Filter")
platforms = ["TikTok", "Instagram", "YouTube", "Spotify", "Facebook", "Twitter"]
selected_platforms = st.sidebar.multiselect(
    "Select Platforms",
    platforms,
    default=["TikTok", "Instagram", "YouTube", "Spotify"]
)

# Main page title
st.title("🌟 Canyon Entertainment Group")
st.markdown("**Girl Pow-R Youth Power** | Social Media Data Monitoring Center")
st.markdown("---")

# Load page content based on selection
if current_page == "dashboard":
    from pages.dashboard import show_dashboard
    show_dashboard(time_range, selected_platforms)
    
elif current_page == "details":
    from pages.details import show_details
    show_details(time_range, selected_platforms)
    
elif current_page == "opportunities":
    from pages.opportunities import show_opportunities
    show_opportunities(time_range, selected_platforms)
    
elif current_page == "predictions":
    from pages.predictions import show_predictions
    show_predictions(time_range, selected_platforms)
    
elif current_page == "platforms":
    from pages.platforms import show_platforms
    show_platforms(time_range, selected_platforms)
    
elif current_page == "emotions":
    from pages.emotions import show_emotions
    show_emotions(time_range, selected_platforms)

# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: #666; padding: 20px;'>
        <p>🎵 Canyon Entertainment Group | Powered by AI & Data Analytics</p>
        <p>Girl Pow-R Youth Power | Data Update: Real-time</p>
    </div>
    """, 
    unsafe_allow_html=True
)