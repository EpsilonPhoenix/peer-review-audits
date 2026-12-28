# Audit Report: Unions and Inequality over the Twentieth Century: New Evidence from Survey Data

## Executive Summary

- **Paper ID:** `10_1093_qje_qjab012_2a0a6e6450`
- **Status:** `completed`
- **Authors:** Henry S. Farber, Daniel Herbst, Ilyana Kuziemko, Suresh Naidu
- **Year:** 2021
- **Venue:** The Quarterly Journal of Economics
- **Discipline:** Social Sciences
- **DOI:** `10.1093/qje/qjab012`
- **Paper Type:** `quasi_experimental`
- **Identification Strategy:** Historical microdata (Gallup and CPS, N ≈ 980,000) combined with distributional decompositions, time-series and state-year regressions, and an instrumental-variables strategy based on the 1935 Wagner Act legalization of unions and the WWII War Labor Board.
- **Generated At:** 2026-12-28 22:16:30 UTC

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
| Deterministic Forensics Flags | 2 |
| Flags by Severity | high: 1, medium: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract]: Using newly compiled survey microdata primarily from Gallup (N ≈ 980,000) dating back to 1936, the household union premium remains relatively steady between 10 and 20 log points despite large shifts in union density and composition.
  > the household union premium holds relatively steady between ten and twenty log points.
- **`C2`** [Abstract] (Tables: table_20, table_21): Unions reduce income inequality and explain a significant share of the fall in inequality between the mid-1930s and late 1940s, supported by decompositions, time-series, state-year, and IV regressions.
  > we find consistent evidence that unions reduce inequality, explaining a significant share of the dramatic fall in inequality between the mid-1930s and late 1940s.
- **`C3`** [Appendix Table F.1 (page 117)] (Tables: table_20): In Appendix Table F.1 (N = 57 yearly observations), union density is negatively and significantly associated with the yearly union impact on the Gini coefficient across specifications (e.g., -0.0481 with SE 0.0145 in column 4, and -0.0716 with SE 0.0125 in column 7).
  > Appendix Table F.1: Yearly Union Impact and Union Density
- **`C4`** [Appendix balance table (table_24, page 152)] (Tables: table_24): State-level balance regressions of the pooled Wagner and war shocks IV on 1920 state covariates (N = 47 states) show manufacturing share strongly predicts the IV without region/division fixed effects, weakening under division FE.
  > Outcome: Pooled Wagner and war shocks IV

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_694c2f63cde5` | `sample_drift` | `HIGH` | table:table_24 | max_N=1960 | min_analysis_N=47 (-1913, -97.6%) | Unexplained sample size drop from 1960 (sec:methods_10) to 47 (table:table_24): drop of 1913 observations (97.6%) with no nearby exclusion/attrition explanation. (`1960 Observations (sec:methods_10) -> Observations [] = 47 (table:table_24)`) |
| `flg_1c963e9a2d32` | `p_density` | `MEDIUM` | document | near_05=10/20 (50.0%) | caliper_binom_p=0.003038 | Disproportionate clustering of borderline p-values near 0.05: 10 of 20 p-values in [0.001, 0.050] fall in [0.040, 0.050] (50.0% vs 20.4% uniform). (`p in [0.040,0.050]: 10/20; \|z\| in [1.96,2.05]: 0/10`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Appendix Table F.1 star symbols follow 0.05/0.01/0.001 thresholds instead of the stated 0.1/0.05/0.01 legend (`tkt_ce7a9f3f3778`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `statcheck_decision_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Appendix Table F.1 (N = 57 yearly OLS regressions of union impact on the Gini coefficient), the table note states the significance legend as * p < 0.1, ** p < 0.05, *** p < 0.01 (rendered as '=' in the PDF). However, two of the eleven reported coefficients contradict that legend while all eleven match Stata's default * p < 0.05, ** p < 0.01, *** p < 0.001 convention: in column (4), Union Density (-0.0481, SE = 0.0145, t = -3.32, df = 52, p = 0.00166) displays '**' rather than '***'; in column (7), College Share (0.0254, SE = 0.0144, t = 1.76, df = 51, p = 0.08374) displays no star rather than '*'. This is a localized legend/display mismatch that does not alter the paper's substantive findings.

**Evidence Anchors:**
- **Location:** Appendix Table F.1 note (page 117) (`footnote`)
> Robust standard errors are shown in parentheses. ∗p = 0.1,∗∗p = 0.05,∗∗∗p = 0.01.
- **Location:** Appendix Table F.1, Column (4), Union Density (`table`)
> -0.0481∗∗
- **Location:** Appendix Table F.1, Column (7), College Share (`table`)
> 0.0254

**Math / Logic Trace:**

For N = 57 yearly OLS regressions: (1) Column (4) has k = 5 regressors (constant, Union Density, College Share, linear and quadratic time trends), giving df = 52. t = -0.0481 / 0.0145 = -3.3172, two-sided p = 0.00166 < 0.01 (*** under stated legend; ** under 0.05/0.01/0.001). (2) Column (7) has k = 6 regressors (adds CF Gini), giving df = 51. t = 0.0254 / 0.0144 = 1.7639, two-sided p = 0.08374 < 0.10 (* under stated legend; unstarred under 0.05/0.01/0.001). All 11/11 entries in Appendix Table F.1 match 0.05/0.01/0.001 exactly.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Appendix Table F.1 (N = 57 yearly OLS regressions of union impact on the Gini coefficient), the table note states the significance legend as * p < 0.1, ** p < 0.05, *** p < 0.01 (rendered as '=' in the PDF). However, two of the eleven reported coefficients contradict that legend while all eleven match Stata's default * p < 0.05, ** p < 0.01, *** p < 0.001 convention: in column (4), Union Density (-0.0481, SE = 0.0145, t = -3.32, df = 52, p = 0.00166) displays '**' rather than '***'; in column (7), College Share (0.0254, SE = 0.0144, t = 1.76, df = 51, p = 0.08374) displays no star rather than '*'. This is a localized legend/display mismatch that does not alter the paper's substantive findings.
  - **Anchor (Appendix Table F.1 note (page 117), `footnote`):**
    > Robust standard errors are shown in parentheses. ∗p = 0.1,∗∗p = 0.05,∗∗∗p = 0.01.
  - **Anchor (Appendix Table F.1, Column (4), Union Density, `table`):**
    > -0.0481∗∗
  - **Anchor (Appendix Table F.1, Column (7), College Share, `table`):**
    > 0.0254
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Appendix Table F.1 (page 117) and its table note. All 11 reported estimates match Stata's default * p<0.05, ** p<0.01, *** p<0.001 thresholds exactly, whereas the table note states * p<0.1, ** p<0.05, *** p<0.01. Under the stated legend, Column (4) Union Density (-0.0481, SE=0.0145, t=-3.32, df=52, p=0.00166) should have '***' rather than '**' and Column (7) College Share (0.0254, SE=0.0144, t=1.76, df=51, p=0.08374) should have '*' rather than no star. Severity is minor because it reflects a legend typo rather than a substantive empirical error.
  - **Anchor (Appendix Table F.1 note (page 117), `footnote`):**
    > Robust standard errors are shown in parentheses. ∗p = 0.1,∗∗p = 0.05,∗∗∗p = 0.01.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
