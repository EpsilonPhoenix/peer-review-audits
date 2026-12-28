# Audit Report: Machine learning based prediction models for cardiovascular disease risk using electronic health records data: systematic review and meta-analysis

## Executive Summary

- **Paper ID:** `10_1093_ehjdh_ztae080_b723215973`
- **Status:** `completed`
- **Authors:** Tianyi Liu, Andrew J. Krentz, Lei Lü, Vasa Ćurčin
- **Year:** 2024
- **Venue:** European Heart Journal - Digital Health
- **Discipline:** Physical Sciences
- **DOI:** `10.1093/ehjdh/ztae080`
- **PMCID:** `PMC11750195`
- **Paper Type:** `meta_analysis`
- **Identification Strategy:** PRISMA systematic review and random-effects meta-analysis of pooled c-statistic/AUROC across ML and conventional CVD primary-prevention prediction models using EHR data (2010-2024)
- **Generated At:** 2026-12-28 21:54:55 UTC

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
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Results (sec:ztae080_s3_1, sec:ztae080_s3_2) and Table 4 (ztae080_t4)] (Tables: ztae080_t4): 21 studies were included from 1,551 identified records and 160 full texts reviewed, spanning 2016-2024 with sample sizes averaging 470,965 patients (range 13,782 to 3,661,932).
  > In total, we identified 1551 publications, reviewed 160 full texts, and finally included 21 studies.
- **`C2`** [Results, Risk of bias in studies (sec:ztae080_s3_3)]: PROBAST assessment rated 16 (34.5%) ML models at high risk of bias (13, 28.3% in analysis; 6, 13.0% in predictors); applicability was acceptable for 41 (89.1%), unclear for 1 (2.2%), and high concern for 4 (8.7%), implying a denominator of 46 models.
  > As shown in Figure 3, we identified 16 (34.5%) ML models with a high risk of bias, mainly due to issues in the analysis domain (13 models, 28.3%)
- **`C3`** [Results, Meta-analysis (sec:ztae080_s3_4)] (Tables: ztae080_t5): After deduplication to avoid double counting, 32 ML models (from 45 retrieved) and 26 baseline conventional models (from 35 retrieved) were retained for random-effects meta-analysis.
  > In total, we retrieved 45 ML models along with 35 baseline conventional models from selected studies, as shown in Table 5
- **`C4`** [Results, Meta-analysis (sec:ztae080_s3_4) and Table 5 (ztae080_t5)] (Tables: ztae080_t5): Pooled random-effects AUCs showed RF (0.865, 95% CI 0.812-0.917) and DL (0.847, 0.766-0.927) leading, with overall ML (0.815, 0.787-0.842) and ensemble (0.820, 0.790-0.850) outperforming conventional baselines (0.765, 0.734-0.796).
  > We observe that ML models generally (0.815, 95% CI: 0.787–0.842), especially ensemble methods (0.820, 95% CI: 0.790–0.850), perform better than conventional baselines (0.765, 95% CI: 0.734–0.796).
- **`C5`** [Results, Meta-analysis (sec:ztae080_s3_4) and Table 5 (ztae080_t5)] (Tables: ztae080_t5): All pooled model subgroups exhibited extreme heterogeneity (I^2 between 93.22% and 99.99%), and Egger's test flagged potential publication bias for Ensemble (P=0.0496) and Conventional (P=0.0096) subgroups.
  > For the publication bias comparison, the ensemble and conventional model subgroups showed significant publication bias risks (P-values of 0.0496 and 0.0096, respectively), as indicated by Egger’s test.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_23dfca45757e` | `sample_drift` | `HIGH` | sec:ztae080_s3_4 | max_N=965 | min_analysis_N=32 (-933, -96.7%) | Unexplained sample size drop from 965 (sec:ztae080_s3_2) to 32 (sec:ztae080_s3_4): drop of 933 observations (96.7%) with no nearby exclusion/attrition explanation. (`965 patients (sec:ztae080_s3_2) -> n = 32 (sec:ztae080_s3_4)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
