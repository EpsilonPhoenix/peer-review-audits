# Audit Report: Atuação do enfermeiro na atenção domiciliar: uma revisão integrativa da literatura

## Executive Summary

- **Paper ID:** `10_1590_0034_7167_2016_0214_39f865314a`
- **Status:** `completed`
- **Authors:** Angélica Mônica Andrade, Kênia Lara Silva, Clarissa Terenzi Seixas, Patrícia Pinto Braga
- **Year:** 2017
- **Venue:** Revista Brasileira de Enfermagem
- **Discipline:** Health Sciences
- **DOI:** `10.1590/0034-7167-2016-0214`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Integrative literature review across five databases (MEDLINE/PubMed, BDENF, IBECS, LILACS, CINAHL) in English, Spanish, and Portuguese with no publication-date cutoff, appraised using a 6-level evidence classification.
- **Generated At:** 2026-12-28 22:23:21 UTC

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

- **`C1`** [Abstract; Method (sec:methods); Results (sec:results); Figure 1]: From 1,027 initial publications (964 excluded at phase 2, 15 excluded at phase 3), 48 articles published 1989-2014 were selected for the final integrative review.
  > It was possible to select 48 articles that met the inclusion criteria to reach the proposed objective(9-56).
- **`C2`** [Results (sec:results)]: Level of evidence IV accounted for 86% of the selected sample (18 qualitative studies, 18 literature reviews, and 1 experience report), level V for 8% (3 reflection studies, 1 experience report), level I for 4% (2 randomized studies), and level VI for 2% (1 standards guide).
  > Regarding types of studies included, level of evidence IV was present in 86% of the selected sample (18 qualitative studies, 18 literature reviews, and one experience report), level V in 8% (three reflection studies and one experience report), level of evidence I in 4% (two randomized studies), and level VI in 2% (standards guide).
- **`C3`** [Results (sec:results, sec:1_articles_indicate_that_nurses_must_be_able_to_); Chart 1] (Tables: table_1): Home-care nursing practice spans interactive actions (31 publications), educational actions (21 publications), care actions, and administrative actions.
  > Interaction among nurses and patients, family members, and/or caregivers is a fundamental aspect of the home context, being mentioned in 31 publications, as shown in Chart 1.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_1c3d13bb331a` | `sample_drift` | `HIGH` | sec:results | max_N=555 | min_analysis_N=12 (-543, -97.8%) | Unexplained sample size drop from 555 (sec:results) to 12 (sec:results): drop of 543 observations (97.8%) with no nearby exclusion/attrition explanation. (`n=555 (sec:results) -> n=12 (sec:results)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [MEDIUM] Level of evidence counts sum to 44 (not 48), and LoE IV is 37/48 (77.08%), not 86% (`tkt_8f4d193bf5ad`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Results, the itemized study-design counts across the four reported Levels of Evidence sum to 44 rather than 48 (4 articles missing): LoE IV lists 18 qualitative studies + 18 literature reviews + 1 experience report = 37; LoE V lists 3 reflection studies + 1 experience report = 4; LoE I lists 2 randomized studies; and LoE VI lists 1 standards guide. The reported percentages sum to 100% (86% + 8% + 4% + 2%), inflating LoE IV from 37/48 = 77.08% to 86% (+8.92 pp).

**Evidence Anchors:**
- **Location:** Results (sec:results) (`text`, file `parsed/paper.md`)
> Regarding types of studies included, level of evidence IV was present in 86% of the selected sample (18 qualitative studies, 18 literature reviews, and one experience report), level V in 8% (three reflection studies and one experience report), level of evidence I in 4% (two randomized studies), and level VI in 2% (standards guide).

**Math / Logic Trace:**

Itemized counts: LoE IV = 18 + 18 + 1 = 37; LoE V = 3 + 1 = 4; LoE I = 2; LoE VI = 1. Total = 37 + 4 + 2 + 1 = 44 != 48 (4 articles missing). Against N=48: LoE V = 4/48 = 8.33% (rounds to 8%), LoE I = 2/48 = 4.17% (rounds to 4%), LoE VI = 1/48 = 2.08% (rounds to 2%), and LoE IV = 37/48 = 77.08% (vs reported 86%, which equals 100% - 8% - 4% - 2% or ~41/48 = 85.42%).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Results, the itemized study-design counts across the four reported Levels of Evidence sum to 44 rather than 48 (4 articles missing): LoE IV lists 18 qualitative studies + 18 literature reviews + 1 experience report = 37; LoE V lists 3 reflection studies + 1 experience report = 4; LoE I lists 2 randomized studies; and LoE VI lists 1 standards guide. The reported percentages sum to 100% (86% + 8% + 4% + 2%), inflating LoE IV from 37/48 = 77.08% to 86% (+8.92 pp).
  - **Anchor (Results (sec:results), `text`, `parsed/paper.md`):**
    > Regarding types of studies included, level of evidence IV was present in 86% of the selected sample (18 qualitative studies, 18 literature reviews, and one experience report), level V in 8% (three reflection studies and one experience report), level of evidence I in 4% (two randomized studies), and level VI in 2% (standards guide).
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Results (sec:results): (18+18+1) + (3+1) + 2 + 1 = 44 != 48 (4 articles missing), and 37/48 = 77.08% vs reported 86% (+8.92 pp). Impact correctly rated minor because it does not affect the qualitative thematic synthesis.
  - **Anchor (Results (sec:results), `text`, `parsed/paper.md`):**
    > Regarding types of studies included, level of evidence IV was present in 86% of the selected sample (18 qualitative studies, 18 literature reviews, and one experience report), level V in 8% (three reflection studies and one experience report), level of evidence I in 4% (two randomized studies), and level VI in 2% (standards guide).


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
