import ollama
import json


def generate_context(sport: str, question: str) -> str:
    """
    Adds rule-based intelligence before calling LLM.
    """

    context = ""

    if sport.lower() == "cricket":
        context += """
        Cricket Tactical Knowledge:
        - Powerplay overs are high scoring.
        - Death overs require yorkers and slower balls.
        - Left-right batting combinations disturb line.
        - Spin effective on slow pitches.
        """

    if sport.lower() == "football":
        context += """
        Football Tactical Knowledge:
        - High press vulnerable to quick transitions.
        - Low block requires width and crossing.
        - 4-3-3 provides attacking width.
        - Counter-pressing after ball loss is effective.
        """

    return context


def analyze_sports_query(question: str, sport: str):

    extra_context = generate_context(sport, question)

    system_prompt = f"""
    You are an elite {sport} tactical analyst.

    Use the following domain knowledge:
    {extra_context}

    Respond strictly in JSON:

    {{
        "tactical_analysis": "...",
        "key_player_insights": "...",
        "strategy_recommendation": "...",
        "risk_factors": "..."
    }}
    """

    response = ollama.chat(
        model="llama3",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": question}
        ]
    )

    content = response["message"]["content"]

    try:
        return json.loads(content)
    except:
        return {"error": "Invalid JSON", "raw": content}