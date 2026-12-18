# Audit Report: A Worked Example of Qualitative Descriptive Design: A Step‐by‐Step Guide for Novice and Early Career Researchers

## Executive Summary

- **Paper ID:** `10_1111_jan_16481_01a21bd232`
- **Status:** `completed`
- **Authors:** Princess Villamin, Violeta López, Deependra Kaji Thapa, Michelle L. Cleary
- **Year:** 2024
- **Venue:** Journal of Advanced Nursing
- **Discipline:** Social Sciences
- **DOI:** `10.1111/jan.16481`
- **PMCID:** `PMC12271654`
- **Paper Type:** `methodological`
- **Identification Strategy:** None applicable - methodological discussion and narrative literature review with an embedded worked qualitative example; no causal identification strategy (no DiD, IV, RCT, RDD, or OLS estimation)
- **Generated At:** 2026-12-18 02:29:08 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 0 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 0 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract (Results and Conclusion); Introduction; Data Sources (Section 3)]: Qualitative descriptive design is widely used in nursing and health science research, but its flexible borrowing of methods from other qualitative traditions creates confusion and risks poorly justified mix-and-match studies; the paper therefore presents a step-by-step guide using a worked example for novice and early career researchers.
  > In this paper, we present a step-by-step guide, using a worked example, to demonstrate how to conduct a qualitative descriptive study.
- **`C2`** [Discussion, Section 4.2 Step 6: Identify parameters for saturation (to determine sample size)]: Worked-example saturation claim: the authors anticipated 15-30 participants, finished with 17 migrant nurses, developed 81 codes narrowed to 62, and stopped after the 14th interview produced no new codes in later interviews.
  > closing our study with 17 participants.
- **`C3`** [Discussion, Section 4.2 Step 3: Identify the sampling method(s)]: Worked-example sampling claim: purposive sampling for migrant nurses meeting the inclusion criteria combined with snowball sampling in a limited setting was sufficient; maximum variation sampling could not be employed in that setting.
  > Nonetheless, the use of both purposive and snowball sampling
- **`C4`** [Discussion, Section 4.1.2 Theoretical Considerations; Section 4.2 Step 4 Collect data and Step 5 Analyse data]: Worked-example data collection and analysis claim: individual semi-structured interviews (not focus groups, because experiences could be personal/sensitive) with a guide informed by the literature and self-determination theory (SDT), analysed by inductive reflexive thematic analysis; pilot interviews were excluded from the count and final themes are reported in other papers under review.
  > the literature and our chosen theoretical framework (SDT).
- **`C5`** [Discussion, Section 4.2 Step 8 Maintain rigour throughout the study; Table 1; Conclusion (Section 5)] (Tables: Table 1 (parsed as parsed/tables/table_2.json): Strategies to achieve rigour in qualitative descriptive studies): Rigour claim: conducting qualitative descriptive studies with rigour and integrity, staying close to participants' descriptions and using strategies such as prolonged engagement, triangulation, peer review, negative case analysis, member checking, thick description, audit trail and reflexivity, makes the design a valuable method that can yield credible, impactful findings.
  > Conducted with rigour and research integrity, qualitative descriptive design is a valuable method, providing first-hand descriptions of events, experiences or phenomena being studied.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_5d4e269edc5e` | `sample_drift` | `HIGH` | sec:methods | max_N=1932 | min_analysis_N=17 (-1915, -99.1%) | Unexplained sample size drop from 1932 (sec:methods) to 17 (sec:methods): drop of 1915 observations (99.1%) with no nearby exclusion/attrition explanation. (`1932 participants (sec:methods) -> 17 participants (sec:methods)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
