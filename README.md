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

*Last run 26 November 2026 · 59 new papers · 657 records examined. This page is regenerated every run, so do not edit it by hand.*

## Topics watched

| Priority | Topic | Terms | New this week |
|---|---|---|---|
| 1 | **Experimental evolution** | 3 | 8 |
| 1 | **Vibrio cholerae** | 3 | 9 |
| 1 | **Wastewater-based epidemiology** | 5 | 5 |
| 2 | **Antimicrobial resistance and resistome** | 5 | 6 |
| 2 | **Bacteriophages and anti-phage defence** | 7 | 11 |
| 2 | **Biofilms and mixed-species interactions** | 4 | 0 |
| 2 | **Protozoan predation and amoeba interactions** | 6 | 8 |
| 2 | **Wastewater and population health biomarkers** | 4 | 0 |
| 3 | **Machine learning for infectious disease surveillance** | 5 | 2 |
| 3 | **Plastisphere and microplastic microbial communities** | 3 | 2 |
| 3 | **Urinary tract infection and catheter biofilms** | 4 | 8 |

## Experimental evolution

- [Model-informed characterization and promoter tuning of a PP_2046-based biosensor responsive to 1,4-butanediol](https://doi.org/10.1016/j.bios.2026.119451)
  <br><sub>Kim DN, Lee G, Kim M et al. ·  · 2026-11-20</sub>
- [Experimental Evolution of Drug Resistance for Antibiotic Target Discovery in Chlamydia trachomatis](https://doi.org/10.1007/978-1-0716-5531-3_23)
  <br><sub>Singh A, Sixt BS ·  · 2027-01-01</sub>
- [ALEE-AMC: a standardizable method to determine evolutionary adaptation of bacteria on non-porous surfaces with antibacterial activity](https://doi.org/10.1038/s44259-026-00297-2)
  <br><sub>Nordholt N, Schmidt SBI, Boenke V et al. ·  · 2026-11-12</sub>
- [Disabling bacterial cellulose synthesis rewires carbon and energy metabolism to enhance methanol bioconversion and low-temperature fitness of cellulose-producing Methylobacterium](https://doi.org/10.1016/j.biortech.2026.136347)
  <br><sub>Tan LL, Tian DD, Zhang LY et al. ·  · 2026-11-24</sub>
- [Engineering methylotrophy in Pseudomonas putida through the synthetic serine-threonine cycle](https://doi.org/10.1016/j.ymben.2026.102598)
  <br><sub>Puiggené Ò, Fricano M, Rossi R et al. ·  · 2026-11-25</sub>
- [Experimental evolution of yeast reveals trade-offs between early and late stationary phase](https://doi.org/10.1371/journal.pgen.1012350)
  <br><sub>Tarkington J, Mahadevan A, Chan AG et al. ·  · 2026-11-16</sub>
- [Plant autonomy in a function-rich microbial world](https://doi.org/10.1016/j.tim.2026.10.013)
  <br><sub>Pylro VS, Del Bem LEV, Morais DK ·  · 2026-11-17</sub>
- [Anoxia selects for high-fitness biofilms and reduces antibiotic susceptibility in &lt;i&gt;Pseudomonas aeruginosa&lt;/i&gt;](https://doi.org/10.1128/jb.00365-26)
  <br><sub>Bridwell S, Bahu M, Okuagu C et al. ·  · 2026-11-19</sub>

## Vibrio cholerae

- [Kappa prophage impacts &lt;i&gt;Vibrio cholerae&lt;/i&gt; fitness and is restricted by the BREX phage defense system](https://doi.org/10.1128/mbio.02518-26)
  <br><sub>Rebolledo Viveros A, Lazinski DW, Sultana M et al. ·  · 2026-11-17</sub>
- [Zebrafish float new hopes for fighting &lt;i&gt;Vibrio cholerae&lt;/i&gt; with phage therapy](https://doi.org/10.1128/spectrum.02189-26)
  <br><sub>Desban L ·  · 2026-11-17</sub>
- [Molecular crowding restricts the conformational flexibility of protein disulfide isomerase and its ability to disassemble cholera toxin](https://doi.org/10.1016/j.bbrc.2026.154916)
  <br><sub>Mooney BJ, Shah N, Vincent E et al. ·  · 2026-11-20</sub>
- [Conformational dynamics of exopolysaccharides underlie biofilm matrix mechanics in &lt;i&gt;Vibrio cholerae&lt;/i&gt;](https://doi.org/10.1016/j.newton.2026.100734)
  <br><sub>Nam KM, Fowler N, Kandel R et al. ·  · 2026-11-12</sub>
- [Long-term antibody responses to Vibrio cholerae across natural infection, vaccination, and challenge: a systematic review](https://europepmc.org/article/PMC/PMC13795608)
  <br><sub> ·  · 2026-11-24</sub>
- [Comparison of Vibrio cholerae O1 O-Specific Polysaccharide Antibody Responses between Shanchol™ and Dukoral® Oral Killed Cholera Vaccine Recipients in Bangladesh](https://doi.org/10.4269/ajtmh.26-0221)
  <br><sub>Rahman MA, Dash P, Aktar A et al. ·  · 2026-11-24</sub>
- [Licensing mechanisms during RNA-guided DNA integration by type I-F3 CAST](https://doi.org/10.1038/s41586-026-11287-9)
  <br><sub>Fatma S, Dubey S, Truong VH et al. ·  · 2026-11-25</sub>
- [Emergence of a Novel Bacteriophage of Toxigenic Vibrio cholerae in Haiti](https://europepmc.org/article/PMC/PMC13803436)
  <br><sub> ·  · 2026-11-17</sub>
- [Enhancing the Immunogenicity and Protective Efficacy of Rotavirus VP8 Protein by Conjugation to Cholera Toxin B Subunit](https://doi.org/10.3390/vaccines14111000)
  <br><sub>Wang Z, Yin Y, Wang S et al. ·  · 2026-11-19</sub>

## Wastewater-based epidemiology

- [Operational criteria for the ethical justification of wastewater surveillance](https://doi.org/10.1186/s44263-026-00342-2)
  <br><sub>Sun Y, Pang JV, Wulandari SM et al. ·  · 2026-11-20</sub>
- [From Sewers to Surveillance: Monitoring Salmonella Through Wastewater](https://doi.org/10.1007/978-1-0716-5559-7_9)
  <br><sub>Kuhn KG, Shelton K, Rimal B et al. ·  · 2027-01-01</sub>
- [Correlation Study between Civilian SARS-CoV-2 Wastewater Concentration and COVID-19 Cases among U.S. Military Health System Beneficiaries](https://doi.org/10.4269/ajtmh.26-0253)
  <br><sub>Cherukuri SP, Bova ML, Mehta SP et al. ·  · 2026-11-12</sub>
- [Respiratory Infections at Mass Gatherings: A Travel-Medicine Review with Hajj and Umrah as a Longitudinal Case Study](https://doi.org/10.1093/jtm/taag105)
  <br><sub>Memish ZA, Sreffen R ·  · 2026-11-14</sub>
- [Emerging Trends in Etomidate and Xylazine: Wastewater-Based Monitoring Reveals the First Detection of Etomidate in Australia](https://doi.org/10.1002/dta.70198)
  <br><sub>Peake B, Barber E, Keller EL et al. ·  · 2026-11-18</sub>

## Antimicrobial resistance and resistome

- [Identification of carbapenemase genes in &lt;i&gt;Delftia tsuruhatensis&lt;/i&gt; isolated from hospital sewage](https://doi.org/10.1093/jacamr/dlag254)
  <br><sub>Fujikura H, Suzuki Y, Nakano R et al. ·  · 2026-11-20</sub>
- [Conjugation Assay for Antimicrobial Resistance Plasmids in Salmonella enterica](https://doi.org/10.1007/978-1-0716-5559-7_12)
  <br><sub>Wang J, He L, Shen J et al. ·  · 2027-01-01</sub>
- [A Simplified Guide to Whole-Genome Sequence Analysis of Salmonella on the Command Line](https://doi.org/10.1007/978-1-0716-5559-7_3)
  <br><sub>Bhandari M, Poelstra JW, Rajashekara G ·  · 2027-01-01</sub>
- [Antimicrobial Resistance in Hospital Wastewater at the Padma River Interface, Rajshahi, Bangladesh: A Phenotypic Assessment](https://doi.org/10.1111/1758-2229.70469)
  <br><sub>Tabassum S, Mohona MA, Ahmed MSS et al. ·  · 2026-12-01</sub>
- [Silent Contaminants: Antibiotic-Resistant Bacteria in Food Systems](https://doi.org/10.1002/mbo3.70418)
  <br><sub>Odocheanu R, Medeleanu ML, Pamfil D et al. ·  · 2026-12-01</sub>
- [Ambient temperature and the global sewage resistome: shifts in clinically relevant bacterial genera](https://doi.org/10.1093/jacamr/dlag253)
  <br><sub>Khurana MP, Scheidwasser N, Pust N et al. ·  · 2026-11-16</sub>

## Bacteriophages and anti-phage defence

- [Charting the Voyages of Acinetobacter baumannii in Southeast Asia: Mapping the Regional Genomic Landscape](https://doi.org/10.1002/mbo3.70446)
  <br><sub>Lean SS, Palittapongarnpim P, Clarke SC et al. ·  · 2026-12-01</sub>
- [What is phage therapy?](https://doi.org/10.1136/archdischild-2026-330838)
  <br><sub>Rose K, Puthenpurayil A, Mitchelmore P et al. ·  · 2026-11-20</sub>
- [Phage therapy reduces bacterial burden and inflammation in a neutropenic murine sepsis model caused by hyperinvasive carbapenem-resistant &lt;i&gt;Klebsiella pneumoniae&lt;/i&gt;](https://doi.org/10.1128/spectrum.02332-26)
  <br><sub>Feng Y, Li M, Zong Z ·  · 2026-11-20</sub>
- [Clonality of Staphylococcus aureus prosthetic joint infections and implications for phage therapy applications](https://doi.org/10.1016/j.trsl.2026.11.004)
  <br><sub>Nebeluk N, Urish K, Doub JB ·  · 2026-11-21</sub>
- [Global Trends in Pseudomonas aeruginosa and Gut Microbiota Research from 2011 to 2025: A Bibliometric Analysis via CiteSpace and VOSviewer](https://doi.org/10.3791/72362)
  <br><sub>Wang W, Liu Q, Gu Y et al. ·  · 2026-11-13</sub>
- [Can Regulatory Innovation Unlock the Full Potential of Phage Therapy Against Antimicrobial Resistance?](https://doi.org/10.1016/j.pharma.2026.11.008)
  <br><sub>Zovi A, Confalonieri C, Vitiello A ·  · 2026-11-23</sub>
- [Genomic analysis of a novel phage species within a putative unassigned genus targeting ST11-KL64 carbapenem-resistant Klebsiella pneumoniae](https://doi.org/10.1016/j.jgar.2026.11.009)
  <br><sub>He J, Zong Z, Yin X ·  · 2026-11-23</sub>
- [Intratumoral microbiota: novel perspectives on pathogenesis, immune microenvironment and clinical translation of nasopharyngeal carcinoma](https://doi.org/10.1007/s12094-026-04616-x)
  <br><sub>Xu Y, Gong L, Lu J et al. ·  · 2026-11-14</sub>
- [Genomic characterization and efficacy of bacteriophages ST22 and ST231 in mitigating Desulfovibrio vulgaris and toxic gases in shrimp aquaculture models](https://doi.org/10.1007/s10529-026-03800-x)
  <br><sub>Van TTB, Anh NTL, Dung LV et al. ·  · 2026-11-14</sub>
- [Developing phage-resistant industrial engineered Escherichia coli strains using a multilayer defense network](https://doi.org/10.1016/j.ymben.2026.102593)
  <br><sub>Dai S, Yang H, Liu K et al. ·  · 2026-11-19</sub>
- [&lt;i&gt;Salmonella enterica&lt;/i&gt; strains differ in the effect of AcrABZ-TolC mutation on cell motility and susceptibility to bacteriophage Chi](https://doi.org/10.1128/jb.00448-26)
  <br><sub>Wood JA, Porwollik S, Chu W et al. ·  · 2026-11-19</sub>

## Protozoan predation and amoeba interactions

- [Seeing the wood and the trees in the Acanthamoeba cyst](https://doi.org/10.1016/j.pt.2026.11.003)
  <br><sub>Maciver SK, de Obeso Fernandez Del Valle A, Lorenzo-Morales J ·  · 2026-11-13</sub>
- [Transient intracellular survival of Leptospira spp. within free-living amoebae](https://doi.org/10.1371/journal.pntd.0014146)
  <br><sub>Luga A, Inizan C, Meunier E et al. ·  · 2026-11-23</sub>
- [Fulminant Pseudomonas aeruginosa Keratitis After Initial Improvement of Acanthamoeba Keratitis Requiring Emergency Large-Diameter Penetrating Keratoplasty](https://doi.org/10.3390/diagnostics16223782)
  <br><sub>Luboń W, Luboń M, Agaś-Lange A et al. ·  · 2026-11-14</sub>
- [Long-Read Assembly of the Ichthyophthirius multifiliis Mitochondrial Genome from Strain GX-TS and Its Long Inverted Repeat Region](https://doi.org/10.3390/ani16223623)
  <br><sub>Luo F, Wang Z, Wen Y et al. ·  · 2026-11-15</sub>
- [Shared and treatment-specific ciliary damage responses in Tetrahymena thermophila](https://doi.org/10.1016/j.ejop.2026.126230)
  <br><sub>Li L, Yang L, Li Y et al. ·  · 2026-11-15</sub>
- [Multiscale three-dimensional tracking reveals mechanoregulatory functions of Hydin and kinesin-9A within C2 motor arm](https://doi.org/10.1242/jcs.265351)
  <br><sub>Ishii H, Marumo A, Matsuda S et al. ·  · 2026-11-25</sub>
- [Blood-borne, yet slow: what delays CNS disease in &lt;i&gt;Acanthamoeba&lt;/i&gt; and &lt;i&gt;Balamuthia&lt;/i&gt;?](https://doi.org/10.1080/23744235.2026.2765321)
  <br><sub>Siddiqui R, Khan NA ·  · 2026-11-16</sub>
- [Clinical spectrum and morbidity of ocular parasitic infections among rural children in central India](https://doi.org/10.1177/00494755261508888)
  <br><sub>Pandey P, Pal V, Singh D ·  · 2026-11-19</sub>

## Machine learning for infectious disease surveillance

- [Nanopore Sequencing for Chikungunya Virus: Principles and Application](https://doi.org/10.1007/978-1-0716-5496-5_23)
  <br><sub>Adelino TÉR, Xavier J, Fonseca V et al. ·  · 2027-01-01</sub>
- [Cortical spreading depression on Riemannian 2-manifolds: eikonal-curvature analysis and sulcal trapping](https://doi.org/10.1007/s11571-026-10605-1)
  <br><sub>Enver A, Tepe N, Sara MY et al. ·  · 2026-11-21</sub>

## Plastisphere and microplastic microbial communities

- [Impacts of microplastic aging and biodegradability on bacterial communities, potential pathogens, and carbon-nitrogen cycling genes in the plastisphere and seawater](https://doi.org/10.1016/j.marenvres.2026.108554)
  <br><sub>Shi J, Zhang Q, Ji C et al. ·  · 2026-11-14</sub>
- [Emerging integral impact of microplastic (MP)-metal interactions on environmental dynamics](https://doi.org/10.1016/j.biotechadv.2026.109101)
  <br><sub>Dutta J, Mondal S, Mishra S et al. ·  · 2026-11-17</sub>

## Urinary tract infection and catheter biofilms

- [CYB2-knockout &lt;i&gt;Saccharomyces cerevisiae&lt;/i&gt; exerts effective antibacterial activity via lactic acid accumulation](https://doi.org/10.1080/21505594.2026.2757947)
  <br><sub>Cong L, Sun N, Zhang Y et al. ·  · 2026-11-12</sub>
- [Say No to Catheter-Associated Urinary Tract Infections: A Sustained Quality Improvement Initiative in the Neuro Intensive Care Unit](https://doi.org/10.1097/dcc.0000000000000807)
  <br><sub>Hicks S, Miller B, Anderson B et al. ·  · 2026-11-25</sub>
- [Unit-based nurse floating and nurse-sensitive indicators: A cross-sectional study](https://doi.org/10.1097/nmg.0000000000000426)
  <br><sub>Stephens CP, Norton J, Walker D et al. ·  · 2026-11-25</sub>
- [A strategic shift to conquering infections](https://doi.org/10.1097/nmg.0000000000000428)
  <br><sub>Monack J, Hebb A, Peters J ·  · 2026-11-25</sub>
- [Corynebacterium striatum bacteremia associated with urinary tract obstruction and urological devices: A Case Report and Literature Review](https://doi.org/10.1016/j.jiac.2026.103133)
  <br><sub>Kurata R, Yamamoto T, Otsuka Y et al. ·  · 2026-11-25</sub>
- [Chasing Shadows? Antibiotic Treatment for Asymptomatic Bacteriuria in the First 30 Days Post Kidney Transplant](https://doi.org/10.1093/ofid/ofag750)
  <br><sub>Tayyar R, Johnson Blachard M, Lan K et al. ·  · 2026-11-16</sub>
- [Infection risk associated with telitacicept treatment: a systematic review and meta-analysis](https://doi.org/10.55563/clinexprheumatol/hc1p2y)
  <br><sub>Xiong A, Xie J, Li L et al. ·  · 2026-11-18</sub>
- [Clinical conundrum in the management of complex urogenital anomaly in a child: A case report](https://doi.org/10.5409/wjcp.120972)
  <br><sub>Kanneganti P, Verma A, Upadhyaya VD et al. ·  · 2026-12-09</sub>

---

Priority journals are listed in `data/topics.yaml` and push a paper up the ranking. They never admit one that failed the topic match.

Licensed under the [MIT License](LICENSE).
