# paper-watch

[![weekly paper watch](https://github.com/mozammel47/paper-watch/actions/workflows/weekly.yml/badge.svg)](https://github.com/mozammel47/paper-watch/actions/workflows/weekly.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

A weekly literature alert that runs itself. It searches Europe PMC, bioRxiv and medRxiv for a fixed set of research topics and emails a digest of what is new, then rewrites this page as the current reading list.

### How it works

- **Title and abstract only.** Never full text. A full-text search for a phrase like *experimental evolution* returns every paper that mentions the idea in a discussion section, which is a firehose rather than an alert.
- **Paired terms** for words that are useless alone. *Machine learning* only counts when it appears alongside *surveillance*, *outbreak* or *wastewater*.
- **Deduplicated** by DOI, then PubMed ID, then normalised title, keeping whichever record carries the abstract.
- **Filed once.** A paper matching several topics appears under its highest-priority topic with the rest shown as tags, because listing it four times makes a digest look full while saying nothing new.
- **No API keys.** Europe PMC and the bioRxiv API are open. The whole thing runs on a GitHub Actions cron.

### Reusing it

Fork it, replace `data/topics.yaml` with your own topics, and turn on Actions. Nothing in the code knows anything about the subject matter. Setup is in [SETUP.md](SETUP.md).

---

*Last run 26 November 2026 · 5 new papers · 8 records examined. This page is regenerated every run, so do not edit it by hand.*

## Topics watched

| Priority | Topic | Terms | New this week |
|---|---|---|---|
| 1 | **Experimental evolution** | 3 | 0 |
| 1 | **Vibrio cholerae** | 3 | 2 |
| 1 | **Wastewater-based epidemiology** | 5 | 1 |
| 2 | **Antimicrobial resistance and resistome** | 5 | 0 |
| 2 | **Bacteriophages and anti-phage defence** | 7 | 1 |
| 2 | **Biofilms and mixed-species interactions** | 4 | 0 |
| 2 | **Protozoan predation and amoeba interactions** | 6 | 0 |
| 2 | **Wastewater and population health biomarkers** | 4 | 0 |
| 3 | **Machine learning for infectious disease surveillance** | 5 | 0 |
| 3 | **Plastisphere and microplastic microbial communities** | 3 | 0 |
| 3 | **Urinary tract infection and catheter biofilms** | 4 | 1 |

## Vibrio cholerae

- [Protozoan predation drives adaptive evolution in Vibrio cholerae biofilms](https://doi.org/10.1038/s41396-026-0001)
  <br><sub>Hoque MM, Noorian P, McDougald D et al. · **ISME J 20(3)** · 2026-11-22</sub>
- [Vibrio cholerae persistence with no journal recorded](https://doi.org/10.1/nojournal)
  <br><sub>A B, C D · 2026-11-23</sub>

## Wastewater-based epidemiology

- [Machine learning improves wastewater surveillance of respiratory viruses](https://doi.org/10.1016/j.watres.2026.0002)
  <br><sub>Jiang G, Yang H · **Water Research** · 2026-11-21</sub>

## Bacteriophages and anti-phage defence

- [Anti-phage defence systems co-occur with antimicrobial resistance genes](https://doi.org/10.1101/2026.11.20.000003) `preprint`
  <br><sub>Smith A, Jones B · **bioRxiv** · 2026-11-20</sub>

## Urinary tract infection and catheter biofilms

- [Metagenomic prediction of catheter-associated urinary tract infection](https://doi.org/10.1186/s40168-026-0004)
  <br><sub>Lee BB, Chari P · **Microbiome** · 2026-11-19</sub>

---

Priority journals are listed in `data/topics.yaml` and push a paper up the ranking. They never admit one that failed the topic match.

Licensed under the [MIT License](LICENSE).
