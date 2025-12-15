import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from data_simulator import get_platform_data, get_emotion_data

def show_platforms(time_range, selected_platforms):
    """Display platform comparison page"""
    
    # Get data
    platform_data = get_platform_data()
    emotion_data = get_emotion_data()
    
    st.header("⚖️ Platform Performance Comparison")
    
    # Platform comparison header
    st.markdown("""
    <div style='padding: 15px; background: linear-gradient(90deg, #8360c3, #2ebf91); border-radius: 10px; margin-bottom: 20px;'>
        <h3 style='color: white; margin: 0;'>📊 Girl Pow-R Multi-Platform Performance Analysis</h3>
        <p style='color: white; margin: 5px 0;'>Comprehensive comparison across 6 major social media platforms</p>
        <p style='color: white; margin: 5px 0;'>Data Period: Last 30 Days | Real-time Updates | Cross-platform Analytics</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Platform filters and controls
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        metric_focus = st.selectbox("Primary Metric", ["Fan Growth", "Engagement Rate", "Emotion Health", "ROI Score"])
    with col2:
        comparison_type = st.selectbox("Comparison Type", ["Performance", "Emotion Distribution", "Growth Potential", "All Metrics"])
    with col3:
        time_period = st.selectbox("Time Period", ["Last 7 Days", "Last 30 Days", "Last 90 Days"], index=1)
    with col4:
        st.button("📊 Generate Report", type="primary")
    
    st.markdown("---")
    
    # Platform Performance Matrix
    st.subheader("📊 Platform Performance Comparison Matrix")
    
    # Create comparison table
    platforms = list(platform_data.keys())
    comparison_data = []
    
    for platform in platforms:
        data = platform_data[platform]
        engagement_display = f"{data['engagement_rate']}%" if data['engagement_rate'] > 0 else "N/A"
        roi_stars = "⭐" * data['roi_score']
        
        comparison_data.append({
            'Platform': platform,
            'Fans': f"{data['fans']:,}",
            'Growth Rate': f"+{data['growth_rate']}%",
            'Engagement Rate': engagement_display,
            'Main Emotion': data['main_emotion'],
            'Content Preference': data['content_preference'],
            'ROI Score': roi_stars
        })
    
    comparison_df = pd.DataFrame(comparison_data)
    
    # Style the dataframe
    st.dataframe(
        comparison_df,
        use_container_width=True,
        height=280
    )
    
    # Performance insights below table
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("🏆 **Best Performance**: TikTok (Score: 94/100)")
    with col2:
        st.markdown("🚀 **Highest Potential**: YouTube (Growth space)")
    with col3:
        st.markdown("⚠️ **Needs Attention**: Facebook (Growth stagnant)")
    
    st.markdown("---")
    
    # Platform Performance Radar and Growth Charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📡 Platform Performance Radar")
        
        # Create radar chart for selected platforms
        selected_platform_names = st.multiselect(
            "Select platforms for radar comparison",
            platforms,
            default=['TikTok', 'Instagram', 'YouTube', 'Spotify']
        )
        
        # Radar chart metrics
        metrics = ['Fan Count', 'Growth Rate', 'Engagement', 'Content Success', 'ROI']
        
        fig_radar = go.Figure()
        
        colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FECA57', '#FF9FF3']
        
        for i, platform in enumerate(selected_platform_names):
            if platform in platform_data:
                data = platform_data[platform]
                # Normalize values for radar chart (0-100 scale)
                values = [
                    min(data['fans'] / 20000, 100),  # Fan count normalized
                    min(data['growth_rate'] * 4, 100),  # Growth rate amplified
                    data['engagement_rate'] if data['engagement_rate'] > 0 else 50,  # Engagement
                    data['roi_score'] * 20,  # ROI amplified
                    data['roi_score'] * 20   # Content success (using ROI as proxy)
                ]
                
                fig_radar.add_trace(go.Scatterpolar(
                    r=values,
                    theta=metrics,
                    fill='toself',
                    name=platform,
                    line=dict(color=colors[i % len(colors)])
                ))
        
        fig_radar.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 100]
                )),
            showlegend=True,
            title="Multi-Platform Performance Comparison",
            height=450
        )
        st.plotly_chart(fig_radar, use_container_width=True)
    
    with col2:
        st.subheader("📈 Growth Rate Comparison")
        
        # Growth rate bar chart
        platforms_list = list(platform_data.keys())
        growth_rates = [platform_data[p]['growth_rate'] for p in platforms_list]
        
        fig_growth = px.bar(
            x=platforms_list,
            y=growth_rates,
            color=growth_rates,
            color_continuous_scale='RdYlGn',
            title='30-Day Growth Rate by Platform',
            labels={'x': 'Platform', 'y': 'Growth Rate (%)'}
        )
        fig_growth.update_layout(height=300, showlegend=False)
        st.plotly_chart(fig_growth, use_container_width=True)
        
        # Fan distribution pie chart
        st.subheader("🥧 Fan Distribution")
        
        fan_counts = [platform_data[p]['fans'] for p in platforms_list]
        
        fig_pie = px.pie(
            values=fan_counts,
            names=platforms_list,
            title='Total Fan Distribution Across Platforms',
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        fig_pie.update_traces(textposition='inside', textinfo='percent+label')
        fig_pie.update_layout(height=300)
        st.plotly_chart(fig_pie, use_container_width=True)
    
    st.markdown("---")
    
    # Platform Emotion Distribution Heatmap
    st.subheader("🎭 Platform Emotion Distribution Analysis")
    
    # Create emotion heatmap data
    emotions = ['Joy', 'Love', 'Confidence', 'Comfort', 'Excitement']
    platforms_for_heatmap = ['TikTok', 'Instagram', 'YouTube', 'Spotify', 'Facebook', 'Twitter']
    
    # Use emotion scores from platform data
    heatmap_data = []
    for platform in platforms_for_heatmap:
        if platform in platform_data:
            emotion_scores = platform_data[platform]['emotion_scores']
            platform_emotions = [emotion_scores.get(emotion, 0) for emotion in emotions]
            heatmap_data.append(platform_emotions)
        else:
            heatmap_data.append([0] * len(emotions))
    
    fig_heatmap = px.imshow(
        heatmap_data,
        x=emotions,
        y=platforms_for_heatmap,
        color_continuous_scale='RdYlBu_r',
        aspect='auto',
        title='Platform vs Emotion Intensity Heatmap'
    )
    
    # Add text annotations
    for i, platform in enumerate(platforms_for_heatmap):
        for j, emotion in enumerate(emotions):
            fig_heatmap.add_annotation(
                x=j, y=i,
                text=str(heatmap_data[i][j]),
                showarrow=False,
                font=dict(color="white" if heatmap_data[i][j] > 50 else "black")
            )
    
    fig_heatmap.update_layout(height=400)
    st.plotly_chart(fig_heatmap, use_container_width=True)
    
    # Emotion insights
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**🔍 Platform Emotion Insights:**")
        st.write("• **TikTok**: Joy and Excitement dominate, perfect for upbeat content")
        st.write("• **Instagram**: Love emotion strongest, ideal for warm daily content")
        st.write("• **YouTube**: Confidence and Comfort balanced, suited for motivational+healing")
        st.write("• **Spotify**: Comfort emotion peaks, healing music's main stage")
        st.write("• **Twitter**: Anxiety higher, requires careful content strategy")
    
    with col2:
        st.markdown("**💡 Content Strategy Recommendations:**")
        st.write("• **High Joy Platforms** → Happy dance videos, celebration content")
        st.write("• **High Love Platforms** → Friendship stories, member interactions")
        st.write("• **High Confidence** → Motivational songs, empowerment themes")
        st.write("• **High Comfort** → Healing music, supportive messages")
        st.write("• **Balanced Emotions** → Diverse content mix strategy")
    
    st.markdown("---")
    
    # Competitive Analysis (Simulated)
    st.subheader("🏁 Competitive Positioning Analysis")
    
    # Simulate competitor data
    competitor_data = {
        'Girl Pow-R': {'performance': 85, 'engagement': 88, 'growth': 92, 'emotion_health': 94},
        'Neon Pulse': {'performance': 82, 'engagement': 85, 'growth': 78, 'emotion_health': 88},
        'Electric Storm': {'performance': 75, 'engagement': 72, 'growth': 85, 'emotion_health': 82},
        'Crystal Beats': {'performance': 78, 'engagement': 90, 'growth': 95, 'emotion_health': 86}
    }
    
    # Create competitive analysis chart
    metrics_comp = ['Performance', 'Engagement', 'Growth', 'Emotion Health']
    
    fig_comp = go.Figure()
    
    for artist, scores in competitor_data.items():
        values = list(scores.values())
        fig_comp.add_trace(go.Scatterpolar(
            r=values,
            theta=metrics_comp,
            fill='toself',
            name=artist,
            line=dict(width=2)
        ))
    
    fig_comp.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 100]
            )),
        showlegend=True,
        title="Girl Pow-R vs Competitors - Overall Performance",
        height=400
    )
    st.plotly_chart(fig_comp, use_container_width=True)
    
    # Competitive insights
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("**🏆 Girl Pow-R Advantages:**")
        st.write("• Highest emotion health score (94)")
        st.write("• Strong growth momentum (92)")
        st.write("• Balanced performance across platforms")
        st.write("• Superior fan engagement quality")
    
    with col2:
        st.markdown("**⚠️ Competitive Threats:**")
        st.write("• Crystal Beats: Rapid growth (95)")
        st.write("• Neon Pulse: Established presence")
        st.write("• Market saturation risk")
        st.write("• Platform algorithm dependencies")
    
    with col3:
        st.markdown("**🎯 Strategic Recommendations:**")
        st.write("• Maintain emotion health leadership")
        st.write("• Accelerate YouTube growth")
        st.write("• Strengthen TikTok dominance")
        st.write("• Develop unique platform strategies")
    
    st.markdown("---")
    
    # Platform Optimization Recommendations
    st.subheader("🚀 Platform Optimization Strategy")
    
    # Create optimization priority matrix
    optimization_data = [
        {
            'Platform': 'TikTok',
            'Current Status': 'Excellent',
            'Priority': 'Maintain & Scale',
            'Key Actions': 'Increase posting frequency, collaborate with trending creators',
            'Investment Level': 'High',
            'Expected ROI': '95%'
        },
        {
            'Platform': 'Instagram',
            'Current Status': 'Strong',
            'Priority': 'Optimize Content',
            'Key Actions': 'Focus on Reels, improve Story engagement',
            'Investment Level': 'Medium-High',
            'Expected ROI': '85%'
        },
        {
            'Platform': 'YouTube',
            'Current Status': 'Developing',
            'Priority': 'Growth Acceleration',
            'Key Actions': 'Longer content, SEO optimization, regular uploads',
            'Investment Level': 'Medium',
            'Expected ROI': '75%'
        },
        {
            'Platform': 'Spotify',
            'Current Status': 'Excellent',
            'Priority': 'Content Diversification',
            'Key Actions': 'More playlists, exclusive content, podcast potential',
            'Investment Level': 'Medium',
            'Expected ROI': '90%'
        },
        {
            'Platform': 'Facebook',
            'Current Status': 'Underperforming',
            'Priority': 'Strategic Review',
            'Key Actions': 'Community building, live events, group engagement',
            'Investment Level': 'Low',
            'Expected ROI': '45%'
        },
        {
            'Platform': 'Twitter',
            'Current Status': 'Moderate',
            'Priority': 'Niche Engagement',
            'Key Actions': 'Real-time interaction, trending topics, fan conversations',
            'Investment Level': 'Low-Medium',
            'Expected ROI': '60%'
        }
    ]
    
    optimization_df = pd.DataFrame(optimization_data)
    st.dataframe(optimization_df, use_container_width=True)
    
    # Final summary metrics
    st.markdown("---")
    st.subheader("📊 Platform Performance Summary")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Best Platform", "TikTok", "94/100 score")
        st.metric("Highest Growth", "TikTok", "+22.5%")
    
    with col2:
        st.metric("Best Engagement", "TikTok", "18.5%")
        st.metric("Most Fans", "Spotify", "1.8M")
    
    with col3:
        st.metric("Emotion Leader", "Spotify", "Comfort: 95%")
        st.metric("ROI Champion", "TikTok & Spotify", "5/5 stars")
    
    with col4:
        st.metric("Growth Opportunity", "YouTube", "Potential: High")
        st.metric("Needs Attention", "Facebook", "Growth: +2.1%")