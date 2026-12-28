# Audit Report: Engaging Children and Young People in Digital Mental Health Interventions: Systematic Review of Modes of Delivery, Facilitators, and Barriers

## Executive Summary

- **Paper ID:** `10_2196_16317_c8f4f0d75c`
- **Status:** `completed`
- **Authors:** Shaun Liverpool, Catarina Pinheiro Mota, Célia M. D. Sales, Anja Čuš, Sara Carletto, Camellia Hancheva, Sónia Sousa, Sonia Conejo Cerón, Patrícia Moreno-Peral, Giada Pietrabissa, Bettina Moltrecht, Randi Ulberg, Nuno Bravo Ferreira, Julian H. Edbrooke-Childs
- **Year:** 2020
- **Venue:** Journal of Medical Internet Research
- **Discipline:** Social Sciences
- **DOI:** `10.2196/16317`
- **PMCID:** `PMC7381028`
- **Paper Type:** `review_survey`
- **Identification Strategy:** PRISMA-guided systematic review (Cochrane Library, EMBASE, MEDLINE, PsycINFO; search date Dec 27, 2018; PROSPERO CRD42018094815) using MMAT-v2018 quality appraisal, descriptive numerical summaries, and thematic synthesis informed by the COM-B model and Digital Behaviour Change Framework.
- **Generated At:** 2026-12-28 22:15:31 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 1 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 1 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract and Results / Overview of the Included Articles; Table 3] (Tables: table3): The systematic review included 83 articles published between 2001 and 2018 identifying 71 digital mental health interventions across 6 modes of delivery: websites (n=43), games/computer-assisted programs (n=23), apps (n=10), robots/digital devices (n=3), virtual reality (n=3), and mobile text messages (n=1).
  > A total of 83 articles published between 2001 and 2018 met the inclusion criteria (Multimedia Appendix 2) identifying 71 interventions (Multimedia Appendix 3).
- **`C2`** [Results / Games or Computer-Assisted Interventions (sec24); Table 3] (Tables: table3): Among the 23 games or computer-assisted intervention articles, the text states that 20 of 23 adopted an interventional study design (11 RCTs and 8 pre- to poststudy designs) with 4 remaining observational studies.
  > Overall, 20 of the 23 articles adopted an interventional study design (11 RCTs and 8 pre- to poststudy designs). The remaining 4 studies adopted observational study designs utilizing quantitative or mixed method approaches.
- **`C3`** [Results / Barriers and Facilitators (sec29)]: Of the 83 included articles, 29% (24/83) provided data supporting two broad themes of barriers and facilitators to engagement: intervention-specific (suitability n=13, usability n=13, acceptability n=14) and person-specific (motivation n=8, capability n=4, opportunity n=13).
  > Overall, 29% (24/83) of the included articles provided data to support these themes, 13 studies provided data for suitability, 13 for usability, and 14 provided data for acceptability.
- **`C4`** [Results / Retention Rates (sec32) and Discussion (sec36)]: Across the 67 articles reporting sufficient retention data (16 excluded for insufficient detail), average retention was 79.2%, with 11.9% (8/67) achieving 100% retention, 8.95% (6/67) below 50%, and 83.58% (56/67) at least 70%.
  > Results showed that the retention rates varied, with 11.9% (8/67) of articles achieving 100% retention and 8.95% (6/67) reporting less than 50% retention. Overall, 83.58% (56/67) of the included articles had a retention rate of at least 70%.
- **`C5`** [Results / Overview of the Included Articles; Table 2] (Tables: table2): Nearly two-thirds of the 83 articles were conducted in the US/Canada (n=31, 37%) or Australia/New Zealand (n=23, 28%), CBT was the most common modality (n=39, 47%), and affective disorders were the most common target (n=38, 46%).
  > Of the 83 articles reviewed, almost two-third were conducted in the United States and Canada or in Australia and New Zealand.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_211076d80ecb` | `sample_drift` | `HIGH` | sec:sec24 | max_N=40 | min_analysis_N=18 (-22, -55.0%) | Unexplained sample size drop from 40 (sec:sec23) to 18 (sec:sec24): drop of 22 observations (55.0%) with no nearby exclusion/attrition explanation. (`n=40 (sec:sec23) -> n=18 (sec:sec24)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Games/computer-assisted study design counts do not sum (20 interventional stated vs 11+8=19; 20+4=24 vs 23 total) (`tkt_3ea9d0591e9a`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Under 'Games or Computer-Assisted Interventions', the prose states: 'Overall, 20 of the 23 articles adopted an interventional study design (11 RCTs and 8 pre- to poststudy designs). The remaining 4 studies adopted observational study designs utilizing quantitative or mixed method approaches.' Both arithmetic checks fail: 11 + 8 = 19 (not 20), and 20 + 4 = 24 (not 23). Table 3 lists RCT (n=11), pre- to posttest (n=8), and observational study (n=4), which correctly sum to 23, indicating '20' in prose is a typo for '19'.

**Evidence Anchors:**
- **Location:** Results / Games or Computer-Assisted Interventions (`text`, file `parsed/paper.md`)
> Overall, 20 of the 23 articles adopted an interventional study design (11 RCTs and 8 pre- to poststudy designs). The remaining 4 studies adopted observational study designs utilizing quantitative or mixed method approaches.
- **Location:** Table 3 (`table`, file `parsed/tables/table3.json`)
> RCT (n=11), pre- to posttest (n=8), observational study—quantitative or mixed methods approaches (n=4)

**Math / Logic Trace:**

11 RCTs + 8 pre-post = 19 != 20 stated interventional articles. 20 interventional + 4 observational = 24 != 23 total articles in this category. Using Table 3 counts: 11 + 8 + 4 = 23 (exact match).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_sec24_counts.py
```
- **Observed Summary:** 11+8=19 (prose says 20); 20+4=24 (total 23); Table 3 subtypes 11+8+4=23.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Under 'Games or Computer-Assisted Interventions', the prose states: 'Overall, 20 of the 23 articles adopted an interventional study design (11 RCTs and 8 pre- to poststudy designs). The remaining 4 studies adopted observational study designs utilizing quantitative or mixed method approaches.' Both arithmetic checks fail: 11 + 8 = 19 (not 20), and 20 + 4 = 24 (not 23). Table 3 lists RCT (n=11), pre- to posttest (n=8), and observational study (n=4), which correctly sum to 23, indicating '20' in prose is a typo for '19'.
  - **Anchor (Results / Games or Computer-Assisted Interventions, `text`, `parsed/paper.md`):**
    > Overall, 20 of the 23 articles adopted an interventional study design (11 RCTs and 8 pre- to poststudy designs). The remaining 4 studies adopted observational study designs utilizing quantitative or mixed method approaches.
  - **Anchor (Table 3, `table`, `parsed/tables/table3.json`):**
    > RCT (n=11), pre- to posttest (n=8), observational study—quantitative or mixed methods approaches (n=4)
  - **Verification Command (`analysis`):** `python3 verify_sec24_counts.py` (exit `0` — 11+8=19 (prose says 20); 20+4=24 (total 23); Table 3 subtypes 11+8+4=23.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against both the Results prose (Games or Computer-Assisted Interventions) and Table 3: 11 RCTs + 8 pre-post = 19 interventional articles (not 20), and 20 + 4 observational = 24 (not 23). Table 3 lists 11 + 8 + 4 = 23, confirming the prose count '20' is an unambiguous arithmetic/typographical error with minor impact (no change to overall review conclusions).
  - **Anchor (Results / Games or Computer-Assisted Interventions, `text`, `parsed/paper.md`):**
    > Overall, 20 of the 23 articles adopted an interventional study design (11 RCTs and 8 pre- to poststudy designs). The remaining 4 studies adopted observational study designs utilizing quantitative or mixed method approaches.
  - **Anchor (Table 3, `table`, `parsed/tables/table3.json`):**
    > RCT (n=11), pre- to posttest (n=8), observational study—quantitative or mixed methods approaches (n=4)
  - **Verification Command (`analysis`):** `python3 verify_sec24_counts.py` (exit `0` — Confirmed: 11+8=19 (prose says 20); 20+4=24 (total 23); Table 3 sum=23.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
