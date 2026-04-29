from fastapi import FastAPI
from pydantic import BaseModel
import requests
import os
from dotenv import load_dotenv
from agents.weather_agent import weather_agent
from agents.places_agent import places_agent
from agents.route_agent import route_agent
from graph.travel_graph import travel_graph

load_dotenv()

OPENWEATHER_KEY = os.getenv("OPENWEATHER_API_KEY")
GEOAPIFY_KEY = os.getenv("GEOAPIFY_API_KEY")
OPENROUTESERVICE_KEY = os.getenv("OPENROUTESERVICE_API_KEY")

app=FastAPI()

class QueryRequest(BaseModel):
    query:str

@app.get('/')
def home():
    return {'message':'Smart Travel Planner Running!'}

@app.get('/health')
def health():
    return {'status':'ok'}

def ask_gemma(prompt:str):
    url = 'http://localhost:11434/api/generate'
    
    payload = {
        'model':'gemma4:e4b',
        'prompt':prompt,
        'stream':False
    }
    response = requests.post(url,json=payload)
    data = response.json()

    return data['response']

def get_weather(city:str):
    url = 'https://api.openweathermap.org/data/2.5/weather'

    params = {
        'q' : city,
        'appid' : OPENWEATHER_KEY,
        'units' : 'metric'
    }

    response = requests.get(url, params=params)
    data = response.json()

    return {
        'city':city,
        'temp': data['main']['temp'],
        'condition' : data['weather'][0]['main'],
        'humidity' : data['main']['humidity']    
        }

def get_places(city: str):

    # -------------------------
    # STEP 1: Geocode city name
    # -------------------------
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

    # -------------------------
    # STEP 2: Search attractions nearby
    # -------------------------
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
        return {
            "error": "No places found",
            "response": places_data
        }

    places = []

    for item in places_data["features"]:
        name = item["properties"].get("name")
        if name:
            places.append(name)

    return {
        "city": city,
        "places": places
    }

def get_route(from_city: str, to_city:str):
    geo_url = "https://api.geoapify.com/v1/geocode/search"

    from_res = requests.get(
        geo_url,
        params={"text": from_city, "apiKey": GEOAPIFY_KEY}
    ).json()

    to_res = requests.get(
        geo_url,
        params={"text": to_city, "apiKey": GEOAPIFY_KEY}
    ).json()

    from_lat = from_res["features"][0]["properties"]["lat"]
    from_lon = from_res["features"][0]["properties"]["lon"]

    to_lat = to_res["features"][0]["properties"]["lat"]
    to_lon = to_res["features"][0]["properties"]["lon"]

    # OpenRouteService API
    url = "https://api.openrouteservice.org/v2/directions/driving-car"

    headers = {
        "Authorization": OPENROUTESERVICE_KEY,
        "Content-Type": "application/json"
    }

    body = {
        "coordinates": [
            [from_lon, from_lat],
            [to_lon, to_lat]
        ]
    }

    response = requests.post(url, json=body, headers=headers)
    data = response.json()

    summary = data["routes"][0]["summary"]

    return {
        "from": from_city,
        "to": to_city,
        "distance_km": round(summary["distance"] / 1000, 2),
        "duration_hours": round(summary["duration"] / 3600, 2)
    }

@app.post('/query')
def query_api(req:QueryRequest):
    
    result = travel_graph.invoke({
        'query':req.query
    })    

    return{
    'success':True,
    'query': req.query,
    'answer': result['final_answer']
    }

@app.get("/weather/{city}")
def weather_test(city: str):
    return get_weather(city)


@app.get("/places/{city}")
def places_test(city: str):
    return get_places(city)


@app.get("/route/{from_city}/{to_city}")
def route_test(from_city: str, to_city: str):
    return get_route(from_city, to_city)

@app.get("/agent/weather/{city}")
def test_weather_agent(city: str):
    return weather_agent(city)


@app.get("/agent/places/{city}")
def test_places_agent(city: str):
    return places_agent(city)


@app.get("/agent/route/{from_city}/{to_city}")
def test_route_agent(from_city: str, to_city: str):
    return route_agent(from_city, to_city)