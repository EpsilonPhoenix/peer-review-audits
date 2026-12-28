# Audit Report: Cluster-robust inference: A guide to empirical practice

## Executive Summary

- **Paper ID:** `10_1016_j_jeconom_2022_04_001_6266610e66`
- **Status:** `completed`
- **Authors:** James G. MacKinnon, Morten Ørregaard Nielsen, Matthew D. Webb
- **Year:** 2022
- **Venue:** Journal of Econometrics
- **Discipline:** Social Sciences
- **DOI:** `10.1016/j.jeconom.2022.04.001`
- **arXiv ID:** `2205.03285`
- **Paper Type:** `methodological`
- **Identification Strategy:** Two-way fixed effects OLS panel/cross-section regression (state and year fixed effects, eq. 40) with alternative cluster-robust variance estimators (HC1, CV1, CV3, two-way CV1) and wild cluster restricted (WCR) bootstrap; simulation-based placebo regressions and score-variance tests.
- **Generated At:** 2026-12-28 21:48:47 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 0 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 0 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 8, Table 1 (p. 22)] (Tables: Table 1 (table_2.json)): Clustering at the state-year level makes all three minimum-wage coefficients statistically significant (WCR bootstrap p-values 0.0005 to 0.0145), whereas clustering at the state or region level renders the employment effect insignificant (state CV1 t = -1.3679, p = 0.1775, WCR p = 0.2141; region CV1 t = -1.0230, WCR p = 0.3826).
  > When we instead cluster at the state-year level, the t-statistics become smaller, especially for the employment model. Nevertheless, clustering at this level still leads us to conclude that all three coefficients are significant, with WCR bootstrap P values ranging from 0.0005 to 0.0145. However, some of our conclusions change radically when we cluster at the state or region levels.
- **`C2`** [Section 8, Table 1 (p. 22)] (Tables: Table 1 (table_2.json)): Minimum wage increases are associated with a statistically significant decrease in hours worked under state clustering (5% level) and a significant increase in student enrollment across all clustering levels, while employment effects are negative but statistically insignificant under state or region clustering.
  > We tentatively conclude that an increase in the minimum wage is associated with a significant decrease in hours worked and a significant increase in the likelihood of being a student.
- **`C3`** [Section 8, Table 2 (p. 23)] (Tables: Table 2 (table_3.json)): Score-variance tests strongly reject independence and state-year clustering in favor of state clustering for all three outcomes; against region clustering, they marginally favor region for hours (bootstrap p = 0.2662 vs state-year vs region p = 0.0279) and favor state for employment (bootstrap p = 0.0410) and student (bootstrap p = 0.5497).
  > For the hours model, the score-variance tests marginally favor region clustering over state clustering, but, for the employment and student models, they clearly favor state clustering.
- **`C4`** [Section 8.1, Table 3 (p. 24)] (Tables: Table 3 (table_4.json)): State-year and state clusters are severely unbalanced: with G = 765 state-year clusters, effective cluster count G*_beta(0) is only 79.4 (hours) and 66.0 (employment/student), roughly 10 to 12 times smaller than G; for G = 51 state clusters, G*_beta(0) is 16.2 and 13.1 respectively.
  > Although there are G = 765 clusters, the effective number G∗
β(0) is smaller than G by a factor of roughly 10 to 12.
- **`C5`** [Section 8.2, Table 4 (p. 26)] (Tables: Table 4 (table_5.json)): In placebo regressions (10,000 simulations at nominal 5% level), no clustering (HC1: 21.7%-62.3%) and state-year clustering (10.0%-32.2%) severely over-reject; state-level CV1 also over-rejects (6.5%-10.0%), while state-level CV3 (4.8%-6.6%) and WCR bootstrap (4.6%-5.8%) achieve near-nominal rejection rates.
  > The placebo-regression results in Table 4 are largely consistent with those of the score-variance tests. They suggest that the CV3 and classic WCR bootstrap results with state-level clustering in Table 1 can probably be relied upon, but that the results without clustering or with state-year clustering should not be believed.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
