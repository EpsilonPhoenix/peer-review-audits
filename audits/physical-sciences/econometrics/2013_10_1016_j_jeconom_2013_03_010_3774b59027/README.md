# Audit Report: Estimation and inference for distribution functions and quantile functions in treatment effect models

## Executive Summary

- **Paper ID:** `10_1016_j_jeconom_2013_03_010_3774b59027`
- **Status:** `completed`
- **Authors:** Stephen G. Donald, Yu‐Chin Hsu
- **Year:** 2013
- **Venue:** Journal of Econometrics
- **Discipline:** Physical Sciences
- **DOI:** `10.1016/j.jeconom.2013.03.010`
- **Paper Type:** `methodological`
- **Identification Strategy:** Inverse probability weighting (IPW) estimation of potential-outcome CDFs and quantile functions under unconfoundedness, with multiplier-bootstrap Kolmogorov-Smirnov tests for first- and second-order stochastic dominance (SD1/SD2).
- **Generated At:** 2026-12-28 22:26:54 UTC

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

- **`C1`** [sec:simulations / Table 1] (Tables: table_1): In Monte Carlo simulations (N=200, 1,000 reps), Example 7.1 (null) achieves rejection rates of 5.8% (whole group) and 4.1% (treated), while Example 7.2 (alternative) achieves power of 43.7% and 45.1%.
  > The rejection rates corresponding to Example 7.1 are 5.8% and 4.1% indicating that the procedure has size properties consistent with the theory even in a very small sample.
- **`C2`** [sec:empirical_illustration / Table 2] (Tables: table_2): In the NSW RE74 experimental subset (185 treated, 260 control), tests accept F1 SD1/SD2 F0 (p=1.000) and reject F0 SD1 F1 at 5% (p=0.019–0.021) and F0 SD2 F1 at 1% (p=0.004–0.009) across all three propensity score specifications.
  > Regarding stochastic dominance of the outcome without job training against that under job training, we reject first-order stochastic dominance at the 5% significance level and reject second-order stochastic dominance at the 1% significance level.
- **`C3`** [sec:empirical_illustration / Table 3] (Tables: table_3): In the nonexperimental PSID-1 sample (185 treated vs. 2,490 PSID comparison units), tests for the treated accept F1 SD1/SD2 F0 across all specifications; F0 SD1/SD2 F1 is accepted under Wooldridge and Firpo specs but rejected under Dehejia-Wahba (p=0.068 and p=0.000).
  > However, under Dehejia and Wahba’s (1999) specification, we reject the first order stochastic dominance of the outcome without job training against that under job training at the 10% significance level and reject second order stochastic dominance at the 1% significance level.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_d54969b51154` | `sample_drift` | `HIGH` | sec:empirical_illustration | max_N=400 | min_analysis_N=185 (-215, -53.8%) | Unexplained sample size drop from 400 (sec:simulations) to 185 (sec:empirical_illustration): drop of 215 observations (53.8%) with no nearby exclusion/attrition explanation. (`N = 400 (sec:simulations) -> 185 individuals (sec:empirical_illustration)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
