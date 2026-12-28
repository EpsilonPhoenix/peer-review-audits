# Audit Report: Uncertainty of risk estimates from clinical prediction models: rationale, challenges, and approaches

## Executive Summary

- **Paper ID:** `10_1136_bmj_2024_080749_414121b9cb`
- **Status:** `completed`
- **Authors:** Richard D Riley, Gary S. Collins, Laura Kirton, Kym I E Snell, Joie Ensor, Rebecca Whittle, Paula Dhiman, Maarten van Smeden, Xiaoxuan Liu, Joseph Edward Alderman, Krishnarajah Nirantharakumar, Jay Manson-Whitton, Andrew J Westwood, Jean‐Baptiste Cazier, Karel G.M. Moons, Glen Philip Martin, Matthew Sperrin, Alastair Keith Denniston, Frank E. Harrell, Lucinda Archer
- **Year:** 2025
- **Venue:** BMJ
- **Discipline:** Physical Sciences
- **DOI:** `10.1136/bmj-2024-080749`
- **PMCID:** `PMC12128882`
- **Paper Type:** `methodological`
- **Identification Strategy:** Methodological guidance and illustrative examples (frequentist bootstrap, Bayesian posterior, calibration curve CIs) rather than causal identification.
- **Generated At:** 2026-12-28 22:08:57 UTC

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

- **`C1`** [sec:sec1 (Introduction)]: A review of 606 Covid-19 prognostic models identified that 545 (89.9%) were at high risk of bias.
  > For example, a review of 606 Covid-19 prognostic models identified that 545 were at high risk of bias,11 such that their reported predictive accuracy is likely optimistic, and estimated outcome risks poorly calibrated with observed outcome risks.
- **`C2`** [sec:sec1 (Introduction, Fig 1)]: In the illustrative CRASH model application to a hypothetical 54-year-old, the point estimate of six-month unfavourable outcome risk is 0.59 (59%) with a 95% uncertainty interval of 0.477 to 0.693.
  > For example, based on the CRASH model application in figure 1, a 95% uncertainty interval for this individual’s risk of an unfavourable six month outcome is 0.477 to 0.693 (presented as 47.7% to 69.3%).
- **`C3`** [sec:sec4 (Fig 3)]: Accounting for model parameter uncertainty via bootstrapping changes a prostate cancer biopsy illustration's point risk estimate from 0.051 (above the 0.05 threshold) to a mean of 0.047 (median 0.043, below the threshold) with mean utility difference -0.11.
  > Applying the fitted model (a logistic regression) equation ignoring uncertainty in the model parameters, the individual’s point estimate of risk is 0.051 and so, as this value is above their threshold, the decision would be to biopsy. However, use of the actual uncertainty distribution for the individual’s risk, which is shown in figure 3A, is more accurate; this distribution has a mean (median) value of 0.047 (0.043), which suggests not to biopsy because this value is below their threshold.
- **`C4`** [sec:sec7 (Fig 4)]: In the GUSTO-1 illustration (Model A: N=40,830, 2,851 deaths vs Model B: N=500, 35 deaths; 10,000 bootstrap models), Model B exhibits substantially wider uncertainty intervals (e.g., point estimate 0.24 with 95% CI about 0.08 to 0.58).
  > For example, one individual had a point estimate of 0.24 from Model B, but a 95% uncertainty interval of about 0.08 to 0.58, ranging from quite low to very high risk.
- **`C5`** [sec:sec8 (Fig 5)]: In the external validation breast cancer recurrence illustration, individuals with estimated risk 0.8 have a 95% calibration curve CI of 0.78 to 1.00, whereas those with estimated risk 0.2 have a 95% CI of about 0.25 to 0.45.
  > For example, figure 5 shows that the group of individuals with an estimated risk of 0.8 (x axis) have a 95% uncertainty interval around the curve (y axis) of between 0.78 and 1.00.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_c4903f5ca1fa` | `sample_drift` | `HIGH` | sec:sec5 | max_N=830 | min_analysis_N=100 (-730, -88.0%) | Unexplained sample size drop from 830 (sec:sec7) to 100 (sec:sec5): drop of 730 observations (88.0%) with no nearby exclusion/attrition explanation. (`830 participants (sec:sec7) -> 100 individuals (sec:sec5)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
