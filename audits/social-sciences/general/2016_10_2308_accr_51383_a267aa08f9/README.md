# Audit Report: Corporate Sustainability: First Evidence on Materiality

## Executive Summary

- **Paper ID:** `10_2308_accr_51383_a267aa08f9`
- **Status:** `completed`
- **Authors:** Mozaffar Khan, George Serafeim, Aaron S. Yoon
- **Year:** 2016
- **Venue:** The Accounting Review
- **Discipline:** Social Sciences
- **DOI:** `10.2308/accr-51383`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Observational calendar-time portfolio design: cross-sectional orthogonalization of changes in SASB-mapped MSCI KLD materiality/immateriality scores on changes in size, market-to-book, ROA, leverage and sector effects (Equations 3-4), quintile/quartile/decile portfolio sorts on the residuals, and Fama-French/Carhart/Pastor-Stambaugh five-factor calendar-time regressions over 249 months (April 1993-December 2013); no IV, RDD, DiD or exogenous shock
- **Generated At:** 2026-12-18 01:50:54 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 3 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 3 |
| Deterministic Forensics Flags | 8 |
| Flags by Severity | high: 1, medium: 7 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 1 Introduction, Section 4 Results (Materiality Index and Stock Returns), Abstract; Table 3] (Tables: table_8, table_9): Firms with good performance on material sustainability issues significantly outperform firms with poor performance on those issues in future risk-adjusted stock returns, consistent with material sustainability investments being shareholder-value enhancing.
  > Results indicate that firms with strong performance on material topics outperform firms with poor
- **`C2`** [Section 4 Results (Immateriality Index and Stock Returns), Abstract; Table 5] (Tables: table_11, table_12): Firms with good performance on immaterial sustainability issues do not significantly outperform (or underperform) firms with poor performance on those same issues, suggesting immaterial sustainability investments are at minimum not value-destroying and do not distinguish future stock performance.
  > In contrast, firms with strong performance on immaterial sustainability topics do not outperform firms
- **`C3`** [Section 4 Results (Materiality Index, Immateriality Index and Stock Returns); Table 6] (Tables: table_13): Firms with good performance on material issues and poor performance on immaterial issues (Material investment firms) perform best, outperforming firms with the reverse profile (Immaterial investment firms), firms investing in both, and firms investing in neither.
  > Material investment firms also outperform All investment firms by 4.05%.
- **`C4`** [Section 4 Results (Future Accounting Performance); Table 7] (Tables: table_14): Firms performing better on material sustainability issues exhibit better future accounting performance (changes in return-on-sales and sales growth, and similarly ROA/ROE untabulated) than firms performing poorly, over one to three years.
  > return-on-sales (ROS) and sales growth are more positive for the portfolio of firms performing better on
- **`C5`** [Section 4 Results, Table 4 robustness tests; Table 5 Panel B for immateriality] (Tables: table_10, table_12): The materiality stock-return result is robust to alternative factor models (three-factor and four-factor instead of five-factor) and to excluding firms involved in controversial 'sin' businesses.
  > The results are unchanged using these alternative factor models. We find a 3.84% and 3.98%

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_eb9ee59688d3` | `sample_drift` | `HIGH` | table:table_8 | max_N=647 | min_analysis_N=249 (-398, -61.5%) | Unexplained sample size drop from 647 (sec:methods_2) to 249 (table:table_8): drop of 398 observations (61.5%) with no nearby exclusion/attrition explanation. (`647 firms (sec:methods_2) -> N [Low Performance] = 249 (table:table_8)`) |
| `flg_1a84efcfd788` | `table_math` | `MEDIUM` | table:table_12 | expected 100% | 10.48% | Percentage column 'Low Performance' in table_12 sums to 10.48% instead of 100% (tolerance ±0.02%). (`Column 'Low Performance' percentages (4 rows)`) |
| `flg_1d5fc1c4b522` | `table_math` | `MEDIUM` | table:table_10 | expected 100% | 18.26% | Percentage column 'Low Performance' in table_10 sums to 18.26% instead of 100% (tolerance ±0.02%). (`Column 'Low Performance' percentages (4 rows)`) |
| `flg_3778fc1aa9e5` | `table_math` | `MEDIUM` | table:table_12 | expected 100% | 18.31% | Percentage column 'High Performance' in table_12 sums to 18.31% instead of 100% (tolerance ±0.02%). (`Column 'High Performance' percentages (4 rows)`) |
| `flg_4f76e120ebfd` | `table_math` | `MEDIUM` | table:table_12 | expected 100% | 25.16% | Percentage column 'Low Performance' in table_12 sums to 25.16% instead of 100% (tolerance ±0.02%). (`Column 'Low Performance' percentages (4 rows)`) |
| `flg_53f2448002a4` | `table_math` | `MEDIUM` | table:table_10 | expected 100% | 22.85% | Percentage column 'High Performance' in table_10 sums to 22.85% instead of 100% (tolerance ±0.02%). (`Column 'High Performance' percentages (4 rows)`) |
| `flg_8654403cc96f` | `table_math` | `MEDIUM` | table:table_12 | expected 100% | 11.63% | Percentage column 'High Performance' in table_12 sums to 11.63% instead of 100% (tolerance ±0.02%). (`Column 'High Performance' percentages (4 rows)`) |
| `flg_895141b3084a` | `table_math` | `MEDIUM` | table:table_10 | expected 100% | 33.16% | Percentage column 'High Performance' in table_10 sums to 33.16% instead of 100% (tolerance ±0.02%). (`Column 'High Performance' percentages (4 rows)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [HIGH] Table 5 significance statement contradicts its own statistics, and a null gap is treated as proof of no harm (`tkt_b0a674b070ca`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The text under Table 5 says none of the estimated alphas is statistically significant. In Table 5 Panel A, however, the equal-weighted low-immaterial portfolio has a t-statistic of 2.64 and the equal-weighted high-immaterial portfolio has a t-statistic of 1.80. Using the paper's own one-tailed thresholds with 243 degrees of freedom, those correspond to p-values of about 0.0044 and 0.0366, so both clear the 5% bar and the first also clears the 1% bar. The high-minus-low differences themselves (0.71% a year value-weighted and -1.49% a year equal-weighted, with no significance stars) are not significant, so a null difference can still be defended. What cannot be defended is the leap to saying immaterial investments are at a minimum not value-destroying: the paper reports no margin or confidence bound for the difference that would rule out economically meaningful harm, and the equal-weighted point difference is itself -1.49% a year.

**Evidence Anchors:**
- **Location:** Section 4, discussion of immateriality and Table 5 (`text`, file `parsed/paper.md`)
> None of the estimated alphas is statistically significant.
- **Location:** Table 5 Panel A, Intercept row (`table`, file `parsed/paper.md`)
> | Intercept | 0.0005 | 0.33 | 0.0011 | 0.91 | 0.0033 | 2.64 | 0.0021 | 1.80 |
- **Location:** Table 5 notes (`footnote`, file `parsed/paper.md`)
> less than 1, 2.5, and 5%, respectively.
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> minimum not value-destroying.

**Math / Logic Trace:**

Each Table 5 regression uses 249 monthly observations and six estimated parameters (intercept plus five factors), leaving 243 degrees of freedom. The paper's stars use one-tailed cutoffs of 1%, 2.5% and 5%, whose t critical values at 243 degrees of freedom are about 2.342, 1.970 and 1.651. The equal-weighted low-immaterial intercept t=2.64 exceeds the 1% cutoff (one-tailed p=0.0044) and the equal-weighted high-immaterial intercept t=1.80 exceeds the 5% cutoff (one-tailed p=0.0366). Hence the sentence claiming no estimated alpha is significant is false for the equal-weighted portfolios. Separately, the absence of stars on the high-minus-low differences only shows those differences were not detected as different from zero at the stated thresholds; without a reported standard error or confidence interval for the difference, and with an equal-weighted point difference of -1.49% per year, that null result does not establish that immaterial investment is harmless.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The text under Table 5 says none of the estimated alphas is statistically significant. In Table 5 Panel A, however, the equal-weighted low-immaterial portfolio has a t-statistic of 2.64 and the equal-weighted high-immaterial portfolio has a t-statistic of 1.80. Using the paper's own one-tailed thresholds with 243 degrees of freedom, those correspond to p-values of about 0.0044 and 0.0366, so both clear the 5% bar and the first also clears the 1% bar. The high-minus-low differences themselves (0.71% a year value-weighted and -1.49% a year equal-weighted, with no significance stars) are not significant, so a null difference can still be defended. What cannot be defended is the leap to saying immaterial investments are at a minimum not value-destroying: the paper reports no margin or confidence bound for the difference that would rule out economically meaningful harm, and the equal-weighted point difference is itself -1.49% a year.
  - **Anchor (Section 4, discussion of immateriality and Table 5, `text`, `parsed/paper.md`):**
    > None of the estimated alphas is statistically significant.
  - **Anchor (Table 5 Panel A, Intercept row, `table`, `parsed/paper.md`):**
    > | Intercept | 0.0005 | 0.33 | 0.0011 | 0.91 | 0.0033 | 2.64 | 0.0021 | 1.80 |
  - **Anchor (Table 5 notes, `footnote`, `parsed/paper.md`):**
    > less than 1, 2.5, and 5%, respectively.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > minimum not value-destroying.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. Each Table 5 regression has 249 months and 6 parameters, so 243 degrees of freedom. On the paper's own one-tailed 1%/2.5%/5% star scale (critical t about 2.342/1.970/1.651), the equal-weighted low-immaterial intercept t=2.64 gives one-tailed p=0.0044 and the equal-weighted high-immaterial intercept t=1.80 gives p=0.0366, contradicting the unqualified sentence that none of the estimated alphas is significant; t=2.64 is significant even two-tailed (p=0.0088), so the contradiction does not depend on the one-tailed convention. The high-minus-low differences carry no stars and no standard error, confidence interval, or equivalence bound is reported anywhere in the text, footnotes, or tables, while the equal-weighted point difference is -1.49% a year, so 'not significant' cannot support the abstract/introduction claim that immaterial investment is at a minimum not value-destroying. No discussion, limitation, footnote, or appendix text answers either point. The null-difference result itself can stand; the false significance sentence and the no-harm leap cannot.
  - **Anchor (Section 4, discussion of immateriality and Table 5, `text`, `parsed/paper.md`):**
    > None of the estimated alphas is statistically significant.
  - **Anchor (Table 5 Panel A, Intercept row, `table`, `parsed/paper.md`):**
    > | Intercept | 0.0005 | 0.33 | 0.0011 | 0.91 | 0.0033 | 2.64 | 0.0021 | 1.80 |
  - **Anchor (Table 5 notes, `footnote`, `parsed/paper.md`):**
    > less than 1, 2.5, and 5%, respectively.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > minimum not value-destroying.

### [HIGH] The February 2014 materiality list is applied to portfolios from 1993 to 2013 that are described as implementable (`tkt_387ccbf20690`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper says SASB had produced guidance for six sectors by February 2014, and that guidance supplies the material-versus-immaterial classification used throughout. The portfolio regressions, however, run from April 1993 to December 2013 (249 months), and the paper justifies forming portfolios at the end of March as allowing an implementable trading strategy, citing only the release timing of the underlying sustainability scores and financial statements. A February 2014 classification was not available to an investor forming portfolios in 1993, 2000 or even December 2013. The historical association with issues later classed as material can still be described, and underlying industry materiality may be fairly stable, but the implementable-strategy framing and the conclusion that the standard-setting effort successfully separates material from immaterial information are weakened because the classification was built after the sample, in a process that itself gathered financial-impact evidence over that era.

**Evidence Anchors:**
- **Location:** Section 3.1 (`text`, file `parsed/paper.md`)
> By February 2014, SASB had produced guidance for six sectors (out of a total of 10) that include
- **Location:** Table 5 notes (same period used for Tables 3 and 6) (`footnote`, file `parsed/paper.md`)
> months from April 1993 to December 2013.
- **Location:** Section 3.4, portfolio formation (`text`, file `parsed/paper.md`)
> portfolios at the end of March to allow an implementable trading strategy.
- **Location:** Appendix II (`appendix`, file `parsed/paper.md`)
> The financial impact test uses a value framework developed by McKinsey

**Math / Logic Trace:**

The regression window is April 1993 through December 2013 inclusive: (2013-1993)*12 + (12-4+1) = 249 months, matching the reported count. The SASB guidance milestone stated in the paper is February 2014, which is 250 months after April 1993 and 2 months after December 2013. Therefore all 249 sample months end before the stated guidance date. A strategy described as implementable on the basis of end-of-March portfolio formation could not have used a classification first produced by February 2014 during any of those 249 months. This timing gap undermines the contemporaneous tradability interpretation; it does not by itself prove the measured historical association is zero.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper says SASB had produced guidance for six sectors by February 2014, and that guidance supplies the material-versus-immaterial classification used throughout. The portfolio regressions, however, run from April 1993 to December 2013 (249 months), and the paper justifies forming portfolios at the end of March as allowing an implementable trading strategy, citing only the release timing of the underlying sustainability scores and financial statements. A February 2014 classification was not available to an investor forming portfolios in 1993, 2000 or even December 2013. The historical association with issues later classed as material can still be described, and underlying industry materiality may be fairly stable, but the implementable-strategy framing and the conclusion that the standard-setting effort successfully separates material from immaterial information are weakened because the classification was built after the sample, in a process that itself gathered financial-impact evidence over that era.
  - **Anchor (Section 3.1, `text`, `parsed/paper.md`):**
    > By February 2014, SASB had produced guidance for six sectors (out of a total of 10) that include
  - **Anchor (Table 5 notes (same period used for Tables 3 and 6), `footnote`, `parsed/paper.md`):**
    > months from April 1993 to December 2013.
  - **Anchor (Section 3.4, portfolio formation, `text`, `parsed/paper.md`):**
    > portfolios at the end of March to allow an implementable trading strategy.
  - **Anchor (Appendix II, `appendix`, `parsed/paper.md`):**
    > The financial impact test uses a value framework developed by McKinsey
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified, with the ticket's own caveat preserved. April 1993 to December 2013 inclusive is 249 months, matching the reported N, and the paper's SASB milestone is February 2014, 2 months after the sample ends and 250 months after it begins, so every sample month precedes the stated guidance date. The introduction itself calls the SASB guidance 'recently-available', and the only justification offered for calling the end-of-March portfolios an implementable trading strategy cites the release timing of the KLD scores and financial statements, never the availability of the SASB material/immaterial classification that defines the portfolios. Appendix II shows SASB's classification process gathered financial-impact evidence (sell-side research, transcripts, case studies, news) rather than being a timeless industry fact observable in 1993. No discussion, limitation, footnote, or appendix qualifies this timing problem. This does not prove the historical association with later-classed material issues is zero, and underlying industry materiality may be persistent, but the contemporaneous implementable-strategy framing and the conclusion that the standard-setting effort successfully separates material from immaterial information for investment are weakened exactly as the ticket states, so it is confirmed rather than challenged.
  - **Anchor (Section 3.1, `text`, `parsed/paper.md`):**
    > By February 2014, SASB had produced guidance for six sectors (out of a total of 10) that include
  - **Anchor (Table 5 notes (same period used for Tables 3 and 6), `footnote`, `parsed/paper.md`):**
    > months from April 1993 to December 2013.
  - **Anchor (Section 3.4, portfolio formation, `text`, `parsed/paper.md`):**
    > portfolios at the end of March to allow an implementable trading strategy.
  - **Anchor (Section 1 Introduction, `text`, `parsed/paper.md`):**
    > recently-available industry-specific guidance on materiality from SASB
  - **Anchor (Appendix II, `appendix`, `parsed/paper.md`):**
    > The financial impact test uses a value framework developed by McKinsey

### [MEDIUM] Results prose misstates Table 3 ranges and Table 4 outperformance figures (`tkt_80be9f8f5343`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Three prose statements do not match the tables they describe. First, the text says the top material portfolio alphas in Table 3 range from about 3% to about 8% a year; the six reported top-portfolio alphas actually run from 2.85% to 5.76% (the roughly 8% figure is a high-minus-low difference, not a top-portfolio alpha). Second, the text says value-weighted alphas are slightly higher than equal-weighted alphas, but in Table 3 every value-weighted low and high alpha is lower than its equal-weighted counterpart; it is the value-weighted high-minus-low differences that are larger. Third, for Table 4 the text calls 3.84% and 3.98% the value-weighted outperformance, but those are the high-portfolio alphas; the value-weighted high-minus-low differences are 4.68% and about 4.70%, while the equal-weighted figures quoted in the same sentence (2.84% and 3.67%) really are differences. The tables' own difference rows reconcile with their entries to within 0.01-0.02 percentage points of rounding, and the significance pattern is unchanged, so this is a reporting error rather than a result-changing one.

**Evidence Anchors:**
- **Location:** Section 4, discussion of Table 3 (`text`, file `parsed/paper.md`)
> specifications in Panels A and B of Table 3, ranging from about 3% to about 8% annualized.
- **Location:** Section 4, discussion of Table 3 (`text`, file `parsed/paper.md`)
> The value-weighted alphas are slightly higher than equal-weighted alphas for equivalent
- **Location:** Table 3 Panel A, Annualized Alpha row (`table`, file `parsed/paper.md`)
> | Annualized Alpha | -1.59% |  | 3.39% |  | -0.15% |  | 2.85% |  | -3.30% |  | 5.56% |  |
- **Location:** Table 3 Panel B, Annualized Alpha row (`table`, file `parsed/paper.md`)
> | Annualized Alpha | 1.86% |  | 5.24% |  | 2.85% |  | 4.29% |  | 2.13% |  | 5.76% |  |
- **Location:** Section 4, discussion of Table 4 robustness (`text`, file `parsed/paper.md`)
> We find a 3.84% and 3.98%
- **Location:** Section 4, discussion of Table 4 robustness (`text`, file `parsed/paper.md`)
> outperformance is 2.84% and 3.67% on a three- and four-factor model respectively using equal-weighted
- **Location:** Table 4, alternative factor models (`table`, file `parsed/paper.md`)
> | 3-factor alpha | -0.84% | 3.84% | 4.68%** | 1.72% | 4.56% | 2.84%* |
- **Location:** Table 4, alternative factor models (`table`, file `parsed/paper.md`)
> | 4-factor alpha | -0.71% | 3.98% | 4.70%** | 2.63% | 6.30% | 3.67%** |

**Math / Logic Trace:**

Table 3 top-portfolio alphas are 3.39%, 2.85% and 5.56% (value-weighted) and 5.24%, 4.29% and 5.76% (equal-weighted), so the range is 2.85% to 5.76%, not about 3% to about 8%. Value-weighted minus equal-weighted top alphas are -1.85, -1.44 and -0.20 percentage points, and for the low portfolios -3.45, -3.00 and -5.43, so value-weighted alphas are lower in all six comparisons; only the differences (4.98 vs 3.38, 3.00 vs 1.44, about 8.85 vs about 3.64) are larger value-weighted. In Table 4, value-weighted high-minus-low equals 3.84-(-0.84)=4.68% for the three-factor model and 3.98-(-0.71)=4.69% from rounded entries (4.70% as reported) for the four-factor model, whereas the prose labels the high alphas 3.84% and 3.98% themselves as outperformance. The equal-weighted figures in the same sentence, 4.56-1.72=2.84% and 6.30-2.63=3.67%, are genuine differences, confirming the two halves of the sentence use different definitions.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Three prose statements do not match the tables they describe. First, the text says the top material portfolio alphas in Table 3 range from about 3% to about 8% a year; the six reported top-portfolio alphas actually run from 2.85% to 5.76% (the roughly 8% figure is a high-minus-low difference, not a top-portfolio alpha). Second, the text says value-weighted alphas are slightly higher than equal-weighted alphas, but in Table 3 every value-weighted low and high alpha is lower than its equal-weighted counterpart; it is the value-weighted high-minus-low differences that are larger. Third, for Table 4 the text calls 3.84% and 3.98% the value-weighted outperformance, but those are the high-portfolio alphas; the value-weighted high-minus-low differences are 4.68% and about 4.70%, while the equal-weighted figures quoted in the same sentence (2.84% and 3.67%) really are differences. The tables' own difference rows reconcile with their entries to within 0.01-0.02 percentage points of rounding, and the significance pattern is unchanged, so this is a reporting error rather than a result-changing one.
  - **Anchor (Section 4, discussion of Table 3, `text`, `parsed/paper.md`):**
    > specifications in Panels A and B of Table 3, ranging from about 3% to about 8% annualized.
  - **Anchor (Section 4, discussion of Table 3, `text`, `parsed/paper.md`):**
    > The value-weighted alphas are slightly higher than equal-weighted alphas for equivalent
  - **Anchor (Table 3 Panel A, Annualized Alpha row, `table`, `parsed/paper.md`):**
    > | Annualized Alpha | -1.59% |  | 3.39% |  | -0.15% |  | 2.85% |  | -3.30% |  | 5.56% |  |
  - **Anchor (Table 3 Panel B, Annualized Alpha row, `table`, `parsed/paper.md`):**
    > | Annualized Alpha | 1.86% |  | 5.24% |  | 2.85% |  | 4.29% |  | 2.13% |  | 5.76% |  |
  - **Anchor (Section 4, discussion of Table 4 robustness, `text`, `parsed/paper.md`):**
    > We find a 3.84% and 3.98%
  - **Anchor (Section 4, discussion of Table 4 robustness, `text`, `parsed/paper.md`):**
    > outperformance is 2.84% and 3.67% on a three- and four-factor model respectively using equal-weighted
  - **Anchor (Table 4, alternative factor models, `table`, `parsed/paper.md`):**
    > | 3-factor alpha | -0.84% | 3.84% | 4.68%** | 1.72% | 4.56% | 2.84%* |
  - **Anchor (Table 4, alternative factor models, `table`, `parsed/paper.md`):**
    > | 4-factor alpha | -0.71% | 3.98% | 4.70%** | 2.63% | 6.30% | 3.67%** |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed from Tables 3 and 4. The six top-portfolio annualized alphas are 3.39%, 2.85%, 5.56% (value-weighted) and 5.24%, 4.29%, 5.76% (equal-weighted), a range of 2.85% to 5.76%, not about 3% to about 8%; the roughly 8% figure is the value-weighted decile high-minus-low difference (8.85%). Value-weighted minus equal-weighted alphas are negative in all six low/high comparisons (top: -1.85, -1.44, -0.20 points; low: -3.45, -3.00, -5.43), so the claim that value-weighted alphas are slightly higher is reversed; only the high-minus-low differences are larger value-weighted. In Table 4 the value-weighted high-minus-low differences are 3.84-(-0.84)=4.68% and 3.98-(-0.71)=4.69% (4.70% as reported from unrounded values), yet the prose labels the high alphas 3.84% and 3.98% themselves as outperformance, while the equal-weighted figures in the same passage, 2.84% and 3.67%, really are differences (4.56-1.72 and 6.30-2.63). The tables' own difference rows reconcile to within rounding and no significance conclusion changes, supporting the ticket's minor tier: a reporting error in the prose, not a result-changing error.
  - **Anchor (Section 4, discussion of Table 3, `text`, `parsed/paper.md`):**
    > specifications in Panels A and B of Table 3, ranging from about 3% to about 8% annualized.
  - **Anchor (Section 4, discussion of Table 3, `text`, `parsed/paper.md`):**
    > The value-weighted alphas are slightly higher than equal-weighted alphas for equivalent
  - **Anchor (Table 3 Panel A, Annualized Alpha row, `table`, `parsed/paper.md`):**
    > | Annualized Alpha | -1.59% |  | 3.39% |  | -0.15% |  | 2.85% |  | -3.30% |  | 5.56% |  |
  - **Anchor (Table 3 Panel B, Annualized Alpha row, `table`, `parsed/paper.md`):**
    > | Annualized Alpha | 1.86% |  | 5.24% |  | 2.85% |  | 4.29% |  | 2.13% |  | 5.76% |  |
  - **Anchor (Section 4, discussion of Table 4 robustness, `text`, `parsed/paper.md`):**
    > We find a 3.84% and 3.98%
  - **Anchor (Section 4, discussion of Table 4 robustness, `text`, `parsed/paper.md`):**
    > outperformance is 2.84% and 3.67% on a three- and four-factor model respectively using equal-weighted
  - **Anchor (Table 4, alternative factor models, `table`, `parsed/paper.md`):**
    > | 3-factor alpha | -0.84% | 3.84% | 4.68%** | 1.72% | 4.56% | 2.84%* |
  - **Anchor (Table 4, alternative factor models, `table`, `parsed/paper.md`):**
    > | 4-factor alpha | -0.71% | 3.98% | 4.70%** | 2.63% | 6.30% | 3.67%** |


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
