import streamlit as st
from main import get_weather_by_city,ask_gemini
import google.generativeai as genai


st.title("Weather Agent")
city = st.text_input("enter the name of the city like karachi, lahore etc:")

if city:
    weather = get_weather_by_city(city)
    st.subheader("Weather Report")
    st.write(weather)
    if "Error" not in weather and "not found" not in weather:
        summary = ask_gemini(
            f"give a friendly summary and clothing advice for this weather:\n{weather}"

        )
        st.subheader("Gemini Advice")
        st.write(summary)