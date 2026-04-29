from services.route_service import get_route

def route_agent(from_city: str, to_city: str):

    result = get_route(from_city, to_city)

    return {
        "agent": "route",
        "result": result
    }