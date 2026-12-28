# Audit Report: Exports, Export Destinations, and Skills

## Executive Summary

- **Paper ID:** `10_1257_aer_102_7_3406_0d5074fbdd`
- **Status:** `completed`
- **Authors:** Irene Brambilla, Daniel Lederman, Guido Gustavo Porto
- **Year:** 2012
- **Venue:** American Economic Review
- **Discipline:** Social Sciences
- **DOI:** `10.1257/aer.102.7.3406`
- **Paper Type:** `quasi_experimental`
- **Identification Strategy:** Online appendix (Tables A1-A9, B1-B12) reporting IV/2SLS and reduced-form firm fixed-effects regressions with industry-year and initial-condition-year effects, instrumenting High Income Exports with 1998 Brazil export shares interacted with year effects or the Brazilian exchange rate.
- **Generated At:** 2026-12-28 22:20:47 UTC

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

- **`C1`** [sec:results; Table A1] (Tables: table_2): The manufacturing panel covers 901 firms in 1998 (543 exporters and 358 non-exporters) across 21 2-digit ISIC Revision 2 industries, led by Food and beverages (139).
  > Among a total of 901 manufacturing firms, the largest number of units are in Food & Beverages (139), followed by Chemical Products (83), Machinery & Equipment n.e.c. (82), Textiles (68), Rubber & Plastic (67) and Metal Products (66).
- **`C2`** [Table A3] (Tables: table_3): Among single-plant firms (750 firms, 2,117 observations), High Income Exports (HI) increase log average wages by 0.253-0.276 (p<0.01) and the share of non-production workers by 0.089-0.090 (p<0.05/0.01).
  > Table A3 reproduces columns (3)-(5) in Table 5 (Log average wage) and Table 7 (Share of non-production workers) restricting the sample to firms with only one plant.
- **`C3`** [Table A4] (Tables: table_4): Reduced-form regressions confirm positive effects of the 1998 Brazil export-share instruments on both log average wages and the share of non-production workers across the full sample (901 firms, 2,544 obs).
  > Table A4 shows results from regressions of the dependent variables (Log average wage and Share of non-production workers) on the instruments (Share of Brazil in exports in 1998 interacted with year effects, and Weighted average exchange rate).

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_6dd0d786ce16` | `sample_drift` | `HIGH` | table:table_20 | max_N=2544 | min_analysis_N=543 (-2001, -78.7%) | Unexplained sample size drop from 2544 (table:table_6) to 543 (table:table_20): drop of 2001 observations (78.7%) with no nearby exclusion/attrition explanation. (`Observations [High Income] = 2544 (table:table_6) -> Observations [] = 543 (table:table_20)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
