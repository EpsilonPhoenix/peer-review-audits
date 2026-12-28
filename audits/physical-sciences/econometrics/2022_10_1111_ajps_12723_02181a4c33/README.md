# Audit Report: A Practical Guide to Counterfactual Estimators for Causal Inference with Time‐Series Cross‐Sectional Data

## Executive Summary

- **Paper ID:** `10_1111_ajps_12723_02181a4c33`
- **Status:** `completed`
- **Authors:** Licheng Liu, Ye Wang, Yiqing Xu
- **Year:** 2022
- **Venue:** American Journal of Political Science
- **Discipline:** Physical Sciences
- **DOI:** `10.1111/ajps.12723`
- **arXiv ID:** `2107.00856`
- **Paper Type:** `methodological`
- **Identification Strategy:** Methodological framework proposing counterfactual imputation estimators (FEct, IFEct, MC) for time-series cross-sectional (TSCS) data, accompanied by diagnostic tests (placebo, pre-trend F/TOST, carryover), Monte Carlo simulations, and two empirical replications (including Hainmueller & Hangartner 2015).
- **Generated At:** 2026-12-28 21:55:17 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 4 total (3 passed, 1 failed)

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

- **`C1`** [Abstract, Table 2 (Comparison of Methods)] (Tables: table_2): The fixed effects counterfactual estimator (FEct), interactive fixed effects counterfactual estimator (IFEct), and matrix completion (MC) estimator avoid negative weighting under heterogeneous treatment effects by imputing counterfactual outcomes using untreated observations only.
- **`C2`** [Table 1 (Diagnostic Tests Summary), Appendix D.3] (Tables: table_1): Diagnostic equivalence tests (TOST) use an equivalence threshold of 0.36 * sigma_hat_eps (or eff) to support no pre-trend and no carryover assumptions, avoiding the power limitations of conventional F/t tests.
  > when the sample size is small, the F test has a power issue while TOST does not
- **`C3`** [Appendix B, Table A1 (Treatment Status)] (Tables: table_3): In the 3-unit, 4-period illustrative example (Table A1), the TWFE estimator weights the 4 treated cells as (1/2, 3/10, 3/10, -1/10), assigning negative weight to cell (3,4), whereas FEct assigns equal positive weights of 1/4 to all four treated cells.
  > We have 4 treated observations, (2, 4), (3, 2), (3, 3), and (3, 4), and 12 untreated ones.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_d9ef5564b2e7` | `sample_drift` | `HIGH` | sec:methods_5 | max_N=100 | min_analysis_N=30 (-70, -70.0%) | Unexplained sample size drop from 100 (sec:methods_5) to 30 (sec:methods_5): drop of 70 observations (70.0%) with no nearby exclusion/attrition explanation. (`N = 100 (sec:methods_5) -> N = 30 (sec:methods_5)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Table A1 prints grand mean treatment as 5/6 instead of 1/3 and text states 12 untreated observations instead of 8 (`tkt_0f43b51691a8`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Table A1 presents a 3-unit by 4-period binary treatment matrix (12 total observations: 4 treated, 8 untreated). The bottom-right grand mean cell prints 5/6 (0.8333), whereas the true grand mean is 4/12 = 1/3 (0.3333)—both the average of row means (0, 1/4, 3/4) and the average of column means (0, 1/3, 1/3, 2/3) equal 1/3. Immediately below the table, the text writes 'We have 4 treated observations, (2, 4), (3, 2), (3, 3), and (3, 4), and 12 untreated ones.' (4 + 12 = 16 > 12). However, the TWFE weights derived in the next sentence (1/2, 3/10, 3/10, -1/10) are exact when computed with the true grand mean 1/3, so this is a localized minor reporting error that does not affect the paper's methodological results.

**Evidence Anchors:**
- **Location:** Appendix B, below Table A1 (`appendix`)
> We have 4 treated observations, (2, 4), (3, 2), (3, 3), and (3, 4), and 12 untreated ones.
- **Location:** Appendix B, Table A1 (`table`)
> Table A1. Treatment Status

**Math / Logic Trace:**

For D = [[0,0,0,0],[0,0,0,1],[0,1,1,1]]: N=3, T=4, total cells = 12. Treated = sum(D) = 4; untreated = 12 - 4 = 8 (not 12). Row means = [0, 0.25, 0.75] (mean = 1/3). Column means = [0, 1/3, 1/3, 2/3] (mean = 1/3). Grand mean = 4/12 = 1/3 (0.3333), whereas Table A1 prints 5/6 (0.8333, diff = +0.50). Computing eps_it = D_it - D_i. - D_.t + 1/3 on the 4 treated cells yields [5/12, 3/12, 3/12, -1/12], summing to 10/12; normalizing yields weights [0.5, 0.3, 0.3, -0.1], matching the paper exactly.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_table_a1.py
```
- **Observed Summary:** 3x4 matrix: 4 treated, 8 untreated (text says 12); true grand mean 1/3 (Table A1 prints 5/6); TWFE weights match true 1/3.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Table A1 presents a 3-unit by 4-period binary treatment matrix (12 total observations: 4 treated, 8 untreated). The bottom-right grand mean cell prints 5/6 (0.8333), whereas the true grand mean is 4/12 = 1/3 (0.3333)—both the average of row means (0, 1/4, 3/4) and the average of column means (0, 1/3, 1/3, 2/3) equal 1/3. Immediately below the table, the text writes 'We have 4 treated observations, (2, 4), (3, 2), (3, 3), and (3, 4), and 12 untreated ones.' (4 + 12 = 16 > 12). However, the TWFE weights derived in the next sentence (1/2, 3/10, 3/10, -1/10) are exact when computed with the true grand mean 1/3, so this is a localized minor reporting error that does not affect the paper's methodological results.
  - **Anchor (Appendix B, below Table A1, `appendix`):**
    > We have 4 treated observations, (2, 4), (3, 2), (3, 3), and (3, 4), and 12 untreated ones.
  - **Anchor (Appendix B, Table A1, `table`):**
    > Table A1. Treatment Status
  - **Verification Command (`analysis`):** `python3 verify_table_a1.py` (exit `0` — 3x4 matrix: 4 treated, 8 untreated (text says 12); true grand mean 1/3 (Table A1 prints 5/6); TWFE weights match true 1/3.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Appendix B Table A1 and its accompanying paragraph. The 3x4 binary matrix has 12 total cells (4 treated, 8 untreated) and grand mean 4/12 = 1/3, not 5/6; the text states 12 untreated observations instead of 8. Because the derived TWFE weights (1/2, 3/10, 3/10, -1/10) match the true grand mean 1/3 exactly, this is confirmed as a localized minor reporting error that does not affect the paper's methodological conclusions.
  - **Anchor (Appendix B, below Table A1, `appendix`):**
    > We have 4 treated observations, (2, 4), (3, 2), (3, 3), and (3, 4), and 12 untreated ones.
  - **Verification Command (`analysis`):** `python3 verify_table_a1.py` (exit `0` — Confirmed 3x4 matrix has 8 untreated (text says 12) and grand mean 1/3 (Table A1 prints 5/6); TWFE weights match 1/3.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
