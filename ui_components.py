import streamlit as st

def show_weather(data, city):
    """Display weather information in the UI."""
    temp = data["main"]["temp"]
    desc = data["weather"][0]["description"].title()
    humidity = data["main"]["humidity"]
    wind = data["wind"]["speed"]

    st.success(f"Weather for **{city.title()}**")
    st.write(f"🌡 Temperature: **{temp}°C**")
    st.write(f"🌥 Condition: **{desc}**")
    st.write(f"💧 Humidity: **{humidity}%**")
    st.write(f"💨 Wind Speed: **{wind} m/s**")
