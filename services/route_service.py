import requests
import os
from dotenv import load_dotenv

load_dotenv()

GEOAPIFY_KEY = os.getenv("GEOAPIFY_API_KEY")
ORS_KEY = os.getenv("OPENROUTESERVICE_API_KEY")


def get_route(from_city: str, to_city: str):

    # -----------------------------------
    # STEP 1: Convert source city to coordinates
    # -----------------------------------
    geo_url = "https://api.geoapify.com/v1/geocode/search"

    from_response = requests.get(
        geo_url,
        params={
            "text": from_city,
            "limit": 1,
            "apiKey": GEOAPIFY_KEY
        }
    )

    from_data = from_response.json()

    if "features" not in from_data or len(from_data["features"]) == 0:
        return {"error": f"Source city '{from_city}' not found"}

    from_lat = from_data["features"][0]["properties"]["lat"]
    from_lon = from_data["features"][0]["properties"]["lon"]

    # -----------------------------------
    # STEP 2: Convert destination city to coordinates
    # -----------------------------------
    to_response = requests.get(
        geo_url,
        params={
            "text": to_city,
            "limit": 1,
            "apiKey": GEOAPIFY_KEY
        }
    )

    to_data = to_response.json()

    if "features" not in to_data or len(to_data["features"]) == 0:
        return {"error": f"Destination city '{to_city}' not found"}

    to_lat = to_data["features"][0]["properties"]["lat"]
    to_lon = to_data["features"][0]["properties"]["lon"]

    # -----------------------------------
    # STEP 3: OpenRouteService Directions API
    # -----------------------------------
    route_url = "https://api.openrouteservice.org/v2/directions/driving-car"

    headers = {
        "Authorization": ORS_KEY,
        "Content-Type": "application/json"
    }

    body = {
        "coordinates": [
            [from_lon, from_lat],
            [to_lon, to_lat]
        ]
    }

    route_response = requests.post(route_url, json=body, headers=headers)
    route_data = route_response.json()

    if "routes" not in route_data:
        return {
            "error": "Could not calculate route",
            "response": route_data
        }

    summary = route_data["routes"][0]["summary"]

    distance_km = round(summary["distance"] / 1000, 2)
    duration_hours = round(summary["duration"] / 3600, 2)

    return {
        "from": from_city,
        "to": to_city,
        "distance_km": distance_km,
        "duration_hours": duration_hours
    }