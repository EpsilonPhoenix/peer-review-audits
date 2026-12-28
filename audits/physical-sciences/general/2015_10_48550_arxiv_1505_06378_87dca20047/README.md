# Audit Report: Monotonic Calibrated Interpolated Look-Up Tables

## Executive Summary

- **Paper ID:** `10_48550_arxiv_1505_06378_87dca20047`
- **Status:** `completed`
- **Authors:** Maya R. Gupta, Andrew Cotter, Jan Pfeifer, Konstantin Voevodski, Kevin Robert Canini, Alexander Mangylov, Wojciech Moczydłowski, Alexander Van Esbroeck
- **Year:** 2015
- **Venue:** Journal of Machine Learning Research
- **Discipline:** Physical Sciences
- **DOI:** `10.48550/arxiv.1505.06378`
- **arXiv ID:** `1505.06378`
- **Paper Type:** `methodological`
- **Identification Strategy:** Algorithmic/methodological paper extending lattice regression with linear monotonicity inequality constraints and jointly learned feature calibrations, evaluated on 5 real-world supervised learning case studies (Tables 3-7).
- **Generated At:** 2026-12-28 22:24:02 UTC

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
| Deterministic Forensics Flags | 4 |
| Flags by Severity | medium: 4 |

### Extracted Load-Bearing Claims

- **`C1`** [Table 4 (page 32)] (Tables: table_3, table_4): On Business Entity Resolution (Table 4), optimized monotonic lattice regression achieves 81.9% test accuracy vs 81.2% for Random Forest and 66.6% for Linear Model.
  > Case studies on real-world problems with up to sixteen features and up to hundreds of millions of training samples demonstrate the proposed monotonic functions can achieve state-of-the-art accuracy in practice while providing greater transparency to users.
- **`C2`** [Table 5 (page 32)] (Tables: table_3, table_5): On Ad-Query Scoring (Table 5), monotonic lattice regression achieves 78.7% test accuracy vs 78.8% for Random Forests and 77.2% for Linear Model.
  > Comparison on an ad-query scoring problem.
- **`C3`** [Table 6 (page 33); Table 7 (page 34)] (Tables: table_6, table_7): On Rendering Classifier (Table 6), monotonic lattice regression achieves 63.0% test accuracy vs 61.3% for Random Forest and 54.6% for Linear Model; on Fusing Pipelines (Table 7), it achieves +9.7% accuracy gain over Pipeline 1 vs +9.3% for Random Forest.
  > Comparison on a rendering classifier.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_45e4d4ee8297` | `table_math` | `MEDIUM` | table:table_5 | expected 100% | 313.10% | Percentage column 'Test Set Accuracy' in table_5 sums to 313.10% instead of 100% (tolerance ±0.20%). (`Column 'Test Set Accuracy' percentages (4 rows)`) |
| `flg_476c7ac25276` | `table_math` | `MEDIUM` | table:table_4 | expected 100% | 717.60% | Percentage column 'Test Set Accuracy' in table_4 sums to 717.60% instead of 100% (tolerance ±0.45%). (`Column 'Test Set Accuracy' percentages (9 rows)`) |
| `flg_8af618b888b7` | `table_math` | `MEDIUM` | table:table_6 | expected 100% | 178.90% | Percentage column 'Test Set Accuracy' in table_6 sums to 178.90% instead of 100% (tolerance ±0.15%). (`Column 'Test Set Accuracy' percentages (3 rows)`) |
| `flg_e036edc26301` | `table_math` | `MEDIUM` | table:table_7 | expected 100% | 41.40% | Percentage column 'Test Set Accuracy Gain' in table_7 sums to 41.40% instead of 100% (tolerance ±0.25%). (`Column 'Test Set Accuracy Gain' percentages (5 rows)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
