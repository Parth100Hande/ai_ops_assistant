import os
import requests
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()


def get_weather(city: str) -> dict:
    """
    Fetches current weather information for a given city.
    Returns temperature and weather condition.
    """

    api_key = os.getenv("OPENWEATHER_API_KEY")

    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }

    response = requests.get(url, params=params)
    data = response.json()

    weather_info = {
        "city": city,
        "temperature_celsius": data["main"]["temp"],
        "condition": data["weather"][0]["description"]
    }

    return weather_info
