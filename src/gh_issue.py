"""Fallback delivery. Open a GitHub issue so GitHub emails you the digest.

This needs no SMTP credentials. GitHub sends the notification to whichever
address your account uses for notifications, which you set in GitHub under
Settings, Notifications. Works with any address you have verified there,
including a university one.
"""
from __future__ import annotations

import json
import os
import re
import urllib.request


class IssueConfigError(RuntimeError):
    pass


def _markdown(text_body: str, dashboard_url: str | None) -> str:
    body = ["```", text_body.strip(), "```"]
    if dashboard_url:
        body.append(f"\nFull digest with links and notes: {dashboard_url}")
    body.append(
        "\n*Opened automatically by the weekly paper-watch run. "
        "Close it once you have read it.*"
    )
    return "\n".join(body)


def open_issue(title: str, text_body: str, html_path: str | None = None) -> str:
    token = os.environ.get("GITHUB_TOKEN")
    repo = os.environ.get("GITHUB_REPOSITORY")
    if not token or not repo:
        raise IssueConfigError("GITHUB_TOKEN and GITHUB_REPOSITORY must be set")

    server = os.environ.get("GITHUB_SERVER_URL", "https://github.com")
    sha = os.environ.get("GITHUB_SHA", "main")
    dashboard = f"{server}/{repo}/blob/{sha}/docs/index.html" if html_path else None

    body = {"title": title, "body": _markdown(text_body, dashboard), "labels": ["digest"]}

    # Assign the issue to the repo owner. Assignment always notifies, whatever
    # the watch setting is, so the digest cannot be missed.
    owner = os.environ.get("DIGEST_ASSIGNEE") or repo.split("/", 1)[0]
    if owner:
        body["assignees"] = [owner]

    payload = json.dumps(body).encode("utf-8")

    req = urllib.request.Request(
        f"https://api.github.com/repos/{repo}/issues",
        data=payload,
        method="POST",
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "Content-Type": "application/json",
            "User-Agent": "paper-watch",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        # An invalid assignee is the only likely rejection here. Retry plain.
        if exc.code not in (403, 422) or "assignees" not in body:
            raise
        body.pop("assignees")
        req.data = json.dumps(body).encode("utf-8")
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    return data.get("html_url", "")


def close_old_digests(keep: int = 4) -> int:
    """Close older digest issues so the list does not pile up."""
    token = os.environ.get("GITHUB_TOKEN")
    repo = os.environ.get("GITHUB_REPOSITORY")
    if not token or not repo:
        return 0

    def _call(url, method="GET", payload=None):
        req = urllib.request.Request(
            url,
            data=json.dumps(payload).encode("utf-8") if payload else None,
            method=method,
            headers={
                "Authorization": f"Bearer {token}",
                "Accept": "application/vnd.github+json",
                "X-GitHub-Api-Version": "2022-11-28",
                "Content-Type": "application/json",
                "User-Agent": "paper-watch",
            },
        )
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read().decode("utf-8") or "{}")

    try:
        issues = _call(
            f"https://api.github.com/repos/{repo}/issues"
            "?state=open&labels=digest&per_page=100&sort=created&direction=desc"
        )
    except Exception:                               # noqa: BLE001
        return 0

    closed = 0
    for issue in issues[keep:]:
        if "pull_request" in issue:
            continue
        try:
            _call(
                f"https://api.github.com/repos/{repo}/issues/{issue['number']}",
                method="PATCH",
                payload={"state": "closed"},
            )
            closed += 1
        except Exception:                           # noqa: BLE001
            pass
    return closed


def strip_ansi(text: str) -> str:
    return re.sub(r"\x1b\[[0-9;]*m", "", text)
