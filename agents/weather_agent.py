from services.weather_service import get_weather

def weather_agent(city:str):
    result = get_weather(city)
    return {
        'agent' : 'weather',
        'result': result
    }