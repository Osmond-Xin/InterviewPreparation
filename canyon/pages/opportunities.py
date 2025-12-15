import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np
from data_simulator import get_emotion_data, get_opportunity_data, get_content_data

def show_opportunities(time_range, selected_platforms):
    """Display opportunity discovery page with emotion analysis focus"""
    
    # Get data
    emotion_data = get_emotion_data()
    opportunity_data = get_opportunity_data()
    content_data = get_content_data()
    
    st.header("🎯 Opportunity Discovery - Emotion Intelligence Driven")
    
    # Emotion Analysis Overview
    st.markdown("""
    <div style='padding: 15px; background: linear-gradient(90deg, #667eea, #764ba2); border-radius: 10px; margin-bottom: 20px;'>
        <h3 style='color: white; margin: 0;'>🧠 Canyon Emotion Intelligence Center</h3>
        <p style='color: white; margin: 5px 0;'>Current Emotion Health: 94/100 | Emotion Volatility: Low | Opportunities Identified: 8</p>
        <p style='color: white; margin: 5px 0;'>Positive Emotion Ratio: 91% | Anomaly Alerts: None | High Priority Opportunities: 3</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Filter controls
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        opportunity_type = st.selectbox("Opportunity Type", ["All", "Viral Content", "Trending Topics", "Competitive Intelligence", "Collaboration"])
    with col2:
        priority_filter = st.multiselect("Priority Level", ["Ultra High", "High", "Medium", "Low"], default=["Ultra High", "High"])
    with col3:
        emotion_filter = st.multiselect("Primary Emotion", ["Joy", "Love", "Confidence", "Comfort", "Excitement"], default=["Joy", "Confidence", "Comfort"])
    with col4:
        st.button("🔄 Refresh Analysis", type="primary")
    
    st.markdown("---")
    
    # Real-time Emotion Monitoring and Emotion Gap Analysis
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📡 Real-time Emotion Radar")
        
        # Create emotion radar chart
        emotions = ['Joy', 'Love', 'Confidence', 'Comfort', 'Excitement', 'Anxiety', 'Sadness', 'Anger']
        current_levels = [45, 25, 12, 8, 15, 7, 5, 3]
        
        fig_radar = go.Figure()
        
        # Add current emotion levels
        fig_radar.add_trace(go.Scatterpolar(
            r=current_levels,
            theta=emotions,
            fill='toself',
            name='Current Levels',
            fillcolor='rgba(70, 130, 180, 0.3)',
            line=dict(color='rgba(70, 130, 180, 1)', width=2)
        ))
        
        # Add ideal levels for comparison
        ideal_levels = [50, 30, 20, 15, 20, 5, 3, 2]
        fig_radar.add_trace(go.Scatterpolar(
            r=ideal_levels,
            theta=emotions,
            fill='toself',
            name='Ideal Levels',
            fillcolor='rgba(255, 107, 107, 0.2)',
            line=dict(color='rgba(255, 107, 107, 1)', width=2, dash='dash')
        ))
        
        fig_radar.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 60]
                )),
            showlegend=True,
            title="Emotion Intensity Distribution",
            height=400
        )
        st.plotly_chart(fig_radar, use_container_width=True)
        
        # Emotion strength indicators
        st.write("**🎯 Emotion Strength Levels:**")
        for emotion, level in zip(emotions[:5], current_levels[:5]):
            stars = "★" * (level // 10) + "☆" * (5 - level // 10)
            st.write(f"• {emotion}: {level}% {stars}")
    
    with col2:
        st.subheader("📊 Emotion Supply & Demand Gap")
        
        # Create emotion gap analysis chart
        gap_data = emotion_data['gap_analysis']
        emotions_gap = list(gap_data.keys())
        demand_values = [gap_data[emotion]['demand'] for emotion in emotions_gap]
        supply_values = [gap_data[emotion]['supply'] for emotion in emotions_gap]
        gap_percentages = [gap_data[emotion]['gap'] for emotion in emotions_gap]
        
        fig_gap = go.Figure()
        
        # Add demand bars
        fig_gap.add_trace(go.Bar(
            name='Demand',
            x=emotions_gap,
            y=demand_values,
            marker_color='rgba(255, 107, 107, 0.8)'
        ))
        
        # Add supply bars
        fig_gap.add_trace(go.Bar(
            name='Current Supply',
            x=emotions_gap,
            y=supply_values,
            marker_color='rgba(78, 205, 196, 0.8)'
        ))
        
        fig_gap.update_layout(
            title='Platform Emotion Supply vs Demand',
            xaxis_title='Emotion Type',
            yaxis_title='Level (%)',
            barmode='group',
            height=300
        )
        st.plotly_chart(fig_gap, use_container_width=True)
        
        # Gap analysis summary
        st.write("**🎯 Biggest Opportunities:**")
        sorted_gaps = sorted([(emotion, data['gap']) for emotion, data in gap_data.items()], key=lambda x: x[1], reverse=True)
        for emotion, gap in sorted_gaps[:3]:
            if gap > 0:
                color = "🔥" if gap > 40 else "⭐"
                st.write(f"{color} {emotion}: {gap}% gap - High opportunity")
    
    st.markdown("---")
    
    # Viral Content Emotion Analysis
    st.subheader("🔥 Viral Content Emotion DNA Analysis")
    
    # Create viral content analysis
    viral_content = opportunity_data['viral_features']
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**🏆 Recent Viral Content Performance:**")
        
        viral_df = pd.DataFrame(viral_content)
        fig_viral = px.scatter(
            viral_df,
            x='emotion_intensity',
            y='views',
            size='viral_score',
            color='platform',
            hover_name='title',
            title='Emotion Intensity vs Viral Performance',
            labels={'emotion_intensity': 'Emotion Intensity (%)', 'views': 'Views'}
        )
        fig_viral.update_traces(marker=dict(sizeref=2.*max(viral_df['viral_score'])/(40.**2), sizemin=4))
        fig_viral.update_layout(height=350)
        st.plotly_chart(fig_viral, use_container_width=True)
    
    with col2:
        st.write("**🧬 Viral Success Pattern Analysis:**")
        st.markdown("""
        **📈 Success Model Discovery:**
        - **Single Strong Emotion (85%+)** > Mixed Emotions > Weak Expression
        - **Confidence Content**: 95% intensity → 3.2M views
        - **Joy+Love Mix**: 88% intensity → 650K views
        
        **🎵 Optimal Emotion Elements:**
        - 🎵 Audio: 120-130 BPM, catchy chorus
        - 📱 Visual: Neon effects, fast cuts
        - 🏷️ Tags: #ElectronicMusic #Summer #Party #Festival
        - ⏱️ Duration: 15-30s (TikTok), 60-90s (Instagram)
        """)
        
        # Emotion success rate chart
        emotion_success = {
            'Confidence': 95,
            'Joy+Love': 88,
            'Comfort': 82,
            'Excitement': 75,
            'Mixed': 65
        }
        
        fig_success = px.bar(
            x=list(emotion_success.keys()),
            y=list(emotion_success.values()),
            title='Emotion Type Success Rate',
            color=list(emotion_success.values()),
            color_continuous_scale='Viridis'
        )
        fig_success.update_layout(height=250, showlegend=False)
        st.plotly_chart(fig_success, use_container_width=True)
    
    st.markdown("---")
    
    # Emotion-Driven Opportunity Ranking
    st.subheader("🎯 AI-Identified Opportunities (Emotion-Driven)")
    
    opportunities = opportunity_data['opportunities']
    
    for i, opp in enumerate(opportunities):
        # Color coding based on priority
        if opp['priority'] == 'Ultra High':
            border_color = "#FF4757"
            bg_color = "rgba(255, 71, 87, 0.1)"
        elif opp['priority'] == 'High':
            border_color = "#FFA726"
            bg_color = "rgba(255, 167, 38, 0.1)"
        else:
            border_color = "#42A5F5"
            bg_color = "rgba(66, 165, 245, 0.1)"
        
        st.markdown(f"""
        <div style='border-left: 4px solid {border_color}; background-color: {bg_color}; padding: 15px; margin: 10px 0; border-radius: 5px;'>
            <h4 style='margin: 0; color: {border_color};'>🌟 Priority: {opp['priority']} (Score: {opp['score']}/100)</h4>
            <h5 style='margin: 5px 0;'>🔥 Opportunity: {opp['type']}</h5>
            <p><strong>📊 Emotion Gap:</strong> {opp['emotion_gap']}</p>
            <p><strong>🎯 Market Size:</strong> {opp['market_size']}</p>
            <p><strong>📈 Expected Impact:</strong> {opp['expected_impact']}</p>
            <p><strong>⏰ Timeframe:</strong> {opp['timeframe']}</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Add action buttons
        col1, col2, col3 = st.columns([1, 1, 4])
        with col1:
            st.button(f"📋 Details", key=f"details_{i}")
        with col2:
            st.button(f"🚀 Take Action", key=f"action_{i}", type="primary")
    
    st.markdown("---")
    
    # Emotion Alert System
    st.subheader("⚠️ Emotion Monitoring & Alerts")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**🚨 Emotion Anomaly Detection:**")
        
        alerts = [
            {"level": "🔴 Critical", "message": "Anxiety emotion surge +380%", "context": "Back-to-school period", "impact": "650K users affected"},
            {"level": "🟡 Watch", "message": "Sadness emotion rise +45%", "context": "Holiday season ending", "impact": "Regional impact"},
            {"level": "🟢 Normal", "message": "Other emotions stable", "context": "Overall health good", "impact": "No action needed"}
        ]
        
        for alert in alerts:
            if "🔴" in alert['level']:
                st.error(f"{alert['level']}: {alert['message']}")
            elif "🟡" in alert['level']:
                st.warning(f"{alert['level']}: {alert['message']}")
            else:
                st.success(f"{alert['level']}: {alert['message']}")
            st.write(f"   Context: {alert['context']} | Impact: {alert['impact']}")
    
    with col2:
        st.write("**🎯 Recommended Emotion Strategy:**")
        
        recommendations = [
            {"action": "Immediate Response", "emotion": "Comfort +57%", "content": "Release 'Back-to-School Support' healing song"},
            {"action": "24h Strategy", "emotion": "Confidence +33%", "content": "Create 'Be Your Own Queen' motivational series"},
            {"action": "48h Opportunity", "emotion": "Joy +25%", "content": "Join #FriendshipChallenge trending topic"}
        ]
        
        for rec in recommendations:
            st.markdown(f"""
            **🎬 {rec['action']}**
            - Target Emotion: {rec['emotion']}  
            - Content Strategy: {rec['content']}
            """)
    
    # Bottom insights
    st.markdown("---")
    st.subheader("💡 Key Emotion Intelligence Insights")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("**🎭 Emotion Patterns**")
        st.write("• Joy peaks during school breaks")
        st.write("• Anxiety spikes at semester start")  
        st.write("• Comfort needed during exam periods")
        st.write("• Confidence builds through achievements")
    
    with col2:
        st.markdown("**🚀 Growth Opportunities**")
        st.write("• 57% Comfort emotion gap (highest)")
        st.write("• Back-to-school anxiety intervention")
        st.write("• Self-confidence building content")
        st.write("• Cross-platform emotion optimization")
    
    with col3:
        st.markdown("**⚡ Action Priorities**")
        st.write("• Release healing content within 12h")
        st.write("• Build confidence content library")
        st.write("• Monitor anxiety triggers closely")
        st.write("• Maintain joy content consistency")