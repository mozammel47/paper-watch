"""Render the weekly literature digest, grouped by topic."""
from __future__ import annotations

import datetime as dt
import html

import topics as T

CSS = """
body{font:15px/1.6 -apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;
color:#1f1f1f;background:#fff;margin:0;padding:22px;max-width:760px}
h1{font-size:20px;margin:0 0 4px}
h2{font-size:15px;margin:28px 0 10px;padding-bottom:5px;border-bottom:2px solid #eee}
.sub{color:#5f6368;font-size:13px;margin:0 0 18px}
.hint{color:#5f6368;font-size:12.5px;margin:-4px 0 12px}
.p{border-left:3px solid #e3e3e3;padding:2px 0 2px 12px;margin:0 0 15px}
.p.hot{border-left-color:#1a56c4}
.t{font-weight:600;line-height:1.4}
.meta{color:#5f6368;font-size:12.5px;margin-top:3px}
.ab{color:#3c4043;font-size:13px;margin-top:6px}
.tag{display:inline-block;font-size:10.5px;padding:1px 6px;border-radius:9px;
background:#f1f3f4;color:#444;margin-right:4px}
.tag.pre{background:#fef7e0;color:#8a5a00}
.tag.j{background:#e8f0fe;color:#174ea6}
a{color:#1a56c4;text-decoration:none}
a:hover{text-decoration:underline}
footer{margin-top:30px;color:#8a8a8a;font-size:12px;border-top:1px solid #eee;padding-top:10px}
.err{color:#8a5a00;font-size:12px}
"""


def _card(p: dict, data: dict) -> str:
    hot = p.get("_score", 0) >= 20
    tags = []
    if p.get("is_preprint"):
        tags.append("<span class='tag pre'>preprint</span>")
    journal = p.get("journal") or ""
    if any(j.lower() in journal.lower() for j in data.get("priority_journals", [])):
        tags.append("<span class='tag j'>key journal</span>")
    for tid in p.get("_topics", [])[:3]:
        if tid != "_authors":
            tags.append(f"<span class='tag'>{html.escape(T.label_for(data, tid))}</span>")

    abstract = p.get("abstract") or ""
    if len(abstract) > 300:
        abstract = abstract[:300].rsplit(" ", 1)[0] + " ..."

    meta = " · ".join(x for x in [
        html.escape(p.get("authors", "")[:110]),
        html.escape(journal[:70]),
        html.escape(str(p.get("date", ""))[:10]),
    ] if x)

    link = html.escape(p.get("url") or "")
    return (
        f"<div class='p{' hot' if hot else ''}'>"
        f"<div class='t'><a href='{link}'>{html.escape(p['title'])}</a></div>"
        f"<div class='meta'>{meta}</div>"
        f"<div style='margin-top:5px'>{''.join(tags)}</div>"
        + (f"<div class='ab'>{html.escape(abstract)}</div>" if abstract else "")
        + "</div>"
    )


def render_html(grouped: dict, data: dict, stats: dict, errors: list[str],
                today: dt.date, new_count: int) -> str:
    parts = [f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>"]
    parts.append("<h1>paper-watch</h1>")
    parts.append(
        f"<p class='sub'>Week of {today:%d %B %Y} · {new_count} new papers · "
        f"{stats.get('unique', 0)} unique records seen · "
        f"{len([g for g in grouped.values() if g])} topics with hits</p>"
    )

    if not new_count:
        parts.append(
            "<p class='hint'>Nothing new matched this week. That is normal for "
            "narrow terms. If it repeats for several weeks, widen a topic in "
            "<code>data/topics.yaml</code>.</p>"
        )

    ordered = T.by_priority(data)
    for topic in ordered:
        items = grouped.get(topic["id"], [])
        if not items:
            continue
        parts.append(f"<h2>{html.escape(topic['label'])} ({len(items)})</h2>")
        parts.extend(_card(p, data) for p in items)

    watched = grouped.get("_authors", [])
    if watched:
        parts.append(f"<h2>New from watched authors ({len(watched)})</h2>")
        parts.append(
            "<p class='hint'>Matched on author, whatever the topic.</p>"
        )
        parts.extend(_card(p, data) for p in watched)

    if errors:
        parts.append("<h2>Source problems</h2>")
        parts.extend(f"<div class='err'>{html.escape(e)[:220]}</div>" for e in errors)

    parts.append(
        "<footer>Searched in title and abstract only, never full text. "
        "Europe PMC covers PubMed, PMC and preprint servers, with bioRxiv and "
        "medRxiv queried directly for the newest few days. "
        "Abstracts are shown in part, follow the link for the paper."
        "</footer></body></html>"
    )
    return "\n".join(parts)


def render_text(grouped: dict, data: dict, today: dt.date, new_count: int) -> str:
    lines = [f"PAPER-WATCH - week of {today:%d %B %Y}", f"{new_count} new papers", ""]
    for topic in T.by_priority(data):
        items = grouped.get(topic["id"], [])
        if not items:
            continue
        lines.append(f"{topic['label'].upper()} ({len(items)})")
        for p in items:
            pre = " [preprint]" if p.get("is_preprint") else ""
            lines.append(f"   {p['title'][:88]}{pre}")
            lines.append(f"      {(p.get('authors') or '')[:70]}")
            lines.append(f"      {(p.get('journal') or '')[:50]} | {str(p.get('date',''))[:10]}")
            lines.append(f"      {p.get('url','')}")
        lines.append("")
    watched = grouped.get("_authors", [])
    if watched:
        lines.append(f"WATCHED AUTHORS ({len(watched)})")
        for p in watched:
            lines.append(f"   {p['title'][:88]}")
            lines.append(f"      {p.get('url','')}")
    return "\n".join(lines)
