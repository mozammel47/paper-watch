import datetime as dt
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
import match  # noqa: E402
import topics as T  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = json.loads((ROOT / "tests" / "fixtures.json").read_text())
TODAY = dt.date(2026, 11, 26)


def test_registry_is_well_formed():
    data = T.load()
    ids = [t["id"] for t in data["topics"]]
    assert len(ids) == len(set(ids))
    for t in data["topics"]:
        assert t["label"] and (t.get("terms") or t.get("pairs"))
        assert 1 <= t.get("priority", 9) <= 5


def test_queries_search_title_and_abstract_only():
    """A full-text match on 'experimental evolution' returns every paper that
    mentions it in a discussion. Scope is the whole point."""
    data = T.load()
    for topic in data["topics"]:
        q = T.build_query(topic)
        assert q
        assert "TITLE:" in q and "ABSTRACT:" in q
        assert "FULL_TEXT" not in q and "BODY:" not in q


def test_pairs_require_both_terms():
    data = T.load()
    ml = [t for t in data["topics"] if t["id"] == "ml-surveillance"][0]
    q = T.build_query(ml)
    assert '(TITLE:"machine learning" OR ABSTRACT:"machine learning") AND' in q


def test_the_three_requested_terms_are_present():
    data = T.load()
    all_terms = " ".join(
        t.lower() for topic in data["topics"] for t in topic.get("terms", [])
    )
    for required in ("vibrio cholerae", "wastewater-based epidemiology",
                     "experimental evolution"):
        assert required in all_terms, required


def test_duplicates_collapse_by_doi():
    data = T.load()
    grouped, stats = match.collate(FIXTURES, data, TODAY, 14)
    assert stats["seen"] == 8
    assert stats["unique"] == 7          # the ISME J paper appears twice
    # and the record with the abstract wins
    found = [p for items in grouped.values() for p in items
             if p["doi"] == "10.1038/s41396-026-0001"]
    assert len(found) == 1
    assert "Acanthamoeba" in found[0]["abstract"]


def test_stale_and_irrelevant_papers_are_dropped():
    data = T.load()
    grouped, stats = match.collate(FIXTURES, data, TODAY, 14)
    titles = [p["title"] for items in grouped.values() for p in items]
    assert not any("older cholera" in t.lower() for t in titles)   # 2019
    assert not any("semiconductor" in t.lower() for t in titles)   # no topic
    assert stats["stale"] == 1 and stats["untopiced"] == 1


def test_a_paper_is_filed_once_under_its_best_topic():
    """Listing the same paper under four headings makes a digest look full
    while saying nothing new."""
    data = T.load()
    grouped, _ = match.collate(FIXTURES, data, TODAY, 14)
    appearances = [k for k, items in grouped.items()
                   for p in items if p["doi"] == "10.1038/s41396-026-0001"]
    assert appearances == ["vibrio"]      # priority 1, and first in the registry
    paper = grouped["vibrio"][0]
    assert len(paper["_topics"]) > 1      # the others survive as tags


def test_priority_journal_and_watched_author_raise_the_score():
    data = T.load()
    base = {"title": "Vibrio cholerae study", "abstract": "Vibrio cholerae",
            "journal": "Obscure Journal", "authors": "Nobody N"}
    plain = match.score(base, data, ["vibrio"])
    good = match.score({**base, "journal": "ISME J",
                        "authors": "McDougald D"}, data, ["vibrio"])
    assert good > plain + 8


def test_watched_author_papers_survive_without_a_topic_hit():
    data = T.load()
    grouped, _ = match.collate(FIXTURES, data, TODAY, 14)
    assert any(p["doi"] == "10.1/auth" for p in grouped.get("_authors", []))


def test_digest_and_readme_render():
    import digest, readme  # noqa: E402
    data = T.load()
    grouped, stats = match.collate(FIXTURES, data, TODAY, 14)
    html = digest.render_html(grouped, data, stats, [], TODAY, 5)
    assert "paper-watch" in html and "Vibrio cholerae" in html
    assert "preprint" in html
    md = readme.build(grouped, data, stats, TODAY, 5)
    assert "Topics watched" in md and "SETUP.md" in md


def test_abstracts_are_truncated_not_reproduced_whole():
    import digest
    data = T.load()
    long_abs = "word " * 200
    p = {"title": "T", "abstract": long_abs, "journal": "J", "authors": "A",
         "url": "https://x", "_topics": ["vibrio"], "_score": 5, "date": "2026-11-20"}
    card = digest._card(p, data)
    assert "..." in card
    assert len(card) < 1200
