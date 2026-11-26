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
        "[![weekly paper watch]"
        "(https://github.com/mozammel47/paper-watch/actions/workflows/weekly.yml/"
        "badge.svg)](https://github.com/mozammel47/paper-watch/actions/workflows/weekly.yml) "
        "[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)]"
        "(LICENSE)"
    )
    out.append("")
    out.append(
        "A weekly literature alert that runs itself. It searches Europe PMC, "
        "bioRxiv and medRxiv for a fixed set of research topics and emails a "
        "digest of what is new, then rewrites this page as the current "
        "reading list."
    )
    out.append("")
    out.append("### How it works")
    out.append("")
    out.append(
        "- **Title and abstract only.** Never full text. A full-text search "
        "for a phrase like *experimental evolution* returns every paper that "
        "mentions the idea in a discussion section, which is a firehose "
        "rather than an alert."
    )
    out.append(
        "- **Paired terms** for words that are useless alone. *Machine "
        "learning* only counts when it appears alongside *surveillance*, "
        "*outbreak* or *wastewater*."
    )
    out.append(
        "- **Deduplicated** by DOI, then PubMed ID, then normalised title, "
        "keeping whichever record carries the abstract."
    )
    out.append(
        "- **Filed once.** A paper matching several topics appears under its "
        "highest-priority topic with the rest shown as tags, because listing "
        "it four times makes a digest look full while saying nothing new."
    )
    out.append(
        "- **No API keys.** Europe PMC and the bioRxiv API are open. The "
        "whole thing runs on a GitHub Actions cron."
    )
    out.append("")
    out.append("### Reusing it")
    out.append("")
    out.append(
        "Fork it, replace `data/topics.yaml` with your own topics, and turn "
        "on Actions. Nothing in the code knows anything about the subject "
        "matter. Setup is in [SETUP.md](SETUP.md)."
    )
    out.append("")
    out.append("---")
    out.append("")
    out.append(
        f"*Last run {today:%d %B %Y} · {new_count} new papers · "
        f"{stats.get('unique', 0)} records examined. "
        "This page is regenerated every run, so do not edit it by hand.*"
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

    any_hits = any(grouped.get(t["id"]) for t in data["topics"])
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
                journal = (p.get("journal") or "")[:60]
                if journal and p.get("volume"):
                    journal = f"{journal} {p['volume']}"
                meta = " · ".join(x for x in [
                    (p.get("authors") or "")[:90],
                    f"**{journal}**" if journal else "",
                    str(p.get("date", ""))[:10],
                ] if x)
                out.append(f"  <br><sub>{meta}</sub>")
            out.append("")

    out.append("---")
    out.append("")
    out.append(
        "Priority journals are listed in `data/topics.yaml` and push a paper "
        "up the ranking. They never admit one that failed the topic match."
    )
    out.append("")
    out.append("Licensed under the [MIT License](LICENSE).")
    out.append("")
    return "\n".join(out)


def write(grouped: dict, data: dict, stats: dict, today: dt.date,
          new_count: int) -> Path:
    README.write_text(build(grouped, data, stats, today, new_count), encoding="utf-8")
    return README
