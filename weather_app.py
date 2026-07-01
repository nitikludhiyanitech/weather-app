import requests
import streamlit as st

st.title("🌤️ Weather App")
st.write("Get real time weather for any city!")

API_KEY = "e46e0726726274bd6dcfa4f93498351f" 
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

city = st.text_input("Enter city name:")

if st.button("Get Weather"):
    if city == "":
        st.warning("Please enter a city name!")
    else:
        params = {
            "q": city,
            "appid": API_KEY,
            "units": "metric"
        }

        response = requests.get(BASE_URL, params=params)
        data = response.json()

        if data["cod"] == 200:
            name        = data["name"]
            country     = data["sys"]["country"]
            temp        = data["main"]["temp"]
            feels_like  = data["main"]["feels_like"]
            humidity    = data["main"]["humidity"]
            description = data["weather"][0]["description"]
            wind        = data["wind"]["speed"]

            st.success(f"📍 {name}, {country}")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric("🌡️ Temperature", f"{temp}°C")
                st.metric("🤔 Feels Like", f"{feels_like}°C")

            with col2:
                st.metric("💧 Humidity", f"{humidity}%")
                st.metric("🌬️ Wind Speed", f"{wind} m/s")

            with col3:
                st.metric("☁️ Condition", description.title())

        else:
            st.error("City not found! Try again.")