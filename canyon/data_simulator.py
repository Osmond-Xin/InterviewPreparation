import pandas as pd
import numpy as np
import random
from pathlib import Path
from datetime import datetime, timedelta

# Set random seed for consistent data
random.seed(42)
np.random.seed(42)

ROOT = Path(__file__).resolve().parent
TWEETCLAW_CONTENT_PATH = ROOT / "data" / "tweetclaw_content.csv"


def load_tweetclaw_content_data(path=TWEETCLAW_CONTENT_PATH):
    """Load optional TweetClaw or Xquik content rows for the dashboard."""
    if not path.exists():
        return None

    df = pd.read_csv(path)
    required_columns = ["title", "platform", "views", "likes", "comments", "emotion", "emotion_score"]
    missing_columns = [column for column in required_columns if column not in df.columns]
    if missing_columns:
        raise ValueError(f"Missing TweetClaw content columns: {', '.join(missing_columns)}")

    cleaned = df[required_columns].copy()
    cleaned["title"] = cleaned["title"].fillna("").astype(str).str.strip()
    cleaned = cleaned[cleaned["title"] != ""]
    for column in ["views", "likes", "comments", "emotion_score"]:
        cleaned[column] = pd.to_numeric(cleaned[column], errors="coerce").fillna(0).astype(int)

    if cleaned.empty:
        return None

    return cleaned.to_dict("records")

def get_kpi_data():
    """Get KPI data"""
    return {
        "total_fans": 2800000,
        "fan_growth": 18.5,
        "emotion_health": 94,
        "emotion_joy": 85,
        "opportunities": 12,
        "high_priority": 3,
        "growth_rate": 15.2,
        "target_completion": 120
    }

def get_realtime_data():
    """Get real-time activity data"""
    activities = [
        {
            "time": "2 mins ago",
            "platform": "TikTok", 
            "event": "Joy emotion surge +340%",
            "detail": "New song release effect significant",
            "type": "emotion"
        },
        {
            "time": "5 mins ago",
            "platform": "Instagram",
            "event": "Teen engagement rate reached 18.5%",
            "detail": "All-time high",
            "type": "engagement"
        },
        {
            "time": "8 mins ago", 
            "platform": "AI System",
            "event": "Detected back-to-school anxiety rise",
            "detail": "Opportunity window opened",
            "type": "opportunity"
        },
        {
            "time": "12 mins ago",
            "platform": "YouTube", 
            "event": "Growth slowed to 5.2%",
            "detail": "Needs attention",
            "type": "warning"
        }
    ]
    return activities

def get_fan_data():
    """Get fan data"""
    # Fan growth data
    dates = pd.date_range(start='2024-07-15', end='2024-08-15', freq='D')
    fans = []
    base = 2600000
    for i, date in enumerate(dates):
        growth = np.random.normal(0.008, 0.003)  # Daily growth rate
        base = base * (1 + growth)
        fans.append(int(base))
    
    fan_growth_df = pd.DataFrame({
        'date': dates,
        'fans': fans
    })
    
    # Age distribution
    age_distribution = {
        '13-15 years': 35,
        '16-18 years': 45, 
        '19-21 years': 20
    }
    
    # Geographic distribution
    geo_distribution = {
        'China': 30,
        'Japan': 18,
        'South Korea': 17,
        'United States': 15,
        'Canada': 10,
        'Others': 10
    }
    
    # Platform distribution
    platform_distribution = {
        'TikTok': 1200000,
        'Instagram': 850000,
        'YouTube': 450000,
        'Spotify': 1800000,
        'Facebook': 180000,
        'Twitter': 95000
    }
    
    return {
        'fan_growth': fan_growth_df,
        'age_distribution': age_distribution,
        'geo_distribution': geo_distribution,
        'platform_distribution': platform_distribution
    }

def get_content_data():
    """Get content performance data"""
    content_performance = [
        {
            'title': '"Be Your Own Queen" MV',
            'platform': 'TikTok',
            'views': 3200000,
            'likes': 180000,
            'comments': 12000,
            'emotion': 'Confidence',
            'emotion_score': 95
        },
        {
            'title': '"First Day of School" Motivational Video',
            'platform': 'Instagram', 
            'views': 2800000,
            'likes': 150000,
            'comments': 8500,
            'emotion': 'Joy+Excitement',
            'emotion_score': 88
        },
        {
            'title': '"Friendship Forever" Challenge',
            'platform': 'TikTok',
            'views': 2100000,
            'likes': 120000,
            'comments': 6800,
            'emotion': 'Love+Friendship',
            'emotion_score': 92
        },
        {
            'title': '"Study Motivation Song"',
            'platform': 'Spotify',
            'views': 1800000,
            'likes': 85000,
            'comments': 3200,
            'emotion': 'Hope+Comfort',
            'emotion_score': 78
        },
        {
            'title': '"Graduation Confession" Live',
            'platform': 'YouTube',
            'views': 1500000,
            'likes': 75000,
            'comments': 4500,
            'emotion': 'Nostalgia+Pride',
            'emotion_score': 85
        }
    ]

    tweetclaw_content = load_tweetclaw_content_data()
    if tweetclaw_content:
        return tweetclaw_content + content_performance

    return content_performance

def get_emotion_data():
    """Get emotion data"""
    # Emotion distribution data
    emotion_distribution = {
        'Joy': 45,
        'Love': 25,
        'Confidence': 12,
        'Excitement': 15,
        'Pride': 8,
        'Comfort': 8,
        'Anxiety': 7,
        'Sadness': 5,
        'Anger': 3
    }
    
    # Emotion demand gap
    emotion_gap = {
        'Joy': {'demand': 80, 'supply': 60, 'gap': 25},
        'Confidence': {'demand': 60, 'supply': 40, 'gap': 33},
        'Comfort': {'demand': 70, 'supply': 30, 'gap': 57},
        'Love': {'demand': 50, 'supply': 50, 'gap': 0},
        'Excitement': {'demand': 40, 'supply': 60, 'gap': -50}
    }
    
    # 24-hour emotion cycle
    hours = list(range(24))
    joy_cycle = [30 + 15*np.sin(2*np.pi*(h-6)/24) + 5*np.random.random() for h in hours]
    anxiety_cycle = [8 + 3*np.sin(2*np.pi*(h-8)/24) + 2*np.random.random() for h in hours]
    
    emotion_24h = pd.DataFrame({
        'hour': hours,
        'joy': joy_cycle,
        'anxiety': anxiety_cycle
    })
    
    # Emotion keywords
    emotion_keywords = {
        'Happy & Joyful': 95,
        'Self-Confident': 78,
        'Friendship Forever': 75,
        'Youth Without Regrets': 68,
        'Warm & Healing': 65,
        'Inspirational': 58,
        'Dream Chasing': 55,
        'Growth & Change': 48,
        'Companionship': 45,
        'Hope for Future': 35
    }
    
    return {
        'distribution': emotion_distribution,
        'gap_analysis': emotion_gap,
        'daily_cycle': emotion_24h,
        'keywords': emotion_keywords
    }

def get_platform_data():
    """Get platform comparison data"""
    platform_comparison = {
        'TikTok': {
            'fans': 1200000,
            'growth_rate': 22.5,
            'engagement_rate': 18.5,
            'main_emotion': 'Joy(50%)',
            'content_preference': 'Short Dance Videos',
            'roi_score': 5,
            'emotion_scores': {
                'Joy': 90,
                'Love': 65,
                'Confidence': 80,
                'Comfort': 40,
                'Excitement': 95
            }
        },
        'Instagram': {
            'fans': 850000,
            'growth_rate': 18.1,
            'engagement_rate': 15.2,
            'main_emotion': 'Love(35%)',
            'content_preference': 'Daily Life',
            'roi_score': 4,
            'emotion_scores': {
                'Joy': 70,
                'Love': 85,
                'Confidence': 65,
                'Comfort': 70,
                'Excitement': 75
            }
        },
        'YouTube': {
            'fans': 450000,
            'growth_rate': 8.9,
            'engagement_rate': 12.3,
            'main_emotion': 'Growth(40%)',
            'content_preference': 'Long-form MVs',
            'roi_score': 3,
            'emotion_scores': {
                'Joy': 65,
                'Love': 60,
                'Confidence': 85,
                'Comfort': 80,
                'Excitement': 55
            }
        },
        'Spotify': {
            'fans': 1800000,
            'growth_rate': 12.4,
            'engagement_rate': 0,  # N/A for music platform
            'main_emotion': 'Mixed',
            'content_preference': 'Music Listening',
            'roi_score': 5,
            'emotion_scores': {
                'Joy': 75,
                'Love': 80,
                'Confidence': 60,
                'Comfort': 95,
                'Excitement': 50
            }
        },
        'Facebook': {
            'fans': 180000,
            'growth_rate': 2.1,
            'engagement_rate': 6.8,
            'main_emotion': 'Joy(25%)',
            'content_preference': 'Community Interaction',
            'roi_score': 2,
            'emotion_scores': {
                'Joy': 45,
                'Love': 50,
                'Confidence': 35,
                'Comfort': 55,
                'Excitement': 40
            }
        },
        'Twitter': {
            'fans': 95000,
            'growth_rate': 5.2,
            'engagement_rate': 8.4,
            'main_emotion': 'Mixed',
            'content_preference': 'Topic Discussion',
            'roi_score': 2,
            'emotion_scores': {
                'Joy': 40,
                'Love': 35,
                'Confidence': 70,
                'Comfort': 30,
                'Excitement': 55
            }
        }
    }
    
    return platform_comparison

def get_prediction_data():
    """Get prediction data"""
    # 90-day fan prediction
    future_dates = pd.date_range(start='2024-08-16', end='2024-11-15', freq='D')
    
    current_fans = 2800000
    expected_growth = []
    optimistic_growth = []
    conservative_growth = []
    
    for i, date in enumerate(future_dates):
        days = i + 1
        # Expected growth path
        expected = current_fans * (1 + 0.003 * days/30)  # 3% monthly growth
        expected_growth.append(int(expected))
        
        # Optimistic prediction
        optimistic = current_fans * (1 + 0.005 * days/30)  # 5% monthly growth
        optimistic_growth.append(int(optimistic))
        
        # Conservative prediction
        conservative = current_fans * (1 + 0.001 * days/30)  # 1% monthly growth
        conservative_growth.append(int(conservative))
    
    prediction_df = pd.DataFrame({
        'date': future_dates,
        'expected': expected_growth,
        'optimistic': optimistic_growth,
        'conservative': conservative_growth
    })
    
    # Key events impact prediction
    key_events = [
        {
            'date': '2024-10-15',
            'event': 'New Album Release',
            'impact': '+180K',
            'confidence': '±50K'
        },
        {
            'date': '2024-11-05', 
            'event': 'University Music Festival',
            'impact': '+95K',
            'confidence': '±25K'
        },
        {
            'date': '2024-12-20',
            'event': 'Year-end Summary Event', 
            'impact': '+120K',
            'confidence': '±30K'
        }
    ]
    
    # Platform predictions
    platform_predictions = {
        'TikTok': {'current': 1200000, 'predicted': 1550000, 'growth': 29.2, 'confidence': 92},
        'Instagram': {'current': 850000, 'predicted': 1100000, 'growth': 29.4, 'confidence': 89},
        'YouTube': {'current': 450000, 'predicted': 580000, 'growth': 28.9, 'confidence': 78},
        'Spotify': {'current': 1800000, 'predicted': 2300000, 'growth': 27.8, 'confidence': 94}
    }
    
    # Emotion trend predictions
    emotion_predictions = {
        'current': {'Joy': 45, 'Confidence': 12, 'Comfort': 8, 'Love': 25, 'Excitement': 15},
        '30_days': {'Joy': 40, 'Confidence': 18, 'Comfort': 15, 'Love': 22, 'Excitement': 12},
        '60_days': {'Joy': 35, 'Confidence': 25, 'Comfort': 20, 'Love': 20, 'Excitement': 18},
        '90_days': {'Joy': 42, 'Confidence': 22, 'Comfort': 18, 'Love': 28, 'Excitement': 25}
    }
    
    return {
        'fan_prediction': prediction_df,
        'key_events': key_events,
        'platform_predictions': platform_predictions,
        'emotion_predictions': emotion_predictions
    }

def get_opportunity_data():
    """Get opportunity discovery data"""
    opportunities = [
        {
            'id': 1,
            'priority': 'Ultra High',
            'score': 96,
            'type': 'Back-to-School Anxiety Relief',
            'emotion_gap': 'Comfort +57%, Hope +45%',
            'market_size': '3.2M Teen Users',
            'expected_impact': '5M Reach, +200K New Fans',
            'timeframe': 'Must respond within 12 hours'
        },
        {
            'id': 2,
            'priority': 'High',
            'score': 88,
            'type': 'Confidence Boost Content',
            'emotion_gap': 'Confidence +33%, Empowerment +28%',
            'market_size': '16-18 years Female Users',
            'expected_impact': '3M Reach, Deep Emotional Connection',
            'timeframe': 'Best within 24 hours'
        },
        {
            'id': 3,
            'priority': 'Medium-High',
            'score': 82,
            'type': 'Friendship Topic Participation',
            'emotion_gap': 'Joy +25%, Love +15%',
            'market_size': 'TikTok #FriendshipChallenge +450%',
            'expected_impact': 'Cross-platform Spread, Brand Penetration',
            'timeframe': 'Respond within 48 hours'
        }
    ]
    
    # Viral content features
    viral_features = [
        {
            'title': '"Summer Rhythm" MV Teaser',
            'platform': 'TikTok',
            'views': 2100000,
            'likes': 180000,
            'comments': 12000,
            'viral_score': 95,
            'main_emotion': 'Confidence',
            'emotion_intensity': 95
        },
        {
            'title': '"Behind the Scenes"',
            'platform': 'Instagram Reels',
            'views': 650000,
            'likes': 45000,
            'comments': 3200,
            'viral_score': 85,
            'main_emotion': 'Joy+Love',
            'emotion_intensity': 88
        }
    ]
    
    return {
        'opportunities': opportunities,
        'viral_features': viral_features
    }

def get_global_emotion_data():
    """Get global emotion data"""
    global_emotions = {
        'China': {'Joy': 48, 'Love': 28, 'Confidence': 15, 'Comfort': 9},
        'Japan': {'Comfort': 35, 'Joy': 30, 'Love': 20, 'Confidence': 15},
        'South Korea': {'Excitement': 40, 'Joy': 35, 'Love': 15, 'Confidence': 10},
        'United States': {'Confidence': 35, 'Joy': 30, 'Love': 20, 'Comfort': 15},
        'Canada': {'Comfort': 40, 'Love': 25, 'Joy': 20, 'Confidence': 15}
    }
    
    return global_emotions
