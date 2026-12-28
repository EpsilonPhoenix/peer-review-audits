# Audit Report: On the Sensitivity of Field Reconstruction and Prediction Using Empirical Orthogonal Functions Derived from Gappy Data

## Executive Summary

- **Paper ID:** `10_1175_jcli_d_13_00089_1_1fa21353ab`
- **Status:** `completed`
- **Authors:** Marc H Taylor, Martin Lösch, Manfred Wenzel, Jens Schröter
- **Year:** 2013
- **Venue:** Journal of Climate
- **Discipline:** Physical Sciences
- **DOI:** `10.1175/jcli-d-13-00089.1`
- **Paper Type:** `methodological`
- **Identification Strategy:** Comparative numerical simulation study evaluating three gappy-data EOF reconstruction methods (LSEOF, DINEOF, RSEOF) on a synthetic field (M=200, N=100) and a Galapagos Archipelago SST/Chlorophyll-a case study (n=3,269).
- **Generated At:** 2026-12-28 22:25:56 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 4 total (3 passed, 1 failed)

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

- **`C1`** [sec:abstract]: Only DINEOF and RSEOF are appropriate for gappy-data EOF reconstruction and prediction; LSEOF fails under high missingness.
  > Only DINEOF and RSEOF were
- **`C2`** [sec:abstract]: DINEOF achieves higher reconstruction accuracy than RSEOF (especially for noisy data), while RSEOF offers faster computation for larger fields.
  > DINEOF proved to be

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_5bff93fc69e9` | `sample_drift` | `HIGH` | sec:require_that_is_included_in_the_scalar_product_s | max_N=3269 | min_analysis_N=100 (-3169, -96.9%) | Unexplained sample size drop from 3269 (sec:list_of_figures) to 100 (sec:require_that_is_included_in_the_scalar_product_s): drop of 3169 observations (96.9%) with no nearby exclusion/attrition explanation. (`n = 3269 (sec:list_of_figures) -> N = 100 (sec:require_that_is_included_in_the_scalar_product_s)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
