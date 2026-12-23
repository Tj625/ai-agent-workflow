"""Tools the agent can call. Each tool is a plain, testable function."""
from .models import Issue, Priority, Ticket

CATEGORY_RULES = [
    ("data-pipeline", ["pipeline", "etl", "backfill", "spark", "databricks", "ingestion"]),
    ("bug", ["error", "exception", "crash", "fails", "broken", "500"]),
    ("access", ["permission", "access", "login", "sso", "role"]),
    ("performance", ["slow", "timeout", "latency", "performance"]),
    ("feature", ["feature", "add support", "request", "enhancement"]),
]
TEAM_BY_CATEGORY = {
    "data-pipeline": "data-engineering", "bug": "backend", "access": "platform",
    "performance": "backend", "feature": "product-eng", "general": "triage",
}
CRITICAL_WORDS = ["production down", "outage", "data loss", "security breach", "p0"]
HIGH_WORDS = ["urgent", "blocking", "deadline today", "customers affected", "p1"]

def classify_issue(issue: Issue) -> str:
    text = f"{issue.title} {issue.body}".lower()
    for category, keywords in CATEGORY_RULES:
        if any(k in text for k in keywords):
            return category
    return "general"

def assess_priority(issue: Issue) -> Priority:
    text = f"{issue.title} {issue.body}".lower()
    if any(w in text for w in CRITICAL_WORDS):
        return Priority.CRITICAL
    if any(w in text for w in HIGH_WORDS):
        return Priority.HIGH
    if "when you get a chance" in text or "minor" in text:
        return Priority.LOW
    return Priority.MEDIUM

class TicketStore:
    """In-memory Jira-style ticket store with sequential keys."""
    def __init__(self, project: str = "ENG") -> None:
        self.project = project
        self.tickets: list[Ticket] = []

    def create_ticket(self, issue: Issue, category: str, priority: Priority) -> Ticket:
        ticket = Ticket(
            key=f"{self.project}-{len(self.tickets) + 1}",
            title=issue.title,
            description=issue.body or issue.title,
            priority=priority,
            category=category,
            assignee=TEAM_BY_CATEGORY.get(category, "triage"),
            labels=sorted(set(issue.labels + [category])),
        )
        self.tickets.append(ticket)
        return ticket

    def find_similar(self, title: str) -> list[Ticket]:
        words = {w for w in title.lower().split() if len(w) > 3}
        return [t for t in self.tickets
                if words & {w for w in t.title.lower().split() if len(w) > 3}]
