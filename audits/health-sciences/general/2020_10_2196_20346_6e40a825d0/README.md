# Audit Report: The Effectiveness of Artificial Intelligence Conversational Agents in Health Care: Systematic Review

## Executive Summary

- **Paper ID:** `10_2196_20346_6e40a825d0`
- **Status:** `completed`
- **Authors:** Madison Milne‐Ives, Caroline de Cock, Ernest Lim, Melissa Harper Shehadeh, Nick de Pennington, Guy Mole, Eduardo Maria Normando, Edward Meinert
- **Year:** 2020
- **Venue:** Journal of Medical Internet Research
- **Discipline:** Health Sciences
- **DOI:** `10.2196/20346`
- **PMCID:** `PMC7644372`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Systematic review (PRISMA-P) searching 6 databases up to November 29, 2019 for studies evaluating unconstrained NLP conversational agents in health care, synthesized via the SF/HIT framework (no meta-analysis).
- **Generated At:** 2026-12-28 21:58:27 UTC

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

- **`C1`** [Abstract; Results (Included Studies; Overall Evaluation)] (Tables: table2): 31 studies were included (from 9,441 retrieved, 2,782 duplicates, 957 abstract-screened, 293 full-text reviewed), showing positive or mixed usability (27/30, 90%), satisfaction (26/31, 84%), and effectiveness (23/30, 77%).
  > In the final review, 31 papers were included.
- **`C2`** [Results (Study Characteristics vs Risk-of-Bias and Quality Assessments)] (Tables: table3): Study designs of the 31 included studies are reported as 9 cross-sectional (29%), 8 RCTs (26%), 7 qualitative (23%), 6 cohort (19%), and 1 cluster crossover in Study Characteristics, but as 8 RCTs, 9 cohort, 3 qualitative, 5 cross-sectional, and 6 other in Risk-of-Bias.
  > with 29% (9/31) using cross-sectional designs, 26% (8/31) using RCTs, 23% (7/31) using qualitative methods, 19% (6/31) using cohort studies

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_9945bea4a15c` | `sample_drift` | `HIGH` | sec:sec19 | max_N=470 | min_analysis_N=46 (-424, -90.2%) | Unexplained sample size drop from 470 (sec:sec19) to 46 (sec:sec19): drop of 424 observations (90.2%) with no nearby exclusion/attrition explanation. (`n=470 (sec:sec19) -> n=46 (sec:sec19)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [MEDIUM] Study-design counts conflict sharply between Study Characteristics and Risk-of-Bias sections (`tkt_7528ab89f6e5`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Both sections sum to 31 included studies, yet every design category except RCTs (8) differs substantially: Study Characteristics reports 9 cross-sectional, 7 qualitative, 6 cohort, 1 cluster crossover, and 0 'other' studies; Risk-of-Bias and Quality Assessments reports 5 cross-sectional (-4), 3 qualitative (-4), 9 cohort (+3), 0 cluster crossover (-1), and 6 'other' (+6) studies. While the text notes that 6 studies initially labeled qualitative/interpretative were reclassified as 'other', it does not reconcile the cross-sectional (9 vs 5), cohort (6 vs 9), or cluster-crossover (1 vs 0) discrepancies.

**Evidence Anchors:**
- **Location:** Results, Study Characteristics (`text`)
> with 29% (9/31) using cross-sectional designs, 26% (8/31) using RCTs, 23% (7/31) using qualitative methods, 19% (6/31) using cohort studies, and 1 using a cluster crossover design.
- **Location:** Results, Risk-of-Bias and Quality Assessments (`text`)
> The cohort (n=9) and qualitative (n=3) studies assessed using the CASP checklists
- **Location:** Results, Risk-of-Bias and Quality Assessments (`text`)
> The cross-sectional (n=5) and other (n=6) studies assessed using the AXIS tool

**Math / Logic Trace:**

Study Characteristics: 9 cross-sectional + 8 RCT + 7 qualitative + 6 cohort + 1 cluster crossover = 31. Risk-of-Bias: 5 cross-sectional + 8 RCT + 3 qualitative + 9 cohort + 6 other = 31. Reclassification diffs: cross-sectional -4, qualitative -4, cohort +3, other +6, cluster crossover -1.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Both sections sum to 31 included studies, yet every design category except RCTs (8) differs substantially: Study Characteristics reports 9 cross-sectional, 7 qualitative, 6 cohort, 1 cluster crossover, and 0 'other' studies; Risk-of-Bias and Quality Assessments reports 5 cross-sectional (-4), 3 qualitative (-4), 9 cohort (+3), 0 cluster crossover (-1), and 6 'other' (+6) studies. While the text notes that 6 studies initially labeled qualitative/interpretative were reclassified as 'other', it does not reconcile the cross-sectional (9 vs 5), cohort (6 vs 9), or cluster-crossover (1 vs 0) discrepancies.
  - **Anchor (Results, Study Characteristics, `text`):**
    > with 29% (9/31) using cross-sectional designs, 26% (8/31) using RCTs, 23% (7/31) using qualitative methods, 19% (6/31) using cohort studies, and 1 using a cluster crossover design.
  - **Anchor (Results, Risk-of-Bias and Quality Assessments, `text`):**
    > The cohort (n=9) and qualitative (n=3) studies assessed using the CASP checklists
  - **Anchor (Results, Risk-of-Bias and Quality Assessments, `text`):**
    > The cross-sectional (n=5) and other (n=6) studies assessed using the AXIS tool
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified verbatim across both Results subsections: Study Characteristics reports 9 cross-sectional, 8 RCT, 7 qualitative, 6 cohort, 1 cluster crossover (sum=31), whereas Risk-of-Bias reports 5 cross-sectional, 8 RCT, 3 qualitative, 9 cohort, 6 other (sum=31). The text explains moving 6 studies into 'other', but leaves the cross-sectional (9 vs 5), cohort (6 vs 9), and cluster-crossover (1 vs 0) shifts unexplained. Confirmed major reporting inconsistency.
  - **Anchor (Results, Study Characteristics, `text`):**
    > with 29% (9/31) using cross-sectional designs, 26% (8/31) using RCTs, 23% (7/31) using qualitative methods, 19% (6/31) using cohort studies, and 1 using a cluster crossover design.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
