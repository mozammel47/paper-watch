"""Assign topics to papers, deduplicate, and rank."""
from __future__ import annotations

import datetime as dt
import re

import topics as T


def _norm_title(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", (title or "").lower())[:120]


def key(paper: dict) -> str:
    """Identity for deduplication. DOI first, then PMID, then the title."""
    if paper.get("doi"):
        return f"doi:{paper['doi']}"
    if paper.get("pmid"):
        return f"pmid:{paper['pmid']}"
    return f"title:{_norm_title(paper['title'])}"


def _term_in(term: str, blob: str) -> bool:
    return term.lower() in blob


def assign_topics(paper: dict, data: dict) -> list[str]:
    """Which topics a paper belongs to, matched on title and abstract only."""
    blob = f"{paper.get('title','')} {paper.get('abstract','')}".lower()
    found = []
    for topic in data["topics"]:
        hit = any(_term_in(t, blob) for t in topic.get("terms", []))
        if not hit:
            hit = any(all(_term_in(t, blob) for t in pair)
                      for pair in topic.get("pairs", []))
        if hit:
            found.append(topic["id"])
    return found


def is_recent(paper: dict, today: dt.date, days: int) -> bool:
    raw = str(paper.get("date") or "")
    for fmt in ("%Y-%m-%d", "%Y-%m", "%Y"):
        try:
            d = dt.datetime.strptime(raw[: {"%Y-%m-%d": 10, "%Y-%m": 7, "%Y": 4}[fmt]], fmt).date()
        except (ValueError, KeyError):
            continue
        return (today - d).days <= days
    return True        # undated, keep it rather than silently drop it


def score(paper: dict, data: dict, assigned: list[str]) -> int:
    """Rank within a topic. Priority journal, watched author, preprint freshness."""
    s = 0
    prio = {t["id"]: t.get("priority", 9) for t in data["topics"]}
    if assigned:
        s += max(0, 4 - min(prio.get(a, 9) for a in assigned)) * 3
    s += min(len(assigned), 3) * 2          # cross-topic papers are usually the good ones

    journal = (paper.get("journal") or "").lower()
    if any(j.lower() in journal for j in data.get("priority_journals", [])):
        s += 6

    authors = (paper.get("authors") or "").lower()
    for a in data.get("watch_authors", []):
        surname = a.split()[0].lower()
        if surname and surname in authors:
            s += 5
            break
    return s


def collate(papers: list[dict], data: dict, today: dt.date,
            days: int) -> tuple[dict, dict]:
    """Deduplicate, assign topics, drop stale, group by topic.

    A paper matching several topics is filed once, under its highest
    priority topic, with the others shown as tags. Listing it four times
    makes the digest look full while saying nothing new.
    """
    merged: dict[str, dict] = {}
    for paper in papers:
        k = key(paper)
        existing = merged.get(k)
        if existing is None:
            merged[k] = paper
            continue
        # Prefer the record with an abstract, then the non-preprint version.
        if len(paper.get("abstract") or "") > len(existing.get("abstract") or ""):
            merged[k] = {**existing, **paper}
        if existing.get("is_preprint") and not paper.get("is_preprint"):
            merged[k]["is_preprint"] = False
            merged[k]["journal"] = paper.get("journal") or existing.get("journal")

    grouped: dict[str, list] = {}
    stats = {"seen": len(papers), "unique": len(merged), "kept": 0, "stale": 0,
             "untopiced": 0}

    for paper in merged.values():
        if not is_recent(paper, today, days):
            stats["stale"] += 1
            continue
        assigned = assign_topics(paper, data)
        if not assigned:
            # Came from an author search or a preprint sweep with no topic hit.
            if paper.get("topic") == "_authors":
                assigned = ["_authors"]
            else:
                stats["untopiced"] += 1
                continue
        paper["_score"] = score(paper, data, assigned)
        paper["_topics"] = assigned
        # Tie-break on the order topics are written in the registry, which is
        # the author's own ordering, rather than alphabetically.
        order = {t["id"]: i for i, t in enumerate(data["topics"])}
        prio = {t["id"]: t.get("priority", 9) for t in data["topics"]}
        primary = min(assigned, key=lambda a: (prio.get(a, 9), order.get(a, 99)))
        grouped.setdefault(primary, []).append(paper)
        stats["kept"] += 1

    for topic_id in grouped:
        grouped[topic_id].sort(key=lambda p: (-p["_score"], str(p.get("date", ""))[::-1]))
    return grouped, stats
