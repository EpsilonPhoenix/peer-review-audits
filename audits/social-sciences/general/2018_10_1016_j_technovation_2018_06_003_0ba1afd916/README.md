# Audit Report: Collaborative modes with Cultural and Creative Industries and innovation performance: The moderating role of heterogeneous sources of knowledge and absorptive capacity

## Executive Summary

- **Paper ID:** `10_1016_j_technovation_2018_06_003_0ba1afd916`
- **Status:** `completed`
- **Authors:** Gabriele Santoro, Stefano Bresciani, Armando Papa
- **Year:** 2018
- **Venue:** Technovation
- **Discipline:** Social Sciences
- **DOI:** `10.1016/j.technovation.2018.06.003`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Cross-sectional CEO survey (N=187 Italian manufacturing and service firms) analyzed via moderated hierarchical OLS regressions (Models 1-6 in Table 3).
- **Generated At:** 2026-12-28 22:19:07 UTC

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
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [sec:results & Table 3 (Model 1)] (Tables: table_3, table_4): Model 1 (control variables: Age, Size, Competition, Industry; k=4) explains R² = 0.148 (adjusted R² = 0.115) with F = 4.750 (p < .001) in text and F = 4.720*** in Table 3.
  > Model 1 has an R2 of 0.148 (the adjusted R2 is 0.115) and an F-value of 4.750 (P<.001) and presents the effect of the control variables.
- **`C2`** [sec:results & Table 3 (Models 2-6)] (Tables: table_4): Informal collaboration modes (ICM) with CCIs are positively associated with innovation performance across Models 2-6 (b = 0.255** to 0.393**), whereas formal collaboration modes (FCM) are non-significant (b = 0.130 to 0.167).
  > Model 2 has an R2 of 0.164 (the adjusted R2 is 0.131) and an F-value of 5.007 (P<.001) and presents the effect of the independent variables (FCMs and ICMs) on the dependent variable.
- **`C3`** [sec:results & Table 3 (Models 3, 5)] (Tables: table_4): Heterogeneous sources of knowledge (HSK) positively moderate both FCM (Model 3: FCM*HSK = 0.261**, R² = 0.168, Adj R² = 0.135, F = 5.146***) and ICM (Model 5: ICM*HSK = 0.322**, R² = 0.163, Adj R² = 0.130, F = 4.972***).
  > Model 3 has an R2 of 0.168 (the adjusted R2 is 0.135) and an F-value of 5.146 (P<.001) and shows the effect of the interaction term between FCMs and HSKs on the dependent variable.
- **`C4`** [sec:results & Table 3 (Models 4, 6)] (Tables: table_4): Absorptive capacity (AC) does not significantly moderate either FCM (Model 4: FCM*AC = 0.102) or ICM (Model 6: ICM*AC = 0.075).
  > Model 4 has an R2 of 0.164 (the adjusted R2 is 0.131) and an F-value of 5.000 (P<.001) and indicates the effect of the interaction term between FCMs and AC on the dependent variable.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [HIGH] Table 3 OLS fit statistics (R², Adjusted R², F) are mathematically impossible across Models 1–6 (`tkt_c189c8948ac5`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Table 3 (N = 187, confirmed to 5 decimals by Table 2's binary Industry mean 79/187 = 0.4225 and SD = 0.49528), the reported R², Adjusted R², and F-statistics are mutually inconsistent with OLS regression arithmetic across all six models. First, Model 1 lists 4 predictors (Age, Size, Competition, Industry), so R² = 0.148 requires Adjusted R² = 0.129 (not 0.115) and F = 7.904 (not 4.720 in Table 3 or 4.750 in Section 4 Results text). Second, every model—Model 1 (k = 4) and Models 2–6 (k = 8)—shows an identical R² − Adj R² gap of 0.033 and implies k ≈ 7 predictors in both Adjusted R² (imp_k = 6.94 to 7.10) and F (imp_k = 6.60 to 7.06). Third, in Models 3 and 5, dropping the non-significant predictor AC (0.041) and adding a claimed p < 0.01 interaction term produces R² changes of only +0.004 (FCM*HSK = 0.261**, 0.164→0.168) and −0.001 (ICM*HSK = 0.322**, 0.164→0.163), far below the minimum partial R² of 0.0305 required for a single predictor with p < 0.01 at df = 178.

**Evidence Anchors:**
- **Location:** Section 4 (Results) (`text`)
> Model 1 has an R2 of 0.148 (the adjusted R2 is 0.115) and an F-value of 4.750 (P<.001) and presents the effect of the control variables. Model 2 has an R2 of 0.164 (the adjusted R2 is 0.131) and an F-value of 5.007 (P<.001) and presents the effect of the independent variables (FCMs and ICMs) on the dependent variable. Model 3 has an R2 of 0.168 (the adjusted R2 is 0.135) and an F-value of 5.146 (P<.001) and shows the effect of the interaction term between FCMs and HSKs on the dependent variable.
- **Location:** Table 3 (R2 row) (`table`)
> R2 |  |  |  |  |  |  |  | 0.148 |  |  |  |  | 0.164 |  |  |  |  | 0.168 |  |  |  |  | 0.164 |  |  |  |  | 0.163 |  |  |  |  | 0.165
- **Location:** Table 3 (Adjusted R2 row) (`table`)
> Adjusted R2 |  |  |  |  |  |  |  | 0.115 |  |  |  |  | 0.131 |  |  |  |  | 0.135 |  |  |  |  | 0.131 |  |  |  |  | 0.130 |  |  |  |  | 0.132
- **Location:** Table 3 (F-value row) (`table`)
> F-value |  |  |  |  |  |  | 4.720*** |  |  |  |  | 5.007*** |  |  |  |  | 5.146*** |  |  |  |  | 5.000*** |  |  |  |  | 4.972*** |  |  |  |  | 5.008***

**Math / Logic Trace:**

For OLS with N = 187 and k predictors: Adj R² = 1 − (1−R²)(N−1)/(N−k−1) and F = (R²/k)/((1−R²)/(N−k−1)).
1. Model 1 (k = 4, R² = 0.148): expected Adj R² = 0.129 (reported 0.115, imp_k = 6.94); expected F = 7.904 (reported 4.720 in Table 3 and 4.750 in text, imp_k = 6.60). Even at k = 7, F = 4.442 (does not match 4.720 or 4.750).
2. Models 2–6 (k = 8 listed in Table 3): expected Adj R² is 0.125–0.131 (reported 0.130–0.135, all imp_k = 7.06–7.10) and expected F is 4.333–4.493 (reported 4.972–5.146, all imp_k = 7.01–7.06). Thus Models 2–6 match k = 7 exactly (one fewer predictor than tabulated), and Model 1 cannot also have k = 7 on the same sample because Model 2 adds 4 predictors (FCM, ICM, HSK, AC).
3. Nested-style ΔR² check: replacing non-significant AC (0.041) with a single interaction claimed significant at p < 0.01 (|t| ≥ 2.604, df = 178) requires minimum partial R² = t²(1−R²)/(df + t²) ≈ 0.0305, contradicting the reported ΔR² of +0.004 (M2→M3: FCM*HSK = 0.261**) and −0.001 (M2→M5: ICM*HSK = 0.322**).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_table3_ols_fit.py
```
- **Observed Summary:** All six models in Table 3 imply k ≈ 7 predictors (imp_k = 6.60–7.10) despite Model 1 having k = 4 and Models 2–6 having k = 8; Model 1 F differs between text (4.750), table (4.720), and OLS(k=4) (7.904); replacing AC=0.041 with p<0.01 interactions yields ΔR² = +0.004 and −0.001 vs required partial R² ≥ 0.0305.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 3 (N = 187, confirmed to 5 decimals by Table 2's binary Industry mean 79/187 = 0.4225 and SD = 0.49528), the reported R², Adjusted R², and F-statistics are mutually inconsistent with OLS regression arithmetic across all six models. First, Model 1 lists 4 predictors (Age, Size, Competition, Industry), so R² = 0.148 requires Adjusted R² = 0.129 (not 0.115) and F = 7.904 (not 4.720 in Table 3 or 4.750 in Section 4 Results text). Second, every model—Model 1 (k = 4) and Models 2–6 (k = 8)—shows an identical R² − Adj R² gap of 0.033 and implies k ≈ 7 predictors in both Adjusted R² (imp_k = 6.94 to 7.10) and F (imp_k = 6.60 to 7.06). Third, in Models 3 and 5, dropping the non-significant predictor AC (0.041) and adding a claimed p < 0.01 interaction term produces R² changes of only +0.004 (FCM*HSK = 0.261**, 0.164→0.168) and −0.001 (ICM*HSK = 0.322**, 0.164→0.163), far below the minimum partial R² of 0.0305 required for a single predictor with p < 0.01 at df = 178.
  - **Anchor (Section 4 (Results), `text`):**
    > Model 1 has an R2 of 0.148 (the adjusted R2 is 0.115) and an F-value of 4.750 (P<.001) and presents the effect of the control variables. Model 2 has an R2 of 0.164 (the adjusted R2 is 0.131) and an F-value of 5.007 (P<.001) and presents the effect of the independent variables (FCMs and ICMs) on the dependent variable. Model 3 has an R2 of 0.168 (the adjusted R2 is 0.135) and an F-value of 5.146 (P<.001) and shows the effect of the interaction term between FCMs and HSKs on the dependent variable.
  - **Anchor (Table 3 (R2 row), `table`):**
    > R2 |  |  |  |  |  |  |  | 0.148 |  |  |  |  | 0.164 |  |  |  |  | 0.168 |  |  |  |  | 0.164 |  |  |  |  | 0.163 |  |  |  |  | 0.165
  - **Anchor (Table 3 (Adjusted R2 row), `table`):**
    > Adjusted R2 |  |  |  |  |  |  |  | 0.115 |  |  |  |  | 0.131 |  |  |  |  | 0.135 |  |  |  |  | 0.131 |  |  |  |  | 0.130 |  |  |  |  | 0.132
  - **Anchor (Table 3 (F-value row), `table`):**
    > F-value |  |  |  |  |  |  | 4.720*** |  |  |  |  | 5.007*** |  |  |  |  | 5.146*** |  |  |  |  | 5.000*** |  |  |  |  | 4.972*** |  |  |  |  | 5.008***
  - **Verification Command (`analysis`):** `python3 verify_table3_ols_fit.py` (exit `0` — All six models in Table 3 imply k ≈ 7 predictors (imp_k = 6.60–7.10) despite Model 1 having k = 4 and Models 2–6 having k = 8; Model 1 F differs between text (4.750), table (4.720), and OLS(k=4) (7.904); replacing AC=0.041 with p<0.01 interactions yields ΔR² = +0.004 and −0.001 vs required partial R² ≥ 0.0305.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently confirmed. No alternative sample size N can reconcile Table 3: for Model 1 (k = 4, R² = 0.148, Adj R² = 0.115), matching Adj R² would require N ≈ 108, whereas for Model 2 (k = 8, R² = 0.164, Adj R² = 0.131), matching Adj R² would require N ≈ 212 (exceeding the total sample of 187 firms). All six models show an identical R² − Adj R² = 0.033 and imply k ≈ 7 predictors in both Adj R² and F. Combined with the Model 1 F discrepancy (4.750 in text vs 4.720 in Table 3 vs 7.904 for OLS k=4) and the impossible ΔR² when replacing non-significant AC (0.041) with claimed p < 0.01 interactions (+0.004 for FCM*HSK = 0.261**, −0.001 for ICM*HSK = 0.322**), this is an indisputable major flaw in the reported regression table.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
