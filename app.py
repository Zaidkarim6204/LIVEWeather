import streamlit as st
import requests
from datetime import datetime, timezone, timedelta

# --- IMPORTANT: API Key Setup ---
# For this to work, create a file named .streamlit/secrets.toml
# and add your API key to it like this:
# OPENWEATHER_API_KEY = "your_actual_api_key_here"
try:
    API_KEY = "ea7179dc05df08002aeeddd65327bac8"
except KeyError:
    st.error("API key not found! Please add it to your Streamlit secrets.")
    st.stop()

def get_weather_data(city):
    """Fetches weather data for a given city from the OpenWeatherMap API."""
    base_url = "http://api.openweathermap.org/data/2.5/weather"
    params = {
        'q': city,
        'appid': API_KEY,
        'units': 'metric'
    }
    try:
        response = requests.get(base_url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        st.error(f"Error fetching data: Could not connect to the weather service.")
        return None

# --- Page Configuration ---
st.set_page_config(
    page_title="Live Weather App",
    page_icon="🌦",
    layout="centered"
)

# --- Main App UI ---
st.title("🌦 Live Weather Dashboard")
st.markdown("Enter a city name to get the current weather conditions.")

city_input = st.text_input("City Name", "Jamshedpur", label_visibility="collapsed")

if st.button("Get Weather", use_container_width=True):
    if not city_input:
        st.warning("Please enter a city name.")
    else:
        weather_data = get_weather_data(city_input)
        
        if weather_data and weather_data.get("cod") == 200:
            city_name = weather_data.get("name", city_input)
            country = weather_data.get("sys", {}).get("country")
            description = weather_data.get("weather", [{}])[0].get("description", "N/A").capitalize()
            icon_code = weather_data.get("weather", [{}])[0].get("icon")
            temperature = weather_data.get("main", {}).get("temp")
            feels_like = weather_data.get("main", {}).get("feels_like")
            humidity = weather_data.get("main", {}).get("humidity")
            wind_speed = weather_data.get("wind", {}).get("speed")

            st.header(f"{city_name}, {country}")
            
            col1, col2 = st.columns([1, 2])
            with col1:
                if icon_code:
                    st.image(f"http://openweathermap.org/img/wn/{icon_code}@2x.png", width=100)
            
            with col2:
                st.metric(label="Temperature", value=f"{temperature}°C")
                st.write(f"*Feels like:* {feels_like}°C")
                st.write(f"*Condition:* {description}")

            st.divider()
            
            col3, col4, col5 = st.columns(3)
            with col3:
                st.metric(label="Humidity", value=f"{humidity}%")
            with col4:
                st.metric(label="Wind Speed", value=f"{wind_speed} m/s")
            with col5:
                try:
                    sunrise_utc_ts = weather_data['sys']['sunrise']
                    sunset_utc_ts = weather_data['sys']['sunset']
                    timezone_offset = weather_data.get('timezone', 0)

                    local_tz = timezone(timedelta(seconds=timezone_offset))
                    
                    sunrise_local_time = datetime.fromtimestamp(sunrise_utc_ts, tz=local_tz)
                    sunset_local_time = datetime.fromtimestamp(sunset_utc_ts, tz=local_tz)
                    
                    st.metric(label="Sunrise", value=sunrise_local_time.strftime('%I:%M %p'))
                    st.metric(label="Sunset", value=sunset_local_time.strftime('%I:%M %p'))

                except (KeyError, TypeError):
                    st.write("Time data not available.")
        
        elif weather_data and weather_data.get("message"):
            st.error(f"Error: {weather_data.get('message').capitalize()}")