from services.places_service import get_places

def places_agent(city:str):
    result = get_places(city)

    return{
        'agent' : 'places',
        'result' : result
    }