"""Deterministic agent workflow: plan -> call tools -> report.

The planner is rule-based so the project runs offline with no API key.
`Agent.run` records every tool call, mirroring how an LLM tool-calling
loop would be traced; an LLM planner can replace `_plan` later.
"""
from dataclasses import dataclass, field
from .models import Issue, Ticket
from .tools import TicketStore, assess_priority, classify_issue

@dataclass
class ToolCall:
    tool: str
    result: str

@dataclass
class AgentResult:
    ticket: Ticket
    duplicate_of: str | None
    tool_calls: list[ToolCall] = field(default_factory=list)

class TriageAgent:
    def __init__(self, store: TicketStore | None = None) -> None:
        self.store = store or TicketStore()

    def run(self, issue: Issue) -> AgentResult:
        if not issue.title.strip():
            raise ValueError("issue title is required")
        calls: list[ToolCall] = []
        category = classify_issue(issue)
        calls.append(ToolCall("classify_issue", category))
        priority = assess_priority(issue)
        calls.append(ToolCall("assess_priority", priority.value))
        similar = self.store.find_similar(issue.title)
        calls.append(ToolCall("find_similar", f"{len(similar)} similar ticket(s)"))
        ticket = self.store.create_ticket(issue, category, priority)
        calls.append(ToolCall("create_ticket", ticket.key))
        return AgentResult(ticket=ticket,
                           duplicate_of=similar[0].key if similar else None,
                           tool_calls=calls)
