from dataclasses import dataclass, field
from enum import Enum

class Priority(str, Enum):
    LOW = "low"; MEDIUM = "medium"; HIGH = "high"; CRITICAL = "critical"

@dataclass
class Issue:
    title: str
    body: str = ""
    reporter: str = "unknown"
    labels: list[str] = field(default_factory=list)

@dataclass
class Ticket:
    key: str
    title: str
    description: str
    priority: Priority
    category: str
    assignee: str
    labels: list[str] = field(default_factory=list)
    status: str = "To Do"
