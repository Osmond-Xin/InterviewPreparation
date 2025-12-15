import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from data_simulator import get_prediction_data, get_emotion_data

def show_predictions(time_range, selected_platforms):
    """Display trend predictions page"""
    
    # Get data
    prediction_data = get_prediction_data()
    emotion_data = get_emotion_data()
    
    st.header("📈 Trend Predictions & Forecasting")
    
    # Prediction Model Overview
    st.markdown("""
    <div style='padding: 15px; background: linear-gradient(90deg, #2196F3, #21CBF3); border-radius: 10px; margin-bottom: 20px;'>
        <h3 style='color: white; margin: 0;'>🔮 Canyon AI Prediction Engine</h3>
        <p style='color: white; margin: 5px 0;'>Prediction Period: Next 90 Days | Confidence Interval: 80%-95% | Last Update: 2 hours ago</p>
        <p style='color: white; margin: 5px 0;'>Historical Validation: 87.5% accuracy in past 30 predictions | Next Calibration: 7 days</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Prediction controls
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        prediction_period = st.selectbox("Prediction Period", ["30 Days", "60 Days", "90 Days", "6 Months"], index=2)
    with col2:
        confidence_level = st.slider("Confidence Level", 70, 95, 87, 5)
    with col3:
        prediction_type = st.selectbox("Prediction Focus", ["Fan Growth", "Emotion Trends", "Platform Performance", "All Metrics"])
    with col4:
        st.button("🔄 Recalculate", type="primary")
    
    st.markdown("---")
    
    # Fan Growth Prediction Chart
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("📊 Girl Pow-R Fan Growth Prediction (Next 3 Months)")
        
        # Get prediction data
        fan_prediction_df = prediction_data['fan_prediction']
        
        # Create prediction chart
        fig_prediction = go.Figure()
        
        # Add historical data (simulated)
        historical_dates = pd.date_range(start='2024-07-15', end='2024-08-15', freq='D')
        historical_fans = np.linspace(2600000, 2800000, len(historical_dates))
        
        fig_prediction.add_trace(go.Scatter(
            x=historical_dates,
            y=historical_fans,
            mode='lines+markers',
            name='Historical Data',
            line=dict(color='#1f77b4', width=3),
            marker=dict(size=4)
        ))
        
        # Add predictions
        fig_prediction.add_trace(go.Scatter(
            x=fan_prediction_df['date'],
            y=fan_prediction_df['expected'],
            mode='lines+markers',
            name='Expected Growth',
            line=dict(color='#ff7f0e', width=3, dash='solid'),
            marker=dict(size=4)
        ))
        
        fig_prediction.add_trace(go.Scatter(
            x=fan_prediction_df['date'],
            y=fan_prediction_df['optimistic'],
            mode='lines',
            name='Optimistic Scenario',
            line=dict(color='#2ca02c', width=2, dash='dash'),
            fill='tonexty',
            fillcolor='rgba(44, 160, 44, 0.1)'
        ))
        
        fig_prediction.add_trace(go.Scatter(
            x=fan_prediction_df['date'],
            y=fan_prediction_df['conservative'],
            mode='lines',
            name='Conservative Scenario',
            line=dict(color='#d62728', width=2, dash='dash'),
            fill='tonexty',
            fillcolor='rgba(214, 39, 40, 0.1)'
        ))
        
        fig_prediction.update_layout(
            title='Fan Growth Projection with Confidence Intervals',
            xaxis_title='Date',
            yaxis_title='Total Fans',
            height=400,
            hovermode='x unified',
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
        )
        st.plotly_chart(fig_prediction, use_container_width=True)
    
    with col2:
        st.subheader("🎪 Key Event Impact Forecast")
        
        # Display key events
        key_events = prediction_data['key_events']
        
        for event in key_events:
            st.markdown(f"""
            **📅 {event['date']}**  
            **🎪 {event['event']}**  
            Expected Impact: {event['impact']}  
            Confidence: {event['confidence']}
            """)
            st.markdown("---")
        
        # Prediction results summary
        st.subheader("🎯 3-Month Forecast")
        st.metric("Expected Fans", "3.2M", "+14.3%")
        st.metric("Optimistic Case", "3.6M", "+28.6%")
        st.metric("Conservative Case", "2.9M", "+3.6%")
        
        # Risk factors
        st.subheader("🚨 Risk Factors")
        st.write("• Competitor releases: -15% impact")
        st.write("• Platform algorithm changes: ±20%")
        st.write("• Market saturation risk")
    
    st.markdown("---")
    
    # Platform Performance Predictions
    st.subheader("📱 Platform Performance Predictions (90 Days)")
    
    platform_predictions = prediction_data['platform_predictions']
    
    # Create platform prediction chart
    platforms = list(platform_predictions.keys())
    current_fans = [platform_predictions[p]['current'] for p in platforms]
    predicted_fans = [platform_predictions[p]['predicted'] for p in platforms]
    growth_rates = [platform_predictions[p]['growth'] for p in platforms]
    confidence_scores = [platform_predictions[p]['confidence'] for p in platforms]
    
    fig_platforms = go.Figure()
    
    # Current vs Predicted bars
    fig_platforms.add_trace(go.Bar(
        name='Current Fans',
        x=platforms,
        y=current_fans,
        marker_color='rgba(70, 130, 180, 0.8)',
        text=[f"{val/1000000:.1f}M" for val in current_fans],
        textposition='auto'
    ))
    
    fig_platforms.add_trace(go.Bar(
        name='Predicted Fans (90 days)',
        x=platforms,
        y=predicted_fans,
        marker_color='rgba(255, 107, 107, 0.8)',
        text=[f"{val/1000000:.1f}M" for val in predicted_fans],
        textposition='auto'
    ))
    
    fig_platforms.update_layout(
        title='Platform Fan Growth Predictions',
        xaxis_title='Platform',
        yaxis_title='Number of Fans',
        barmode='group',
        height=400
    )
    st.plotly_chart(fig_platforms, use_container_width=True)
    
    # Platform prediction details table
    platform_df = pd.DataFrame({
        'Platform': platforms,
        'Current Fans': [f"{val:,}" for val in current_fans],
        'Predicted Fans': [f"{val:,}" for val in predicted_fans],
        'Growth Rate': [f"+{rate:.1f}%" for rate in growth_rates],
        'Confidence': [f"{conf}%" for conf in confidence_scores]
    })
    
    st.dataframe(platform_df, use_container_width=True)
    
    st.markdown("---")
    
    # Emotion Trend Predictions
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🎭 Emotion Trend Predictions")
        
        emotion_predictions = prediction_data['emotion_predictions']
        
        # Create emotion prediction chart
        periods = ['Current', '30 Days', '60 Days', '90 Days']
        emotions = ['Joy', 'Confidence', 'Comfort', 'Love', 'Excitement']
        
        emotion_df = pd.DataFrame({
            'Period': periods,
            'Joy': [emotion_predictions['current']['Joy'], emotion_predictions['30_days']['Joy'], 
                   emotion_predictions['60_days']['Joy'], emotion_predictions['90_days']['Joy']],
            'Confidence': [emotion_predictions['current']['Confidence'], emotion_predictions['30_days']['Confidence'],
                          emotion_predictions['60_days']['Confidence'], emotion_predictions['90_days']['Confidence']],
            'Comfort': [emotion_predictions['current']['Comfort'], emotion_predictions['30_days']['Comfort'],
                       emotion_predictions['60_days']['Comfort'], emotion_predictions['90_days']['Comfort']],
            'Love': [emotion_predictions['current']['Love'], emotion_predictions['30_days']['Love'],
                    emotion_predictions['60_days']['Love'], emotion_predictions['90_days']['Love']],
            'Excitement': [emotion_predictions['current']['Excitement'], emotion_predictions['30_days']['Excitement'],
                          emotion_predictions['60_days']['Excitement'], emotion_predictions['90_days']['Excitement']]
        })
        
        fig_emotion_trends = go.Figure()
        
        colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FECA57']
        for i, emotion in enumerate(emotions):
            fig_emotion_trends.add_trace(go.Scatter(
                x=emotion_df['Period'],
                y=emotion_df[emotion],
                mode='lines+markers',
                name=emotion,
                line=dict(color=colors[i], width=3),
                marker=dict(size=8)
            ))
        
        fig_emotion_trends.update_layout(
            title='Future Emotion Demand Trends',
            xaxis_title='Time Period',
            yaxis_title='Emotion Level (%)',
            height=400,
            hovermode='x unified'
        )
        st.plotly_chart(fig_emotion_trends, use_container_width=True)
    
    with col2:
        st.subheader("🔮 Key Emotion Predictions")
        
        # Emotion prediction insights
        st.markdown("""
        **📊 Seasonal Pattern Analysis:**
        
        **September-November (Study Period):**
        - Joy: 45% → 35% (Holiday fatigue)
        - Confidence: 12% → 25% (New goals)
        - Comfort: 8% → 20% (Winter needs)
        
        **December (Holiday Season):**
        - Love: 25% → 28% (Valentine prep)
        - Excitement: 15% → 25% (Holiday peak)
        
        **🎯 Critical Intervention Points:**
        • **60 days**: Comfort emotion peaks (Winter SAD impact)
        • **Post-New Year**: Confidence demand surge (Resolution psychology)
        • **Pre-Valentine**: Love emotion spike anticipated
        """)
        
        # Content type predictions
        st.subheader("🎬 Content Performance Forecast")
        
        content_predictions = {
            'Motivational Music': {'current': 4, 'predicted': 5, 'change': '+25%', 'timing': 'Oct-Nov'},
            'Healing Songs': {'current': 3, 'predicted': 5, 'change': '+67%', 'timing': 'Nov-Dec'},
            'Happy Dance': {'current': 5, 'predicted': 3, 'change': '-40%', 'timing': 'Avoid Nov-Dec'},
            'Daily Vlogs': {'current': 3, 'predicted': 4, 'change': '+33%', 'timing': 'Consistent'},
            'Live Performance': {'current': 4, 'predicted': 4, 'change': '0%', 'timing': 'Maintain'}
        }
        
        for content_type, data in content_predictions.items():
            change_color = "green" if "+" in data['change'] else "red" if "-" in data['change'] else "blue"
            st.markdown(f"**{content_type}**: {data['change']} *({data['timing']})*", 
                       help=f"Current: {data['current']}★ → Predicted: {data['predicted']}★")
    
    st.markdown("---")
    
    # ROI and Investment Predictions
    st.subheader("💰 ROI & Investment Forecast")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("**📈 Investment Priorities (Next 60 Days)**")
        st.write("1. **Healing Content** - Growth potential: 67%")
        st.write("2. **Motivational Music** - Stable growth: 25%")
        st.write("3. **Daily Vlogs** - Moderate growth: 33%")
        st.write("4. **Live Performance** - Maintain current")
        st.write("5. **Happy Dance** - Reduce investment")
    
    with col2:
        st.markdown("**💡 Predicted ROI Analysis**")
        st.metric("Content Investment", "$70K", "Projected spend")
        st.metric("Emotion ROI", "450%", "High emotional return")
        st.metric("Fan Acquisition Cost", "$0.35", "Per new fan")
        st.metric("Engagement Boost", "+35%", "Average across platforms")
    
    with col3:
        st.markdown("**⚠️ Risk Assessment**")
        st.write("📊 **Model Accuracy**: 87.5%")
        st.write("🎯 **Confidence Range**: 80%-95%")
        st.write("⚠️ **Key Uncertainties**:")
        st.write("• Algorithm changes: High impact")
        st.write("• Competitor activity: Medium impact") 
        st.write("• Market saturation: Low impact")
        st.write("• External events: Variable impact")
    
    # Final insights
    st.markdown("---")
    st.subheader("🎯 Strategic Recommendations Based on Predictions")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**🚀 Immediate Actions (Next 30 Days)**")
        st.write("• Increase healing content production by 50%")
        st.write("• Prepare confidence-building content library")
        st.write("• Reduce happy dance video frequency")
        st.write("• Focus TikTok and Spotify investments")
    
    with col2:
        st.markdown("**📅 Long-term Strategy (60-90 Days)**")
        st.write("• Build winter comfort content arsenal")
        st.write("• Prepare Valentine's Day love-themed content")
        st.write("• Develop YouTube growth strategy")
        st.write("• Create seasonal emotion response playbook")