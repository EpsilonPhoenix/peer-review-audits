# Audit Report: Two-way fixed effects and differences-in-differences with heterogeneous treatment effects: a survey

## Executive Summary

- **Paper ID:** `10_1093_ectj_utac017_fb3ae6cc58`
- **Status:** `completed`
- **Authors:** Clément de Chaisemartin, Xavier D’Haultfœuille
- **Year:** 2022
- **Venue:** Econometrics Journal
- **Discipline:** Physical Sciences
- **DOI:** `10.1093/ectj/utac017`
- **arXiv ID:** `2112.04565v6`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Methodological survey of two-way fixed effects (TWFE) and heterogeneity-robust differences-in-differences (DiD) estimators under parallel trends, illustrated with an empirical revisit of Wolfers (2006a) unilateral divorce laws panel data.
- **Generated At:** 2026-12-28 21:49:28 UTC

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
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract, Section 1 (Introduction), Section 3.3]: 26 of the 100 most cited AER papers published from 2015 to 2019 estimate at least one TWFE regression, and only 4 of those 26 have a binary treatment with a staggered design.
  > Of those 100 papers, 26 have estimated at least one TWFE regression to estimate the effect of a treatment on an outcome.
- **`C2`** [Section 2.1]: In Gentzkow et al. (2011), under parallel trends beta_fd (0.0026, s.e. 0.0009) weights 10,077 county-election cells with 5,472 positive and 4,605 negative weights (negative weights summing to -1.43); for beta_fe more than half of weights are negative (summing to -0.53).
  > 5,472 effects are weighted positively while 4,605 are weighted negatively, and where negative weights sum to -1.43.
- **`C3`** [Section 3.1]: In Gentzkow et al. (2011), DID_M = 0.0043 (s.e. = 0.0014), which is ~66% larger than beta_fd = 0.0026.
  > de Chaisemartin and D’Haultfœuille (2020) find that DIDM = 0.0043 (s.e. = 0.0014), meaning that one more newspaper increases turnout by 0.43 percentage point.
- **`C4`** [Section 4 (Application), Table 1] (Tables: table_2): In the revisit of Wolfers (2006a) unilateral divorce laws (1968-1988, 29 treated states, 19 never-treated states), the 0-7 year average effect estimates are fairly similar across estimators and around 0.20 (Wolfers 0.200, Event-study 0.249, BJS 0.198, dC&DH no trends 0.185, dC&DH linear trends 0.219).
  > All estimates are fairly similar to each other and point towards an increase of 20%.
- **`C5`** [Section 4 (Application)]: In the Wolfers (2006a) event-study regression, contamination weights on the instantaneous effect sum to around +0.064 and -0.064, and pre-trend placebos are jointly insignificant (TWFE F-test p=0.863, did_imputation p=0.541, did_multiplegt p=0.427).
  > In total, the positive and negative weights in that second term respectively sum to around 0.064 and −0.064.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
