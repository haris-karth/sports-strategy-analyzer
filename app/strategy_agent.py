import ollama
import json


def build_context(data):
    context = ""

    if data.sport.lower() == "cricket":
        context += """
        Cricket Strategic Rules:
        - Use yorkers in death overs.
        - Slow pitch favors spinners.
        - Protect short boundaries.
        - Adjust field to left-right combos.
        """

    if data.sport.lower() == "football":
        context += """
        Football Strategic Rules:
        - Against high press use quick transitions.
        - Against low block use width.
        - Manage midfield overload.
        """

    return context


def generate_strategy(data):

    context = build_context(data)

    system_prompt = f"""
    You are a professional {data.sport} strategy architect.

    Match Format: {data.match_format}
    Opponent: {data.opponent}
    Venue: {data.venue_type}

    Use this domain knowledge:
    {context}

    Provide response strictly in JSON:

    {{
        "game_plan": "...",
        "key_tactical_moves": "...",
        "player_utilization": "...",
        "risk_management": "...",
        "future_adjustments": "..."
    }}
    """

    response = ollama.chat(
        model="tinyllama",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": data.situation}
        ]
    )

    content = response["message"]["content"]

    try:
        return json.loads(content)
    except:
        return {"error": "Invalid JSON", "raw_response": content}