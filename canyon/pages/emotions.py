import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from data_simulator import get_global_emotion_data, get_emotion_data

def show_emotions(time_range, selected_platforms):
    """Display emotion intelligence page"""
    
    # Get data
    global_emotion_data = get_global_emotion_data()
    emotion_data = get_emotion_data()
    
    st.header("🧠 Emotion Intelligence & Global Mapping")
    
    # Emotion Intelligence header
    st.markdown("""
    <div style='padding: 15px; background: linear-gradient(90deg, #667eea, #764ba2); border-radius: 10px; margin-bottom: 20px;'>
        <h3 style='color: white; margin: 0;'>🧠 Canyon Emotion Intelligence Center</h3>
        <p style='color: white; margin: 5px 0;'>Global emotion mapping for Girl Pow-R fanbase across 5 major regions</p>
        <p style='color: white; margin: 5px 0;'>Real-time emotion analysis | 24/7 monitoring | Cultural insight integration</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Control panel
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        region_focus = st.selectbox("Region Focus", ["Global View", "Asia Pacific", "North America", "Europe", "Individual Countries"])
    with col2:
        emotion_focus = st.selectbox("Emotion Focus", ["All Emotions", "Joy", "Love", "Confidence", "Comfort", "Anxiety"])
    with col3:
        time_granularity = st.selectbox("Time Granularity", ["Real-time", "Hourly", "Daily", "Weekly"])
    with col4:
        st.button("🔄 Refresh Global Data", type="primary")
    
    st.markdown("---")
    
    # Global Emotion Distribution Map
    st.subheader("🌍 Global Emotion Distribution Map")
    
    # Create global emotion data for visualization
    countries = list(global_emotion_data.keys())
    
    # Simulate geographic coordinates for countries
    country_coords = {
        'China': {'lat': 35.8617, 'lon': 104.1954, 'fans': 840000},
        'Japan': {'lat': 36.2048, 'lon': 138.2529, 'fans': 504000},
        'South Korea': {'lat': 35.9078, 'lon': 127.7669, 'fans': 476000},
        'United States': {'lat': 37.0902, 'lon': -95.7129, 'fans': 420000},
        'Canada': {'lat': 56.1304, 'lon': -106.3468, 'fans': 280000}
    }
    
    # Create map data
    map_data = []
    for country, emotions in global_emotion_data.items():
        if country in country_coords:
            coords = country_coords[country]
            dominant_emotion = max(emotions, key=emotions.get)
            emotion_score = emotions[dominant_emotion]
            
            map_data.append({
                'Country': country,
                'Latitude': coords['lat'],
                'Longitude': coords['lon'],
                'Fans': coords['fans'],
                'Dominant_Emotion': dominant_emotion,
                'Emotion_Score': emotion_score,
                'Hover_Text': f"{country}<br>Fans: {coords['fans']:,}<br>Main: {dominant_emotion} ({emotion_score}%)"
            })
    
    map_df = pd.DataFrame(map_data)
    
    # Create emotion map
    fig_map = px.scatter_geo(
        map_df,
        lat='Latitude',
        lon='Longitude',
        size='Fans',
        color='Dominant_Emotion',
        hover_name='Country',
        hover_data={'Emotion_Score': True, 'Fans': ':,'},
        title='Girl Pow-R Global Fanbase Emotion Map',
        color_discrete_sequence=px.colors.qualitative.Set1
    )
    
    fig_map.update_layout(
        geo=dict(
            showframe=False,
            showcoastlines=True,
            projection_type='equirectangular'
        ),
        height=500
    )
    st.plotly_chart(fig_map, use_container_width=True)
    
    # Regional insights below map
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("**🎯 Asia Pacific Insights:**")
        st.write("• China: Joy-dominant (48%) - positive content resonates")
        st.write("• Japan: Comfort-focused (35%) - healing content preferred")
        st.write("• S. Korea: Excitement-driven (40%) - high-energy content")
    
    with col2:
        st.markdown("**🎯 North America Insights:**")
        st.write("• USA: Confidence-oriented (35%) - empowerment culture")
        st.write("• Canada: Comfort-seeking (40%) - gentle, supportive content")
        st.write("• Cultural preference for authenticity")
    
    with col3:
        st.markdown("**🎯 Content Strategy by Region:**")
        st.write("• Asia: Joy + Excitement content priority")
        st.write("• Japan: Develop healing music library")
        st.write("• North America: Focus on empowerment themes")
    
    st.markdown("---")
    
    # 24-Hour Emotion Cycle and Emotion Keywords
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("⏰ 24-Hour Global Emotion Cycle")
        
        # Get 24-hour emotion data
        emotion_24h = emotion_data['daily_cycle']
        
        # Create 24-hour emotion chart
        fig_24h = go.Figure()
        
        # Add Joy cycle
        fig_24h.add_trace(go.Scatter(
            x=emotion_24h['hour'],
            y=emotion_24h['joy'],
            mode='lines+markers',
            name='Joy Level',
            line=dict(color='#FFD700', width=3),
            marker=dict(size=8),
            fill='tonexty'
        ))
        
        # Add Anxiety cycle
        fig_24h.add_trace(go.Scatter(
            x=emotion_24h['hour'],
            y=emotion_24h['anxiety'],
            mode='lines+markers',
            name='Anxiety Level',
            line=dict(color='#FF6B6B', width=3),
            marker=dict(size=8)
        ))
        
        # Add optimal posting zones
        fig_24h.add_vrect(
            x0=7, x1=9, 
            fillcolor="rgba(255,0,0,0.2)", 
            annotation_text="Anxiety Peak", 
            annotation_position="top left"
        )
        fig_24h.add_vrect(
            x0=12, x1=14, 
            fillcolor="rgba(0,255,0,0.2)", 
            annotation_text="Joy Peak", 
            annotation_position="top left"
        )
        fig_24h.add_vrect(
            x0=18, x1=20, 
            fillcolor="rgba(0,255,0,0.2)", 
            annotation_text="Joy Peak", 
            annotation_position="top left"
        )
        
        fig_24h.update_layout(
            title='Fan Emotion 24-Hour Cycle (Beijing Time)',
            xaxis_title='Hour of Day',
            yaxis_title='Emotion Level (%)',
            height=400,
            hovermode='x unified'
        )
        st.plotly_chart(fig_24h, use_container_width=True)
        
        # Key time insights
        st.markdown("**🕐 Optimal Posting Times:**")
        st.write("• 07:00-09:00: Anxiety peak (support content)")
        st.write("• 12:00-14:00: Joy peak (upbeat content)")
        st.write("• 18:00-20:00: Joy peak (celebration content)")
        st.write("• 22:00-24:00: Comfort needed (healing content)")
    
    with col2:
        st.subheader("💭 Real-time Emotion Keywords")
        
        # Get emotion keywords
        emotion_keywords = emotion_data['keywords']
        
        # Create word cloud visualization using bar chart
        keywords = list(emotion_keywords.keys())
        scores = list(emotion_keywords.values())
        
        fig_keywords = px.bar(
            x=scores,
            y=keywords,
            orientation='h',
            title='Trending Emotion Keywords',
            color=scores,
            color_continuous_scale='Viridis'
        )
        fig_keywords.update_layout(
            height=400,
            showlegend=False,
            yaxis={'categoryorder': 'total ascending'}
        )
        st.plotly_chart(fig_keywords, use_container_width=True)
        
        # Keyword insights
        st.markdown("**🔥 Trending Emotion Themes:**")
        top_keywords = sorted(emotion_keywords.items(), key=lambda x: x[1], reverse=True)[:5]
        for i, (keyword, score) in enumerate(top_keywords, 1):
            st.write(f"{i}. {keyword}: {score}% engagement")
    
    st.markdown("---")
    
    # Teen Emotion Cycle Analysis
    st.subheader("📚 Teen Emotion Lifecycle & Intervention Points")
    
    # Create teen emotion lifecycle visualization
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**📅 Academic Year Emotion Pattern:**")
        
        # Simulate academic year emotion data
        months = ['Sep', 'Oct', 'Nov', 'Dec', 'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug']
        joy_levels = [30, 40, 35, 45, 50, 35, 40, 30, 25, 60, 70, 65]
        anxiety_levels = [60, 45, 55, 30, 35, 40, 50, 65, 70, 20, 15, 20]
        confidence_levels = [25, 35, 30, 40, 55, 45, 40, 35, 30, 45, 50, 45]
        
        fig_academic = go.Figure()
        
        fig_academic.add_trace(go.Scatter(
            x=months, y=joy_levels, mode='lines+markers',
            name='Joy', line=dict(color='#FFD700', width=3)
        ))
        fig_academic.add_trace(go.Scatter(
            x=months, y=anxiety_levels, mode='lines+markers',
            name='Anxiety', line=dict(color='#FF6B6B', width=3)
        ))
        fig_academic.add_trace(go.Scatter(
            x=months, y=confidence_levels, mode='lines+markers',
            name='Confidence', line=dict(color='#4ECDC4', width=3)
        ))
        
        fig_academic.update_layout(
            title='Teen Emotion Academic Year Cycle',
            xaxis_title='Month',
            yaxis_title='Emotion Level (%)',
            height=350
        )
        st.plotly_chart(fig_academic, use_container_width=True)
    
    with col2:
        st.markdown("**🎯 Strategic Intervention Timeline:**")
        
        intervention_data = [
            {"Period": "Back to School (Sep)", "Emotion": "Anxiety ↑60%", "Strategy": "Comfort + Hope content", "Priority": "🔴 Critical"},
            {"Period": "Mid-semester (Nov)", "Emotion": "Stress Peak", "Strategy": "Support + Encouragement", "Priority": "🟡 High"},
            {"Period": "Winter Break (Dec)", "Emotion": "Joy ↑45%", "Strategy": "Celebration content", "Priority": "🟢 Maintain"},
            {"Period": "New Year (Jan)", "Emotion": "Confidence ↑55%", "Strategy": "Goal-setting themes", "Priority": "🟡 High"},
            {"Period": "Exam Period (Apr-May)", "Emotion": "Anxiety ↑70%", "Strategy": "Stress relief", "Priority": "🔴 Critical"},
            {"Period": "Summer Break (Jul-Aug)", "Emotion": "Joy ↑70%", "Strategy": "Fun + Freedom", "Priority": "🟢 Maintain"}
        ]
        
        for intervention in intervention_data:
            st.markdown(f"""
            **{intervention['Period']}**  
            {intervention['Emotion']} | {intervention['Strategy']}  
            Priority: {intervention['Priority']}
            """)
            st.markdown("---")
    
    st.markdown("---")
    
    # Emotion Intelligence Insights
    st.subheader("🔬 Advanced Emotion Intelligence Analysis")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("**🧬 Emotion DNA Patterns**")
        
        # Emotion correlation matrix (simulated)
        emotions_corr = ['Joy', 'Love', 'Confidence', 'Comfort']
        correlation_matrix = np.array([
            [1.0, 0.7, 0.6, 0.2],   # Joy correlations
            [0.7, 1.0, 0.5, 0.8],   # Love correlations  
            [0.6, 0.5, 1.0, 0.3],   # Confidence correlations
            [0.2, 0.8, 0.3, 1.0]    # Comfort correlations
        ])
        
        fig_corr = px.imshow(
            correlation_matrix,
            x=emotions_corr,
            y=emotions_corr,
            color_continuous_scale='RdBu',
            title='Emotion Correlation Matrix'
        )
        fig_corr.update_layout(height=300)
        st.plotly_chart(fig_corr, use_container_width=True)
        
        st.write("**Key Correlations:**")
        st.write("• Love ↔ Comfort: 0.8 (strong)")
        st.write("• Joy ↔ Love: 0.7 (strong)")
        st.write("• Joy ↔ Confidence: 0.6 (moderate)")
    
    with col2:
        st.markdown("**📊 Emotion Volatility Index**")
        
        # Emotion stability scores
        stability_data = {
            'Joy': 85,
            'Love': 90,
            'Confidence': 70,
            'Comfort': 60,
            'Excitement': 55,
            'Anxiety': 45
        }
        
        fig_stability = px.bar(
            x=list(stability_data.keys()),
            y=list(stability_data.values()),
            title='Emotion Stability Scores',
            color=list(stability_data.values()),
            color_continuous_scale='RdYlGn'
        )
        fig_stability.update_layout(height=300, showlegend=False)
        st.plotly_chart(fig_stability, use_container_width=True)
        
        st.write("**Stability Insights:**")
        st.write("• Love: Most stable (90%)")
        st.write("• Anxiety: Most volatile (45%)")
        st.write("• Monitor Comfort fluctuations")
    
    with col3:
        st.markdown("**🎯 Emotion Intervention Success Rate**")
        
        # Success rates for different emotion interventions
        intervention_success = {
            'Joy Boost': 92,
            'Anxiety Relief': 88,
            'Confidence Build': 85,
            'Comfort Provide': 94,
            'Love Enhance': 89
        }
        
        fig_success = px.pie(
            values=list(intervention_success.values()),
            names=list(intervention_success.keys()),
            title='Intervention Success Rates'
        )
        fig_success.update_layout(height=300)
        st.plotly_chart(fig_success, use_container_width=True)
        
        st.write("**Best Interventions:**")
        st.write("• Comfort provision: 94%")
        st.write("• Joy boosting: 92%")
        st.write("• Love enhancement: 89%")
    
    # Final insights and recommendations
    st.markdown("---")
    st.subheader("💡 Global Emotion Strategy Recommendations")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**🌍 Regional Adaptation Strategy:**")
        st.write("• **Asia Pacific**: Develop joy-focused content with cultural nuances")
        st.write("• **Japan Market**: Invest heavily in healing/comfort content")
        st.write("• **North America**: Emphasize empowerment and authenticity")
        st.write("• **Global Timing**: Coordinate releases with emotion peak hours")
        st.write("• **Cultural Sensitivity**: Adapt emotional expressions to local contexts")
    
    with col2:
        st.markdown("**⚡ Immediate Action Items:**")
        st.write("• Monitor September anxiety spike closely (back-to-school)")
        st.write("• Prepare winter comfort content for Japan market")
        st.write("• Schedule joy content during global peak hours")
        st.write("• Develop region-specific emotional intervention protocols")
        st.write("• Establish 24/7 emotion monitoring alerts system")