# Audit Report: New Evidence on the Finite Sample Properties of Propensity Score Reweighting and Matching Estimators

## Executive Summary

- **Paper ID:** `10_1162_rest_a_00431_d43f5c4b95`
- **Status:** `completed`
- **Authors:** Matías Busso, John DiNardo, Justin McCrary
- **Year:** 2014
- **Venue:** The Review of Economics and Statistics
- **Discipline:** Physical Sciences
- **DOI:** `10.1162/rest_a_00431`
- **Paper Type:** `methodological`
- **Identification Strategy:** Asymptotic efficiency derivations combined with Monte Carlo simulations (10,000 replications, n = 100) across 30 DGPs from Frolich (2004) comparing pair matching, ridge matching, unnormalized reweighting, and normalized (correct) reweighting.
- **Generated At:** 2026-12-28 22:17:33 UTC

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

- **`C1`** [Section IV.A, Table 4] (Tables: Table 4): Correct reweighting (normalized weights with estimated propensity score) and ridge matching have finite-sample variance that is roughly 60% to 80% of pair matching across the 30 DGPs (Var[e] = 0.1, n = 100).
  > First, correct reweighting and ridge matching have a variance that is 60% to 80% of pair matching.
- **`C2`** [Section III, Table 3] (Tables: Table 3): In the baseline DGP (Design 1, Curve 1), normalizing weights and estimating the propensity score eliminates the large excess variance (G_F = 5.83) observed in Frolich's unnormalized true-score reweighting.
  > Table 3. Decomposing Variance of Estimators: Fr
- **`C3`** [Section IV.A, Table 4] (Tables: Table 4): Finite-sample variances of pair matching and correct reweighting match asymptotic variances closely in strict-overlap designs (2, 3, 4) but diverge in weak-overlap designs (1 and 5).
  > Third, the variances of pair matching and reweighting are close to their asymptotic variances in designs 2, 3 and 4, but are different for designs 1 and 5.
- **`C4`** [Section IV.A, Table 4] (Tables: Table 4): Across most of the 30 DGPs, ridge matching exhibits the largest bias among pair matching, ridge matching, and correct reweighting.
  > Fifth, in most DGPs the bias of ridge matching is the largest of the three estimators under consideration.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
