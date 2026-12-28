# Audit Report: Resilience during uncertainty? Greater social connectedness during COVID‐19 lockdown is associated with reduced distress and fatigue

## Executive Summary

- **Paper ID:** `10_1111_bjhp_12485_01328c0662`
- **Status:** `completed`
- **Authors:** Jonas Paul Nitschke, Paul Forbes, Nida Ali, Jo Cutler, Matthew A J Apps, Patricia L. Lockwood, Claus Lamm
- **Year:** 2020
- **Venue:** British Journal of Health Psychology
- **Discipline:** Social Sciences
- **DOI:** `10.1111/bjhp.12485`
- **PMCID:** `PMC8247344`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Cross-sectional representative online survey of Austrian adults (N=902 final from 981 recruited) using multiple OLS regressions and bootstrapped mediation models
- **Generated At:** 2026-12-28 22:17:11 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 4 total (3 passed, 1 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 2 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 2 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | medium: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Methods — Sample]: Of 981 recruited Austrian adults, 37 failed the attention check and 42 dropped out before it, leaving a final sample of 902 participants (502 women, 55.6%; 551 higher education, 61%; 169 knowing someone with COVID-19, 18.3%).
  > Of the 981 participants, 37 failed to correctly answer the attention check (“Please choose the option 'maybe'”) towards the end of the survey, an additional 42 participants dropped out of the study before reaching the attention check. We proceeded with a final sample of 902 Austrians between 18 and 90 years of age (mean age = 49.60; ±14.45; median = 52).
- **`C2`** [Results — Association between social connectedness and distress & Table 1] (Tables: Table 1): Social network size (SNI) significantly negatively predicted general worry (PSWQ: b=-0.015, t=-3.245, p<.001; Table 1: ** p<.01).
  > The model predicting PSWQ (z‐standardized) was also significant (F(5,892) = 18.39, p < .001, R
2 = .095), with three significant predictors, SNI size (b = −0.015 (SE ± 0.005; 95% CI [−0.024, −0.006), t = −3.245, p < .001)
- **`C3`** [Results — Association between social connectedness and distress] (Tables: Table 1): The COVID-19-specific worries regression reports F(4,892)=25.44, R2=.1248 with five predictors (SNI size, age, gender, financial worries, COVID experience).
  > The third model, predicting COVID‐19‐specific worries (z‐standardized), was also significant (F(4,892) = 25.44, p < .001, R
2 = .1248)
- **`C4`** [Results — Association between social connectedness and distress]: Controlling for PSWQ, SNI size (t=-2.991, p<.001) and age (t=-2.524, p<.001) still predicted COVID-19-specific worries.
  > Here, all previously significant associations remained significant, including SNI size (b = −0.013 (SE = 0.004; 95% CI [−0.021, −0.004]), t = −2.991, p < .001), and age (b = −0.005 (SE = 0.002; 95% CI [−0.009, −0.001]), t = −2.524, p < .001).
- **`C5`** [Results — Fatigue] (Tables: Table 1): In the mediation analysis, SNI size was significantly negatively associated with fatigue (b=-0.014, t=-2.938, p<.001) and mediated by PSS, PSWQ, and COVID-19 worries.
  > First, SNI size was significantly negatively associated with fatigue, b = −0.014, t = −2.938, p < .001.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_a0f24225ae6c` | `sample_drift` | `MEDIUM` | sec:bjhp12485_sec_0017 | max_N=981 | min_analysis_N=897 (-84, -8.6%) | Unexplained sample size drop from 981 (sec:abstract) to 897 (sec:bjhp12485_sec_0017): drop of 84 observations (8.6%) with no nearby exclusion/attrition explanation. (`981 individuals (sec:abstract) -> F(4,892) = (sec:bjhp12485_sec_0017)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [LOW] Four regression/mediation t-statistics reported as p < .001 have exact two-tailed p-values from .0012 to .0118 (`tkt_92b85c3b4ae7`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `statcheck_decision_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Recomputing two-tailed p-values from reported t-statistics and degrees of freedom shows four 'p < .001' claims are inaccurate: (1) PSWQ ~ SNI size (t = -3.245, df = 892) has p = .00122 (Table 1 correctly lists ** p < .01); (2) COVID-19 worries + PSWQ ~ SNI size (t = -2.991, df = 891) has p = .00286; (3) COVID-19 worries + PSWQ ~ age (t = -2.524, df = 891) has p = .01178 (over 10x larger than .001); (4) mediation CFQ ~ SNI size (t = -2.938, df = 892) has p = .00339. All effects remain statistically significant at alpha = .05, so substantive conclusions are unchanged (minor impact).

**Evidence Anchors:**
- **Location:** Results — Association between social connectedness and distress (`text`, file `parsed/paper.md`)
> SNI size (b = −0.015 (SE ± 0.005; 95% CI [−0.024, −0.006), t = −3.245, p < .001)
- **Location:** Results — Association between social connectedness and distress (`text`, file `parsed/paper.md`)
> Here, all previously significant associations remained significant, including SNI size (b = −0.013 (SE = 0.004; 95% CI [−0.021, −0.004]), t = −2.991, p < .001), and age (b = −0.005 (SE = 0.002; 95% CI [−0.009, −0.001]), t = −2.524, p < .001).
- **Location:** Results — Fatigue (`text`, file `parsed/paper.md`)
> First, SNI size was significantly negatively associated with fatigue, b = −0.014, t = −2.938, p < .001.

**Math / Logic Trace:**

Two-tailed Student's t probabilities: 2*P(T_892 >= 3.245) = 0.00122; 2*P(T_891 >= 2.991) = 0.00286; 2*P(T_891 >= 2.524) = 0.01178; 2*P(T_892 >= 2.938) = 0.00339. All exceed 0.001.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_bjhp.py
```
- **Observed Summary:** Exact p-values: 0.00122, 0.00286, 0.01178, and 0.00339 (all reported as p < .001).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Recomputing two-tailed p-values from reported t-statistics and degrees of freedom shows four 'p < .001' claims are inaccurate: (1) PSWQ ~ SNI size (t = -3.245, df = 892) has p = .00122 (Table 1 correctly lists ** p < .01); (2) COVID-19 worries + PSWQ ~ SNI size (t = -2.991, df = 891) has p = .00286; (3) COVID-19 worries + PSWQ ~ age (t = -2.524, df = 891) has p = .01178 (over 10x larger than .001); (4) mediation CFQ ~ SNI size (t = -2.938, df = 892) has p = .00339. All effects remain statistically significant at alpha = .05, so substantive conclusions are unchanged (minor impact).
  - **Anchor (Results — Association between social connectedness and distress, `text`, `parsed/paper.md`):**
    > SNI size (b = −0.015 (SE ± 0.005; 95% CI [−0.024, −0.006), t = −3.245, p < .001)
  - **Anchor (Results — Association between social connectedness and distress, `text`, `parsed/paper.md`):**
    > Here, all previously significant associations remained significant, including SNI size (b = −0.013 (SE = 0.004; 95% CI [−0.021, −0.004]), t = −2.991, p < .001), and age (b = −0.005 (SE = 0.002; 95% CI [−0.009, −0.001]), t = −2.524, p < .001).
  - **Anchor (Results — Fatigue, `text`, `parsed/paper.md`):**
    > First, SNI size was significantly negatively associated with fatigue, b = −0.014, t = −2.938, p < .001.
  - **Verification Command (`analysis`):** `python3 verify_bjhp.py` (exit `0` — Exact p-values: 0.00122, 0.00286, 0.01178, and 0.00339 (all reported as p < .001).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified via standalone stdlib verify_bjhp.py: all four reported 'p < .001' claims exceed .001 (exact two-tailed p-values: .00122, .00286, .01178, and .00339). All effects remain significant at alpha = .05, confirming minor impact.
  - **Anchor (Results — Association between social connectedness and distress, `text`, `parsed/paper.md`):**
    > Here, all previously significant associations remained significant, including SNI size (b = −0.013 (SE = 0.004; 95% CI [−0.021, −0.004]), t = −2.991, p < .001), and age (b = −0.005 (SE = 0.002; 95% CI [−0.009, −0.001]), t = −2.524, p < .001).
  - **Verification Command (`analysis`):** `python3 verify_bjhp.py` (exit `0` — Confirmed exact p-values: 0.00122, 0.00286, 0.01178, 0.00339.)

### [LOW] COVID-19 worries regression reports F(4, 892) = 25.44 with R² = .1248 (numerator df should be 5) (`tkt_0d06ea6bbc1d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Results, the regression predicting COVID-19-specific worries includes 5 predictors (SNI size, age, gender, financial worries, and COVID experience), matching Table 1 and the other models. However, the text reports F(4, 892) = 25.44, R² = .1248. Given R² = .1248 and residual df = 892, k = 4 implies F = 31.80, whereas k = 5 implies F = 25.44 exactly. This is a minor typo in the reported numerator degrees of freedom (4 instead of 5).

**Evidence Anchors:**
- **Location:** Results — Association between social connectedness and distress (`text`, file `parsed/paper.md`)
> The third model, predicting COVID‐19‐specific worries (z‐standardized), was also significant (F(4,892) = 25.44, p < .001, R
> 2 = .1248)

**Math / Logic Trace:**

F = (R² / k) / ((1 - R²) / df_resid). For R²=0.1248, df_resid=892: k=4 gives F=31.80; k=5 gives F=25.44 (exact match to reported 25.44).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_bjhp.py
```
- **Observed Summary:** k=4 -> F=31.80; k=5 -> F=25.44 (matches reported 25.44).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Results, the regression predicting COVID-19-specific worries includes 5 predictors (SNI size, age, gender, financial worries, and COVID experience), matching Table 1 and the other models. However, the text reports F(4, 892) = 25.44, R² = .1248. Given R² = .1248 and residual df = 892, k = 4 implies F = 31.80, whereas k = 5 implies F = 25.44 exactly. This is a minor typo in the reported numerator degrees of freedom (4 instead of 5).
  - **Anchor (Results — Association between social connectedness and distress, `text`, `parsed/paper.md`):**
    > The third model, predicting COVID‐19‐specific worries (z‐standardized), was also significant (F(4,892) = 25.44, p < .001, R
    > 2 = .1248)
  - **Verification Command (`analysis`):** `python3 verify_bjhp.py` (exit `0` — k=4 -> F=31.80; k=5 -> F=25.44 (matches reported 25.44).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified via verify_bjhp.py: for R² = .1248 and df_resid = 892, k = 4 yields F = 31.80 whereas k = 5 yields F = 25.44 (exact match). Confirms minor numerator-df typo (4 instead of 5).
  - **Anchor (Results — Association between social connectedness and distress, `text`, `parsed/paper.md`):**
    > The third model, predicting COVID‐19‐specific worries (z‐standardized), was also significant (F(4,892) = 25.44, p < .001, R
    > 2 = .1248)
  - **Verification Command (`analysis`):** `python3 verify_bjhp.py` (exit `0` — Confirmed: k=4 -> F=31.80; k=5 -> F=25.44.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
