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

*Last run 30 November 2026 · 13 new papers · 656 records examined. This page is regenerated every run, so do not edit it by hand.*

## Topics watched

| Priority | Topic | Terms | New this week |
|---|---|---|---|
| 1 | **Experimental evolution** | 3 | 1 |
| 1 | **Vibrio cholerae** | 3 | 2 |
| 1 | **Wastewater-based epidemiology** | 5 | 0 |
| 2 | **Antimicrobial resistance and resistome** | 5 | 3 |
| 2 | **Bacteriophages and anti-phage defence** | 7 | 1 |
| 2 | **Biofilms and mixed-species interactions** | 4 | 0 |
| 2 | **Protozoan predation and amoeba interactions** | 6 | 2 |
| 2 | **Wastewater and population health biomarkers** | 4 | 0 |
| 3 | **Machine learning for infectious disease surveillance** | 5 | 1 |
| 3 | **Plastisphere and microplastic microbial communities** | 3 | 0 |
| 3 | **Urinary tract infection and catheter biofilms** | 4 | 3 |

## Experimental evolution

- [Adaptive laboratory evolution expands microbial substrate utilization for sustainable bioconversion: from conventional sugars to C1 feedstocks](https://doi.org/10.1007/s11274-026-05430-x)
  <br><sub>Ding LM, Xie ZY, Zhu MY et al. · **World journal of microbiology & biotechnology 43(1)** · 2026-11-26</sub>

## Vibrio cholerae

- [Community and metabolic cues gate arsenate uptake via a promiscuous glycerol-3-phosphate transporter](https://doi.org/10.1126/sciadv.aeg6278)
  <br><sub>Bueno E, Rey D, Alvarez L et al. · **Science advances 12(48)** · 2026-11-27</sub>
- [[(Trimethylsilyl)cyclopropenyl]rifampicinium-A Novel Antitubercular Antibiotic Active Versus NIAID Category A/B Priority Pathogens](https://doi.org/10.3390/molecules31224187)
  <br><sub>Kesel AJ, Hundhammer A, Zerfaoui M et al. · **Molecules (Basel, Switzerland) 31(22)** · 2026-11-18</sub>

## Antimicrobial resistance and resistome

- [Antimicrobial Susceptibility Patterns of Wound Infections Among Patients at Thika Level 5 Hospital, Kenya](https://doi.org/10.1111/iwj.71129)
  <br><sub>Ombasa E, Ndungu P, Karanja P et al. · **International wound journal 23(12)** · 2026-12-01</sub>
- [Aerobic and anaerobic cultivation shapes steroid-degrading wastewater consortia: Metagenomic insights into catabolic potential and antibiotic resistance genes](https://doi.org/10.1016/j.envres.2026.126213)
  <br><sub>Parab P, Dasarahally Huligowda LK, Featherston J et al. · **Environmental research 312** · 2026-11-17</sub>
- [Comparative genomic analysis of South American bacterial pathogens reveals phylogenetic relatedness across reservoirs and country-specific resistome structure](https://doi.org/10.1016/j.onehlt.2026.101662)
  <br><sub>Ramos MS, Stehling EG, Boucher C · **One health (Amsterdam, Netherlands) 23** · 2026-11-17</sub>

## Bacteriophages and anti-phage defence

- [Microfluidic Photocrosslinked Polysaccharide Microspheres for Colon-Biased Oral Delivery of Bacteriophage Against Escherichia coli O157:H7](https://doi.org/10.1002/smll.76918)
  <br><sub>Zhu H, Cheng Z, Peng K et al. · **Small (Weinheim an der Bergstrasse, Germany)** · 2026-11-27</sub>

## Protozoan predation and amoeba interactions

- [Amoebostatic Effect of Anti-Acanthamoeba Recombinant Monoclonal Antibodies and Their Impact on Cell-Cycle Progression](https://doi.org/10.1016/j.actatropica.2026.108431)
  <br><sub>Prado-Costa B, Finco AB, Leal DAG et al. · **Acta tropica** · 2026-11-27</sub>
- [A review of pathogenic, free-living amoeba infections in animals with 3 new cases](https://doi.org/10.1177/03009858261505119)
  <br><sub>White ME, Struthers JD, Ritter JM et al. · **Veterinary pathology** · 2026-11-28</sub>

## Machine learning for infectious disease surveillance

- [Aging, Structural, and Neighborhood-Environmental Correlates of Cardiovascular-Kidney-Metabolic Risk Factor Burden Across U.S. Census Tracts](https://doi.org/10.64898/2026.11.12.26367979) `preprint`
  <br><sub>Batobara, A.; Alfaraidhy, M.; Tanriover, B.; Liu, Y.; Damluji, A. A.; Vest, A. R.; Lim, C. · **medrxiv preprint** · 2026-11-16</sub>

## Urinary tract infection and catheter biofilms

- [Short-Term Outcomes and Factors Associated With Morbidity Following Colorectal Cancer Resection in Yemen: A Retrospective, Multicenter Observational Study](https://doi.org/10.1002/cnr2.70786)
  <br><sub>Obadiel YA, Alqousi N, Al-Hameli M et al. · **Cancer reports (Hoboken, N.J.) 9(12)** · 2026-12-01</sub>
- [Empirical broad-spectrum antibiotic use, de-escalation, and outcomes in Enterobacterales bloodstream infections: a retrospective observational study](https://doi.org/10.1093/jacamr/dlag255)
  <br><sub>Capsoni N, Ottolenghi S, Bettina M et al. · **JAC-antimicrobial resistance 8(6)** · 2026-11-25</sub>
- [Urinary Tract Devices, Preoperative Urine Cultures, and Postoperative Infectious Outcomes in Endourology: A Retrospective Observational Study](https://doi.org/10.7759/cureus.120391)
  <br><sub>Sim S, Angus R, Squizzoni EM et al. · **Cureus 18(11)** · 2026-11-28</sub>

---

Priority journals are listed in `data/topics.yaml` and push a paper up the ranking. They never admit one that failed the topic match.

Licensed under the [MIT License](LICENSE).
