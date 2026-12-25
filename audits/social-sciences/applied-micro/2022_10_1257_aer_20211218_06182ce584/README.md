# Audit Report: Social Media and Mental Health

## Executive Summary

- **Paper ID:** `10_1257_aer_20211218_06182ce584`
- **Status:** `completed`
- **Authors:** Luca Braghieri, Roee Levy, Alexey Makarin
- **Year:** 2022
- **Venue:** American Economic Review
- **Discipline:** Social Sciences
- **DOI:** `10.1257/aer.20211218`
- **Paper Type:** `quasi_experimental`
- **Identification Strategy:** Generalized difference-in-differences exploiting staggered rollout of Facebook across U.S. colleges (TWFE with college and survey-wave fixed effects; robustness via De Chaisemartin & d'Haultfoeuille estimator and length-of-exposure specification with college×survey-wave fixed effects).
- **Generated At:** 2026-12-24 00:58:19 UTC

### Models & Submissions

- **`extractor`:** `iceman-contributor`
- **`reviewer`:** `iceman-contributor`
- **`meta_reviewer`:** `iceman-contributor`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 0 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 0 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | medium: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 5.2 Baseline Results; Table 1 (table_2_2.json); Abstract/Introduction] (Tables: Table 1 (parsed/tables/table_2_2.json)): The staggered introduction of Facebook across U.S. colleges worsened student mental health, increasing the overall poor-mental-health index by about 0.085 standard deviations in the preferred specification.
  > The effect size on the index of poor mental health in our preferred specification, namely
the one that includes college rather than expansion-group fixed effects, is 0.085 standard deviation units.
- **`C2`** [Section 5.2 Heterogeneity; Figure 4 (text discussion)] (Tables: Figure 4 (referenced in text), Appendix Table A.5 (referenced in text)): The negative mental-health effects are strongest for students predicted to be most susceptible to mental illness, and for this group Facebook's introduction increased take-up of depression-related services (diagnosis, therapy, antidepressants).
  > The effects become more pronounced for individuals in the top quintile; in particular, the point estimate on the top quintile is relatively large in magnitude (0.06 standard
deviations) and more than twice as large as the point estimate on the bottom quintile. The additional heterogeneity estimate for the top quintile, with the first quintile as an omitted category,
is significant at the 5% level.30
- **`C3`** [Section 5.3 Effects Based on Length of Exposure to Facebook; Table 2 (table_3.json)] (Tables: Table 2 (parsed/tables/table_3.json)): Longer individual exposure to Facebook led to worse mental health outcomes, with five semesters of exposure associated with about a 0.12 standard-deviation worsening in the poor-mental-health index.
  > Specifically, for the average student, being exposed to Facebook for 5 semesters—the maximum length of exposure we observe in our data—leads to a worsening of the index of poor
mental health of approximately 0.12 standard deviation units.33
- **`C4`** [Section 6.1 Social Comparisons; Table 3 (table_4.json)] (Tables: Table 3 (parsed/tables/table_4.json)): Facebook increased students' perceptions of peers' alcohol consumption but had much smaller, statistically insignificant effects on students' own reported alcohol use, consistent with distorted social comparisons.
  > Table 3b shows that the effects on actual usage are substantially smaller than the
effect on perceptions, suggesting the effect on perceptions is not driven by a change in actual
behavior.
- **`C5`** [Section 5.5 Impaired Academic Performance; Figure 5 (text discussion)] (Tables: Figure 5 (referenced in text)): The mental-health deterioration after Facebook's introduction translated into worse self-reported academic performance due to mental-health-related impairments.
  > The number of students who reported that
depression/anxiety-disorder affected their academic performance increased by three percentage points over a baseline of 13%.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_8d3990d3191b` | `sample_drift` | `MEDIUM` | table:table_3 | max_N=389878 | min_analysis_N=316256 (-73622, -18.9%) | Unexplained sample size drop from 389878 (table:table_13) to 316256 (table:table_3): drop of 73622 observations (18.9%) with no nearby exclusion/attrition explanation. (`Observations [] = 389,878 (table:table_13) -> Observations [Index Symptoms Poor Mental Health] = 316,256 (table:table_3)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
