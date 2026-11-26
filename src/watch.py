#!/usr/bin/env python3
"""Weekly literature watcher for a fixed set of topics."""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import digest          # noqa: E402
import match           # noqa: E402
import readme          # noqa: E402
import sources         # noqa: E402
import topics as T     # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
STATE = ROOT / "state" / "seen.json"
DOCS = ROOT / "docs" / "index.html"


def load_state() -> dict:
    if STATE.exists():
        try:
            return json.loads(STATE.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            pass
    return {"seen": {}}


def save_state(state: dict) -> None:
    cutoff = (dt.date.today() - dt.timedelta(days=400)).isoformat()
    state["seen"] = {k: v for k, v in state["seen"].items() if v >= cutoff}
    STATE.parent.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(state, indent=1, sort_keys=True), encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--all-new", action="store_true",
                    help="ignore the seen-state, useful on the first run")
    ap.add_argument("--offline", action="store_true",
                    help="render from tests/fixtures.json instead of the network")
    ap.add_argument("--days", type=int, help="override lookback_days")
    ap.add_argument("--today")
    args = ap.parse_args()

    today = dt.date.fromisoformat(args.today) if args.today else dt.date.today()
    data = T.load()
    days = args.days or int((data.get("settings") or {}).get("lookback_days", 14))

    if args.offline:
        papers = json.loads((ROOT / "tests" / "fixtures.json").read_text(encoding="utf-8"))
        errors: list[str] = []
    else:
        papers, errors = sources.collect(data)

    grouped, stats = match.collate(papers, data, today, days)

    # Drop anything already reported, topic by topic.
    state = load_state()
    new_count = 0
    fresh: dict[str, list] = {}
    for topic_id, items in grouped.items():
        for paper in items:
            k = match.key(paper)
            if args.all_new or k not in state["seen"]:
                fresh.setdefault(topic_id, []).append(paper)
    # Count unique new papers, not per-topic appearances.
    counted = set()
    for items in fresh.values():
        for paper in items:
            counted.add(match.key(paper))
    new_count = len(counted)
    for k in counted:
        state["seen"][k] = today.isoformat()

    html_body = digest.render_html(fresh, data, stats, errors, today, new_count)
    text_body = digest.render_text(fresh, data, today, new_count)

    DOCS.parent.mkdir(parents=True, exist_ok=True)
    DOCS.write_text(html_body, encoding="utf-8")
    readme.write(fresh, data, stats, today, new_count)

    named = [(T.label_for(data, k), len(v)) for k, v in fresh.items()
             if v and k != "_authors"]
    named.sort(key=lambda x: -x[1])
    hits = [f"{n} {lbl.lower()}" for lbl, n in named[:3]]
    if fresh.get("_authors"):
        hits.append(f"{len(fresh['_authors'])} from watched authors")
    subject = (f"Papers {today:%d %b} - {new_count} new"
               + (f" ({', '.join(hits)})" if hits else ""))

    print(text_body)
    print(f"\nstats: {stats}")
    print(f"subject: {subject}")
    if errors:
        print("source errors:", *errors, sep="\n  ")

    if args.dry_run:
        print("\n[dry run] not delivered")
        return 0

    try:
        delivered = _deliver(subject, html_body, text_body)
    finally:
        save_state(state)

    if not delivered:
        print(
            "::error title=Digest not delivered::No delivery route worked. "
            "If the GitHub issue route was refused, set Settings > Actions > "
            "General > Workflow permissions to 'Read and write permissions'.",
            file=sys.stderr,
        )
        return 1
    return 0


def _deliver(subject: str, html_body: str, text_body: str) -> bool:
    import mailer
    try:
        mailer.send(subject, html_body, text_body)
        print("email sent over SMTP")
        return True
    except mailer.MailConfigError as exc:
        print(f"SMTP not configured ({exc}), falling back to a GitHub issue")
    except Exception as exc:                        # noqa: BLE001
        print(f"SMTP send failed ({exc}), falling back to a GitHub issue", file=sys.stderr)

    import gh_issue
    try:
        url = gh_issue.open_issue(subject, text_body, html_path=str(DOCS))
        print(f"issue opened: {url}")
        try:
            n = gh_issue.close_old_digests(keep=6)
            if n:
                print(f"closed {n} older digest issue(s)")
        except Exception as exc:                    # noqa: BLE001
            print(f"could not tidy old issues: {exc}", file=sys.stderr)
        return True
    except gh_issue.IssueConfigError as exc:
        print(f"no delivery route available: {exc}", file=sys.stderr)
    except Exception as exc:                        # noqa: BLE001
        print(f"could not open issue: {exc}", file=sys.stderr)
    return False


if __name__ == "__main__":
    raise SystemExit(main())
