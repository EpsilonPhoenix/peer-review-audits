# Audit Report: ESG disclosure and firm performance before and after IR: The moderating role of governance mechanisms

## Executive Summary

- **Paper ID:** `10_1108_ijaim_09_2019_0108_a6dc2fa4b4`
- **Status:** `completed`
- **Authors:** Khaldoon Albitar, Khaled Hussainey, Nasir Kolade, Ali Meftah Gerged
- **Year:** 2020
- **Venue:** International Journal of Accounting and Information Management
- **Discipline:** Social Sciences
- **DOI:** `10.1108/ijaim-09-2019-0108`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** OLS and firm fixed-effects panel regressions with year/industry dummies on FTSE 350 (2009-2018 excluding 2013), supplemented by subsample analysis and claimed 2SLS robustness checks.
- **Generated At:** 2026-12-28 22:10:23 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 4 total (3 passed, 1 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 4 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 4 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 4, Table V] (Tables: table_6): ESG disclosure score (ESGDS) is positively and significantly associated with firm performance (Tobin's Q) before 2013 (2009-2012), after 2013 (2014-2018), and in the pooled sample.
  > The findings of the study discovered that ESDS enhances firm performance before and after the introduction of IR, which can also be explained by stakeholder theory consistent with the results of previous studies
- **`C2`** [Section 4, Table VI] (Tables: table_7): In subsample analysis, firms with high ESGDS (>40%) exhibit a larger positive coefficient (reported in text as 0.266) than low (<30%) and medium (30%-40%) ESGDS firms.
  > The coefficients of low ESGDS, Medium ESDS and High ESGDS are positive; however, the coefficient of the high ESGDS firms is 0.266, which is larger than the coefficients of the low ESGDS, and the medium ESGDS samples.
- **`C3`** [Section 4, Table VII (Model 2)] (Tables: table_8): Ownership concentration moderates the relationship between ESGDS and firm performance (claimed significant at 5% in Table VII).
  > Moreover, the results from Table VII indicate that the coefficient of the interaction between ownership concentration and ESGDS is significant at 5%; so this confirms that ownership concentration moderates the relationship between ESDS and firm performance.
- **`C4`** [Section 4, Table VII (Models 3 and 4)] (Tables: table_8): Board gender diversity (Women%) and board size (Bsize) positively moderate the ESGDS-firm performance nexus.
  > Furthermore, the results when running Model 3 show that gender diversity moderates the effect of ESDS on firm performance
- **`C5`** [Section 4, Tables I-IV] (Tables: table_2, table_3, table_4, table_iv): Mean ESGDS, ENV, Soc, Gov, Hold, Women%, TobinsQ, and LogFS increased after 2013; descriptive stats and correlations are presented in Tables I-IV.
  > The mean of ESG disclosure score for the pre-2013 sample is 36.304% which reflects that many firms don’t provide high-level of ESG information according to Bloomberg measurement.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 4)

### [CRITICAL] Non-significant H2 interaction claimed significant at 5% plus pervasive significance-star inflation across Tables V-VII (`tkt_038debac283c`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Section 4 claims that the interaction between ownership concentration and ESGDS in Table VII is significant at the 5% level, confirming H2. However, Table VII reports ESGDS*Hold = 0.096 (t=0.76, p=0.4473) in Model 2 and 0.098 (t=0.63, p=0.5289) in Model 5. Across Tables V, VI, and VII, 19 reported significance stars are inflated relative to the stated two-tailed thresholds (* p<0.10, ** p<0.05, *** p<0.01), including Bsize pooled in Table V/VI (t=1.621, p=0.1052, marked ***), LowESG in Table VI (t=1.13, 1.02, 0.54, all marked *), Hold (t=1.06) and IR (t=1.10) in Table VII Model 5 (marked *), and ESGDS*IR (t=1.81, p=0.0706, marked **).

**Evidence Anchors:**
- **Location:** Section 4, p. 9 (`text`, file `parsed/paper.md`)
> the coefficient of the interaction between ownership concentration and ESGDS is significant at 5%; so this confirms that ownership concentration moderates the relationship between ESDS and firm performance.
- **Location:** Table VII, p. 18 (`table`, file `parsed/tables/table_8.json`)
> 0.096 0.098

**Math / Logic Trace:**

Using two-tailed Student-t p-values with conservative df = N - k - 1 (df=1025 for 2009-2012, df=904 for 2014-2018, df=1936 for Pooled, df=1937/902 for Table VII), the footnote thresholds (* p<0.10, ** p<0.05, *** p<0.01) are violated 19 times, and ESGDS*Hold has p=0.4473 (Model 2) and p=0.5289 (Model 5), refuting H2.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Section 4 claims that the interaction between ownership concentration and ESGDS in Table VII is significant at the 5% level, confirming H2. However, Table VII reports ESGDS*Hold = 0.096 (t=0.76, p=0.4473) in Model 2 and 0.098 (t=0.63, p=0.5289) in Model 5. Across Tables V, VI, and VII, 19 reported significance stars are inflated relative to the stated two-tailed thresholds (* p<0.10, ** p<0.05, *** p<0.01), including Bsize pooled in Table V/VI (t=1.621, p=0.1052, marked ***), LowESG in Table VI (t=1.13, 1.02, 0.54, all marked *), Hold (t=1.06) and IR (t=1.10) in Table VII Model 5 (marked *), and ESGDS*IR (t=1.81, p=0.0706, marked **).
  - **Anchor (Section 4, p. 9, `text`, `parsed/paper.md`):**
    > the coefficient of the interaction between ownership concentration and ESGDS is significant at 5%; so this confirms that ownership concentration moderates the relationship between ESDS and firm performance.
  - **Anchor (Table VII, p. 18, `table`, `parsed/tables/table_8.json`):**
    > 0.096 0.098
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against the raw PDF (pages 9 and 17-19). Table footnotes explicitly state '* p<0.10, ** p<0.05, *** p<0.01' with no mention of one-tailed tests anywhere in the text or footnotes. ESGDS*Hold has t=0.76 (p=0.4473) in Model 2 and t=0.63 (p=0.5289) in Model 5, directly contradicting the claim of 5% significance. Even if one-tailed tests were assumed, LowESG (t=1.13, 1.02, 0.54), Hold M5 (t=1.06), and IR M5 (t=1.10) still fail p<0.10, and Bsize pooled (t=1.621) fails p<0.01.

### [CRITICAL] 26 coefficient/t-statistic sign inversions across Tables V, VI, and VII (`tkt_5609d1bdc074`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Because t = coef / SE and SE > 0, a coefficient and its t-statistic must have the same sign. Across Tables V, VI, and VII, all Lev, LogFS (in Tables V and VI), and _cons entries report strictly positive coefficients with strictly negative t-statistics (26/26 inversions), such as Table V Lev (1.817***, t=-11.65), LogFS (7.787***, t=-11.79), and _cons (178.0***, t=-13.37). Notably, Table VII LogFS entries are correctly negative (-1.052***, t=-9.06), indicating likely dropped minus signs or corrupted manual transcription across the regression tables.

**Evidence Anchors:**
- **Location:** Table V, p. 17 (`table`, file `parsed/tables/table_6.json`)
> Lev 1.817*** 0.0780*** 0.0962***

**Math / Logic Trace:**

For any regression coefficient beta_hat with standard error SE(beta_hat) > 0, sgn(t) = sgn(beta_hat / SE) = sgn(beta_hat). In Tables V, VI, and VII, 26 entries have beta_hat > 0 and t < 0, which is mathematically impossible.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Because t = coef / SE and SE > 0, a coefficient and its t-statistic must have the same sign. Across Tables V, VI, and VII, all Lev, LogFS (in Tables V and VI), and _cons entries report strictly positive coefficients with strictly negative t-statistics (26/26 inversions), such as Table V Lev (1.817***, t=-11.65), LogFS (7.787***, t=-11.79), and _cons (178.0***, t=-13.37). Notably, Table VII LogFS entries are correctly negative (-1.052***, t=-9.06), indicating likely dropped minus signs or corrupted manual transcription across the regression tables.
  - **Anchor (Table V, p. 17, `table`, `parsed/tables/table_6.json`):**
    > Lev 1.817*** 0.0780*** 0.0962***
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the raw PDF (pages 17-19), ruling out parser artifacts. All 26 flagged Lev, LogFS (Tables V-VI), and _cons entries print strictly positive coefficients with strictly negative t-statistics, which is mathematically impossible since SE > 0. No footnote or explanation addresses dropped minus signs.

### [HIGH] Table IV post-2013 correlation matrix contains duplicated constant rows (`tkt_6937bb42a2cc`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Table IV (post-2013 correlation matrix, p. 16), the lower-triangular off-diagonal correlations are identically repeated horizontally across rows: Hold (0.096, 0.096), Women% (0.079, 0.079, 0.079), Bsize (0.014, 0.014, 0.014, 0.014), and Lev (0.288, 0.288, 0.288, 0.288, 0.288). In addition, the Hold-ESGDS correlation shifts dramatically from 0.880 in Table III (pre-2013) to 0.096 in Table IV (post-2013).

**Evidence Anchors:**
- **Location:** Table IV, p. 16 (`table`, file `parsed/tables/table_iv.json`)
> (3) Hold | 0.096 | 0.096 | 1.000
- **Location:** Table IV, p. 16 (`table`, file `parsed/tables/table_iv.json`)
> (6) Lev | 0.288 | 0.288 | 0.288 | 0.288 | 0.288 | 1.000

**Math / Logic Trace:**

Four consecutive rows (Hold, Women%, Bsize, Lev) in the post-2013 correlation matrix have 14/14 off-diagonal cells identically equal to column (1) of that row, confirming a corrupted/copy-pasted correlation matrix rather than genuine empirical pairwise correlations.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Table IV (post-2013 correlation matrix, p. 16), the lower-triangular off-diagonal correlations are identically repeated horizontally across rows: Hold (0.096, 0.096), Women% (0.079, 0.079, 0.079), Bsize (0.014, 0.014, 0.014, 0.014), and Lev (0.288, 0.288, 0.288, 0.288, 0.288). In addition, the Hold-ESGDS correlation shifts dramatically from 0.880 in Table III (pre-2013) to 0.096 in Table IV (post-2013).
  - **Anchor (Table IV, p. 16, `table`, `parsed/tables/table_iv.json`):**
    > (3) Hold | 0.096 | 0.096 | 1.000
  - **Anchor (Table IV, p. 16, `table`, `parsed/tables/table_iv.json`):**
    > (6) Lev | 0.288 | 0.288 | 0.288 | 0.288 | 0.288 | 1.000
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the raw PDF (page 16). Rows 3 (Hold), 4 (Women%), 5 (Bsize), and 6 (Lev) of Table IV repeat a single constant value horizontally across all off-diagonal lower-triangular columns (0.096, 0.079, 0.014, 0.288 respectively). Confirmed parser-independent.

### [HIGH] Impossible observation counts in Tables V-VI and duplicated/mismatched Table VI statistics (`tkt_3b81951c4794`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `sample_size_drift`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Table I reports 1017 observations for Hold (15 missing compared to 1032 for all other pre-2013 variables), yet Tables V and VI include Hold in the 2009-2012 regression and report 1032 observations (and 1943 pooled = 1032 + 911 instead of at most 1928). Additionally, Section 4 text states the HighESG coefficient is 0.266 while Table VI reports 0.166 (pooled), 0.174 (2009-2012), and 0.197 (2014-2018); and Table VI repeats Table V's exact Bsize coefficients (0.062, 0.053, 0.067) and LogFS t-statistics (-11.79, -10.05).

**Evidence Anchors:**
- **Location:** Section 4, p. 8 (`text`, file `parsed/paper.md`)
> the coefficient of the high ESGDS firms is 0.266, which is larger than the coefficients of the low ESGDS, and the medium ESGDS samples.
- **Location:** Table V, p. 17 (`table`, file `parsed/tables/table_6.json`)
> Obs 1032 911 1943

**Math / Logic Trace:**

With complete-case listwise deletion, any regression including Hold in 2009-2012 cannot exceed N=1017 (and pooled cannot exceed 1017 + 911 = 1928). Tables V and VI report N=1032 and N=1943 (+15 excess observations). Text also misstates HighESG as 0.266 vs 0.166 in Table VI (diff = 0.100).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Table I reports 1017 observations for Hold (15 missing compared to 1032 for all other pre-2013 variables), yet Tables V and VI include Hold in the 2009-2012 regression and report 1032 observations (and 1943 pooled = 1032 + 911 instead of at most 1928). Additionally, Section 4 text states the HighESG coefficient is 0.266 while Table VI reports 0.166 (pooled), 0.174 (2009-2012), and 0.197 (2014-2018); and Table VI repeats Table V's exact Bsize coefficients (0.062, 0.053, 0.067) and LogFS t-statistics (-11.79, -10.05).
  - **Anchor (Section 4, p. 8, `text`, `parsed/paper.md`):**
    > the coefficient of the high ESGDS firms is 0.266, which is larger than the coefficients of the low ESGDS, and the medium ESGDS samples.
  - **Anchor (Table V, p. 17, `table`, `parsed/tables/table_6.json`):**
    > Obs 1032 911 1943
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the raw PDF (pages 8, 16-18). Table I reports Hold Obs=1017 (15 missing vs 1032 for all other pre-2013 variables), yet Tables V and VI include Hold and report Obs=1032 (pre-2013) and 1943 (pooled) with no mention of imputation anywhere in the paper. Text misreports HighESG as 0.266 vs 0.166 in Table VI, and Table VI repeats Table V's Bsize coefficients identically.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
