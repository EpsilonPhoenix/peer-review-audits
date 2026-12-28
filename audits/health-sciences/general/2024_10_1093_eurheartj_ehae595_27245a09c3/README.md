# Audit Report: Prediction of incident atrial fibrillation using deep learning, clinical models, and polygenic scores

## Executive Summary

- **Paper ID:** `10_1093_eurheartj_ehae595_27245a09c3`
- **Status:** `completed`
- **Authors:** Gilbert Jabbour, Alexis Nolin-Lapalme, Olivier Tastet, Denis Corbin, Paloma Jordà, Achille Sowa, Jacques Delfrate, David Busseuil, Julie G. Hussin, Marie‐Pierre Dubé, Jean‐Claude Tardif, Léna Rivard, Laurent Macle, Julia Cadrin‐Tourigny, Paul Khairy, Robert Avram, Rafik Tadros
- **Year:** 2024
- **Venue:** European Heart Journal
- **Discipline:** Health Sciences
- **DOI:** `10.1093/eurheartj/ehae595`
- **PMCID:** `PMC11631091`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Retrospective cohort study developing and internally testing a deep learning model (ECG-AI) on Montreal Heart Institute sinus-rhythm ECGs (70/10/20 patient-level split, N = 145,323 patients, 669,782 ECGs) and externally validating on MIMIC-IV (N = 109,870 patients, 437,323 ECGs).
- **Generated At:** 2026-12-28 22:20:02 UTC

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

- **`C1`** [Abstract and Table 1] (Tables: ehae595_t1): The development cohort includes 669,782 ECGs from 145,323 patients (mean age 61 ± 15 years, 58% male), with 5-year incident AF in 15.6% (22,695 patients) and an ECG-AI AUC-ROC of 0.78.
  > A total of 669 782 ECGs from 145 323 patients were included.
- **`C2`** [Table 2] (Tables: ehae595_t2): The MHI Hospitalized cohort comprises 76,680 patients split into training (53,724), validation (7,685), and test (15,271) sets across 12 comorbidity rows.
  > Table 2: Detailed patient comorbidities for MHI Hospitalized group
- **`C3`** [Abstract and Table 1] (Tables: ehae595_t1): In the external validation cohort (MIMIC-IV, N = 109,870 patients, 437,323 ECGs, median follow-up 1.1 year), ECG-AI model performance remained consistent at AUC-ROC = 0.77.
  > In the external validation cohort (mean age 59 ± 18 years, 47% male, median follow-up 1.1 year), ECG-AI model performance remained consistent (AUC-ROC = .77).

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_4f4e1d4aaeca` | `sample_drift` | `HIGH` | sec:ehae595_s3_2 | max_N=870 | min_analysis_N=65 (-805, -92.5%) | Unexplained sample size drop from 870 (sec:ehae595_s3_5) to 65 (sec:ehae595_s3_2): drop of 805 observations (92.5%) with no nearby exclusion/attrition explanation. (`870 patients (sec:ehae595_s3_5) -> 065 patients (sec:ehae595_s3_2)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
