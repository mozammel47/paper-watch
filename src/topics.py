"""Load the topic registry and turn it into Europe PMC queries."""
from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
REGISTRY = ROOT / "data" / "topics.yaml"


def load(path: Path = REGISTRY) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def _field_clause(term: str) -> str:
    """Match a term in the title or the abstract, never the full text.

    A full-text match on something like "experimental evolution" returns every
    paper that mentions the idea in its discussion, which is not an alert, it
    is a firehose.
    """
    quoted = f'"{term}"'
    return f"(TITLE:{quoted} OR ABSTRACT:{quoted})"


def build_query(topic: dict) -> str:
    """One Europe PMC query string for a topic."""
    clauses = [_field_clause(t) for t in topic.get("terms", [])]
    for pair in topic.get("pairs", []):
        both = " AND ".join(_field_clause(t) for t in pair)
        clauses.append(f"({both})")
    if not clauses:
        return ""
    return " OR ".join(clauses)


def author_query(authors: list[str]) -> str:
    return " OR ".join(f'AUTH:"{a}"' for a in authors)


def by_priority(data: dict) -> list[dict]:
    return sorted(data["topics"], key=lambda t: (t.get("priority", 9), t["label"]))


def label_for(data: dict, topic_id: str) -> str:
    for t in data["topics"]:
        if t["id"] == topic_id:
            return t["label"]
    return topic_id
