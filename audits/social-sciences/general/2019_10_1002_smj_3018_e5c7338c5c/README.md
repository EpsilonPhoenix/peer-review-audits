# Audit Report: Corporate governance and the rise of integrating corporate social responsibility criteria in executive compensation: Effectiveness and implications for firm outcomes

## Executive Summary

- **Paper ID:** `10_1002_smj_3018_e5c7338c5c`
- **Status:** `completed`
- **Authors:** Caroline Flammer, Bryan Hong, Dylan B. Minor
- **Year:** 2019
- **Venue:** Strategic Management Journal
- **Discipline:** Social Sciences
- **DOI:** `10.1002/smj.3018`
- **Paper Type:** `quasi_experimental`
- **Identification Strategy:** Two-way fixed effects OLS regressions (firm and year fixed effects, 1-year lagged RHS variables, SE clustered at 2-digit SIC industry level) supplemented with 2SLS regressions using enactment of state-level constituency statutes (Texas 2006, Nebraska 2007) as an instrumental variable.
- **Generated At:** 2026-12-28 22:09:53 UTC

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

- **`C1`** [sec:csr_contracting_and_firm_level_outcomes; Table 4 col (1); Table 5 col (1)] (Tables: table_4, table_5): Adoption of CSR contracting increases organizational long-term orientation (LT-index) by 1.2 percentage points in both OLS and 2SLS specifications.
  > Following the adoption of CSR contracting, the LT-index increases by 1.2 percentage points (t = 3.01).
- **`C2`** [sec:csr_contracting_and_firm_level_outcomes; Table 4 col (2); Table 5 col (2)] (Tables: table_1, table_4, table_5): Adoption of CSR contracting increases firm value (Tobin's Q) by 0.062 (3.1% relative to mean 1.984) in both OLS and 2SLS specifications.
  > Following the adoption of CSR contracting, Tobin’s Q increases by 0.062 (t = 2.00). Since the average Tobin’s Q is 1.984 (see Table 1), this corresponds to an increase in firm value by 3.1%.
- **`C3`** [sec:csr_contracting_and_firm_level_outcomes; Table 4 cols (3)-(5); Table 5 cols (3)-(5)] (Tables: table_1, table_4, table_5): Adoption of CSR contracting increases overall CSR performance (KLD-index) by 0.208 points (5.2%), primarily driven by less salient stakeholders (environment and communities) rather than more salient stakeholders (employees and customers).
  > As is shown, the KLD-index increases by 0.2 index points (t = 1.91)—since the average KLD-index is 3.84, this implies that CSR performance increases by 5.2%.
- **`C4`** [sec:csr_contracting_and_firm_level_outcomes; Table 4 cols (6)-(9); Table 5 cols (6)-(9)] (Tables: table_4, table_5): Adoption of CSR contracting reduces toxic emissions (log(1+TRI)) by 8.7% and increases the green patents ratio by 2.8 percentage points (driven by pollution & recycling patents).
  > As can be seen, we find that emissions decrease by 8.7% (t = 3.63) following the adoption of CSR contracting.
- **`C5`** [sec:csr_contracting_and_firm_level_outcomes; sec:symbol_versus_substance; Table 6; Table 7; Appendix Table A1] (Tables: table_6, table_7): Enactment of state-level constituency statutes increases CSR contracting by 14.4% in the first stage (F=47.0), and effects are stronger when CSR compensation is specific rather than vague and when the share of CSR compensation is larger.
  > On average, firms incorporated in the treated states are 14.4% more likely to adopt CSR criteria in executive compensation following the enactment of constituency statutes. The F-statistic of the instrument is 47.0

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_0eeaa600e210` | `sample_drift` | `HIGH` | sec:results_2 | max_N=4533 | min_analysis_N=59 (-4474, -98.7%) | Unexplained sample size drop from 4533 (sec:6_tobin_s_q) to 59 (sec:results_2): drop of 4474 observations (98.7%) with no nearby exclusion/attrition explanation. (`N = 4,533 (sec:6_tobin_s_q) -> 59 Observations (sec:results_2)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [HIGH] 2SLS estimates mirror OLS across all 27 regressions despite only two treated states, with invalid manual plug-in procedure and under-identified interaction model (`tkt_907a7afd4130`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The paper claims causal identification via two-stage least squares (2SLS) using state-level enactment of constituency statutes, which only switched in Texas (2006) and Nebraska (2007) during 2004-2013. Yet across all 9 outcomes in Table 4 (OLS) vs Table 5 (2SLS), 6 of 9 main coefficients are identical to 3 decimal places (r = 0.9999, max diff = 0.003), all 9 R-squared values are identical to 2 decimal places, and median SE inflation is only 1.12x (while several control SEs drop sharply, e.g., ROA SE in Tobin's Q falls from 1.375 to 0.609). The text explicitly describes a manual two-step plug-in regression rather than joint 2SLS, and Table 6b instruments two endogenous regressors (CSR contracting and CSR contracting x Specific) with only one reported instrument and no second first stage.

**Evidence Anchors:**
- **Location:** sec:two_stage_least_squares_2sls_regressions (`text`, file `parsed/paper.md`)
> Two of them adopted a constituency statute during the sample period—Texas in 2006 and Nebraska in 2007.
- **Location:** sec:csr_contractingit_ai_at_b_constituency_statuteit (`text`, file `parsed/paper.md`)
> In the second-stage regression, we then re-estimate equation (1) using CSR contracting (instrumented) instead of CSR contracting:
- **Location:** Table 4 (p. 39) (`table`, file `parsed/tables/table_4.json`)
> CSR contracting | 0.012 | 0.062 | 0.208 | 0.130 0.079 | -0.087 | 0.028 | 0.018 | 0.010
- **Location:** Table 5 (p. 40) (`table`, file `parsed/tables/table_5.json`)
> CSR contracting (instr.) | 0.012 | 0.062 | 0.211 | 0.129 0.082 | -0.087 | 0.028 | 0.018 | 0.010

**Math / Logic Trace:**

In Table 4 vs Table 5 (pp. 39-40), the 9 main OLS and 2SLS coefficients correlate at r=0.999893 with max |diff|=0.0030 and 6/9 exact matches at 3 decimal places. All 9 R-squared values match exactly to 2 decimal places in Table 4 vs Table 5 (0.53, 0.87, 0.84, 0.79, 0.79, 0.93, 0.84, 0.81, 0.60), Table 6a vs 6b, and Table 7a vs 7b (0.55, 0.87, 0.84, 0.79, 0.79, 0.93, 0.85, 0.82, 0.56). SE_2SLS / SE_OLS ranges only 1.07x to 1.75x (median 1.12x), whereas control SEs drop substantially (ROA SE in col 2: 1.375 -> 0.609, ratio 0.44x; Size SE in col 7: 0.032 -> 0.016, ratio 0.50x). Under a single binary instrument affecting only TX (2006) and NE (2007), standard joint 2SLS identifies a LATE from those two states only and does not replicate OLS point estimates and R-squared across 27 separate regressions with minimal SE inflation. Furthermore, plugging in predicted values from equation (2) into equation (1) yields invalid second-stage standard errors, and Table 6b reports two endogenous regressors (CSR contracting and CSR contracting x Specific) with no second instrument defined.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
/home/epsilon/Desktop/auto-peer-review/.venv/bin/python verify_2sls_vs_ols.py
```
- **Observed Summary:** T4 vs T5 coef corr: 0.999893; max abs diff: 0.0030; 6/9 exact matches; 9/9 R2 exact matches; median SE ratio 1.12; ROA SE ratio 0.44; Size SE ratio 0.50.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The paper claims causal identification via two-stage least squares (2SLS) using state-level enactment of constituency statutes, which only switched in Texas (2006) and Nebraska (2007) during 2004-2013. Yet across all 9 outcomes in Table 4 (OLS) vs Table 5 (2SLS), 6 of 9 main coefficients are identical to 3 decimal places (r = 0.9999, max diff = 0.003), all 9 R-squared values are identical to 2 decimal places, and median SE inflation is only 1.12x (while several control SEs drop sharply, e.g., ROA SE in Tobin's Q falls from 1.375 to 0.609). The text explicitly describes a manual two-step plug-in regression rather than joint 2SLS, and Table 6b instruments two endogenous regressors (CSR contracting and CSR contracting x Specific) with only one reported instrument and no second first stage.
  - **Anchor (sec:two_stage_least_squares_2sls_regressions, `text`, `parsed/paper.md`):**
    > Two of them adopted a constituency statute during the sample period—Texas in 2006 and Nebraska in 2007.
  - **Anchor (sec:csr_contractingit_ai_at_b_constituency_statuteit, `text`, `parsed/paper.md`):**
    > In the second-stage regression, we then re-estimate equation (1) using CSR contracting (instrumented) instead of CSR contracting:
  - **Anchor (Table 4 (p. 39), `table`, `parsed/tables/table_4.json`):**
    > CSR contracting | 0.012 | 0.062 | 0.208 | 0.130 0.079 | -0.087 | 0.028 | 0.018 | 0.010
  - **Anchor (Table 5 (p. 40), `table`, `parsed/tables/table_5.json`):**
    > CSR contracting (instr.) | 0.012 | 0.062 | 0.211 | 0.129 0.082 | -0.087 | 0.028 | 0.018 | 0.010
  - **Verification Command (`analysis`):** `/home/epsilon/Desktop/auto-peer-review/.venv/bin/python verify_2sls_vs_ols.py` (exit `0` — T4 vs T5 coef corr: 0.999893; max abs diff: 0.0030; 6/9 exact matches; 9/9 R2 exact matches; median SE ratio 1.12; ROA SE ratio 0.44; Size SE ratio 0.50.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against the full paper text, footnotes, Tables 4-7, and Appendix Table A1. No footnote, appendix, or discussion explains why all 27 R-squared values match OLS to 2 decimal places across Tables 4-5, 6a-6b, and 7a-7b, why 6/9 Table 4 vs 5 main coefficients match identically to 3 decimal places (r=0.9999, max diff 0.003) despite identification relying solely on two states (TX 2006, NE 2007), or why control SEs drop sharply in 2SLS (e.g., ROA SE in Tobin's Q drops from 1.375 to 0.609). The text explicitly specifies a manual two-step plug-in procedure rather than joint 2SLS, and Table 6b includes two endogenous regressors (CSR contracting and CSR contracting x Specific) with only a single instrument defined and no second first stage. This is a genuine major identification/implementation flaw affecting the paper's causal 2SLS claims (while the underlying OLS associations remain internally consistent).
  - **Anchor (sec:two_stage_least_squares_2sls_regressions, `text`, `parsed/paper.md`):**
    > Two of them adopted a constituency statute during the sample period—Texas in 2006 and Nebraska in 2007.
  - **Anchor (sec:csr_contracting_and_firm_level_outcomes, `text`, `parsed/paper.md`):**
    > The first-stage regression is provided in Appendix Table A1.
  - **Verification Command (`analysis`):** `/home/epsilon/Desktop/auto-peer-review/.venv/bin/python verify_2sls_vs_ols.py` (exit `0` — T4 vs T5 coef corr: 0.999893; max abs diff: 0.0030; 6/9 exact matches; 9/9 R2 exact matches; median SE ratio 1.12; ROA SE ratio 0.44; Size SE ratio 0.50.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
