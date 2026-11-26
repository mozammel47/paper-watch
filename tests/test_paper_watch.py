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
    assert stats["seen"] == 9
    assert stats["unique"] == 8          # the ISME J paper appears twice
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
    # 2 untopiced: the semiconductor paper and the author-only fixture
    assert stats["stale"] == 1 and stats["untopiced"] == 2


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


def test_priority_journal_raises_the_score():
    data = T.load()
    base = {"title": "Vibrio cholerae study", "abstract": "Vibrio cholerae",
            "journal": "Obscure Journal", "authors": "Nobody N"}
    plain = match.score(base, data, ["vibrio"])
    good = match.score({**base, "journal": "ISME J"}, data, ["vibrio"])
    assert good == plain + 6


def test_nothing_is_selected_by_author():
    """Author watching was removed. A paper earns its place on its topic
    terms alone, whoever wrote it."""
    data = T.load()
    assert "watch_authors" not in data
    grouped, _ = match.collate(FIXTURES, data, TODAY, 14)
    assert "_authors" not in grouped
    # the author-only fixture has no topic terms, so it must be dropped
    titles = [p["title"] for items in grouped.values() for p in items]
    assert not any("Quorum sensing in a marine isolate" in t for t in titles)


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


def test_readme_serves_a_public_audience():
    """The repo is public, so the README has to explain itself to a stranger,
    not just list this week's papers."""
    import readme
    data = T.load()
    grouped, stats = match.collate(FIXTURES, data, TODAY, 14)
    md = readme.build(grouped, data, stats, TODAY, 4)
    for expected in ("How it works", "Reusing it", "MIT License",
                     "Title and abstract only", "No API keys"):
        assert expected in md, expected


def test_licence_names_the_author():
    text = (ROOT / "LICENSE").read_text()
    assert "MIT License" in text
    assert "Md Mozammel Hoque" in text
    assert "2026" in text


def test_journal_is_read_from_every_europe_pmc_shape():
    """The journal showed as blank because core results nest it under
    journalInfo.journal while lite results use a top-level journalTitle."""
    import sources
    core = {"journalInfo": {"journal": {"title": "The ISME Journal"},
                            "volume": "20", "issue": "3"}, "source": "MED"}
    assert sources._journal(core) == "The ISME Journal"
    assert sources._volume_year(core) == "20(3)"
    assert sources._journal({"journalTitle": "Water Research"}) == "Water Research"
    assert sources._journal({"source": "PPR", "publisher": "bioRxiv"}) == "bioRxiv"
    assert sources._journal({"source": "MED"}) == ""


def test_journal_appears_in_every_rendering():
    import digest, readme
    data = T.load()
    grouped, stats = match.collate(FIXTURES, data, TODAY, 14)
    html = digest.render_html(grouped, data, stats, [], TODAY, 5)
    txt = digest.render_text(grouped, data, TODAY, 5)
    md = readme.build(grouped, data, stats, TODAY, 5)
    for out in (html, txt, md):
        assert "ISME J" in out, out[:200]
        assert "Water Research" in out


def test_a_missing_journal_does_not_leave_a_dangling_separator():
    import digest, readme
    data = T.load()
    grouped, stats = match.collate(FIXTURES, data, TODAY, 14)
    html = digest.render_html(grouped, data, stats, [], TODAY, 5)
    md = readme.build(grouped, data, stats, TODAY, 5)
    assert " ·  · " not in html and " ·  · " not in md
    # the text digest says so plainly rather than showing a blank
    txt = digest.render_text(grouped, data, TODAY, 5)
    assert "no journal listed" in txt
