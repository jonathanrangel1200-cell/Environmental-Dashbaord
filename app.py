
# ENVIRONMENTAL DATA DASHBOARD
# ========================================
# This app shows how environmental factors affect bird habitats
# Perfect for learning Python and data visualization!

# Step 1: Import libraries (these are tools that help us build the app)
import streamlit as st  # Creates the web dashboard
import pandas as pd  # Handles data (like Excel in Python)
import plotly.express as px  # Makes interactive charts
import plotly.graph_objects as go  # Makes custom charts
from datetime import datetime, timedelta
import time
import io
# ========================================
# ========================================
# STEP 2: CONFIGURE THE PAGE
# ========================================
st.set_page_config(
    page_title="Jonathan's AI Environmental Dashboard",
    page_icon="🌍",
    layout="wide",  # Use full width of the screen
    initial_sidebar_state="expanded"
)




# ========================================
# STEP 3: LOAD THE DATA
# ========================================
# The @st.cache_data decorator makes the app faster by remembering the data
@st.cache_data
def load_data():
    """Load environmental data from CSV file"""
    df = pd.read_csv('environmental_data.csv')
    # Convert the datetime column from text to actual datetime objects
    df['datetime'] = pd.to_datetime(df['datetime'])
    return df


# Load the data into a variable called 'data'
data = load_data()

# ========================================
# STEP 3.5: NIGHT MODE TOGGLE
# ========================================
# Initialize session state for dark mode
if 'dark_mode' not in st.session_state:
    st.session_state.dark_mode = False

# Night mode toggle in sidebar
st.sidebar.markdown("---")
dark_mode = st.sidebar.toggle("🌙 Night Mode", value=st.session_state.dark_mode)
st.session_state.dark_mode = dark_mode

# Apply dark mode CSS - only affects background, keeps graphs light
if dark_mode:
    st.markdown("""
    <style>
        .main, .block-container, .element-container, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
            background-color: #1a1a2e !important;
            color: #e0e0e0;
        }
        .main {
            padding: 0rem 1rem;
        }
        .stMetric {
            background-color: #16213e;
            padding: 15px;
            border-radius: 10px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.3);
            color: #e0e0e0;
        }
        .stMetric:hover {
            box-shadow: 0 4px 8px rgba(0,0,0,0.5);
            transform: translateY(-2px);
            transition: all 0.3s ease;
        }
        .stMetric label {
            color: #b0b0b0 !important;
        }
        .stMetric [data-testid="stMetricValue"] {
            color: #e0e0e0 !important;
        }
        h1 {
            color: #5dade2;
            font-weight: 700;
        }
        h2 {
            color: #85c1e9;
            border-bottom: 2px solid #5dade2;
            padding-bottom: 10px;
        }
        h3 {
            color: #aed6f1;
        }
        .alert-box {
            padding: 15px;
            border-radius: 5px;
            margin: 10px 0;
        }
        .alert-success {
            background-color: #1e4620;
            border-left: 4px solid #28a745;
            color: #90ee90;
        }
        .alert-warning {
            background-color: #4d3800;
            border-left: 4px solid #ffc107;
            color: #ffd966;
        }
        .alert-danger {
            background-color: #4a1a1a;
            border-left: 4px solid #dc3545;
            color: #ff9999;
        }
        [data-testid="stSidebar"] {
            background-color: #1a1a2e !important;
        }
        [data-testid="stSidebar"] > div:first-child {
            background-color: #1a1a2e !important;
        }
        [data-testid="stSidebar"] * {
            color: #e0e0e0;
        }
        [data-testid="stSidebarNav"] {
            background-color: #1a1a2e !important;
        }
        p, li, span, div {
            color: #e0e0e0 !important;
        }
        .stMarkdown {
            color: #e0e0e0;
        }
        [data-testid="stExpander"] {
            background-color: #16213e;
            border: 1px solid #404040;
        }
        [data-testid="stExpander"] p {
            color: #e0e0e0 !important;
        }
    </style>
    """, unsafe_allow_html=True)
else:
    st.markdown("""
    <style>
        .main {
            padding: 0rem 1rem;
        }
        .stMetric {
            background-color: #f0f2f6;
            padding: 15px;
            border-radius: 10px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        .stMetric:hover {
            box-shadow: 0 4px 8px rgba(0,0,0,0.15);
            transform: translateY(-2px);
            transition: all 0.3s ease;
        }
        .stMetric label {
            color: #000000 !important;
        }
        .stMetric [data-testid="stMetricValue"] {
            color: #000000 !important;
        }
        h1 {
            color: #000000;
            font-weight: 700;
        }
        h2 {
            color: #000000;
            border-bottom: 2px solid #3498db;
            padding-bottom: 10px;
        }
        h3 {
            color: #000000;
        }
        p, li, span, div {
            color: #000000 !important;
        }
        .stMarkdown {
            color: #000000;
        }
        [data-testid="stExpander"] p {
            color: #000000 !important;
        }
        .alert-box {
            padding: 15px;
            border-radius: 5px;
            margin: 10px 0;
        }
        .alert-success {
            background-color: #d4edda;
            border-left: 4px solid #28a745;
            color: #000000;
        }
        .alert-warning {
            background-color: #fff3cd;
            border-left: 4px solid #ffc107;
            color: #000000;
        }
        .alert-danger {
            background-color: #f8d7da;
            border-left: 4px solid #dc3545;
            color: #000000;
        }
    </style>
    """, unsafe_allow_html=True)

st.sidebar.markdown("---")

# ========================================
# STEP 4: CREATE THE HEADER
# ========================================
# Personalized name input
user_name = st.text_input("👤 Enter your name to personalize the dashboard:", placeholder="Your name")

if user_name:
    st.title(f"🐦 {user_name}'s AI Environmental Bird Habitat Dashboard")
    st.markdown(f"""
    Welcome to **your** environmental data dashboard, {user_name}! This tool helps you understand how different 
    environmental factors affect bird habitats and activity. Use the controls below to explore the data.
    """)
else:
    st.title("🐦 Jonathan's AI Environmental Bird Habitat Dashboard")
    st.markdown("""
    Welcome to your environmental data dashboard! This tool helps you understand how different 
    environmental factors affect bird habitats and activity. Use the controls below to explore the data.
    """)

# ========================================
# STEP 5: ADD SIDEBAR CONTROLS
# ========================================
st.sidebar.header("📊 Dashboard Controls")
st.sidebar.markdown(
    "Adjust the settings below to explore different time periods and metrics.")

# Time range selector
st.sidebar.subheader("⏰ Time Range")
time_range = st.sidebar.selectbox("Select time period:", [
    "Last 24 Hours", "Last 3 Days", "Last 7 Days", "Last 14 Days",
    "Last 30 Days"
])

# Convert selection to number of days
time_mapping = {
    "Last 24 Hours": 1,
    "Last 3 Days": 3,
    "Last 7 Days": 7,
    "Last 14 Days": 14,
    "Last 30 Days": 30
}
days_to_show = time_mapping[time_range]

# Filter data based on selected time range
cutoff_date = data['datetime'].max() - timedelta(days=days_to_show)
filtered_data = data[data['datetime'] >= cutoff_date]

# Advanced Filters
st.sidebar.subheader("🔍 Advanced Filters")

# Temperature filter
temp_range = st.sidebar.slider(
    "Temperature Range (°C)",
    float(data['temperature'].min()),
    float(data['temperature'].max()),
    (float(data['temperature'].min()), float(data['temperature'].max())),
    help="Filter data by temperature range"
)

# Humidity filter
humidity_range = st.sidebar.slider(
    "Humidity Range (%)",
    float(data['humidity'].min()),
    float(data['humidity'].max()),
    (float(data['humidity'].min()), float(data['humidity'].max())),
    help="Filter data by humidity range"
)

# Air Quality filter
aqi_range = st.sidebar.slider(
    "Air Quality Index Range",
    float(data['air_quality'].min()),
    float(data['air_quality'].max()),
    (float(data['air_quality'].min()), float(data['air_quality'].max())),
    help="Filter data by AQI range"
)

# Apply advanced filters
filtered_data = filtered_data[
    (filtered_data['temperature'] >= temp_range[0]) &
    (filtered_data['temperature'] <= temp_range[1]) &
    (filtered_data['humidity'] >= humidity_range[0]) &
    (filtered_data['humidity'] <= humidity_range[1]) &
    (filtered_data['air_quality'] >= aqi_range[0]) &
    (filtered_data['air_quality'] <= aqi_range[1])
]

# Data Export
st.sidebar.subheader("💾 Export Data")
if st.sidebar.button("Download Filtered Data (CSV)", use_container_width=True):
    csv = filtered_data.to_csv(index=False)
    st.sidebar.download_button(
        label="📥 Download CSV File",
        data=csv,
        file_name=f"environmental_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
        mime="text/csv",
        use_container_width=True
    )

# Alert Settings
st.sidebar.subheader("🔔 Alert Thresholds")
alert_temp_high = st.sidebar.number_input("High Temperature Alert (°C)", value=28.0, step=0.5)
alert_aqi_high = st.sidebar.number_input("High AQI Alert", value=100.0, step=5.0)
alert_bird_low = st.sidebar.number_input("Low Bird Activity Alert", value=40.0, step=5.0)

# ========================================
# STEP 5.5: ENVIRONMENTAL ALERTS
# ========================================
latest = filtered_data.iloc[-1]
alerts = []

if latest['temperature'] > alert_temp_high:
    alerts.append(("🌡️ High Temperature Alert", f"Current temperature ({latest['temperature']:.1f}°C) exceeds threshold ({alert_temp_high}°C)", "danger"))
if latest['air_quality'] > alert_aqi_high:
    alerts.append(("🌫️ Air Quality Alert", f"Current AQI ({latest['air_quality']:.0f}) exceeds threshold ({alert_aqi_high:.0f})", "warning"))
if latest['bird_activity'] < alert_bird_low:
    alerts.append(("🐦 Low Bird Activity Alert", f"Current bird activity ({latest['bird_activity']:.0f}) is below threshold ({alert_bird_low:.0f})", "warning"))

if alerts:
    st.markdown("### 🚨 Active Alerts")
    for title, message, alert_type in alerts:
        st.markdown(f"""
        <div class="alert-box alert-{alert_type}">
            <strong>{title}</strong><br>
            {message}
        </div>
        """, unsafe_allow_html=True)
else:
    st.markdown("""
    <div class="alert-box alert-success">
        <strong>✅ All Systems Normal</strong><br>
        All environmental conditions are within normal ranges.
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ========================================
# STEP 6: DISPLAY KEY METRICS
# ========================================
st.header("📈 Current Conditions")
st.markdown(f"*Last updated: {latest['datetime'].strftime('%Y-%m-%d %H:%M')}*")

# Create columns for metrics
col1, col2, col3, col4 = st.columns(4)

# Get the most recent values
latest = filtered_data.iloc[-1]

# Display metrics in each column
with col1:
    st.metric(
        label="🌡️ Temperature",
        value=f"{latest['temperature']:.1f}°C",
        delta=
        f"{latest['temperature'] - filtered_data.iloc[-24]['temperature']:.1f}°C"
        if len(filtered_data) >= 24 else None)

with col2:
    st.metric(
        label="💧 Humidity",
        value=f"{latest['humidity']:.1f}%",
        delta=f"{latest['humidity'] - filtered_data.iloc[-24]['humidity']:.1f}%"
        if len(filtered_data) >= 24 else None)

with col3:
    # For AQI, negative delta is good (lower is better)
    aqi_delta = latest['air_quality'] - filtered_data.iloc[-24][
        'air_quality'] if len(filtered_data) >= 24 else 0
    st.metric(
        label="🌫️ Air Quality (AQI)",
        value=f"{latest['air_quality']:.0f}",
        delta=f"{aqi_delta:.1f}",
        delta_color="inverse"  # Red when going up, green when going down
    )

with col4:
    st.metric(
        label="🐦 Bird Activity",
        value=f"{latest['bird_activity']:.0f}/100",
        delta=
        f"{latest['bird_activity'] - filtered_data.iloc[-24]['bird_activity']:.1f}"
        if len(filtered_data) >= 24 else None)

# ========================================
# STEP 7: CREATE TEMPERATURE CHART
# ========================================
st.header("🌡️ Temperature Trends")

fig_temp = px.line(filtered_data,
                   x='datetime',
                   y='temperature',
                   title=f'Temperature Over {time_range}',
                   labels={
                       'datetime': 'Date & Time',
                       'temperature': 'Temperature (°C)'
                   })
fig_temp.update_traces(line_color='#FF6B6B')
st.plotly_chart(fig_temp, use_container_width=True)

# ========================================
# STEP 8: CREATE HUMIDITY AND AIR QUALITY CHARTS
# ========================================
col1, col2 = st.columns(2)

with col1:
    st.subheader("💧 Humidity Levels")
    fig_humidity = px.area(filtered_data,
                           x='datetime',
                           y='humidity',
                           title='Humidity Over Time',
                           labels={
                               'datetime': 'Date & Time',
                               'humidity': 'Humidity (%)'
                           })
    fig_humidity.update_traces(line_color='#4ECDC4',
                               fillcolor='rgba(78, 205, 196, 0.3)')
    st.plotly_chart(fig_humidity, use_container_width=True)

with col2:
    st.subheader("🌫️ Air Quality Index")
    fig_aqi = px.area(filtered_data,
                      x='datetime',
                      y='air_quality',
                      title='Air Quality Over Time',
                      labels={
                          'datetime': 'Date & Time',
                          'air_quality': 'AQI'
                      })
    fig_aqi.update_traces(line_color='#95E1D3',
                          fillcolor='rgba(149, 225, 211, 0.3)')
    st.plotly_chart(fig_aqi, use_container_width=True)

# ========================================
# STEP 9: CREATE BIRD ACTIVITY CHART
# ========================================
st.header("🐦 Bird Activity Analysis")
st.markdown("""
Bird activity is calculated based on optimal environmental conditions. Birds are most active when:
- Temperature is around 20°C (68°F)
- Humidity is moderate (around 60%)
- Air quality is good (low AQI)
- Wind is gentle
""")

fig_birds = px.line(filtered_data,
                    x='datetime',
                    y='bird_activity',
                    title=f'Estimated Bird Activity Over {time_range}',
                    labels={
                        'datetime': 'Date & Time',
                        'bird_activity': 'Activity Level (0-100)'
                    })
fig_birds.update_traces(line_color='#F38181')
fig_birds.add_hline(y=70,
                    line_dash="dash",
                    line_color="green",
                    annotation_text="High Activity")
fig_birds.add_hline(y=40,
                    line_dash="dash",
                    line_color="orange",
                    annotation_text="Moderate Activity")
st.plotly_chart(fig_birds, use_container_width=True)

# ========================================
# STEP 10: CREATE COMPARISON CHART
# ========================================
st.header("📊 Multi-Factor Comparison")
st.markdown(
    "This chart shows all environmental factors together so you can see patterns and relationships."
)

# Normalize all values to 0-100 scale for comparison
normalized_data = filtered_data.copy()
normalized_data['temp_normalized'] = (
    normalized_data['temperature'] - normalized_data['temperature'].min()) / (
        normalized_data['temperature'].max() -
        normalized_data['temperature'].min()) * 100
normalized_data['humidity_normalized'] = normalized_data['humidity']
normalized_data['aqi_normalized'] = (normalized_data['air_quality'] /
                                     150) * 100

fig_multi = go.Figure()
fig_multi.add_trace(
    go.Scatter(x=normalized_data['datetime'],
               y=normalized_data['temp_normalized'],
               name='Temperature',
               line=dict(color='#FF6B6B')))
fig_multi.add_trace(
    go.Scatter(x=normalized_data['datetime'],
               y=normalized_data['humidity_normalized'],
               name='Humidity',
               line=dict(color='#4ECDC4')))
fig_multi.add_trace(
    go.Scatter(x=normalized_data['datetime'],
               y=normalized_data['aqi_normalized'],
               name='Air Quality',
               line=dict(color='#95E1D3')))
fig_multi.add_trace(
    go.Scatter(x=normalized_data['datetime'],
               y=normalized_data['bird_activity'],
               name='Bird Activity',
               line=dict(color='#F38181', width=3)))

fig_multi.update_layout(
    title='All Environmental Factors (Normalized to 0-100 Scale)',
    xaxis_title='Date & Time',
    yaxis_title='Normalized Value',
    hovermode='x unified')
st.plotly_chart(fig_multi, use_container_width=True)

# ========================================
# STEP 10.5: CORRELATION ANALYSIS
# ========================================
st.header("🔗 Environmental Correlations")
st.markdown("Understand how different environmental factors relate to bird activity")

# Calculate correlations with bird activity
correlations = {
    'Temperature': filtered_data['temperature'].corr(filtered_data['bird_activity']),
    'Humidity': filtered_data['humidity'].corr(filtered_data['bird_activity']),
    'Air Quality': filtered_data['air_quality'].corr(filtered_data['bird_activity']),
    'Wind Speed': filtered_data['wind_speed'].corr(filtered_data['bird_activity'])
}

# Create correlation chart
fig_corr = go.Figure(data=[
    go.Bar(
        x=list(correlations.keys()),
        y=list(correlations.values()),
        marker_color=['#FF6B6B' if v < 0 else '#4ECDC4' for v in correlations.values()],
        text=[f"{v:.2f}" for v in correlations.values()],
        textposition='auto',
    )
])
fig_corr.update_layout(
    title='Correlation with Bird Activity',
    yaxis_title='Correlation Coefficient',
    xaxis_title='Environmental Factor',
    yaxis=dict(range=[-1, 1])
)
st.plotly_chart(fig_corr, use_container_width=True)

col1, col2 = st.columns(2)
with col1:
    st.info("""
    **Positive Correlation (Green)**: As this factor increases, bird activity tends to increase.

    **Negative Correlation (Red)**: As this factor increases, bird activity tends to decrease.
    """)
with col2:
    # Find best and worst conditions
    best_conditions = filtered_data.nlargest(1, 'bird_activity').iloc[0]
    worst_conditions = filtered_data.nsmallest(1, 'bird_activity').iloc[0]

    st.success(f"""
    **🌟 Peak Activity Conditions:**
    - Temperature: {best_conditions['temperature']:.1f}°C
    - Humidity: {best_conditions['humidity']:.1f}%
    - AQI: {best_conditions['air_quality']:.0f}
    - Bird Activity: {best_conditions['bird_activity']:.0f}/100
    """)

st.markdown("---")

# ========================================
# STEP 11: SHOW STATISTICS
# ========================================
st.header("📋 Statistical Summary")

stats_col1, stats_col2 = st.columns(2)

with stats_col1:
    st.subheader("Temperature Statistics")
    st.write(f"Average: {filtered_data['temperature'].mean():.1f}°C")
    st.write(f"Minimum: {filtered_data['temperature'].min():.1f}°C")
    st.write(f"Maximum: {filtered_data['temperature'].max():.1f}°C")

    st.subheader("Humidity Statistics")
    st.write(f"Average: {filtered_data['humidity'].mean():.1f}%")
    st.write(f"Minimum: {filtered_data['humidity'].min():.1f}%")
    st.write(f"Maximum: {filtered_data['humidity'].max():.1f}%")

with stats_col2:
    st.subheader("Air Quality Statistics")
    st.write(f"Average AQI: {filtered_data['air_quality'].mean():.0f}")
    st.write(f"Best AQI: {filtered_data['air_quality'].min():.0f}")
    st.write(f"Worst AQI: {filtered_data['air_quality'].max():.0f}")

    st.subheader("Bird Activity Statistics")
    st.write(
        f"Average Activity: {filtered_data['bird_activity'].mean():.1f}/100")
    st.write(f"Peak Activity: {filtered_data['bird_activity'].max():.1f}/100")
    st.write(f"Low Activity: {filtered_data['bird_activity'].min():.1f}/100")

# ========================================
# STEP 12: ADD EDUCATIONAL INFO
# ========================================
with st.expander("📚 Learn About Air Quality Index (AQI)"):
    st.markdown("""
    **What is AQI?**
    - **0-50 (Good)**: Air quality is satisfactory, perfect for birds
    - **51-100 (Moderate)**: Acceptable air quality for most birds
    - **101-150 (Unhealthy for Sensitive)**: Some bird species may be affected
    - **151+ (Unhealthy)**: All birds may experience reduced activity

    Lower AQI numbers are better for bird habitats!
    """)

with st.expander("🐦 How Environment Affects Birds"):
    st.markdown("""
    **Temperature**: Most birds are active between 15-25°C (59-77°F)

    **Humidity**: Birds prefer moderate humidity (50-70%) for healthy breathing

    **Air Quality**: Clean air is essential for bird respiratory health

    **Wind**: Light winds are okay, but strong winds reduce bird activity

    **Rain**: Some birds are more active before rain, others less active during rain
    """)

# ========================================
# STEP 13: FOOTER
# ========================================
st.markdown("---")

footer_col1, footer_col2, footer_col3 = st.columns(3)

with footer_col1:
    st.markdown("""
    **📊 Data Insights**
    - Total Records: {:,}
    - Time Span: {} days
    - Update Frequency: Hourly
    """.format(len(filtered_data), days_to_show))

with footer_col2:
    st.markdown("""
    **🛠️ Built With**
    - Python & Streamlit
    - Plotly Visualizations
    - Pandas Data Analysis
    """)

with footer_col3:
    st.markdown("""
    **📈 Data Quality**
    - Complete Dataset ✓
    - Real-time Analysis ✓
    - Interactive Filters ✓
    """)

st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #7f8c8d;'>
    <p>Environmental Bird Habitat Dashboard | © 2025 | Built for Conservation & Education</p>
</div>
""", unsafe_allow_html=True)

  