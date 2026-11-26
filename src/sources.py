"""Literature sources. Each returns normalised dicts and never raises.

Europe PMC is the primary source. It indexes PubMed, PMC, Agricola and
preprint servers, needs no API key, and supports field-scoped search, which
is what keeps a term like "experimental evolution" from becoming a firehose.
"""
from __future__ import annotations

import datetime as dt
import re
import time

import requests

TIMEOUT = 40
EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
BIORXIV = "https://api.biorxiv.org/details/{server}/{start}/{end}"

UA = {"User-Agent": "paper-watch/1.0 (personal literature alert)"}


def _clean(text: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", text or "")).strip()


def _journal(rec: dict) -> str:
    """Europe PMC puts the journal in several places depending on resultType.

    The core result nests it under journalInfo.journal, while lite results
    carry a top-level journalTitle. Reading only one of them left the field
    blank on most records.
    """
    info = rec.get("journalInfo") or {}
    journal = info.get("journal") or {}
    for value in (
        journal.get("title"),
        journal.get("medlineAbbreviation"),
        journal.get("isoabbreviation"),
        rec.get("journalTitle"),
        (rec.get("bookOrReportDetails") or {}).get("publisher"),
    ):
        if value and str(value).strip():
            return _clean(str(value)).title() if str(value).isupper() else _clean(str(value))
    # Preprints have no journal, name the server instead of showing nothing.
    if rec.get("source") == "PPR":
        pub = (rec.get("publisher") or "").strip()
        return pub or "Preprint"
    return ""


def _volume_year(rec: dict) -> str:
    info = rec.get("journalInfo") or {}
    bits = [str(info.get("volume") or "").strip(),
            str(info.get("issue") or "").strip()]
    vol = bits[0] + (f"({bits[1]})" if bits[0] and bits[1] else "")
    return vol


def _authors(rec: dict) -> str:
    raw = rec.get("authorString") or ""
    names = [n.strip() for n in raw.split(",") if n.strip()]
    if len(names) > 3:
        return f"{', '.join(names[:3])} et al."
    return raw.rstrip(".")


def _parse_date(value: str | None) -> dt.date | None:
    if not value:
        return None
    for fmt in ("%Y-%m-%d", "%Y-%m", "%Y"):
        try:
            return dt.datetime.strptime(value[: len(fmt.replace("%Y", "2000"))], fmt).date()
        except ValueError:
            continue
    return None


def europe_pmc(query: str, label: str, topic_id: str, page_size: int = 60,
               email: str | None = None) -> list[dict]:
    """Search Europe PMC. No API key, no authentication."""
    if not query:
        return []
    params = {
        "query": query,
        "format": "json",
        "resultType": "core",        # core includes the abstract
        "pageSize": min(page_size, 100),
        "sort": "P_PDATE_D desc",    # newest first
    }
    if email:
        params["email"] = email
    try:
        r = requests.get(EPMC, params=params, timeout=TIMEOUT, headers=UA)
        r.raise_for_status()
        payload = r.json()
    except Exception as exc:                          # noqa: BLE001
        return [{"_error": f"Europe PMC '{label}': {type(exc).__name__}"}]

    out = []
    for rec in (payload.get("resultList") or {}).get("result") or []:
        doi = (rec.get("doi") or "").lower().strip()
        pmid = rec.get("pmid") or ""
        title = _clean(rec.get("title", "")).rstrip(".")
        if not title:
            continue
        url = (f"https://doi.org/{doi}" if doi
               else f"https://europepmc.org/article/{rec.get('source','MED')}/{rec.get('id','')}")
        out.append(
            {
                "source": "Europe PMC",
                "topic": topic_id,
                "doi": doi,
                "pmid": pmid,
                "title": title,
                "authors": _authors(rec),
                "journal": _journal(rec),
                "volume": _volume_year(rec),
                "date": rec.get("firstPublicationDate") or rec.get("pubYear", ""),
                "abstract": _clean(rec.get("abstractText", "")),
                "is_preprint": (rec.get("source") == "PPR"),
                "url": url,
                "cited_by": rec.get("citedByCount", 0),
            }
        )
    time.sleep(0.5)        # Europe PMC asks for restraint, this is one request
    return out


def biorxiv(days: int, servers=("biorxiv", "medrxiv")) -> list[dict]:
    """Recent preprints straight from bioRxiv and medRxiv.

    Europe PMC indexes preprints but with a lag, so this catches the newest
    few days. Filtering happens locally because the API has no search.
    """
    end = dt.date.today()
    start = end - dt.timedelta(days=min(days, 30))
    out = []
    for server in servers:
        url = BIORXIV.format(server=server, start=start.isoformat(), end=end.isoformat())
        try:
            r = requests.get(url, timeout=TIMEOUT, headers=UA)
            r.raise_for_status()
            payload = r.json()
        except Exception as exc:                      # noqa: BLE001
            out.append({"_error": f"{server}: {type(exc).__name__}"})
            continue

        for rec in payload.get("collection") or []:
            title = _clean(rec.get("title", "")).rstrip(".")
            if not title:
                continue
            doi = (rec.get("doi") or "").lower().strip()
            out.append(
                {
                    "source": server,
                    "topic": None,          # assigned by local matching
                    "doi": doi,
                    "pmid": "",
                    "title": title,
                    "authors": _clean(rec.get("authors", "")),
                    "journal": f"{server} preprint",
                    "date": rec.get("date", ""),
                    "abstract": _clean(rec.get("abstract", "")),
                    "is_preprint": True,
                    "url": f"https://doi.org/{doi}" if doi else "",
                    "cited_by": 0,
                }
            )
        time.sleep(0.5)
    return out


def collect(data: dict, enabled: set[str] | None = None) -> tuple[list[dict], list[str]]:
    import topics as T

    enabled = enabled or {"europe_pmc", "biorxiv"}
    settings = data.get("settings") or {}
    email = (data.get("person") or {}).get("email")
    per_topic = int(settings.get("per_topic", 60))
    days = int(settings.get("lookback_days", 14))

    papers, errors = [], []

    def _drain(items):
        for item in items:
            (errors.append(item["_error"]) if "_error" in item
             else papers.append(item))

    if "europe_pmc" in enabled:
        for topic in T.by_priority(data):
            _drain(europe_pmc(T.build_query(topic), topic["label"], topic["id"],
                              per_topic, email))

    if "biorxiv" in enabled and settings.get("include_preprints", True):
        _drain(biorxiv(days))

    return papers, errors
