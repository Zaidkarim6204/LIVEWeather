# 🌦 Live Weather App

A clean and intuitive web application that provides current weather conditions for any city in the world using the OpenWeatherMap API.

*[Live Demo Link](https://liveweather-b6xdypvrjpxv5yzk2w7deo.streamlit.app/)*



## About The Project

This app allows users to get instant, real-time weather information for any city. It fetches and displays key meteorological data, including temperature, humidity, wind speed, and sunrise/sunset times. The project focuses on creating a user-friendly experience and presenting data clearly using Streamlit's powerful layout features.

---

### Key Features

* Real-time Weather Data: Fetches live data from the OpenWeatherMap API.
* Global Search: Users can search for any city worldwide.
* Clear Data Presentation: Uses st.columns and st.metric to display weather data in a clean, organized layout.
* Dynamic Icons: Shows weather icons that correspond to the current conditions.
* Secure API Key Handling: Uses Streamlit's secrets management.

---

### Technologies Used

* Language: Python
* Framework: Streamlit
* Libraries: Requests

---

### Setup and Local Installation

To run this project locally, follow these steps:

1.  Clone the repository:
    bash
    git clone [https://github.com/your-username/your-repo-name.git](https://github.com/your-username/your-repo-name.git)
    cd your-repo-name
    
2.  Create a Conda environment:
    bash
    conda create -n weather_env python=3.9
    conda activate weather_env
    
3.  Install dependencies:
    bash
    pip install -r requirements.txt
    
4.  Add your API key:
    * Create a folder named .streamlit in the project directory.
    * Inside this folder, create a file named secrets.toml.
    * Add your OpenWeatherMap API key to this file:
        toml
        OPENWEATHER_API_KEY = "your_actual_api_key_goes_here"
        
5.  Run the app:
    bash
    streamlit run app.py
