import os
import requests
from typing import Optional
from dataclasses import dataclass
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

@dataclass
class WeatherInfo:
    temperature: float
    feels_like: float
    humidity: int
    description: str
    wind_speed: float
    pressure: int
    location_name: str
    rain_1h: Optional[float] = None
    visibility: Optional[float] = None

def get_weather_by_city(city: str) -> str:
    """Get the current weather for a specified city using OpenWeatherMap API."""
    WEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
    if not WEATHER_API_KEY:
        return "Weather API key not found. Please set OPENWEATHER_API_KEY in your .env file."
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        weather_info = WeatherInfo(
            temperature=data["main"]["temp"],
            feels_like=data["main"]["feels_like"],
            humidity=data["main"]["humidity"],
            description=data["weather"][0]["description"],
            wind_speed=data["wind"]["speed"],
            pressure=data["main"]["pressure"],
            location_name=data["name"],
            visibility=data.get("visibility"),
            rain_1h=data.get("rain", {}).get("1h"),
        )
        weather_report = (
            f"Weather in {weather_info.location_name}:\n"
            f"- Temperature: {weather_info.temperature}°C (feels like {weather_info.feels_like}°C)\n"
            f"- Conditions: {weather_info.description}\n"
            f"- Humidity: {weather_info.humidity}%\n"
            f"- Wind speed: {weather_info.wind_speed} m/s\n"
            f"- Pressure: {weather_info.pressure} hPa\n"
        )
        return weather_report
    except requests.exceptions.RequestException as e:
        return f"Error fetching weather data: {str(e)}"
    except KeyError:
        return "City not found or invalid response from weather API."

def ask_gemini(prompt: str) -> str:
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    if not GEMINI_API_KEY:
        return "Gemini API key not found. Please set GEMINI_API_KEY in your .env file."
    genai.configure(api_key=GEMINI_API_KEY)
    try:
        model = genai.GenerativeModel("gemini-2.0-flash")
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"Error from Gemini API: {e}"

if __name__ == "__main__":
    # User se shehar ka naam lein
    city = input("enter the name of the city like karachi, lahore etc: ")
    weather = get_weather_by_city(city)
    print("\n=== Weather Report ===")
    print(weather)
    if "Error" not in weather and "not found" not in weather:
        summary = ask_gemini(
            f"Give a friendly summary and clothing advice for this weather:\n{weather}"
        )
        print("\n=== Gemini Advice ===")
        print(summary)