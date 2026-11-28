# Audit Report: The Impact of Corporate Sustainability on Organizational Processes and Performance

## Executive Summary

- **Paper ID:** `10_1287_mnsc_2014_1984_25e982fc30`
- **Status:** `completed`
- **Authors:** Robert G. Eccles, Ioannis Ioannou, George Serafeim
- **Year:** 2014
- **Venue:** Management Science
- **DOI:** `10.1287/mnsc.2014.1984`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Propensity score matching in 1993 (nearest-neighbor without replacement, exact industry/sector match, using log total assets, ROA, asset turnover, market-to-book ratio, and leverage as covariates) to pair 90 US firms that voluntarily adopted corporate sustainability policies by the early-to-mid 1990s (High Sustainability) with 90 control firms that adopted almost none (Low Sustainability). Downstream differences in 2009 organizational processes are evaluated via univariate difference tests and multivariate OLS/logistic regressions with sector (and year) fixed effects; long-run stock performance (1993-2010) is evaluated via Carhart four-factor portfolio regressions and cross-sectional alpha regressions with sector moderators, supplemented by accounting performance (ROA/ROE) and analyst earnings surprise (SUE/%FE) regressions.
- **Generated At:** 2026-11-28 23:17:58 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-hydrogen-medium`
- **`reviewer`:** `gemini-4-neon-high`
- **`meta_reviewer`:** `gemini-4-neon-high`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 2 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 2 |
| Deterministic Forensics Flags | 12 |
| Flags by Severity | medium: 12 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 3 (Corporate Governance), Table 2 (parsed table_3 and table_4)] (Tables: table_3, table_4): High Sustainability firms have distinct corporate governance structures: their boards of directors are more likely to hold formal responsibility for sustainability and establish a sustainability committee, and senior executive compensation is more likely to be linked to environmental, social, and external perception metrics.
  > Consistent with the results above, we find that firms in the High Sustainability group adopt significantly more of the mechanisms described in Panel A: the coefficient on High Sustainability is positive and significant (0.144, p-value=0.006).
- **`C2`** [Section 4 (Stakeholder Engagement), Table 3 (parsed table_5 and table_6)] (Tables: table_5, table_6): High Sustainability firms are significantly more likely to adopt stakeholder engagement practices across all three phases of the engagement process (prior to, during, and after engagement).
  > We find that High Sustainability firms are more likely to adopt practices of stakeholder engagement for all three phases of the process (prior to, during, and after) compared to Low Sustainability ones.
- **`C3`** [Section 5 (Time Horizon), Table 4 (parsed table_7 and table_8)] (Tables: table_7, table_8): High Sustainability firms exhibit a more long-term time horizon, reflected in a higher ratio of long-term to short-term keywords in analyst conference calls and a higher share of dedicated relative to transient institutional investors.
  > We find that High Sustainability firms are more likely to have conference call discussions with analysts whose content is relatively more long-term as opposed to short-term focused (1.08 vs. 0.96, Long-term vs. Short-term Discussion). In addition, High Sustainability firms are significantly more likely to attract dedicated rather than transient investors (-2.29 vs. -5.31, Long-term vs. Short-term Investors).
- **`C4`** [Section 6 (Measurement and Disclosure), Tables 5-6 (parsed table_9 through table_15)] (Tables: table_9, table_10, table_11, table_12, table_13, table_14, table_15): High Sustainability firms adopt significantly more nonfinancial performance measurement practices for employees and suppliers (though not customers), greater third-party assurance of sustainability reports, and higher quantity, global coverage, and integration of nonfinancial disclosure.
  > Consistent with the results above, we find that firms in the High Sustainability group adopt significantly more of the nonfinancial measurement practices described in Panels A-D: the coefficients on High Sustainability are positive and significant for Employees and Suppliers (but not for Customers), and the same is true for the assurance dimension.
- **`C5`** [Section 7 (Corporate Performance), Tables 7-9 (parsed table_16, table_17, table_18)] (Tables: table_16, table_17, table_18): Over 1993-2010, High Sustainability firms significantly outperform Low Sustainability firms in risk-adjusted stock returns (especially in B2C, brand-intensive, and natural-resource-intensive sectors), accounting profitability (ROA and ROE), and positive analyst earnings surprises.
  > Both figures document that firms in the High Sustainability group significantly outperform firms in the Low Sustainability group. Investing $1 in the beginning of 1993 in a value-weighted (equal-weighted) portfolio of High Sustainability firms would have grown to $22.6 ($14.3) by the end of 2010.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_31c654730048` | `table_math` | `MEDIUM` | table:table_11 | expected 100% | 91.50% | Percentage column 'Sustainability' in table_11 sums to 91.50% instead of 100% (tolerance ±0.55%). (`Column 'Sustainability' percentages (11 rows)`) |
| `flg_31fff3f7c946` | `table_math` | `MEDIUM` | table:table_3 | expected 100% | 178.70% | Percentage column 'col_3' in table_3 sums to 178.70% instead of 100% (tolerance ±0.25%). (`Column 'col_3' percentages (5 rows)`) |
| `flg_34d24d96b3b0` | `table_math` | `MEDIUM` | table:table_10 | expected 100% | 89.20% | Percentage column 'col_3' in table_10 sums to 89.20% instead of 100% (tolerance ±0.35%). (`Column 'col_3' percentages (7 rows)`) |
| `flg_4c5f48023717` | `table_math` | `MEDIUM` | table:table_9 | expected 100% | 291.20% | Percentage column 'col_3' in table_9 sums to 291.20% instead of 100% (tolerance ±0.20%). (`Column 'col_3' percentages (4 rows)`) |
| `flg_a70d36cb9b58` | `table_math` | `MEDIUM` | table:table_5 | expected 100% | 316.20% | Percentage column 'col_3' in table_5 sums to 316.20% instead of 100% (tolerance ±0.55%). (`Column 'col_3' percentages (11 rows)`) |
| `flg_af2691bc1bb3` | `table_math` | `MEDIUM` | table:table_11 | expected 100% | 266.10% | Percentage column 'col_3' in table_11 sums to 266.10% instead of 100% (tolerance ±0.55%). (`Column 'col_3' percentages (11 rows)`) |
| `flg_b3b57a4baf40` | `table_math` | `MEDIUM` | table:table_12 | expected 100% | 160.00% | Percentage column 'col_3' in table_12 sums to 160.00% instead of 100% (tolerance ±0.65%). (`Column 'col_3' percentages (13 rows)`) |
| `flg_b5bc58c46e0a` | `table_math` | `MEDIUM` | table:table_9 | expected 100% | 158.30% | Percentage column 'Sustainability' in table_9 sums to 158.30% instead of 100% (tolerance ±0.20%). (`Column 'Sustainability' percentages (4 rows)`) |
| `flg_b6460ce35dfd` | `table_math` | `MEDIUM` | table:table_5 | expected 100% | 45.90% | Percentage column 'Sustainability' in table_5 sums to 45.90% instead of 100% (tolerance ±0.55%). (`Column 'Sustainability' percentages (11 rows)`) |
| `flg_df0f4c550dc6` | `table_math` | `MEDIUM` | table:table_10 | expected 100% | 43.20% | Percentage column 'Sustainability' in table_10 sums to 43.20% instead of 100% (tolerance ±0.35%). (`Column 'Sustainability' percentages (7 rows)`) |
| `flg_eda2e0acdea3` | `table_math` | `MEDIUM` | table:table_3 | expected 100% | 76.80% | Percentage column 'Sustainability' in table_3 sums to 76.80% instead of 100% (tolerance ±0.25%). (`Column 'Sustainability' percentages (5 rows)`) |
| `flg_f2f1cbcd398d` | `table_math` | `MEDIUM` | table:table_12 | expected 100% | 55.40% | Percentage column 'Sustainability' in table_12 sums to 55.40% instead of 100% (tolerance ±0.65%). (`Column 'Sustainability' percentages (13 rows)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [HIGH] Mathematically impossible sample size (N = 2072 > 180 x 9 = 1620) in Table 6 Panel B global sustainability report logistic regression (`tkt_dd0d6afbaf8d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `gemini-4-neon-high`

**Summary:** In Table 6 Panel B (parsed table_15, Column 4: 'Sustainability report covers global activities'), the logistic regression reports N = 2072 observations for Thomson Reuters ASSET4 annual data over 2002-2010. Because the study's matched sample contains exactly 180 firms (90 High Sustainability + 90 Low Sustainability) and 2002-2010 spans 9 annual periods, the strict mathematical upper bound on firm-year observations is 180 x 9 = 1620. The reported N = 2072 exceeds this ceiling by 452 observations (+27.9%, requiring >= 11.51 annual observations per firm), directly undermining Claim C4's multivariate evidence on global sustainability report coverage.

**Evidence Anchors:**
- **Location:** Table 6 Panel B note (page 41) (`text`, file `parsed/paper.md`)
> Data for years 2002-2010 are used for the ―ESG Disclosure - Thomson
> Reuters‖ and ―Sustainability report covers global activities‖ analyses.
- **Location:** Table 6 Panel B (parsed table_15) (`table`, file `parsed/tables/table_15.json`)
> N | 464 |  | 1314 | 980 |  | 2072 | 180 |  | 180 |
- **Location:** Table 6 Panel B (parsed table_15) (`table`, file `parsed/tables/table_15.json`)
> High Sustainability | 8.618 | <.0001 | 9.759 <.0001 | 0.180 | 0.043 | 4.279 <0.001 | 5.395 | 0.031 | 4.143 | 0.028
- **Location:** Section 2, Footnote 3 (page 5) (`footnote`, file `parsed/paper.md`)
> Founded in 2003, ASSET4 was a privately held Swiss-based firm, acquired by Thomson Reuters in 2009. The firm
> collects data and scores firms on environmental and social dimensions since 2002.

**Math / Logic Trace:**

1. Study sample size: 90 High Sustainability + 90 Low Sustainability = 180 firms (Table 1 Panel B / table_2).
2. Source and frequency: Thomson Reuters ASSET4 provides annual firm-year ESG indicators beginning in 2002 (Footnote 3; Section 6, p. 16). Table 6 Panel B explicitly includes 'Year f.e. = Yes' and states: 'Data for years 2002-2010 are used for the "ESG Disclosure - Thomson Reuters" and "Sustainability report covers global activities" analyses.'
3. Strict upper bound: 2002 through 2010 inclusive is 2010 - 2002 + 1 = 9 years. Therefore, max possible firm-year observations = 180 firms * 9 years = 1,620.
4. Internal benchmark: The companion ASSET4 regression in Column 2 ('ESG Disclosure - Thomson Reuters') over the identical 2002-2010 window reports N = 1,314 (<= 1,620, averaging 7.30 years/firm). All other panel regressions in Tables 4B, 6B, and 9 also obey N <= 180 * num_years.
5. Violation: Column 4 ('Sustainability report covers global activities', OR = 4.279, p < 0.001) reports N = 2,072, exceeding the mathematical ceiling of 1,620 by +452 observations (+27.9%) and implying an average of 2072 / 180 = 11.51 annual observations per firm (at least 12 years even with 100% coverage, which also predates ASSET4's 2002 inception). This proves either inclusion of non-matched/duplicate firm-years in the logistic regression (corrupting standard errors and sample comparability) or a substantial reporting error in a headline Claim C4 table.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
uv run python verify_table6b_n2072.py
```
- **Observed Summary:** Verified 180 firms x 9 years (2002-2010) = 1620 max firm-years; companion ASSET4 model has N=1314 <= 1620, while 'Sustainability report covers global activities' reports N=2072 (+452 obs, +27.9% above ceiling).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-neon-high):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 6 Panel B (parsed table_15, Column 4: 'Sustainability report covers global activities'), the logistic regression reports N = 2072 observations for Thomson Reuters ASSET4 annual data over 2002-2010. Because the study's matched sample contains exactly 180 firms (90 High Sustainability + 90 Low Sustainability) and 2002-2010 spans 9 annual periods, the strict mathematical upper bound on firm-year observations is 180 x 9 = 1620. The reported N = 2072 exceeds this ceiling by 452 observations (+27.9%, requiring >= 11.51 annual observations per firm), directly undermining Claim C4's multivariate evidence on global sustainability report coverage.
  - **Anchor (Table 6 Panel B note (page 41), `text`, `parsed/paper.md`):**
    > Data for years 2002-2010 are used for the ―ESG Disclosure - Thomson
    > Reuters‖ and ―Sustainability report covers global activities‖ analyses.
  - **Anchor (Table 6 Panel B (parsed table_15), `table`, `parsed/tables/table_15.json`):**
    > N | 464 |  | 1314 | 980 |  | 2072 | 180 |  | 180 |
  - **Anchor (Table 6 Panel B (parsed table_15), `table`, `parsed/tables/table_15.json`):**
    > High Sustainability | 8.618 | <.0001 | 9.759 <.0001 | 0.180 | 0.043 | 4.279 <0.001 | 5.395 | 0.031 | 4.143 | 0.028
  - **Anchor (Section 2, Footnote 3 (page 5), `footnote`, `parsed/paper.md`):**
    > Founded in 2003, ASSET4 was a privately held Swiss-based firm, acquired by Thomson Reuters in 2009. The firm
    > collects data and scores firms on environmental and social dimensions since 2002.
  - **Verification Command (`analysis`):** `uv run python verify_table6b_n2072.py` (exit `0` — Verified 180 firms x 9 years (2002-2010) = 1620 max firm-years; companion ASSET4 model has N=1314 <= 1620, while 'Sustainability report covers global activities' reports N=2072 (+452 obs, +27.9% above ceiling).)
- **R2 — `meta_reviewer` (gemini-4-neon-high):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed via independent inspection of both the parsed tables and the raw PDF (page 41 / paper page 40, visual and text extraction) as well as all footnotes, table notes, and Section 6 text. Table 6 Panel B literally prints N = 2072 for Column 4 ('Sustainability report covers global activities') and explicitly specifies in its table note that 'Data for years 2002-2010 are used for the "ESG Disclosure - Thomson Reuters" and "Sustainability report covers global activities" analyses.' Footnote 3 confirms Thomson Reuters ASSET4 collects annual firm-year ESG data beginning in 2002 ('Every year, a firm receives a z-score for each of the pillars'), and Table 1 Panel B establishes the matched sample as exactly 90 Low + 90 High = 180 firms. Thus the strict mathematical ceiling for 2002-2010 (9 annual periods) is 180 x 9 = 1,620 firm-years. Every other panel regression in the manuscript obeys its firm-year ceiling (Table 4B: 830 and 980 <= 1260; Table 6B Bloomberg: 464 <= 1080; Table 6B companion ASSET4 ESG Disclosure: 1314 <= 1620; Table 6B Discussion: 980 <= 1260; Table 9 SUE/%FE: 2406 and 2680 <= 3240). No footnote, appendix, or discussion anywhere in the 47-page PDF explains N = 2072 (+452 observations, +27.9% above ceiling, >=11.51 annual observations/firm). Whether caused by a data-merge/sample-inclusion bug (e.g., running on unmatched firms or duplicated firm-years) or a major reporting error, this is an indisputable mathematical impossibility directly affecting Claim C4.
  - **Anchor (Table 6 Panel B note (PDF page 41 / paper page 40), `text`, `parsed/paper.md`):**
    > Data for years 2002-2010 are used for the ―ESG Disclosure - Thomson
    > Reuters‖ and ―Sustainability report covers global activities‖ analyses.
  - **Anchor (Section 2, Footnote 3 (page 5), `footnote`, `parsed/paper.md`):**
    > Every year, a firm receives a z-score for each of
    > the pillars, benchmarking its performance with the rest of the firms in the database.
  - **Anchor (Table 6 Panel B (parsed table_15), `table`, `parsed/tables/table_15.json`):**
    > N | 464 |  | 1314 | 980 |  | 2072 | 180 |  | 180 |
  - **Verification Command (`analysis`):** `uv run python meta_verify_r2.py` (exit `0` — Independently verified from raw PDF page 41 and table_15.json that Table 6B col 4 reports N=2072 for 2002-2010 ASSET4 annual data (> 180x9=1620 by +452 obs / +27.9%), while companion ASSET4 col 2 (N=1314) and all other panel regressions in Tables 4B, 6B, and 9 strictly obey N <= 180 x years.)

### [HIGH] Granularity proof of severe undisclosed differential attrition in 2009 SAM data (n_Low = 37, n_High = 74, N = 111) contradicting reported N = 180 across eight multivariate regressions (Tables 2, 3, 5, and 6) (`tkt_80877de8f7b9`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `grim_failure`
- **Opened By:** `reviewer` / `gemini-4-neon-high`

**Summary:** Integer-denominator granularity analysis of all 37 standard single-year (2009) SAM binary frequency items across Tables 2A, 3A, 5A, 5B, 5D, and 6A proves that the reported percentages cannot come from 90 Low and 90 High Sustainability firms: n = 90 fails granularity on 32/32 non-zero Low cells and 28/37 High cells (60/69 non-zero cells). Instead, High Sustainability has a unique valid denominator n_High = 74 (16/90 = 17.8% missing) and Low Sustainability has n_Low = 37 (53/90 = 58.9% missing; 0/32 non-zero items are odd multiples of 1/74, p = 2.33e-10 under n = 74), yielding N = 111 (or at most 148 even if n_Low were 74), with Table 5A EHS KPI rows further restricted to unique n_High = 62 and n_Low in {19, 38, 57, 76}. Despite zero disclosure of SAM missingness, non-response, or imputation anywhere in the 47-page manuscript, all eight multivariate regressions built directly on these 2009 SAM outcomes (Table 2B, Table 3B, all four columns of Table 5E, and Columns 5-6 of Table 6B) report N = 180. Under either complete-case estimation with misreported N (strongly indicated by Table 6B odds ratios matching 37-vs-74 rather than zero-imputed 90-vs-90) or undisclosed zero-imputation under 3.3x differential attrition, Claims C1, C2, and C4 are substantively affected.

**Evidence Anchors:**
- **Location:** Section 3 (page 8) (`text`, file `parsed/paper.md`)
> Table 2, Panel A shows the governance data items that SAM provided to us for fiscal year 2009,
> as they relate to the board of directors and the executives’ incentive systems.
- **Location:** Table 3 Panel A (parsed table_5) (`table`, file `parsed/tables/table_5.json`)
> Opportunities Risks Examination | 2.7% | 31.1% | <0.001
- **Location:** Table 3 Panel A (parsed table_5) (`table`, file `parsed/tables/table_5.json`)
> Stakeholder Identification | 10.8% | 45.9% | <0.001
- **Location:** Table 3 Panel B (parsed table_6) (`table`, file `parsed/tables/table_6.json`)
> N | 180 |
- **Location:** Table 2 Panel B (parsed table_4) (`table`, file `parsed/tables/table_4.json`)
> N | 180 |
- **Location:** Table 5 Panel E (parsed table_13) (`table`, file `parsed/tables/table_13.json`)
> N | 180 |  | 180 |  | 180 |  | 180 |
- **Location:** Table 6 Panel B (parsed table_15) (`table`, file `parsed/tables/table_15.json`)
> N | 464 |  | 1314 | 980 |  | 2072 | 180 |  | 180 |

**Math / Logic Trace:**

1. Single-year binary structure: Tables 2A, 3A, 5A-D, and 6A (last two rows) report fiscal-year-2009 binary adoption frequencies (% of firms) from SAM for the matched sample of <= 90 Low and <= 90 High Sustainability firms.
2. Exact denominator proof (37 standard SAM items across Table 2A [4 items], Table 3A [all 11 items], Table 5A [row 1], Table 5B [all 7 items], Table 5D [12 SAM items], and Table 6A [2 SAM items]):
   - Exhaustive search over all integer denominators n in [1, 90] requiring |round(k/n*100, 1) - reported| <= 0.05% gives a UNIQUE solution for High Sustainability across all 37 items (and independently within Table 3A, Table 5B, and Table 5D): n_High = 74 (max error 0.0459%, with 19/37 odd numerators k/74).
   - For Low Sustainability across all 37 items (and independently within Table 3A, Table 5B, and Table 5D), valid n in [1, 90] are only {37, 74} (max error 0.0216%). All 32 non-zero Low percentages are even multiples of 1/74 (0/32 odd multiples; exact binomial probability 2^-32 = 2.33e-10 under n_Low = 74, vs. 19/37 odd in High), pinpointing n_Low = 37.
   - Impossibility of n = 90: n = 90 fails granularity on 32/32 non-zero Low cells and 28/37 High cells (60/69 non-zero cells; e.g., 52.7% lies strictly between 47/90 = 52.2% and 48/90 = 53.3%; 14.9% lies between 13/90 = 14.4% and 14/90 = 15.6%; 2.7% lies between 2/90 = 2.2% and 3/90 = 3.3%). Even if n_Low were 74, total N <= 148 != 180.
   - Additional SAM subsets also exclude n = 90: Table 5A EHS KPI rows (77.4%, 64.5%, 95.2% High; 26.3%, 26.3%, 89.5% Low) yield unique n_High = 62 and n_Low in {19, 38, 57, 76}; Table 2A Sustainability committee (14.7% vs 40.9%) is impossible for n = 90 in both groups.
3. Direct contradiction with multivariate N = 180: All eight multivariate regressions using these exact 2009 SAM outcomes—Table 2B (table_4), Table 3B (table_6), Table 5E (table_13, all 4 columns), and Table 6B (table_15, cols 5-6)—report N = 180, with zero mention of SAM missingness, non-response, or imputation anywhere in the manuscript.
4. Quantitative evidence distinguishing complete-case misreporting vs. zero-imputation:
   - Table 6B cols 5-6 ('Social/Environmental Data Integrated in Financial Reports', 2009 logistic regressions, N = 180) report Odds Ratios of 5.395 (p = 0.031) and 4.143 (p = 0.028). Complete-case (37 vs 74) unadjusted ORs are (19/55)/(2/35) = 6.045 and (24/50)/(4/33) = 3.960, closely matching reported estimates, whereas zero-imputing the 53 missing Low and 16 missing High firms (90 vs 90) yields unadjusted ORs of (19/71)/(2/88) = 11.775 and (24/66)/(4/86) = 7.818 (nearly double).
   - Similarly, Table 3B OLS coef = 0.245 closely matches the complete-case 37-vs-74 univariate mean difference (0.2457) rather than the zero-imputed difference (0.2192).
   - Under EITHER explanation—(a) N = 180 falsely reported on complete-case N = 111 regressions with undisclosed 58.9% vs. 17.8% differential attrition that breaks the 1:1 matched-pair covariate balance of Table 1, OR (b) undisclosed zero-imputation of 53 missing Low firms vs. 16 missing High firms mechanically inflating treatment effects—this is a substantive empirical flaw affecting Claims C1, C2, and C4.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
uv run python verify_sam_granularity.py
```
- **Observed Summary:** Verified 37 standard 2009 SAM items imply unique n_High=74 and n_Low=37 (0/32 odd multiples of 1/74, p=2.33e-10; N=111), n=90 fails on 60/69 non-zero cells, Table 5A EHS rows imply unique n_High=62, yet all 8 multivariate SAM regressions report N=180; Table 6B ORs (5.395, 4.143) align with complete-case 37-vs-74 ORs (6.045, 3.960) rather than zero-imputed 90-vs-90 ORs (11.775, 7.818).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-neon-high):** `NEW` → `PROPOSED`
  - **Rationale:** Integer-denominator granularity analysis of all 37 standard single-year (2009) SAM binary frequency items across Tables 2A, 3A, 5A, 5B, 5D, and 6A proves that the reported percentages cannot come from 90 Low and 90 High Sustainability firms: n = 90 fails granularity on 32/32 non-zero Low cells and 28/37 High cells (60/69 non-zero cells). Instead, High Sustainability has a unique valid denominator n_High = 74 (16/90 = 17.8% missing) and Low Sustainability has n_Low = 37 (53/90 = 58.9% missing; 0/32 non-zero items are odd multiples of 1/74, p = 2.33e-10 under n = 74), yielding N = 111 (or at most 148 even if n_Low were 74), with Table 5A EHS KPI rows further restricted to unique n_High = 62 and n_Low in {19, 38, 57, 76}. Despite zero disclosure of SAM missingness, non-response, or imputation anywhere in the 47-page manuscript, all eight multivariate regressions built directly on these 2009 SAM outcomes (Table 2B, Table 3B, all four columns of Table 5E, and Columns 5-6 of Table 6B) report N = 180. Under either complete-case estimation with misreported N (strongly indicated by Table 6B odds ratios matching 37-vs-74 rather than zero-imputed 90-vs-90) or undisclosed zero-imputation under 3.3x differential attrition, Claims C1, C2, and C4 are substantively affected.
  - **Anchor (Section 3 (page 8), `text`, `parsed/paper.md`):**
    > Table 2, Panel A shows the governance data items that SAM provided to us for fiscal year 2009,
    > as they relate to the board of directors and the executives’ incentive systems.
  - **Anchor (Table 3 Panel A (parsed table_5), `table`, `parsed/tables/table_5.json`):**
    > Opportunities Risks Examination | 2.7% | 31.1% | <0.001
  - **Anchor (Table 3 Panel A (parsed table_5), `table`, `parsed/tables/table_5.json`):**
    > Stakeholder Identification | 10.8% | 45.9% | <0.001
  - **Anchor (Table 3 Panel B (parsed table_6), `table`, `parsed/tables/table_6.json`):**
    > N | 180 |
  - **Anchor (Table 2 Panel B (parsed table_4), `table`, `parsed/tables/table_4.json`):**
    > N | 180 |
  - **Anchor (Table 5 Panel E (parsed table_13), `table`, `parsed/tables/table_13.json`):**
    > N | 180 |  | 180 |  | 180 |  | 180 |
  - **Anchor (Table 6 Panel B (parsed table_15), `table`, `parsed/tables/table_15.json`):**
    > N | 464 |  | 1314 | 980 |  | 2072 | 180 |  | 180 |
  - **Verification Command (`analysis`):** `uv run python verify_sam_granularity.py` (exit `0` — Verified 37 standard 2009 SAM items imply unique n_High=74 and n_Low=37 (0/32 odd multiples of 1/74, p=2.33e-10; N=111), n=90 fails on 60/69 non-zero cells, Table 5A EHS rows imply unique n_High=62, yet all 8 multivariate SAM regressions report N=180; Table 6B ORs (5.395, 4.143) align with complete-case 37-vs-74 ORs (6.045, 3.960) rather than zero-imputed 90-vs-90 ORs (11.775, 7.818).)
- **R2 — `meta_reviewer` (gemini-4-neon-high):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed via independent granularity verification across all 47 pages of the raw PDF and all parsed tables. Full-text search of raw/paper.pdf confirms zero mention of SAM missingness, non-response, imputation, or reduced sample size anywhere in the manuscript, footnotes, table notes, or appendix (0 occurrences of 'missing', 'imput', 'non-response', 'nonresponse', 'responded', or '111'). Independent denominator search over n in [1, 90] confirms that across all 37 standard fiscal-year-2009 SAM binary items (Tables 2A, 3A, 5A row 1, 5B, 5D SAM items, and 6A cols 5-6), n_High = 74 is the unique valid denominator (max rounding error 0.0459%, 19/37 odd numerators) and n_Low in {37, 74} with 0/32 non-zero Low cells being odd multiples of 1/74 (exact p = 2^-32 = 2.33e-10 under n_Low = 74), proving n_Low = 37 (58.9% missing in Low vs. 17.8% missing in High; N = 111) and ruling out n = 90 on 60/69 non-zero cells. Furthermore, two independent checks strengthen the flaw beyond R1: (1) Table 5C (Suppliers, table_11) also exhibits pervasive variable SAM missingness, failing n = 90 on 6/6 non-zero Low cells and 9/11 non-zero High cells (e.g., 18.2%, 25.7%, 5.7%, 8.1% Low; 12.3%, 17.4%, 6.6%, 62.9%, 18.6%, 14.9% High), yet Table 5E Column 3 reports N = 180; and (2) in Table 6B Column 5 ('Social Data Integrated in Financial Reports', logistic regression with 29 sector fixed effects from Table 1A), the reported rates (5.4% Low, 25.7% High) yield only 2 + 19 = 21 positive outcomes (and even under hypothetical 90/90 denominators, only 5 + 23 = 28 < 29), so by the Pigeonhole Principle at least 8 sectors (or >=1 even under 90/90) have all-zero outcomes and suffer complete separation in standard MLE logistic regression, making N = 180 doubly impossible. Under either complete-case estimation with misreported N = 180 (strongly indicated by Table 6B odds ratios 5.395/4.143 matching complete-case 6.045/3.960 rather than zero-imputed 11.775/7.818, and Table 5E Employees OLS 0.174 vs. zero-imputed +0.428) or undisclosed zero-imputation under 3.3x differential attrition, Claims C1, C2, and C4 are substantively compromised.
  - **Anchor (Section 3 (page 8), `text`, `parsed/paper.md`):**
    > The SAM Questionnaires are distributed to the CEOs and heads of investor
    > relations of all the companies in the starting universe. The completed company questionnaire, signed by a
    > senior company representative, is the most important source of information for the assessment.
  - **Anchor (Table 6 Panel B note (PDF page 41 / paper page 40), `text`, `parsed/paper.md`):**
    > For the last two
    > analyses data from year 2009 are used.
  - **Anchor (Table 5 Panel C (parsed table_11), `table`, `parsed/tables/table_11.json`):**
    > EMS | 18.2% | 50.0% | <0.001
  - **Anchor (Table 6 Panel A (parsed table_14), `table`, `parsed/tables/table_14.json`):**
    > Social Data Integrated in Financial Reports | 5.4% | 25.7% | 0.008
  - **Anchor (Table 6 Panel B (parsed table_15), `table`, `parsed/tables/table_15.json`):**
    > N | 464 |  | 1314 | 980 |  | 2072 | 180 |  | 180 |
  - **Verification Command (`analysis`):** `uv run python meta_verify_r2.py` (exit `0` — Independently verified zero disclosure of missingness/imputation across all 47 PDF pages, exact granularity denominators (n_High=74, n_Low=37, N=111; Table 5C Suppliers failing n=90 on 6/6 Low and 9/11 High non-zero cells), and Pigeonhole separation in Table 6B col 5 (21 positive outcomes < 29 sector fixed effects) contradicting reported N=180 across all 8 multivariate SAM regressions.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
