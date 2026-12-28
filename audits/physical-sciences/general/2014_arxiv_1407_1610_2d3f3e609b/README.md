# Audit Report: arXiv:1407.1610

## Executive Summary

- **Paper ID:** `arxiv_1407_1610_2d3f3e609b`
- **Status:** `completed`
- **Authors:** Pulkit Agrawal, Ross Girshick, Jitendra Malik
- **Year:** 2014
- **Venue:** Lecture notes in computer science
- **Discipline:** Physical Sciences
- **DOI:** `10.1007/978-3-319-10584-0_22`
- **arXiv ID:** `1407.1610`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Controlled empirical probing and ablation experiments using AlexNet (Caffe) across PASCAL VOC 2007/2012 (PASCAL-CLS, PASCAL-DET, PASCAL-DET-GT, PASCAL-DET+DATA) and SUN-397 (SUN-CLS) datasets
- **Generated At:** 2026-12-28 22:17:42 UTC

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
| Deterministic Forensics Flags | 2 |
| Flags by Severity | medium: 2 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 3.1, Table 1] (Tables: table_1): Training from scratch on PASCAL-DET achieves 40.7% mAP and on PASCAL-DET+DATA achieves 52.3% mAP, but ImageNet pre-training plus fine-tuning still improves performance substantially (54.1% and 59.2% mAP, respectively).
  > The final mAP when fine-tuning with the additional detection data is 59.2%, which is 5 percentage points higher than the best result reported in \cite{Rcnn} (both without bounding-box regression).
- **`C2`** [Section 3.2, Table 2] (Tables: table_2): With limited data, fine-tuning only fc-6 and fc-7 (fc-ft) closely matches full fine-tuning (ft) on SUN-CLS (51.6 vs 52.2) and PASCAL-DET (53.3 vs 54.1), while full fine-tuning helps substantially more on PASCAL-DET+DATA (59.2 vs 56.0).
  > These results, in Table \ref{table:fine-fc-ft}, show that with small amounts of data, fine-tuning amounts to ``rewiring'' the fully connected layers.
- **`C3`** [Section 4, Tables 4 and 5] (Tables: table_4, table_5): Longer ImageNet pre-training (5k to 305k iterations) monotonically improves or maintains generalization performance on PASCAL-CLS, SUN-CLS, and PASCAL-DET without overfitting, with all layers reaching close to 80% and 90% of final performance by 15k and 50k iterations.
  > By 15k and 50k iterations all layers are close to 80% and 90% of their final performance (5k iterations is only $\sim$1 epoch).
- **`C4`** [Section 5.2, Table 6, Fig. 4] (Tables: table_6, table_12): In conv-5, only a few classes exhibit grandmother-cell-like filters; for most classes, around 30 to 40 filters are required to reach 90% of complete performance, and top-50 filter overlap between classes is low (chance = 0.195).
  > For classes such as persons, cars, and cats relatively few filters are required, but for most classes around 30 to 40 filters are required to achieve at least 90% of the full performance.
- **`C5`** [Section 6, Tables 8, 9, and 10] (Tables: table_8, table_9, table_10): Binarizing CNN features barely degrades PASCAL-CLS or PASCAL-DET performance (conv-5: 47.6 -> 45.7 mAP), whereas spatial max-pooling (sp-max) preserves PASCAL-CLS accuracy (65.6 -> 62.5) but severely degrades PASCAL-DET (47.6 -> 25.4 mAP).
  > For the fully-connected layers (fc-6 and fc-7) PASCAL-CLS performance is nearly identical before and after binarization.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_3bb6b7f40e08` | `table_math` | `MEDIUM` | table:table_6 | expected 100% | 280.00% | Percentage column 'perf.' in table_6 sums to 280.00% instead of 100% (tolerance ±2.00%). (`Column 'perf.' percentages (4 rows)`) |
| `flg_a23b6867dae2` | `table_math` | `MEDIUM` | table:table_12 | expected 100% | 280.00% | Percentage column 'perf.' in table_12 sums to 280.00% instead of 100% (tolerance ±2.00%). (`Column 'perf.' percentages (4 rows)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
