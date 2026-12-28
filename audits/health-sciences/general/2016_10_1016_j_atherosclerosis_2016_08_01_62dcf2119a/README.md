# Audit Report: 2016 ESC/EAS Guidelines for the Management of Dyslipidaemias

## Executive Summary

- **Paper ID:** `10_1016_j_atherosclerosis_2016_08_01_62dcf2119a`
- **Status:** `completed`
- **Authors:** Alberico Luigi Catapano, Ian M Graham, Guy DE BACKER, Olov Wiklund, M. John Chapman, Heinz Drexel, Arno Wilhelmus Hoes, Catriona Sian Jennings, Ulf Landmesser, Terje Rolf Pedersen, Željko Reiner, Gabriele Riccardi, Marja‐Riitta Taskinen, Lale S Tokgözoğlu, W. M. Monique Verschuren, Charalambos Vlachopoulos, David Wood, José Luis Zamorano
- **Year:** 2016
- **Venue:** Atherosclerosis
- **Discipline:** Health Sciences
- **DOI:** `10.1016/j.atherosclerosis.2016.08.018`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Consensus clinical practice guideline synthesizing epidemiological studies, RCTs, and meta-analyses (ESC/EAS Class of Recommendation and Level of Evidence grading).
- **Generated At:** 2026-12-28 22:15:51 UTC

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

- **`C1`** [Table 3 / Summary of recommendations] (Tables: table_3): For very high-risk patients, the guideline recommends an LDL-C target of <1.8 mmol/L (70 mg/dL) or a reduction of at least 50% if baseline LDL-C is between 1.8 and 3.5 mmol/L (70 and 135 mg/dL).
  > Very high-risk: LDL-C <1.8 mmol/L (70 mg/dL) or a reduction of at least 50% if the baselineb is between 1.8 and 3.5 mmol/L (70 and 135 mg/dL).
- **`C2`** [Table 3 / Summary of recommendations] (Tables: table_3): For high-risk patients, the guideline recommends an LDL-C target of <2.6 mmol/L (100 mg/dL).
  > High-risk: LDL-C <2.6 mmol/L (100
- **`C3`** [sec:7_7_2_efficacy_in_clinical_trials]: A cited meta-analysis of omega-3 fatty acids including 63,030 subjects from 20 trials reported no overall effect on composite CV events (RR 0.96, 95% CI 0.90 to 1.02, p=0.24).
  > One meta-analysis included 63 030 subjects from 20 trials and reported no overall effect of omega-3 fatty acids on composite CV events {relative risk [RR] 0.96 [95% confidence interval (CI) 0.90, 1.02]; P 1⁄4 0.24}

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_296b73d1a1dc` | `sample_drift` | `HIGH` | sec:7_7_2_efficacy_in_clinical_trials | max_N=534906 | min_analysis_N=30 (-534876, -100.0%) | Unexplained sample size drop from 534906 (sec:162_kastorini_cm_milionis_hj_esposito_k_giuglian) to 30 (sec:7_7_2_efficacy_in_clinical_trials): drop of 534876 observations (100.0%) with no nearby exclusion/attrition explanation. (`534,906 individuals (sec:162_kastorini_cm_milionis_hj_esposito_k_giuglian) -> 030 subjects (sec:7_7_2_efficacy_in_clinical_trials)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
