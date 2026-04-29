# Smart Travel Planner

Smart Travel Planner is an Agentic AI based travel assistant that understands user travel queries, decides which tools to use, fetches live data from APIs, and returns intelligent travel suggestions.

## Features

- Understands natural language travel queries
- Weather based trip suggestions
- Tourist attraction recommendations
- Route distance and ETA calculation
- AI powered query routing using Gemma
- LangGraph multi-agent workflow
- FastAPI backend
- Streamlit frontend UI

## Example Queries

- Can I travel to Munnar tomorrow?
- Plan a one-day trip to Fort Kochi
- Suggest places in Kottayam
- Tourist attractions in Alappuzha
- Is Vagamon good this weekend?

## Tech Stack

- Python
- FastAPI
- LangGraph
- Ollama
- Gemma (gemma4:e4b)
- Streamlit
- OpenWeatherMap API
- Geoapify API
- OpenRouteService API

## Project Structure

```text
travel_planner/
│── main.py
│── ui.py
│── requirements.txt
│── .env
│── README.md

├── graph/
│   └── travel_graph.py

├── agents/
│   ├── weather_agent.py
│   ├── places_agent.py
│   └── route_agent.py

├── services/
│   ├── weather_service.py
│   ├── places_service.py
│   └── route_service.py

└── utils/
    └── llm.py