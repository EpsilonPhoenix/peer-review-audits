# Audit Report: Sample size for binary logistic prediction models: Beyond events per variable criteria

## Executive Summary

- **Paper ID:** `10_1177_0962280218784726_7f4465bc7d`
- **Status:** `completed`
- **Authors:** Maarten van Smeden, Karel G.M. Moons, Joris A. H. de Groot, Gary S. Collins, Douglas G. Altman, Marinus J.C. Eijkemans, Johannes B. Reitsma
- **Year:** 2018
- **Venue:** Statistical Methods in Medical Research
- **Discipline:** Physical Sciences
- **DOI:** `10.1177/0962280218784726`
- **PMCID:** `PMC6710621`
- **Paper Type:** `methodological`
- **Identification Strategy:** Full-factorial Monte Carlo simulation study (4,032 scenarios × 5,000 runs = 20,160,000 datasets) summarized with Gaussian Ridge linear metamodels
- **Generated At:** 2026-12-28 21:51:23 UTC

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

- **`C1`** [Section 4.3, Tables 4-6] (Tables: table4_0962280218784726, table5_0962280218784726, table6_0962280218784726): EPV alone explains only 28.5%-43.2% of variance in ln(MSPE) and ln(MAPE) and <1.0% in ln(Brier), whereas the simplified three-parameter metamodel (N, events fraction, P) explains 93.5%-99.2% of variance in ln(MSPE)/ln(MAPE) and >92.0% in ln(Brier).
  > Using only EPV as covariate in the metamodel yielded
R2 between 28.5% and 43.2% for the ln(MSPE) and
ln(MAPE) outcomes.
- **`C2`** [Section 3.2, Tables 1-3] (Tables: table1_0962280218784726, table2_0962280218784726, table3_0962280218784726): The full-factorial simulation evaluates 4,032 unique scenarios across 5,000 replicates each (20,160,000 development datasets total) comparing 9 binary logistic regression modeling strategies (ML, Firth, HS, Lasso, Ridge, MLp, MLAIC, Firthp, FirthAIC).
  > In total, 4032 unique simulation scenarios were investigated. For each of these
scenarios, 5000 simulation runs were executed using the following steps:
- **`C3`** [Section 4.3, Tables 7-8] (Tables: table7_0962280218784726, table8_0962280218784726): For discrimination loss (ΔAUC) and calibration slope (CS), the 8-covariate metamodel achieves R^2 between 49.6% and 84.8%, the 3-covariate simplified model achieves 19.0%-70.0%, and EPV-only achieves 18.0%-63.3%.
  > Similarly, for the
simplified metamodel with three covariates, R2 was
between 70.0% and 19.0%. R2 dropped even further for
metamodels with EPV as the only predictor, R2 was
between 63.3% and 18.0%.
- **`C4`** [Section 5.3] (Tables: table4_0962280218784726, table5_0962280218784726): In the worked sample-size example with N=400, P=8 candidate predictors, and events fraction 1/4, the metamodels predict out-of-sample rMSPE of 0.065 (ML) and 0.053 (Ridge), and MAPE of 0.045 (ML) and 0.038 (Ridge), while stating EPV = 20.
  > For
instance, at a sample size of N = 400, with
P = 8 candidate predictors and an expected event fraction of
1/4, the predicted out-of-sample rMPSE is 0.065 when ML model (without variable
selection) is applied and 0.053 for Ridge regression; MAPE is 0.045 for the ML
model and 0.038 for the Ridge regression.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_fa1689438cc1` | `sample_drift` | `HIGH` | sec:sec25_0962280218784726 | max_N=400 | min_analysis_N=10 (-390, -97.5%) | Unexplained sample size drop from 400 (sec:sec26_0962280218784726) to 10 (sec:sec25_0962280218784726): drop of 390 observations (97.5%) with no nearby exclusion/attrition explanation. (`N = 400 (sec:sec26_0962280218784726) -> N=10 (sec:sec25_0962280218784726)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Section 5.3 worked example states EPV = 20 when N=400, P=8, event fraction=1/4 yields EPV = 12.5 (`tkt_18c3989bcfd6`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Section 5.3 (New sample size criteria), the authors present a worked example with N = 400, P = 8 candidate predictors, and an expected event fraction of 1/4, and verify metamodel predictions of rMSPE = 0.065 (ML) and 0.053 (Ridge), MAPE = 0.045 (ML) and 0.038 (Ridge). Those four predictions accurately match Tables 4-5. However, the sentence concludes 'even though for this example EPV = 20'. Using the paper's own formula N = (EPV × P) / Pr(Y=1) from Section 3.2, N = 400 with P = 8 and Pr(Y=1) = 1/4 yields 100 events and EPV = 100 / 8 = 12.5 (reaching EPV = 20 would require N = 640).

**Evidence Anchors:**
- **Location:** Section 5.3 (New sample size criteria) (`text`, file `parsed/paper.md`)
> For
> instance, at a sample size of N = 400, with
> P = 8 candidate predictors and an expected event fraction of
> 1/4, the predicted out-of-sample rMPSE is 0.065 when ML model (without variable
> selection) is applied and 0.053 for Ridge regression; MAPE is 0.045 for the ML
> model and 0.038 for the Ridge regression.
- **Location:** Section 5.3 (New sample size criteria) (`text`, file `parsed/paper.md`)
> N = 400 may not be sufficient for accurate estimation of
> probability for high risk treatment decisions, even though for this example
> EPV = 20).

**Math / Logic Trace:**

By the paper's definition in Section 3.2, EPV = (N × Pr(Y=1)) / P. Substituting N=400, Pr(Y=1)=1/4, and P=8 gives expected events = 400 × 0.25 = 100 and EPV = 100 / 8 = 12.5 (not 20). To obtain EPV = 20 with P=8 and event fraction 1/4 requires N = (20 × 8) / 0.25 = 640. The metamodel predictions (rMSPE ML=0.0644, Ridge=0.0530; MAPE ML=0.0456, Ridge=0.0382) were indeed evaluated at N=400 (EPV=12.5), so the error is localized to the stated EPV value.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 5.3 (New sample size criteria), the authors present a worked example with N = 400, P = 8 candidate predictors, and an expected event fraction of 1/4, and verify metamodel predictions of rMSPE = 0.065 (ML) and 0.053 (Ridge), MAPE = 0.045 (ML) and 0.038 (Ridge). Those four predictions accurately match Tables 4-5. However, the sentence concludes 'even though for this example EPV = 20'. Using the paper's own formula N = (EPV × P) / Pr(Y=1) from Section 3.2, N = 400 with P = 8 and Pr(Y=1) = 1/4 yields 100 events and EPV = 100 / 8 = 12.5 (reaching EPV = 20 would require N = 640).
  - **Anchor (Section 5.3 (New sample size criteria), `text`, `parsed/paper.md`):**
    > For
    > instance, at a sample size of N = 400, with
    > P = 8 candidate predictors and an expected event fraction of
    > 1/4, the predicted out-of-sample rMPSE is 0.065 when ML model (without variable
    > selection) is applied and 0.053 for Ridge regression; MAPE is 0.045 for the ML
    > model and 0.038 for the Ridge regression.
  - **Anchor (Section 5.3 (New sample size criteria), `text`, `parsed/paper.md`):**
    > N = 400 may not be sufficient for accurate estimation of
    > probability for high risk treatment decisions, even though for this example
    > EPV = 20).
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. For N=400, P=8, and event fraction 1/4, expected events = 100 and EPV = 100/8 = 12.5, not 20. The four predicted metamodel metrics (rMSPE 0.065/0.053, MAPE 0.045/0.038) match Tables 4-5 evaluated at N=400 (EPV=12.5), confirming that EPV=20 is a localized arithmetic error in the illustrative example. It does not affect the paper's main simulation findings or metamodels.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
