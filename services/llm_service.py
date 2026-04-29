import requests
import json

def ask_gemma(prompt:str):
    url = 'http://localhost:11434/api/generate'

    payload={
        'model':'gemma4:e4b',
        'prompt': prompt,
        "stream": False
    }

    response = requests.post(url, json=payload)
    data = response.json()

    return data["response"]
    
def gemma_route_query(user_query:str):

    system_prompt = """
You are an intelligent travel planning router.

Your job:
1. Read user travel query
2. Detect source place if mentioned
3. Detect destination place
4. Decide whether weather info is needed
5. Decide whether places recommendation is needed
6. Decide whether route calculation is needed

Rules:
- If source not mentioned, set source as empty string
- If destination unclear, guess best likely destination
- Always return JSON only
- No explanation text
-DO NOT GIVE OUT OF THE CONTEXT ANSWERS.
"""
    user_prompt=f"""
User Query:
{user_query}

Return JSON:

{{
  "source": "",
  "destination": "",
  "needs_weather": true,
  "needs_places": false,
  "needs_route": false
}}
"""

    final_prompt = system_prompt + "\n\n" + user_prompt

    reply = ask_gemma(final_prompt)

    try:
        return json.loads(reply)
    except:
        return {
            "source": "",
            "destination": "",
            "needs_weather": True,
            "needs_places": False,
            "needs_route": False
            }

def generate_travel_answer(user_query: str, state: dict):

    prompt = f"""
You are a smart travel assistant.

User asked:
{user_query}

Available travel data:
{json.dumps(state, indent=2)}

Write a friendly, useful travel response.

Rules:
- Be concise but helpful
- Mention weather if available
- Mention places if available
- Mention route if available
- If weather is bad, warn user politely
- Sound natural and professional
- ANSWER ONLY TO THE QUESTION. NO EXTRA DETAILS NEEDED.
"""

    return ask_gemma(prompt)