import requests
import os
from dotenv import load_dotenv

load_dotenv()

GEOAPIFY_KEY = os.getenv("GEOAPIFY_API_KEY")


def get_places(city: str):

    # Step 1: Convert city to coordinates
    geo_url = "https://api.geoapify.com/v1/geocode/search"

    geo_params = {
        "text": city,
        "limit": 1,
        "apiKey": GEOAPIFY_KEY
    }

    geo_response = requests.get(geo_url, params=geo_params)
    geo_data = geo_response.json()

    if "features" not in geo_data or len(geo_data["features"]) == 0:
        return {"error": "Location not found"}

    lat = geo_data["features"][0]["properties"]["lat"]
    lon = geo_data["features"][0]["properties"]["lon"]

    # Step 2: Find attractions nearby
    places_url = "https://api.geoapify.com/v2/places"

    places_params = {
        "categories": "tourism.attraction",
        "filter": f"circle:{lon},{lat},5000",
        "bias": f"proximity:{lon},{lat}",
        "limit": 5,
        "apiKey": GEOAPIFY_KEY
    }

    places_response = requests.get(places_url, params=places_params)
    places_data = places_response.json()

    if "features" not in places_data:
        return {"error": "No places found"}

    places = []

    for item in places_data["features"]:
        name = item["properties"].get("name")
        if name:
            places.append(name)

    return {
        "city": city,
        "places": places
    }