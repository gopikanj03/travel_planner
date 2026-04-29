from langgraph.graph import StateGraph, END
from graph.state import TravelState
from agents.weather_agent import weather_agent
from agents.places_agent import places_agent
from agents.route_agent import route_agent
from services.llm_service import gemma_route_query
from services.llm_service import generate_travel_answer

#ROUTER NODE
def router_node(state):

    query = state["query"]

    decision = gemma_route_query(query)

    return {
        "destination": decision["destination"],
        "needs_weather": decision["needs_weather"],
        "needs_places": decision["needs_places"],
        "needs_route": decision["needs_route"]
    }

#WEATHER NODE

def weather_node(state:TravelState):
    result = weather_agent(state['destination'])
    return {
        'weather_result':result
    }

#PLACES NODE

def places_node(state:TravelState):
    result=places_agent(state['destination'])
    return {
        'places_result':result
    }

#ROUTER NODE

def route_node(state: TravelState):

    result = route_agent("Kochi", state["destination"])

    return {
        "route_result": result
    }

#FINAL NODE

def final_node(state):

    answer = generate_travel_answer(
        user_query=state["query"],
        state=state
    )

    return {
        "final_answer": answer
    }

#DECISION FUNCTION

def route_decision(state:TravelState):
    paths=[]

    if state.get('needs_weather'):
        paths.append('weather')

    if state.get('needs_places'):
        paths.append('places')

    if state.get('needs_route'):
        paths.append('route')

    if not paths:
        paths.append('final')

    return paths

#BUILD GRAPH

builder = StateGraph(TravelState)

builder.add_node('router', router_node)
builder.add_node('weather',weather_node)
builder.add_node("places", places_node)
builder.add_node("route", route_node)
builder.add_node("final", final_node)

builder.set_entry_point('router')
builder.add_conditional_edges(
    'router',
    route_decision,
    {'weather':'weather',
        'places':'places',
        'route':'route',
        'final':'final'

    }
    )
    

builder.add_edge('weather','final')
builder.add_edge('places','final')
builder.add_edge('route','final')
builder.add_edge('final',END)

travel_graph = builder.compile()