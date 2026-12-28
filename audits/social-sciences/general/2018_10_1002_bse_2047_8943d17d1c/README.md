# Audit Report: Environmental, social and governance transparency and firm value

## Executive Summary

- **Paper ID:** `10_1002_bse_2047_8943d17d1c`
- **Status:** `completed`
- **Authors:** Ellen Pei‐yi Yu, Qian Guo, Bac Van Luu
- **Year:** 2018
- **Venue:** Business Strategy and the Environment
- **Discipline:** Social Sciences
- **DOI:** `10.1002/bse.2047`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Panel EGLS (period weights) quadratic regression for Tobin's Q on industry-adjusted ESG/environmental disclosure, plus cross-section random effects and 2SLS (instrumented by 3-year average EPS growth) for determinants of ESG disclosure
- **Generated At:** 2026-12-28 22:12:30 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 5 total (3 passed, 2 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 3 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 3 |
| Deterministic Forensics Flags | 3 |
| Flags by Severity | high: 3 |

### Extracted Load-Bearing Claims

- **`C1`** [Results - Section IV, Table 4, Figure 1] (Tables: table_6_2, table_7, table_8): ESG disclosure has a statistically significant U-shaped relationship with industry-adjusted Tobin's Q (Model 1: linear -0.0027**, quadratic +0.0130**), with the paper claiming a local minimum at 0.2077 (20.77/100) and a +1 SD increase raising Tobin's Q by 4.77% of the mean.
  > Therefore, the average score of ESG transparency is greater than a local minimum point at 0.2077, placing it on the righthand side of the U-shaped curve.
- **`C2`** [Results - Section IV, Table 4] (Tables: table_7, table_8): Environmental disclosure has no statistically significant linear or quadratic effect on industry-adjusted Tobin's Q in the subsample of 1444 firms with available environmental scores (Hypothesis 1(b) rejected).
  > Missing observations of Environmental disclosure reduce our sample size from 1996 firms to 1444 firms. Based on Model (3) and (4) shown in Table 4, Hypothesis 1(b) is rejected.
- **`C3`** [Abstract, Results - Section IV, Table 5, Table 10] (Tables: table_9, table_10): Firm-level determinants of ESG disclosure include larger firm size, higher R&D intensity, higher GDP per capita, lower corruption, and past financial performance (ROA in industry-adjusted EGLS models), while 2SLS tests suggest no endogeneity between ROA and ESG disclosure.
  > The regression results shown in the last two models (refer to Table 5) suggest that the higher ROA, the more ESG transparency (disclosure) in firms.
- **`C4`** [Section 4.1, Table 2, Table 3] (Tables: table_5, table_6_2): Descriptive statistics cover 1996 non-financial MSCI ACWI firms across 10 GICS sectors and 47 countries/territories over 2012-2016, including mean ESG score 0.3336 (SD 0.1605), Tobin's Q mean 0.0201, and R&D intensity max 133.2702 (SD 1.4161).
  > We employ a global dataset comprised of 1996 firms, which are selected from MSCI All Country World Index (ACWI).

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_2401125ab54f` | `grim` | `HIGH` | table:table_6_2 | M=0.2179 (N=1870) | nearest=0.2171,0.2176,0.2182,0.2187 | Mean 0.2179 is mathematically impossible for N=1870, items=1 (nearest valid means: 0.2171, 0.2176, 0.2182, 0.2187) (`Percentage of Women in Management (%): M=0.2179, N=1870`) |
| `flg_27df9ec8dd2d` | `grim` | `HIGH` | table:table_6_2 | M=0.3149 (N=6321) | nearest=0.3147,0.3148,0.3150,0.3151 | Mean 0.3149 is mathematically impossible for N=6321, items=1 (nearest valid means: 0.3147, 0.3148, 0.3150, 0.3151) (`(Environmental disclosure score/100): M=0.3149, N=6321`) |
| `flg_1abc811aafda` | `sample_drift` | `HIGH` | sec:table | max_N=1996 | min_analysis_N=87 (-1909, -95.6%) | Unexplained sample size drop from 1996 (sec:methods_2) to 87 (sec:table): drop of 1909 observations (95.6%) with no nearby exclusion/attrition explanation. (`1996 firms (sec:methods_2) -> 87 firms (sec:table)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [HIGH] U-shaped curve local minimum omits the factor of 2 (-a1/a2 instead of -a1/(2*a2)) (`tkt_a6687ff46c5f`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Section IV, the authors report that the U-shaped relationship between industry-adjusted ESG disclosure and Tobin's Q (Table 4 Model 1: linear a1 = -0.0027, quadratic a2 = 0.0130) reaches its local minimum at 0.2077 (20.77 out of 100). That value equals -a1/a2 (the non-zero root where a1*x + a2*x^2 = 0), omitting the factor of 2 from the first-order condition a1 + 2*a2*x = 0. The true local minimum is x* = -a1/(2*a2) = 0.1038 (10.38/100) for Model 1 and 0.1066 (10.66/100) for Model 2. In addition, the text compares this threshold directly to the unadjusted sample mean (0.3336) despite the regression using industry-adjusted ESG disclosure.

**Evidence Anchors:**
- **Location:** Section IV, Results for Table 4 (`text`, file `parsed/paper.md`)
> of ESG transparency is greater than a local minimum point at 0.2077, placing it on the righthand side of the U-shaped curve.
- **Location:** Table 4, ESG disclosure row (`table`, file `parsed/tables/table_7.json`)
> ESG disclosure | -0.0027** | -0.0029**
- **Location:** Table 4, (ESG disclosure)^2 row (`table`, file `parsed/tables/table_7.json`)
> (ESG disclosure)^2 | 0.0130**

**Math / Logic Trace:**

For f(x) = a1*x + a2*x^2 with a2 > 0, the derivative f'(x) = a1 + 2*a2*x = 0 gives vertex x* = -a1/(2*a2). Model 1: -(-0.0027)/(2*0.0130) = 0.1038 (10.38/100). Model 2: -(-0.0029)/(2*0.0136) = 0.1066 (10.66/100). By contrast, -(-0.0027)/0.0130 = 0.2077 is the non-zero root where f(x) = 0, not the turning point.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Section IV, the authors report that the U-shaped relationship between industry-adjusted ESG disclosure and Tobin's Q (Table 4 Model 1: linear a1 = -0.0027, quadratic a2 = 0.0130) reaches its local minimum at 0.2077 (20.77 out of 100). That value equals -a1/a2 (the non-zero root where a1*x + a2*x^2 = 0), omitting the factor of 2 from the first-order condition a1 + 2*a2*x = 0. The true local minimum is x* = -a1/(2*a2) = 0.1038 (10.38/100) for Model 1 and 0.1066 (10.66/100) for Model 2. In addition, the text compares this threshold directly to the unadjusted sample mean (0.3336) despite the regression using industry-adjusted ESG disclosure.
  - **Anchor (Section IV, Results for Table 4, `text`, `parsed/paper.md`):**
    > of ESG transparency is greater than a local minimum point at 0.2077, placing it on the righthand side of the U-shaped curve.
  - **Anchor (Table 4, ESG disclosure row, `table`, `parsed/tables/table_7.json`):**
    > ESG disclosure | -0.0027** | -0.0029**
  - **Anchor (Table 4, (ESG disclosure)^2 row, `table`, `parsed/tables/table_7.json`):**
    > (ESG disclosure)^2 | 0.0130**
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Section IV and Table 4. Model 1 coefficients (a1=-0.0027, a2=0.0130) yield a true vertex at -a1/(2*a2)=0.1038 (10.38/100), not 0.2077 (which is -a1/a2, the non-zero root). Model 2 yields vertex 0.1066. No footnote or appendix clarifies this factor-of-2 error.

### [HIGH] Single unwinsorized R&D intensity outlier (133.27) accounts for 99.1% of the variable's variance (`tkt_a7f95e4af12d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Table 3 reports R&D Intensity (%) with Mean = 0.0466, Minimum = 0.0000, Maximum = 133.2702, SD = 1.4161, and N = 8928. A single observation at 133.2702 alone forces the sample SD to be at least 1.4100—explaining 99.1% of the total reported variance (1.4161^2 = 2.005). No winsorization or outlier sensitivity check is reported even though R&D Intensity is a key regressor in Tables 4 and 5.

**Evidence Anchors:**
- **Location:** Table 3, R&D Intensity (%) row (`table`, file `parsed/tables/table_6_2.json`)
> R&D Intensity (%) | 0.0466 | 133.2702 | 0.0000 | 1.4161 | 8928

**Math / Logic Trace:**

Var(X) >= (x_max - mean)^2 / N = (133.2702 - 0.0466)^2 / 8928 = 1.9880. Total reported variance is SD^2 = 1.4161^2 = 2.0053. Thus one extreme observation generates at least 1.9880 / 2.0053 = 99.1% of the entire variance of R&D Intensity, and sqrt(1.9880) = 1.4100 vs reported SD = 1.4161.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Table 3 reports R&D Intensity (%) with Mean = 0.0466, Minimum = 0.0000, Maximum = 133.2702, SD = 1.4161, and N = 8928. A single observation at 133.2702 alone forces the sample SD to be at least 1.4100—explaining 99.1% of the total reported variance (1.4161^2 = 2.005). No winsorization or outlier sensitivity check is reported even though R&D Intensity is a key regressor in Tables 4 and 5.
  - **Anchor (Table 3, R&D Intensity (%) row, `table`, `parsed/tables/table_6_2.json`):**
    > R&D Intensity (%) | 0.0466 | 133.2702 | 0.0000 | 1.4161 | 8928
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified from Table 3: (133.2702 - 0.0466)^2 / 8928 = 1.9880 vs reported variance 1.4161^2 = 2.0053, proving a single observation accounts for at least 99.1% of the variable's variance with no winsorization or outlier check reported.

### [MEDIUM] Table 3 reports Tobin's Q (and liquidity/PB ratios) scaled down by 100x relative to Table 1 definition (`tkt_84c29788c98f`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Table 1 defines Tobin's Q as (market capitalization + liabilities + preferred equity + minority interests) / total assets, which must exceed total liabilities/assets and is normally around 1.5–2.5 for large-cap firms. Table 3 instead reports Mean = 0.0201, Minimum = 0.0038, and Maximum = 0.4339 (and similarly Current ratio mean = 0.0187, Quick ratio mean = 0.0123, PB ratio mean = 0.0484), all off by a factor of 100 from standard definitions.

**Evidence Anchors:**
- **Location:** Table 1, Tobin's Q definition (`table`, file `parsed/tables/table_3.json`)
> market capitalization + liabilities + preferred equity + minority interests
- **Location:** Table 3, Tobin's Q row (`table`, file `parsed/tables/table_6_2.json`)
> 0.0038 | 0.0182 | 9409
- **Location:** Table 3, Current ratio row (`table`, file `parsed/tables/table_6_2.json`)
> 0.0000 | 0.0288 | 9293

**Math / Logic Trace:**

Under the standard formula (market cap + liabilities + preferred + minority) / assets, a firm's mean Tobin's Q of 0.0201 (and min 0.0038) implies total liabilities + equity market value is only 2% (0.38%) of total assets, which is financially impossible. Multiplying by 100 yields plausible values: Tobin's Q mean=2.01 (range 0.38-43.39), Quick ratio mean=1.23, Current ratio mean=1.87, PB ratio mean=4.84.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Table 1 defines Tobin's Q as (market capitalization + liabilities + preferred equity + minority interests) / total assets, which must exceed total liabilities/assets and is normally around 1.5–2.5 for large-cap firms. Table 3 instead reports Mean = 0.0201, Minimum = 0.0038, and Maximum = 0.4339 (and similarly Current ratio mean = 0.0187, Quick ratio mean = 0.0123, PB ratio mean = 0.0484), all off by a factor of 100 from standard definitions.
  - **Anchor (Table 1, Tobin's Q definition, `table`, `parsed/tables/table_3.json`):**
    > market capitalization + liabilities + preferred equity + minority interests
  - **Anchor (Table 3, Tobin's Q row, `table`, `parsed/tables/table_6_2.json`):**
    > 0.0038 | 0.0182 | 9409
  - **Anchor (Table 3, Current ratio row, `table`, `parsed/tables/table_6_2.json`):**
    > 0.0000 | 0.0288 | 9293
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 1 and Table 3. Under the standard Tobin's Q formula given in Table 1, a mean of 0.0201 and minimum of 0.0038 are financially impossible and reflect a 100x downscaling consistent with Quick ratio (0.0123), Current ratio (0.0187), and PB ratio (0.0484).


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
