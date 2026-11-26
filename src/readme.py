"""Regenerate README.md as the current reading list."""
from __future__ import annotations

import datetime as dt
from pathlib import Path

import topics as T

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"


def build(grouped: dict, data: dict, stats: dict, today: dt.date,
          new_count: int) -> str:
    out = ["# paper-watch", ""]
    out.append(
        "A weekly literature alert. Searches Europe PMC, bioRxiv and medRxiv "
        "for a fixed set of topics, matched in the **title or abstract only** "
        "so that a common phrase does not return every paper that mentions it "
        "in passing."
    )
    out.append("")
    out.append("> Setup and how to change the topics live in [SETUP.md](SETUP.md).")
    out.append("> This page is regenerated every run. Do not edit it by hand.")
    out.append("")
    out.append(
        f"*Last run {today:%d %B %Y} · {new_count} new papers · "
        f"{stats.get('unique', 0)} records examined*"
    )
    out.append("")

    out.append("## Topics watched")
    out.append("")
    out.append("| Priority | Topic | Terms | New this week |")
    out.append("|---|---|---|---|")
    for topic in T.by_priority(data):
        n_terms = len(topic.get("terms", [])) + len(topic.get("pairs", []))
        out.append(
            f"| {topic.get('priority', 9)} | **{topic['label']}** | {n_terms} "
            f"| {len(grouped.get(topic['id'], []))} |"
        )
    out.append("")

    any_hits = any(grouped.get(t["id"]) for t in data["topics"]) or grouped.get("_authors")
    if not any_hits:
        out.append("No new papers this week.")
        out.append("")
    else:
        for topic in T.by_priority(data):
            items = grouped.get(topic["id"], [])
            if not items:
                continue
            out.append(f"## {topic['label']}")
            out.append("")
            for p in items:
                pre = " `preprint`" if p.get("is_preprint") else ""
                title = p["title"].replace("|", "/")
                out.append(f"- [{title}]({p.get('url','')}){pre}")
                out.append(
                    f"  <br><sub>{(p.get('authors') or '')[:90]} · "
                    f"{(p.get('journal') or '')[:60]} · {str(p.get('date',''))[:10]}</sub>"
                )
            out.append("")

        watched = grouped.get("_authors", [])
        if watched:
            out.append("## New from watched authors")
            out.append("")
            for p in watched:
                out.append(f"- [{p['title'].replace('|','/')}]({p.get('url','')})")
                out.append(f"  <br><sub>{(p.get('authors') or '')[:90]}</sub>")
            out.append("")

    out.append("---")
    out.append("")
    out.append(
        "Watched authors and priority journals are listed in "
        "`data/topics.yaml` and push a paper up the ranking. "
        "Europe PMC needs no API key."
    )
    out.append("")
    return "\n".join(out)


def write(grouped: dict, data: dict, stats: dict, today: dt.date,
          new_count: int) -> Path:
    README.write_text(build(grouped, data, stats, today, new_count), encoding="utf-8")
    return README
