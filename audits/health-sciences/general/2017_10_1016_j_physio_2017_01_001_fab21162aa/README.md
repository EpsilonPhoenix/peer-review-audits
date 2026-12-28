# Audit Report: Physiotherapy interventions for people with dementia and a hip fracture—a scoping review of the literature

## Executive Summary

- **Paper ID:** `10_1016_j_physio_2017_01_001_fab21162aa`
- **Status:** `completed`
- **Authors:** Abi Hall, Iain Lang, Ruth Endacott, Abi Hall, Victoria A Goodwin
- **Year:** 2017
- **Venue:** Physiotherapy
- **Discipline:** Health Sciences
- **DOI:** `10.1016/j.physio.2017.01.001`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Scoping review guided by the Arksey & O'Malley (2005) 5-step framework across 11 databases and grey literature through July 2015.
- **Generated At:** 2026-12-28 22:26:11 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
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

- **`C1`** [sec:introduction_2]: Of the estimated 80,000 UK annual hip fractures (costing £2.3 billion), 40% involve coexisting dementia (~32,000 people, £0.92 billion/year).
  > It is estimated that, in the UK, 80,000 people will fracture their hip each year (10), costing £2.3 billion (11). Of these, it is suggested that 40% will have coexisting dementia (10), which equates to approximately 32,000 people at a cost of £0.92 billion per year.
- **`C2`** [sec:results_2 & Table 1] (Tables: table_1): Twenty-six studies met inclusion criteria: 3 systematic reviews, 6 RCTs, 13 observational studies, 2 qualitative surveys, and 2 qualitative studies (total 2,915 participants, 838 with dementia).
  > Indeed, a total of 2915 participants were included in the studies, of whom it was reported only 838 had dementia.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_5a37c9d7bdf8` | `sample_drift` | `HIGH` | sec:results_2 | max_N=80000 | min_analysis_N=2915 (-77085, -96.4%) | Unexplained sample size drop from 80000 (sec:introduction_2) to 2915 (sec:results_2): drop of 77085 observations (96.4%) with no nearby exclusion/attrition explanation. (`80,000 people (sec:introduction_2) -> 2915 participants (sec:results_2)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
