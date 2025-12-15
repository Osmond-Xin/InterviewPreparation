import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
from data_simulator import get_kpi_data, get_realtime_data, get_fan_data, get_emotion_data

def show_dashboard(time_range, selected_platforms):
    """Display main dashboard page"""
    
    # Get data
    kpi_data = get_kpi_data()
    realtime_data = get_realtime_data()
    fan_data = get_fan_data()
    emotion_data = get_emotion_data()
    
    st.header("🏠 Main Dashboard")
    st.markdown("### Girl Pow-R Performance Overview")
    
    # KPI Cards Row
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="📊 Total Fans",
            value=f"{kpi_data['total_fans']:,}",
            delta=f"+{kpi_data['fan_growth']}%"
        )
        st.caption("Gen Z Users: 87%")
    
    with col2:
        st.metric(
            label="💖 Emotion Health Index",
            value=f"{kpi_data['emotion_health']}/100",
            delta=f"Joy {kpi_data['emotion_joy']}%"
        )
        st.caption("Excellent Level")
    
    with col3:
        st.metric(
            label="🚀 Opportunities Identified",
            value=f"{kpi_data['opportunities']}",
            delta=f"High Priority: {kpi_data['high_priority']}"
        )
        st.caption("AI-Driven Analysis")
    
    with col4:
        st.metric(
            label="📈 Growth Rate",
            value=f"+{kpi_data['growth_rate']}%/month",
            delta=f"Target: {kpi_data['target_completion']}%"
        )
        st.caption("Above Target")
    
    st.markdown("---")
    
    # Real-time Data Flow and Emotion Health
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("⚡ Real-time Activity Stream")
        
        for activity in realtime_data:
            # Color coding based on activity type
            if activity['type'] == 'emotion':
                icon = "🔥"
                color = "#FF6B6B"
            elif activity['type'] == 'engagement':
                icon = "📊"
                color = "#4ECDC4"
            elif activity['type'] == 'opportunity':
                icon = "🎯"
                color = "#45B7D1"
            else:
                icon = "⚠️"
                color = "#FFA726"
            
            st.markdown(
                f"""
                <div style='padding: 10px; border-left: 4px solid {color}; margin: 10px 0; background-color: rgba(255,255,255,0.1);'>
                    <strong>{icon} {activity['time']} - {activity['platform']}</strong><br>
                    {activity['event']}<br>
                    <small style='color: #666;'>{activity['detail']}</small>
                </div>
                """,
                unsafe_allow_html=True
            )
    
    with col2:
        st.subheader("🎭 Emotion Health Gauge")
        
        # Create emotion health gauge
        fig_gauge = go.Figure(go.Indicator(
            mode = "gauge+number+delta",
            value = kpi_data['emotion_health'],
            domain = {'x': [0, 1], 'y': [0, 1]},
            title = {'text': "Emotion Health Score"},
            delta = {'reference': 80},
            gauge = {
                'axis': {'range': [None, 100]},
                'bar': {'color': "#1f77b4"},
                'steps': [
                    {'range': [0, 50], 'color': "#ffcccc"},
                    {'range': [50, 80], 'color': "#ffffcc"},
                    {'range': [80, 100], 'color': "#ccffcc"}
                ],
                'threshold': {
                    'line': {'color': "red", 'width': 4},
                    'thickness': 0.75,
                    'value': 90
                }
            }
        ))
        fig_gauge.update_layout(height=300)
        st.plotly_chart(fig_gauge, use_container_width=True)
        
        # Emotion breakdown
        st.write("**Current Emotion Distribution:**")
        emotion_dist = emotion_data['distribution']
        for emotion, percentage in list(emotion_dist.items())[:5]:
            st.write(f"• {emotion}: {percentage}%")
    
    st.markdown("---")
    
    # Girl Pow-R Performance Overview Charts
    st.subheader("📈 Girl Pow-R Performance Overview")
    
    # Create tabs for different views
    tab1, tab2, tab3 = st.tabs(["Fan Growth Trend", "Platform Distribution", "Emotion Timeline"])
    
    with tab1:
        # Fan growth chart
        fan_growth_df = fan_data['fan_growth']
        fig_growth = px.line(
            fan_growth_df, 
            x='date', 
            y='fans',
            title='30-Day Fan Growth Trend',
            labels={'fans': 'Total Fans', 'date': 'Date'}
        )
        fig_growth.update_traces(line=dict(color='#FF6B6B', width=3))
        fig_growth.update_layout(
            xaxis_title="Date",
            yaxis_title="Total Fans",
            height=400
        )
        st.plotly_chart(fig_growth, use_container_width=True)
    
    with tab2:
        # Platform distribution
        platform_dist = fan_data['platform_distribution']
        fig_platform = px.pie(
            values=list(platform_dist.values()),
            names=list(platform_dist.keys()),
            title='Fan Distribution by Platform',
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        fig_platform.update_traces(textposition='inside', textinfo='percent+label')
        fig_platform.update_layout(height=400)
        st.plotly_chart(fig_platform, use_container_width=True)
    
    with tab3:
        # 24-hour emotion cycle
        emotion_24h = emotion_data['daily_cycle']
        fig_emotion = go.Figure()
        
        fig_emotion.add_trace(go.Scatter(
            x=emotion_24h['hour'],
            y=emotion_24h['joy'],
            mode='lines+markers',
            name='Joy Level',
            line=dict(color='#FFD700', width=3),
            marker=dict(size=6)
        ))
        
        fig_emotion.add_trace(go.Scatter(
            x=emotion_24h['hour'],
            y=emotion_24h['anxiety'],
            mode='lines+markers',
            name='Anxiety Level',
            line=dict(color='#FF6B6B', width=3),
            marker=dict(size=6)
        ))
        
        fig_emotion.update_layout(
            title='24-Hour Emotion Cycle',
            xaxis_title='Hour of Day',
            yaxis_title='Emotion Level (%)',
            height=400,
            hovermode='x unified'
        )
        st.plotly_chart(fig_emotion, use_container_width=True)
    
    # Current Stats Summary
    st.markdown("---")
    st.subheader("📊 Current Performance Summary")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("**🎯 Fan Demographics**")
        age_dist = fan_data['age_distribution']
        for age_group, percentage in age_dist.items():
            st.write(f"• {age_group}: {percentage}%")
    
    with col2:
        st.markdown("**🌍 Geographic Reach**")
        geo_dist = fan_data['geo_distribution']
        for country, percentage in geo_dist.items():
            st.write(f"• {country}: {percentage}%")
    
    with col3:
        st.markdown("**💡 Key Insights**")
        st.write("• 87% Gen Z audience (13-21 years)")
        st.write("• Joy emotion dominates (45%)")
        st.write("• TikTok highest engagement")
        st.write("• Back-to-school opportunity detected")
        st.write("• Emotion health: Excellent")