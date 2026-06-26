import requests
import streamlit as st
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("WEATHER_API_KEY")
st.set_page_config(
    page_title="Wheather App",
    page_icon="🌧️"
)
st.title("Wheather App")
st.write("Enter the city name and click the button to Fetch th data")
city = st.text_input("Enter the city Name")
API_URL = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

if st.button("fetch weather Data"):
    response = requests.get(API_URL)
    if response.status_code==200:
        st.success("Weather Data Fetched Successfully!")
        data = response.json()
        name = data["name"]
        country = data["sys"]["country"]
        st.subheader(f"{name}, {country}")

        temperature = data["main"]["temp"]
        speed = data["wind"]["speed"]
        weather = data["weather"][0]["main"]
        humidity = data["main"]["humidity"]

    


        col1, col2, col3, col4 =  st.columns(4)
        col1.metric("Temperature",f"🌡️{temperature}°C")
        col2.metric("wind speed",f"༄ {speed} m/s")
        col3.metric("Weather",f"⛈️{weather}")
        col4.metric("Humidity",f"💧{humidity}%")
    else:
        st.error("Please Enter valid city name")    