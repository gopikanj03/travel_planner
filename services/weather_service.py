import requests
import os
from dotenv import load_dotenv

load_dotenv()

OPENWEATHER_KEY = os.getenv("OPENWEATHER_API_KEY")


def get_weather(city: str):

    if not city or city.strip() == "":
        return {
            "error": "No city provided"
        }

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": OPENWEATHER_KEY,
        "units": "metric"
    }

    response = requests.get(url, params=params)
    data = response.json()

    print("Weather Response:", data)

    if "main" not in data:
        return {
            "error": "Could not fetch weather",
            "api_response": data
        }

    return {
        "city": city,
        "temp": data["main"]["temp"],
        "condition": data["weather"][0]["main"]
    }