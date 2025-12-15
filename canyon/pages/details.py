import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from data_simulator import get_fan_data, get_content_data, get_emotion_data, get_platform_data

def show_details(time_range, selected_platforms):
    """Display Girl Pow-R details page"""
    
    # Get data
    fan_data = get_fan_data()
    content_data = get_content_data()
    emotion_data = get_emotion_data()
    platform_data = get_platform_data()
    
    st.header("📊 Girl Pow-R - Detailed Analytics")
    
    # Band Information Header
    st.markdown("""
    <div style='padding: 20px; background: linear-gradient(90deg, #FF6B6B, #4ECDC4); border-radius: 10px; margin-bottom: 20px;'>
        <h2 style='color: white; margin: 0;'>🌟 Girl Pow-R - Youth Power</h2>
        <p style='color: white; margin: 5px 0;'>Teen Pop | 4 Members | Debut: 2021</p>
        <p style='color: white; margin: 5px 0;'>Teen Fans: 2.8M (13-19 years: 87%) | Health Score: 96/100 (S-Class)</p>
        <p style='color: white; margin: 5px 0;'>📍 Core Market: Global Gen Z User Base</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Quick Action Buttons
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.button("🎵 New Release", type="primary")
    with col2:
        st.button("🧠 Emotion Analysis")
    with col3:
        st.button("👥 Fan Interaction")
    with col4:
        st.button("🎯 Youth Topics")
    with col5:
        st.button("📊 Data Report")
    
    st.markdown("---")
    
    # Key Metrics Overview
    st.subheader("📈 Key Performance Indicators")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Gen Z Fan Growth", "+25,800", "↑12.8% this week")
        st.metric("Core Age (16-18)", "+18,500", "↑15.2%")
        st.metric("Campus Influence Rank", "#3", "Among similar artists")
    
    with col2:
        st.metric("Youth Topic Participation", "28 topics/week", "↑35%")
        st.metric("Trending Hashtags", "#YouthPower #BestFriends", "#BeYourself")
        st.metric("Topic Creation Rate", "85%", "Original topics")
    
    with col3:
        st.metric("Emotional Connection", "18.5%", "↑3.2% deep interaction")
        st.metric("Fan Loyalty Score", "89/100", "Extremely high")
        st.metric("Positive Emotion Ratio", "91%", "Far above industry avg")
    
    st.markdown("---")
    
    # Fan Analysis and Content Performance
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("👥 Fan Demographics Analysis")
        
        # Age distribution chart
        age_data = fan_data['age_distribution']
        fig_age = px.pie(
            values=list(age_data.values()),
            names=list(age_data.keys()),
            title='Fan Age Distribution',
            color_discrete_sequence=['#FF6B6B', '#4ECDC4', '#45B7D1']
        )
        fig_age.update_traces(textposition='inside', textinfo='percent+label')
        fig_age.update_layout(height=300)
        st.plotly_chart(fig_age, use_container_width=True)
        
        # Geographic distribution
        st.write("**🌍 Geographic Distribution:**")
        geo_data = fan_data['geo_distribution']
        for country, percentage in geo_data.items():
            st.progress(percentage/100)
            st.write(f"{country}: {percentage}%")
    
    with col2:
        st.subheader("🎬 Content Performance Analysis")
        
        # Content performance table
        content_df = pd.DataFrame(content_data)
        
        # Create content performance chart
        fig_content = px.bar(
            content_df,
            x='title',
            y='views',
            color='emotion_score',
            title='Content Performance by Views',
            color_continuous_scale='Viridis',
            hover_data=['likes', 'comments', 'emotion']
        )
        fig_content.update_layout(
            xaxis_title="Content Title",
            yaxis_title="Views",
            height=300,
            xaxis_tickangle=-45
        )
        st.plotly_chart(fig_content, use_container_width=True)
        
        # Top performing content
        st.write("**🏆 Top Performing Content:**")
        for i, content in enumerate(content_df.head(3).to_dict('records')):
            st.write(f"{i+1}. {content['title']} ({content['platform']})")
            st.write(f"   📊 {content['views']:,} views | {content['emotion']} emotion")
    
    st.markdown("---")
    
    # Emotion Response Heatmap
    st.subheader("🎭 Emotion Response Analysis")
    
    # Create emotion heatmap data
    content_types = ['Motivational Songs', 'Healing Music', 'Happy Dance', 'Daily Vlog', 'Live Performance']
    emotions = ['Joy', 'Love', 'Confidence', 'Comfort', 'Excitement']
    
    # Generate heatmap data
    np.random.seed(42)
    heatmap_data = np.random.randint(20, 100, size=(len(content_types), len(emotions)))
    
    fig_heatmap = px.imshow(
        heatmap_data,
        x=emotions,
        y=content_types,
        title='Content Type vs Emotion Response Intensity',
        color_continuous_scale='RdYlBu_r',
        aspect='auto'
    )
    fig_heatmap.update_layout(height=400)
    st.plotly_chart(fig_heatmap, use_container_width=True)
    
    st.markdown("---")
    
    # Platform Performance Radar and Teen Fan Profile
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📱 Platform Performance Radar")
        
        # Create radar chart data
        platforms = ['TikTok', 'Instagram', 'YouTube', 'Spotify']
        metrics = ['Fan Activity', 'Growth Rate', 'Engagement', 'Content Success', 'ROI']
        
        # Sample data for radar chart
        radar_data = {
            'TikTok': [92, 88, 95, 90, 95],
            'Instagram': [88, 85, 85, 85, 80],
            'YouTube': [75, 70, 75, 80, 60],
            'Spotify': [90, 85, 80, 95, 90]
        }
        
        fig_radar = go.Figure()
        
        for platform in platforms:
            fig_radar.add_trace(go.Scatterpolar(
                r=radar_data[platform],
                theta=metrics,
                fill='toself',
                name=platform
            ))
        
        fig_radar.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 100]
                )),
            showlegend=True,
            title="Platform Performance Comparison",
            height=400
        )
        st.plotly_chart(fig_radar, use_container_width=True)
    
    with col2:
        st.subheader("🎯 Teen Fan Profile Analysis")
        
        # Academic stage distribution
        st.write("**📚 Academic Stage Distribution:**")
        academic_stages = {
            'Middle School (13-15)': 35,
            'High School (16-18)': 45,
            'College (19-21)': 20
        }
        
        for stage, percentage in academic_stages.items():
            st.write(f"• {stage}: {percentage}%")
        
        # Interest tags wordcloud simulation
        st.write("**🏷️ Interest Tags:**")
        interests = [
            'Music Creation', 'K-Pop', 'Dance', 'Study Tips', 'Fashion',
            'Friendship Stories', 'Dream Planning', 'Emotional Expression', 'Campus Life'
        ]
        
        # Display interests as colored tags
        tag_html = ""
        colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FECA57', '#FF9FF3', '#54A0FF', '#5F27CD', '#1DD1A1']
        for i, interest in enumerate(interests):
            color = colors[i % len(colors)]
            tag_html += f'<span style="background-color: {color}; color: white; padding: 5px 10px; margin: 5px; border-radius: 20px; display: inline-block;">{interest}</span>'
        
        st.markdown(tag_html, unsafe_allow_html=True)
        
        # Usage behavior patterns
        st.write("**📱 Usage Behavior Patterns:**")
        st.write("• Active Hours: After school (3-5 PM), Evening (8-10 PM)")
        st.write("• Content Preference: Short videos (85%), Music (95%), Images (45%)")
        st.write("• Interaction Style: Comments (70%), Shares (55%), Creation (35%)")
        st.write("• Emotion Expression: Emojis (90%), Lyric quotes (75%)")
    
    st.markdown("---")
    
    # Additional Insights
    st.subheader("💡 Key Insights & Recommendations")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("**🎯 Strengths**")
        st.write("• Extremely high Gen Z penetration (87%)")
        st.write("• Strong emotional connection (91% positive)")
        st.write("• Excellent campus influence (#3 ranking)")
        st.write("• High fan loyalty (89/100 score)")
    
    with col2:
        st.markdown("**🚀 Opportunities**")
        st.write("• YouTube growth potential (lowest engagement)")
        st.write("• College segment expansion (19-21 years)")
        st.write("• International market development")
        st.write("• Cross-platform content optimization")
    
    with col3:
        st.markdown("**⚠️ Watch Points**")
        st.write("• Fan age progression (aging out risk)")
        st.write("• Platform algorithm changes")
        st.write("• Competitive pressure from new acts")
        st.write("• Content freshness maintenance")