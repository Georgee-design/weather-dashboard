# app.py - CORRECTED VERSION
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
import numpy as np

# Page configuration
st.set_page_config(
    page_title="Weather Dashboard",
    page_icon="🌤️",
    layout="wide"
)

# Title
st.title("🌤️ Weather Dashboard")
st.markdown("---")

# Sidebar
with st.sidebar:
    st.header("Settings")
    
    # City selection
    cities = ["London", "New York", "Tokyo", "Paris", "Sydney"]
    selected_cities = st.multiselect(
        "Select cities:",
        cities,
        default=["London", "New York"]
    )
    
    # Units
    units = st.radio("Units:", ["°C", "°F"])
    
    # API key placeholder
    st.subheader("API Key")
    st.info("Get free key from: https://openweathermap.org/api")
    api_key = st.text_input("Enter your key:", type="password")

# Main content
if not selected_cities:
    st.warning("Please select at least one city from the sidebar")
else:
    # Display selected cities
    st.subheader(f"Selected Cities: {', '.join(selected_cities)}")
    
    # Create sample data
    dates = pd.date_range(start='2024-01-01', periods=7, freq='D')
    
    # Sample weather data
    weather_data = []
    for city in selected_cities:
        # Random temperatures for demo
        temps = [20 + i + (hash(city) % 10) for i in range(7)]
        for date, temp in zip(dates, temps):
            weather_data.append({
                "City": city,
                "Date": date,
                "Temperature": temp
            })
    
    df = pd.DataFrame(weather_data)
    
    # Display data
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Temperature Chart")
        fig = px.line(df, x="Date", y="Temperature", color="City",
                     title="7-Day Forecast")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Data Table")
        pivot_df = df.pivot_table(
            index="Date", 
            columns="City", 
            values="Temperature"
        ).round(1)
        st.dataframe(pivot_df, use_container_width=True)
    
    # Metrics - FIXED SYNTAX HERE!
    st.subheader("Current Conditions")
    cols = st.columns(len(selected_cities))
    
    for idx, city in enumerate(selected_cities):
        with cols[idx]:
            # FIXED LINE BELOW:
            temp_value = df[df['City'] == city]['Temperature'].iloc[0]
            st.metric(
                label=city,
                value=f"{temp_value:.1f}°C",
                delta="+2.5°C" if idx % 2 == 0 else "-1.3°C"
            )

# Footer
# Replace the footer section (around line 240) with:
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; padding: 1rem;">
    <div style="font-weight: bold; color: #4F46E5; margin-bottom: 0.5rem;">
        GAKOBO Weather Intelligence System
    </div>
    <div style="font-size: 0.9rem;">
        Last updated: {} • Built with Streamlit • Data from OpenWeatherMap
    </div>
    <div style="font-size: 0.8rem; color: #9CA3AF; margin-top: 0.5rem;">
        © 2024 GAKOBO Weather Station • Version 1.0
    </div>
</div>
""".format(datetime.now().strftime('%Y-%m-%d %H:%M:%S')), unsafe_allow_html=True)
