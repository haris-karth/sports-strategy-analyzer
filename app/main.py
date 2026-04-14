from fastapi import FastAPI
from app.models import SportsQuery
from app.ai_engine import analyze_sports_query

from app.models import StrategyRequest
from app.strategy_agent import generate_strategy

from fastapi.middleware.cors import CORSMiddleware



app = FastAPI(
    title="NED Sports AI Analyser",
    description="AI Agent for Cricket and Football Tactical Analysis",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"status": "running"}


@app.post("/analyze")
def analyze(query: SportsQuery):
    result = analyze_sports_query(query.question, query.sport)
    return {"analysis": result}

@app.post("/strategy")
def strategy(data: StrategyRequest):
    return generate_strategy(data)