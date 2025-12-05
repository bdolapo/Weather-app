import streamlit as st
import requests

st.set_page_config(page_title="Weather App", page_icon="⛅")

st.title("🌤️ Simple Weather App")

API_KEY = st.secrets["99ab8f9067386049e9fa1a8fb91558dd"]   # secret key stored safely

city = st.text_input("Enter a city name")

if st.button("Get Weather"):
    if city:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            temp = data["main"]["temp"]
            desc = data["weather"][0]["description"].title()
            humidity = data["main"]["humidity"]
            wind = data["wind"]["speed"]

            st.success(f"Weather for **{city.title()}**")
            st.write(f"🌡 Temperature: **{temp}°C**")
            st.write(f"🌥 Condition: **{desc}**")
            st.write(f"💧 Humidity: **{humidity}%**")
            st.write(f"💨 Wind Speed: **{wind} m/s**")

        else:
            st.error("City not found! Try again.")
    else:
        st.warning("Please enter a city name.")
