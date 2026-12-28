# Audit Report: arXiv:1503.07810

## Executive Summary

- **Paper ID:** `arxiv_1503_07810_eb9daa7e57`
- **Status:** `completed`
- **Authors:** Jiaming Zeng, Berk Ustun, Cynthia D Rudin
- **Year:** 2016
- **Venue:** Journal of the Royal Statistical Society Series A (Statistics in Society)
- **Discipline:** Physical Sciences
- **DOI:** `10.1111/rssa.12227`
- **arXiv ID:** `1503.07810`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Comparative benchmark of 9 classification methods (including SLIM integer scoring systems, SVM, SGB, Ridge, RF, CART, C5.0) across 6 recidivism prediction tasks derived from U.S. prisoner release data using 5-fold cross-validation and held-out test AUC.
- **Generated At:** 2026-12-28 22:20:29 UTC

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
| Flags by Severity | medium: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Experimental Results, Table 4] (Tables: Table 4, Table 5, Table 6): Multiple machine learning methods (SVM, SGB, Ridge Regression) achieve comparable predictive accuracy along the full ROC curve across the 6 recidivism prediction tasks.
  > We show that many methods (SVM, SGB, Ridge Regression) produce equally accurate models along the full ROC curve.
- **`C2`** [Abstract; Experimental Results, Tables 7 and 8] (Tables: Table 7, Table 8): Supersparse Linear Integer Models (SLIM) produce transparent, interpretable scoring systems that match the predictive accuracy of black-box models even when constrained to at most 8 coefficients.
  > To handle this shortcoming, we use a recent method called Supersparse Linear Integer Models (SLIM) to produce accurate, transparent, and interpretable scoring systems along the full ROC curve.
- **`C3`** [Appendices, Tables 9-12 and 16-17] (Tables: Table 9, Table 10, Table 11, Table 12, Table 16, Table 17): Encoding features as continuous (or both binary and continuous) or adding race-related indicators yields only small percentage changes in test AUC compared to the standard binary feature set.
  > However, methods that designed for interpretability (CART, C5.0) cannot be tuned to produce models that are accurate and/or interpretable.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_557be39c507e` | `table_math` | `MEDIUM` | table:table_1 | expected 100% | 105.30% | Percentage column 'P$(y_i=+1)$' in table_1 sums to 105.30% instead of 100% (tolerance ±0.30%). (`Column 'P$(y_i=+1)$' percentages (6 rows)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
