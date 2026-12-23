"""CLI: python -m agent.cli "Pipeline backfill fails" --body "Spark job error" """
import argparse, json
from dataclasses import asdict
from .models import Issue
from .workflow import TriageAgent

def main() -> None:
    p = argparse.ArgumentParser(description="Triage an issue into a ticket")
    p.add_argument("title")
    p.add_argument("--body", default="")
    p.add_argument("--reporter", default="unknown")
    args = p.parse_args()
    result = TriageAgent().run(Issue(args.title, args.body, args.reporter))
    print(json.dumps({
        "ticket": asdict(result.ticket),
        "duplicate_of": result.duplicate_of,
        "tool_calls": [asdict(c) for c in result.tool_calls],
    }, indent=2))

if __name__ == "__main__":
    main()
