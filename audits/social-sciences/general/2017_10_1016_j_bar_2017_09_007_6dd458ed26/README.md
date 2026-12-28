# Audit Report: The impact of environmental, social, and governance disclosure on firm value: The role of CEO power

## Executive Summary

- **Paper ID:** `10_1016_j_bar_2017_09_007_6dd458ed26`
- **Status:** `completed`
- **Authors:** Yiwei Li, Mengfeng Gong, Xiu‐Ye Zhang, Lenny S. C. Koh
- **Year:** 2017
- **Venue:** The British Accounting Review
- **Discipline:** Social Sciences
- **DOI:** `10.1016/j.bar.2017.09.007`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Panel OLS regression with industry and year fixed effects on FTSE 350 firms (2,415 firm-year observations), supplemented by 2SLS instrumental-variables estimation and Heckman two-stage selection correction.
- **Generated At:** 2026-12-28 21:54:22 UTC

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
| Deterministic Forensics Flags | 27 |
| Flags by Severity | high: 27 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 4.2 (p. 18-19) and Table 2 Panel A] (Tables: table_1, table_2): ESG disclosure score is positively and significantly associated with firm value (Tobin's Q) in OLS (coef = 0.016, t = 8.729, p < 0.01), and authors claim a 1 SD increase leads to a 17.872% (0.016 * 11.170) increase in Tobin's Q.
  > The estimated coefficient of ESG is 0.016 and is statistically significant at 1% level
- **`C2`** [Section 4.2 (p. 19-20) and Table 2 Panels B and C] (Tables: table_2, table_3, table_4): Environmental (ENV) and social (SOC) disclosure scores are each positively and significantly associated with firm value (Tobin's Q), indicating the ESG effect is not solely driven by governance.
  > when an environmental disclosure score is used as our test variable, the coefficient on ENV is positive and significant (t-statistics = 5.394), suggesting that our results are not driven by the governance component.
- **`C3`** [Section 4.2 / Table 3 Panel A (p. 21-22)] (Tables: table_5): Higher CEO power positively moderates (strengthens) the relationship between ESG disclosure and Tobin's Q; authors claim a 1 SD increase raises Tobin's Q by 13.404% for low CEO power and 26.808% for high CEO power.
  > a one standard deviation increase in the ESG disclosure leads to a 13.404% increase (0.012*11.170) in the value of Tobin’s Q for firms with lower CEO power, and a one standard deviation increase in the ESG disclosure leads to a 26.808% increase (0.012*11.170+0.012*11.170) in the value of Tobin’s Q for firms with higher CEO power.
- **`C4`** [Abstract and Sections 4.2, 5, 6] (Tables: table_2, table_4, table_5, table_7, table_9, table_11): Findings for ESG, ENV, and SOC disclosure and the moderating role of CEO power are robust to 2SLS instrumental variables and Heckman two-stage estimation procedures.
  > The results are robust to the use of an instrumental variable approach, and the Heckman two-stage estimation procedure.
- **`C5`** [Section 5 Sensitivity Test / Table 4 (pp. 26-27)] (Tables: table_9, table_10): ESG disclosure is also positively associated with firm profitability measured by return on assets (ROA).
  > We find a positive association between ESG disclosure level and firm value, suggesting that improved transparency and accountability and enhanced stakeholder trust play a role in boosting firm value.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_062492209682` | `table_math` | `HIGH` | table:table_8 | coef=2.088, se=10.848, stars='***' | \|t\|=0.19, p=0.8474 | Regression cell mismatch in table_8 (Constant, 0.009***): coef=2.088, se=10.848 implies \|t\|=0.19 (p=0.8474), inconsistent with reported stars '***' (econ: overclaimed_stars (p_min=0.8473 > 0.01); psych: overclaimed_stars (p_min=0.8473 > 0.001)). (`Constant [0.009***]: 2.088*** (10.848)`) |
| `flg_074e71e48888` | `table_math` | `HIGH` | table:table_14 | coef=0.446, se=17.969, stars='***' | \|t\|=0.02, p=0.9802 | Regression cell mismatch in table_14 (LNTA, ESG_DUM): coef=0.446, se=17.969 implies \|t\|=0.02 (p=0.9802), inconsistent with reported stars '***' (econ: overclaimed_stars (p_min=0.9802 > 0.01); psych: overclaimed_stars (p_min=0.9802 > 0.001)). (`LNTA [ESG_DUM]: 0.446*** / (17.969)`) |
| `flg_07d139266274` | `table_math` | `HIGH` | table:table_2 | coef=2.097, se=11.249, stars='***' | \|t\|=0.19, p=0.8521 | Regression cell mismatch in table_2 (Constant, (1) OLS): coef=2.097, se=11.249 implies \|t\|=0.19 (p=0.8521), inconsistent with reported stars '***' (econ: overclaimed_stars (p_min=0.8521 > 0.01); psych: overclaimed_stars (p_min=0.8521 > 0.001)). (`Constant [(1) OLS]: 2.097*** (11.249)`) |
| `flg_1006004ea1f0` | `table_math` | `HIGH` | table:table_13 | coef=0.078, se=3.544, stars='***' | \|t\|=0.02, p=0.9824 | Regression cell mismatch in table_13 (Constant, (-4.185) 0.056***): coef=0.078, se=3.544 implies \|t\|=0.02 (p=0.9824), inconsistent with reported stars '***' (econ: overclaimed_stars (p_min=0.9823 > 0.01); psych: overclaimed_stars (p_min=0.9823 > 0.001)). (`Constant [(-4.185) 0.056***]: 0.078*** (3.544)`) |
| `flg_16e78786b118` | `table_math` | `HIGH` | table:table_14 | coef=0.070, se=3.560, stars='***' | \|t\|=0.02, p=0.9843 | Regression cell mismatch in table_14 (PPE, ESG_DUM): coef=0.070, se=3.560 implies \|t\|=0.02 (p=0.9843), inconsistent with reported stars '***' (econ: overclaimed_stars (p_min=0.9842 > 0.01); psych: overclaimed_stars (p_min=0.9842 > 0.001)). (`PPE [ESG_DUM]: 0.070*** / (3.560)`) |
| `flg_19a6910e4d86` | `table_math` | `HIGH` | table:table_13 | coef=0.072, se=3.263, stars='***' | \|t\|=0.02, p=0.9824 | Regression cell mismatch in table_13 (Constant, (-4.156) 0.056***): coef=0.072, se=3.263 implies \|t\|=0.02 (p=0.9824), inconsistent with reported stars '***' (econ: overclaimed_stars (p_min=0.9823 > 0.01); psych: overclaimed_stars (p_min=0.9823 > 0.001)). (`Constant [(-4.156) 0.056***]: 0.072*** (3.263)`) |
| `flg_1fb649087258` | `table_math` | `HIGH` | table:table_11 | coef=0.125, se=6.905, stars='***' | \|t\|=0.02, p=0.9856 | Regression cell mismatch in table_11 (Constant, (2) 2SLS): coef=0.125, se=6.905 implies \|t\|=0.02 (p=0.9856), inconsistent with reported stars '***' (econ: overclaimed_stars (p_min=0.9855 > 0.01); psych: overclaimed_stars (p_min=0.9855 > 0.001)). (`Constant [(2) 2SLS]: 0.125*** (6.905)`) |
| `flg_352f68959eb8` | `table_math` | `HIGH` | table:table_13 | coef=0.076, se=4.118, stars='***' | \|t\|=0.02, p=0.9853 | Regression cell mismatch in table_13 (Constant, (-4.724) 0.056***): coef=0.076, se=4.118 implies \|t\|=0.02 (p=0.9853), inconsistent with reported stars '***' (econ: overclaimed_stars (p_min=0.9852 > 0.01); psych: overclaimed_stars (p_min=0.9852 > 0.001)). (`Constant [(-4.724) 0.056***]: 0.076*** (4.118)`) |
| `flg_382f571dd0d1` | `table_math` | `HIGH` | table:table_9 | coef=0.082, se=4.569, stars='***' | \|t\|=0.02, p=0.9857 | Regression cell mismatch in table_9 (Constant, (5) 2SLS): coef=0.082, se=4.569 implies \|t\|=0.02 (p=0.9857), inconsistent with reported stars '***' (econ: overclaimed_stars (p_min=0.9856 > 0.01); psych: overclaimed_stars (p_min=0.9856 > 0.001)). (`Constant [(5) 2SLS]: 0.082*** (4.569)`) |
| `flg_3f1b3d55fbdf` | `table_math` | `HIGH` | table:table_11 | coef=0.127, se=6.456, stars='***' | \|t\|=0.02, p=0.9843 | Regression cell mismatch in table_11 (Constant, (5) 2SLS): coef=0.127, se=6.456 implies \|t\|=0.02 (p=0.9843), inconsistent with reported stars '***' (econ: overclaimed_stars (p_min=0.9842 > 0.01); psych: overclaimed_stars (p_min=0.9842 > 0.001)). (`Constant [(5) 2SLS]: 0.127*** (6.456)`) |
| `flg_419c0eeb1bb8` | `table_math` | `HIGH` | table:table_13 | coef=0.072, se=3.245, stars='***' | \|t\|=0.02, p=0.9823 | Regression cell mismatch in table_13 (Constant, (-4.143) 0.056***): coef=0.072, se=3.245 implies \|t\|=0.02 (p=0.9823), inconsistent with reported stars '***' (econ: overclaimed_stars (p_min=0.9822 > 0.01); psych: overclaimed_stars (p_min=0.9822 > 0.001)). (`Constant [(-4.143) 0.056***]: 0.072*** (3.245)`) |
| `flg_67665520f580` | `table_math` | `HIGH` | table:table_2 | coef=0.007, se=5.394, stars='***' | \|t\|=0.00, p=0.9990 | Regression cell mismatch in table_2 (ENV ENV_DUM, (1) OLS): coef=0.007, se=5.394 implies \|t\|=0.00 (p=0.9990), inconsistent with reported stars '***' (econ: overclaimed_stars (p_min=0.9989 > 0.01); psych: overclaimed_stars (p_min=0.9989 > 0.001)). (`ENV ENV_DUM [(1) OLS]: 0.007*** (5.394)`) |
| `flg_6c034ee74593` | `table_math` | `HIGH` | table:table_4 | coef=2.001, se=10.513, stars='***' | \|t\|=0.19, p=0.8490 | Regression cell mismatch in table_4 (Constant, (1) OLS): coef=2.001, se=10.513 implies \|t\|=0.19 (p=0.8490), inconsistent with reported stars '***' (econ: overclaimed_stars (p_min=0.8490 > 0.01); psych: overclaimed_stars (p_min=0.8490 > 0.001)). (`Constant [(1) OLS]: 2.001*** (10.513)`) |
| `flg_6d2f86defcd2` | `table_math` | `HIGH` | table:table_7 | coef=2.273, se=11.984, stars='***' | \|t\|=0.19, p=0.8496 | Regression cell mismatch in table_7 (Constant, (2) 2SLS): coef=2.273, se=11.984 implies \|t\|=0.19 (p=0.8496), inconsistent with reported stars '***' (econ: overclaimed_stars (p_min=0.8495 > 0.01); psych: overclaimed_stars (p_min=0.8495 > 0.001)). (`Constant [(2) 2SLS]: 2.273*** (11.984)`) |
| `flg_6eadf55efc6a` | `table_math` | `HIGH` | table:table_9 | coef=0.017, se=3.461, stars='***' | \|t\|=0.00, p=0.9961 | Regression cell mismatch in table_9 (ESG_DUM, (6) HECKMAN): coef=0.017, se=3.461 implies \|t\|=0.00 (p=0.9961), inconsistent with reported stars '***' (econ: overclaimed_stars (p_min=0.9960 > 0.01); psych: overclaimed_stars (p_min=0.9960 > 0.001)). (`ESG_DUM [(6) HECKMAN]: 0.017*** (3.461)`) |
| `flg_7db5a0f7054d` | `table_math` | `HIGH` | table:table_8 | coef=2.077, se=9.979, stars='***' | \|t\|=0.21, p=0.8351 | Regression cell mismatch in table_8 (Constant, 0.012***): coef=2.077, se=9.979 implies \|t\|=0.21 (p=0.8351), inconsistent with reported stars '***' (econ: overclaimed_stars (p_min=0.8351 > 0.01); psych: overclaimed_stars (p_min=0.8351 > 0.001)). (`Constant [0.012***]: 2.077*** (9.979)`) |
| `flg_838e52d68232` | `table_math` | `HIGH` | table:table_11 | coef=0.119, se=6.814, stars='***' | \|t\|=0.02, p=0.9861 | Regression cell mismatch in table_11 (Constant, (1) OLS): coef=0.119, se=6.814 implies \|t\|=0.02 (p=0.9861), inconsistent with reported stars '***' (econ: overclaimed_stars (p_min=0.9860 > 0.01); psych: overclaimed_stars (p_min=0.9860 > 0.001)). (`Constant [(1) OLS]: 0.119*** (6.814)`) |
| `flg_8c75cf8ef1d0` | `table_math` | `HIGH` | table:table_9 | coef=0.021, se=5.440, stars='***' | \|t\|=0.00, p=0.9969 | Regression cell mismatch in table_9 (ESG_DUM, (3) HECKMAN): coef=0.021, se=5.440 implies \|t\|=0.00 (p=0.9969), inconsistent with reported stars '***' (econ: overclaimed_stars (p_min=0.9968 > 0.01); psych: overclaimed_stars (p_min=0.9968 > 0.001)). (`ESG_DUM [(3) HECKMAN]: 0.021*** (5.440)`) |
| `flg_8ef45d030d7f` | `table_math` | `HIGH` | table:table_9 | coef=0.077, se=3.576, stars='***' | \|t\|=0.02, p=0.9828 | Regression cell mismatch in table_9 (Constant, (1) OLS): coef=0.077, se=3.576 implies \|t\|=0.02 (p=0.9828), inconsistent with reported stars '***' (econ: overclaimed_stars (p_min=0.9827 > 0.01); psych: overclaimed_stars (p_min=0.9827 > 0.001)). (`Constant [(1) OLS]: 0.077*** (3.576)`) |
| `flg_c518e9e53833` | `table_math` | `HIGH` | table:table_11 | coef=0.121, se=7.008, stars='***' | \|t\|=0.02, p=0.9862 | Regression cell mismatch in table_11 (Constant, (4) OLS): coef=0.121, se=7.008 implies \|t\|=0.02 (p=0.9862), inconsistent with reported stars '***' (econ: overclaimed_stars (p_min=0.9862 > 0.01); psych: overclaimed_stars (p_min=0.9862 > 0.001)). (`Constant [(4) OLS]: 0.121*** (7.008)`) |
| `flg_c51ac5b93f6d` | `table_math` | `HIGH` | table:table_9 | coef=0.082, se=3.865, stars='***' | \|t\|=0.02, p=0.9831 | Regression cell mismatch in table_9 (Constant, (4) OLS): coef=0.082, se=3.865 implies \|t\|=0.02 (p=0.9831), inconsistent with reported stars '***' (econ: overclaimed_stars (p_min=0.9830 > 0.01); psych: overclaimed_stars (p_min=0.9830 > 0.001)). (`Constant [(4) OLS]: 0.082*** (3.865)`) |
| `flg_c5223cd361fb` | `table_math` | `HIGH` | table:table_5 | coef=0.199, se=1.677, stars='*' | \|t\|=0.12, p=0.9055 | Regression cell mismatch in table_5 (LEVERAGE, (3) HECKMAN): coef=0.199, se=1.677 implies \|t\|=0.12 (p=0.9055), inconsistent with reported stars '*' (econ: overclaimed_stars (p_min=0.9053 > 0.1); psych: overclaimed_stars (p_min=0.9053 > 0.05)). (`LEVERAGE [(3) HECKMAN]: 0.199* (1.677)`) |
| `flg_cf1881dfa068` | `table_math` | `HIGH` | table:table_4 | coef=2.000, se=10.565, stars='***' | \|t\|=0.19, p=0.8499 | Regression cell mismatch in table_4 (Constant, (2) 2SLS): coef=2.000, se=10.565 implies \|t\|=0.19 (p=0.8499), inconsistent with reported stars '***' (econ: overclaimed_stars (p_min=0.8498 > 0.01); psych: overclaimed_stars (p_min=0.8498 > 0.001)). (`Constant [(2) 2SLS]: 2.000*** (10.565)`) |
| `flg_cfbd569e7139` | `table_math` | `HIGH` | table:table_7 | coef=2.164, se=11.530, stars='***' | \|t\|=0.19, p=0.8511 | Regression cell mismatch in table_7 (Constant, (1) OLS): coef=2.164, se=11.530 implies \|t\|=0.19 (p=0.8511), inconsistent with reported stars '***' (econ: overclaimed_stars (p_min=0.8511 > 0.01); psych: overclaimed_stars (p_min=0.8511 > 0.001)). (`Constant [(1) OLS]: 2.164*** (11.530)`) |
| `flg_d9aa6decc85c` | `table_math` | `HIGH` | table:table_11 | coef=0.065, se=3.027, stars='***' | \|t\|=0.02, p=0.9829 | Regression cell mismatch in table_11 (ENV_DUM*CEO POWER LAMBDA, (3) HECKMAN): coef=0.065, se=3.027 implies \|t\|=0.02 (p=0.9829), inconsistent with reported stars '***' (econ: overclaimed_stars (p_min=0.9827 > 0.01); psych: overclaimed_stars (p_min=0.9827 > 0.001)). (`ENV_DUM*CEO POWER LAMBDA [(3) HECKMAN]: 0.065*** (3.027)`) |
| `flg_e3a1d635c785` | `table_math` | `HIGH` | table:table_9 | coef=0.047, se=2.501, stars='**' | \|t\|=0.02, p=0.9850 | Regression cell mismatch in table_9 (LAMBDA, (3) HECKMAN): coef=0.047, se=2.501 implies \|t\|=0.02 (p=0.9850), inconsistent with reported stars '**' (econ: overclaimed_stars (p_min=0.9848 > 0.05); psych: overclaimed_stars (p_min=0.9848 > 0.01)). (`LAMBDA [(3) HECKMAN]: 0.047** (2.501)`) |
| `flg_ff291c909735` | `table_math` | `HIGH` | table:table_9 | coef=0.077, se=3.593, stars='***' | \|t\|=0.02, p=0.9829 | Regression cell mismatch in table_9 (Constant, (2) 2SLS): coef=0.077, se=3.593 implies \|t\|=0.02 (p=0.9829), inconsistent with reported stars '***' (econ: overclaimed_stars (p_min=0.9828 > 0.01); psych: overclaimed_stars (p_min=0.9828 > 0.001)). (`Constant [(2) 2SLS]: 0.077*** (3.593)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [HIGH] Economic magnitudes misreport level changes in Tobin's Q as percentages (overstated by 1.791x) (`tkt_9ef4ba335069`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Because the dependent variable is Tobin's Q in levels (mean = 1.791, Table 1), the product beta * SD(ESG) measures the absolute change in Tobin's Q units, not a percentage change. In Section 4.2, the authors multiply beta * SD(ESG) by 100 and report it as a percentage increase in Tobin's Q: (1) Table 2 Panel A (beta = 0.016): 0.016 * 11.170 = 0.17872 units is reported as 17.872%, vs 9.98% of mean Tobin's Q; (2) Table 3 Panel A low CEO power (beta = 0.012): 0.13404 units is reported as 13.404%, vs 7.48%; and (3) high CEO power (beta = 0.024): 0.26808 units is reported as 26.808%, vs 14.97%. Every reported percentage magnitude is inflated by a factor of 1.791x.

**Evidence Anchors:**
- **Location:** Section 4.2 (p. 18) (`text`, file `parsed/paper.md`)
> we find that a one standard deviation increase in the ESG disclosure leads to a 17.872% (0.016*11.170) increase in the value of Tobin’s Q.
- **Location:** Section 4.2 / Table 3 discussion (p. 21) (`text`, file `parsed/paper.md`)
> a one standard deviation increase in the ESG disclosure leads to a 13.404% increase (0.012*11.170) in the value of Tobin’s Q for firms with lower CEO power, and a one standard deviation increase in the ESG disclosure leads to a 26.808% increase (0.012*11.170+0.012*11.170) in the value of Tobin’s Q for firms with higher CEO power.
- **Location:** Section 4.1 (p. 17) (`text`, file `parsed/paper.md`)
> Tobin’s Q has a mean of 1.791 (median = 1.471).

**Math / Logic Trace:**

Tobin's Q is in levels with mean 1.791 (Table 1). Main ESG: 0.016 * 11.170 = 0.17872 units -> 0.17872 / 1.791 = 9.98% (reported 17.872%, ratio 1.791x). Low CEO power: 0.012 * 11.170 = 0.13404 units -> 0.13404 / 1.791 = 7.48% (reported 13.404%, ratio 1.791x). High CEO power: (0.012+0.012) * 11.170 = 0.26808 units -> 0.26808 / 1.791 = 14.97% (reported 26.808%, ratio 1.791x).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Because the dependent variable is Tobin's Q in levels (mean = 1.791, Table 1), the product beta * SD(ESG) measures the absolute change in Tobin's Q units, not a percentage change. In Section 4.2, the authors multiply beta * SD(ESG) by 100 and report it as a percentage increase in Tobin's Q: (1) Table 2 Panel A (beta = 0.016): 0.016 * 11.170 = 0.17872 units is reported as 17.872%, vs 9.98% of mean Tobin's Q; (2) Table 3 Panel A low CEO power (beta = 0.012): 0.13404 units is reported as 13.404%, vs 7.48%; and (3) high CEO power (beta = 0.024): 0.26808 units is reported as 26.808%, vs 14.97%. Every reported percentage magnitude is inflated by a factor of 1.791x.
  - **Anchor (Section 4.2 (p. 18), `text`, `parsed/paper.md`):**
    > we find that a one standard deviation increase in the ESG disclosure leads to a 17.872% (0.016*11.170) increase in the value of Tobin’s Q.
  - **Anchor (Section 4.2 / Table 3 discussion (p. 21), `text`, `parsed/paper.md`):**
    > a one standard deviation increase in the ESG disclosure leads to a 13.404% increase (0.012*11.170) in the value of Tobin’s Q for firms with lower CEO power, and a one standard deviation increase in the ESG disclosure leads to a 26.808% increase (0.012*11.170+0.012*11.170) in the value of Tobin’s Q for firms with higher CEO power.
  - **Anchor (Section 4.1 (p. 17), `text`, `parsed/paper.md`):**
    > Tobin’s Q has a mean of 1.791 (median = 1.471).
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 1 (mean Tobin's Q = 1.791, SD(ESG) = 11.170) and Section 4.2. The dependent variable is Tobin's Q in levels, not log(Tobin's Q), so beta * SD(ESG) is a level change in Tobin's Q units. Reporting 0.17872, 0.13404, and 0.26808 as 17.872%, 13.404%, and 26.808% omits division by mean Tobin's Q (1.791), overstating all three percentage magnitudes by 1.791x (true: 9.98%, 7.48%, and 14.97%).
  - **Anchor (Section 4.2 (p. 18), `text`, `parsed/paper.md`):**
    > we find that a one standard deviation increase in the ESG disclosure leads to a 17.872% (0.016*11.170) increase in the value of Tobin’s Q.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
