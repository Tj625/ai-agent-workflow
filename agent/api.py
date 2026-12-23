"""Optional HTTP API: uvicorn agent.api:app --reload"""
from dataclasses import asdict
from fastapi import FastAPI
from pydantic import BaseModel, Field
from .models import Issue
from .workflow import TriageAgent

app = FastAPI(title="AI Agent Workflow", version="0.1.0")
agent = TriageAgent()

class IssueIn(BaseModel):
    title: str = Field(min_length=1)
    body: str = ""
    reporter: str = "unknown"
    labels: list[str] = Field(default_factory=list)

@app.get("/health")
def health() -> dict:
    return {"status": "ok", "tickets": len(agent.store.tickets)}

@app.post("/triage", status_code=201)
def triage(issue: IssueIn) -> dict:
    result = agent.run(Issue(**issue.model_dump()))
    return {"ticket": asdict(result.ticket), "duplicate_of": result.duplicate_of,
            "tool_calls": [asdict(c) for c in result.tool_calls]}

@app.get("/tickets")
def tickets() -> list[dict]:
    return [asdict(t) for t in agent.store.tickets]
