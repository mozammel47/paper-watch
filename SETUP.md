# paper-watch — setup and tuning

A weekly literature alert. The live reading list is on the
[README](README.md), which the weekly run regenerates.

## Sources

| Source | Covers | Key needed |
|---|---|---|
| Europe PMC | PubMed, PMC, Agricola, preprint servers | none |
| bioRxiv and medRxiv | the newest preprints, before Europe PMC indexes them | none |

Europe PMC needs no account and no API key. This is the opposite situation
to job boards, where almost nothing is openly queryable.

## Setup

### 1. Allow Actions to write

**Settings → Actions → General → Workflow permissions → Read and write
permissions.** New repositories default to a read-only token, which blocks
both the digest issue and the state commit.

### 2. First run

**Actions → weekly paper watch → Run workflow**, tick `all_new`. After that
it runs itself every Monday morning, after the grant and job digests.

Delivery works like the other repos. With SMTP secrets you get an email.
Without them the run opens a GitHub issue assigned to you and GitHub emails
it to your notification address, which needs no setup.

This repository is public and MIT licensed, so anyone can fork it and swap
in their own `data/topics.yaml`. The digest issues and the reading list are
visible, which is fine, nothing sensitive goes in either.

## Changing what it watches

Everything is in `data/topics.yaml`. The code holds no subject knowledge.

**`terms`** are matched in the **title or abstract only**, never full text.
That restriction is the whole design. A full-text search for "experimental
evolution" returns every paper that mentions the concept in a discussion
section, which is not an alert, it is a firehose.

**`pairs`** are for terms that are useless alone. "machine learning" on its
own returns hundreds of irrelevant papers a week, so it is paired with
"surveillance", "outbreak" or "wastewater" and both must appear.

**`priority`** orders the digest and breaks ties. A paper matching several
topics is filed once, under its highest priority topic, with the rest shown
as tags. Ties are broken by the order topics appear in the file, so putting
a topic higher up makes it win.

**`priority_journals`** pushes a paper up the ranking. It never admits one
that failed the topic match.

**`lookback_days`** defaults to 14. Papers older than that are dropped even
if newly indexed, which stops a reindexed 2019 paper arriving as news.

## Local testing

```bash
pip install -r requirements.txt
python -m pytest tests -q
python src/watch.py --offline --dry-run      # sample data, no network
python src/watch.py --dry-run                # live sources, no delivery
python src/watch.py --dry-run --days 30      # widen the window
```

`tests/fixtures.json` holds eight sample records including a duplicate, a
2019 paper and an irrelevant one, so a change that breaks deduplication or
lets stale results through fails the tests.

## Layout

```
data/topics.yaml     topics, terms, pairs, journals — the only file you edit
src/topics.py        loads the registry and builds Europe PMC queries
src/sources.py       Europe PMC and bioRxiv, each fails soft
src/match.py         topic assignment, deduplication, ranking
src/digest.py        renders the email
src/readme.py        rebuilds README.md as the reading list
src/mailer.py        SMTP delivery
src/gh_issue.py      fallback delivery as a GitHub issue
src/watch.py         entry point
```

## Honest limits

- Europe PMC indexes most but not all journals. A paper in a small or very
  new journal may not appear.
- Preprints are matched on title and abstract like anything else, so a
  preprint with a thin abstract can be missed.
- Deduplication uses DOI, then PMID, then a normalised title. A preprint and
  its published version usually have different DOIs, so you may see both.
  That is deliberate, since the published version often differs.

## Schedule and delivery

Runs **fortnightly, Sunday mid-morning Sydney time**. GitHub cron has no
fortnightly option, so the workflow fires every Sunday and a parity check
skips odd ISO weeks. A manual run always goes ahead, and ticking
`ignore_cadence` forces a scheduled-style run on an off week.

**Nothing is emailed.** The run writes its results into the repository, to
`README.md` and `docs/index.html`, and commits them. Read them on GitHub.

To send a digest after all, run the workflow manually and tick `deliver`.
That uses SMTP if the secrets are set, and otherwise opens a GitHub issue.
