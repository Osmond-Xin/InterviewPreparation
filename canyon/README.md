# Canyon Entertainment Group - Data Visualization Portal

A comprehensive social media monitoring and analytics dashboard for Girl Pow-R, a teen pop band under Canyon Entertainment Group.

## Features

### 🏠 Dashboard
- Real-time KPI monitoring
- Fan growth tracking
- Emotion health indicators
- Live activity stream

### 📊 Girl Pow-R Details
- Detailed fan demographics
- Content performance analysis
- Emotion response heatmaps
- Platform performance radar

### 🎯 Opportunity Discovery (Emotion Intelligence Driven)
- Real-time emotion monitoring
- Emotion gap analysis
- Viral content DNA analysis
- AI-driven opportunity identification

### 📈 Trend Predictions
- 90-day fan growth forecasting
- Platform performance predictions
- Emotion trend analysis
- ROI projections

### ⚖️ Platform Comparison
- Multi-platform performance matrix
- Emotion distribution heatmaps
- Competitive analysis
- Optimization recommendations

### 🧠 Emotion Intelligence
- Global emotion mapping
- 24-hour emotion cycles
- Cultural emotion insights
- Strategic intervention points

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
streamlit run app.py
```

3. Open your browser to: `http://localhost:8501`

## Project Structure

```
canyon/
├── app.py                 # Main Streamlit application
├── data_simulator.py      # Mock data generation
├── requirements.txt       # Python dependencies
├── README.md             # This file
└── pages/
    ├── dashboard.py      # Main dashboard
    ├── details.py        # Girl Pow-R details
    ├── opportunities.py  # Opportunity discovery
    ├── predictions.py    # Trend predictions
    ├── platforms.py      # Platform comparison
    └── emotions.py       # Emotion intelligence
```

## Data

All data in this application is simulated for demonstration purposes. The mock data includes:

- Fan demographics and growth metrics
- Social media platform performance
- Emotion analysis and sentiment data
- Content performance statistics
- Predictive analytics scenarios

### TweetClaw or Xquik Content Imports

Use the converter when you want reviewed X/Twitter export rows to appear in the
content-performance views:

```bash
python scripts/tweetclaw_to_content_csv.py examples/tweetclaw-export.json data/tweetclaw_content.csv
streamlit run app.py
```

The converter accepts CSV, JSON, JSONL, and NDJSON exports. It maps common
TweetClaw or Xquik fields into the dashboard's `title`, `platform`, `views`,
`likes`, `comments`, `emotion`, and `emotion_score` columns. Blank text rows are
skipped, missing engagement metrics default to 0, and invalid sentiment values
fall back to `Neutral`.

## Key Technologies

- **Streamlit**: Web application framework
- **Plotly**: Interactive data visualization
- **Pandas**: Data manipulation
- **NumPy**: Numerical computations

## Usage Notes

- Use the sidebar to navigate between different pages
- Adjust time ranges and platform filters as needed
- All charts are interactive - hover for details
- The emotion analysis features are particularly emphasized in the Opportunity Discovery page

## Demo Features

This portal demonstrates:
- Real-time social media monitoring capabilities
- Advanced emotion intelligence analysis
- Predictive analytics for entertainment industry
- Multi-platform performance comparison
- Cultural and demographic insights for global audiences
