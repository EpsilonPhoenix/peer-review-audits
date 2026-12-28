# Audit Report: Estimating the Peace Dividend: The Impact of Violence on House Prices in Northern Ireland

## Executive Summary

- **Paper ID:** `10_1920_wp_ifs_2009_0918_8677ea7f29`
- **Status:** `completed`
- **Authors:** Tim Besley, Hannes Mueller
- **Year:** 2012
- **Venue:** Working paper series - Institute for Fiscal Studies/Working papers
- **Discipline:** Social Sciences
- **DOI:** `10.1920/wp.ifs.2009.0918`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Two-way fixed effects (11 regions, quarterly time fixed effects) combined with a Markov-switching model constructing the discounted present value of conflict-related killings across Northern Ireland (N = 1,038 region-quarters; N = 921 when controlling for ln(unemployment)).
- **Generated At:** 2026-12-28 22:25:09 UTC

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
| Flags by Severity | medium: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Table 1 (Linear Results), Column (3)] (Tables: Table 1): Linear two-way fixed effects regressions show a statistically significant negative association between conflict-related deaths and log house prices in Northern Ireland (-0.0134, SE = 0.00291, p < 0.01).
  > We begin with a linear model that estimates the average treatment effect of a conflictrelated killing on house prices - showing a negative correlation between house prices and killings.
- **`C2`** [Table 3 (Main Results)] (Tables: Table 3): The present value of killings derived from the region-specific Markov-switching model negatively predicts log house prices (r = 5%: -0.0607, SE = 0.00895, p < 0.01; r = 1%: -0.210, SE = 0.0303, p < 0.01), robust to lags, unemployment controls, and region-specific trends.
  > This model naturally suggests a heterogeneous effect of killings across space and time which we use to generate estimates of the peace dividend.
- **`C3`** [Table 5, Table 7] (Tables: Table 5, Table 7): The estimated impact of conflict on house prices varies substantially across regions, averaging 1.71%-3.10% (95% CI) across the 11 regions (highest in Belfast at 8.02%-14.54%) and showing evidence of spillovers to adjacent regions.
  > We also show that there is some evidence of spillover effects of violence in adjacent regions.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_aff135402b6e` | `sample_drift` | `MEDIUM` | table:table_4 | max_N=1038 | min_analysis_N=921 (-117, -11.3%) | Unexplained sample size drop from 1038 (table:table_3) to 921 (table:table_4): drop of 117 observations (11.3%) with no nearby exclusion/attrition explanation. (`Observations [(1)] = 1038 (table:table_3) -> Observations [(6)] = 921 (table:table_4)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
