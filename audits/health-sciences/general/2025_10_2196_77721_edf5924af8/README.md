# Audit Report: Beyond Comparing Machine Learning and Logistic Regression in Clinical Prediction Modelling: Shifting from Model Debate to Data Quality

## Executive Summary

- **Paper ID:** `10_2196_77721_edf5924af8`
- **Status:** `completed`
- **Authors:** Yanan Hu, Xin Zhang, Valerie J. Slavin, Yitayeh Belsti, Sofonyas Abebaw Tiruneh, Emily Joy Callander, Joanne Enticott
- **Year:** 2025
- **Venue:** Journal of Medical Internet Research
- **Discipline:** Health Sciences
- **DOI:** `10.2196/77721`
- **PMCID:** `PMC12631085`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Narrative viewpoint/commentary synthesizing prior systematic reviews and methodological papers comparing statistical logistic regression and supervised machine learning on clinical tabular data (no new empirical dataset or statistical analysis).
- **Generated At:** 2026-12-28 22:11:11 UTC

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

- **`C1`** [Comparative Performance: What Was Already Known (sec:sec3)]: A 2019 meta-regression of 145 low-risk-of-bias comparisons between statistical LR and ML binary clinical prediction models on tabular data showed no AUROC benefit of ML over statistical LR, while 79% (56/71) of studies did not report calibration and only one reported clinical utility.
  > A 2019 meta-regression of 145 low-risk-of-bias comparisons between statistical LR and ML binary clinical prediction models on tabular data showed no performance benefit of ML over statistical LR [1].
- **`C2`** [Comparative Performance: What Was Already Known (sec:sec3)]: A 2023 systematic review reported that 73% of binary clinical prediction models using statistical LR had sample sizes below the recommended minimum threshold, and random forest may require more than 20 times the number of events per candidate predictor compared to statistical LR.
  > Notably, a 2023 systematic review reported that 73% of the binary clinical prediction models using statistical LR had sample sizes below the recommended minimum threshold [11].
- **`C3`** [No Free Lunch Theorem (sec:sec5); Policy and Research Recommendation (sec:sec6); Table 3] (Tables: table2, table3): Clinical tabular datasets often favor statistical LR over ML due to small-to-moderate sample sizes, high noise, low dimensionality, and binary outcomes, so research should shift from model debate toward data quality, curation, and transparent reporting.
  > Clinical tabular datasets often exhibit characteristics that tend to favor LR over ML models [9].

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
