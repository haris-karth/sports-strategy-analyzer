from pydantic import BaseModel


class SportsQuery(BaseModel):
    sport: str
    question: str

class StrategyRequest(BaseModel):
    sport: str
    match_format: str | None = None
    situation: str
    opponent: str | None = None
    venue_type: str | None = None