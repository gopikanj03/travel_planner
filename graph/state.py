from typing import TypedDict, Optional

class TravelState(TypedDict, total=False):

    query:str
    destination:str

    needs_weather:bool
    needs_places:bool
    needs_route:bool

    weather_result:dict
    places_result:dict
    route_result:dict

    final_answer:str
