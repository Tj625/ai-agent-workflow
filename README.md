# AI Agent Workflow — Issue Triage Agent

An agent that triages incoming issues and creates Jira-style tickets:
it classifies the issue, assesses priority, checks for duplicates, routes
to a team, and records every tool call it makes. Built by Tejaswini
Chinthala, inspired by real ticket-automation work on a trading-platform team.

## How it works
`TriageAgent.run(issue)` executes a traced tool-calling workflow:
1. `classify_issue` — category from keywords (data-pipeline, bug, access, …)
2. `assess_priority` — critical/high/medium/low from urgency signals
3. `find_similar` — duplicate detection against existing tickets
4. `create_ticket` — sequential `ENG-n` key, assignee by category, labels

## Honest scope
The planner is deterministic and rule-based so it runs offline with no API
key — it is **not** calling an LLM today. The tool interface and trace are
shaped so an LLM planner can replace the rules without changing the tools.
Tickets are stored in memory, not in a real Jira instance.

## Run
```bash
pip install -r requirements.txt
python -m agent.cli "ETL pipeline backfill fails" --body "Spark ingestion error, blocking reports"
uvicorn agent.api:app --reload   # optional HTTP API: POST /triage, GET /tickets
```

## Tests
```bash
pip install -r requirements-dev.txt
python -m pytest -q
```

## License
MIT — see [LICENSE](LICENSE).
