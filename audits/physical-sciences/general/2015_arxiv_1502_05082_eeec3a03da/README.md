# Audit Report: arXiv:1502.05082

## Executive Summary

- **Paper ID:** `arxiv_1502_05082_eeec3a03da`
- **Status:** `completed`
- **Authors:** Jan Hosang, Rodrigo Benenson, Piotr Dollár, Bernt Schiele
- **Year:** 2015
- **Venue:** IEEE Transactions on Pattern Analysis and Machine Intelligence
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/tpami.2015.2465908`
- **arXiv ID:** `1502.05082`
- **Paper Type:** `methodological`
- **Identification Strategy:** Unified empirical benchmark evaluation of 12 object detection proposal methods and 4 baselines across PASCAL VOC 2007, ImageNet 2013, and MS COCO 2014, paired with Pearson correlation analysis against DPM (LM-LLDA), R-CNN, and Fast R-CNN detection mAP and oracle ablation experiments.
- **Generated At:** 2026-12-28 22:09:24 UTC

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

- **`C1`** [Section 'Average recall (AR)' / correlation analysis (around lines 1100-1135)]: Average recall (AR) correlates strongly with detector mAP across proposal methods; restricting AR to IoU 0.5-0.7 increases Pearson correlation with Fast R-CNN (with bounding box regression) from 0.877 to 0.949.
  > If we restrict the AR to IoU from 0.5 to 0.7, we obtain a higher correlation of 0.949 for Fast R-CNN with bounding box regression
- **`C2`** [Table 2 (tab:pascal-lm-llda) and Table 3 (tab:pascal-mAP)] (Tables: table_2, table_3): On PASCAL VOC 2007, adding proposals to LM-LLDA (dense = 34.4 mAP) reduces overall mAP across all methods, with MCG performing best overall at -1.4 mAP loss (33.0 mAP).
  > Edge\-Boxes achieves top results on 6 of the 20 categories; MCG performs best overall with -1.4 mAP loss.
- **`C3`** [Table 3 (tab:pascal-mAP) and Table 4 (tab:pascal-FRCN-per-class)] (Tables: table_3, table_4): For Fast R-CNN (model M) with bounding box regression on PASCAL VOC 2007, EdgeBoxes achieves the highest overall mAP (60.4), followed closely by MCG (60.3) and SelectiveSearch (59.5); choosing the best proposal method per class yields 62.1 mAP.
  > The ``best per class'' row shows the best performance when choosing the optimal proposals per class, improving from 60.4 mAP (EdgeBoxes) to 62.1 mAP.
- **`C4`** [Section 'Detection with oracles' and Table 5 (tab:pascal-FRCN-L-per-class-oracles)] (Tables: table_5): Re-training Fast R-CNN (model L) with EdgeBoxes-AR proposals yields 67.8 mAP on PASCAL VOC 2007 test (vs. 66.7 with SelectiveSearch), and adding ground-truth and NMS oracles improves mAP to 71.2 (+3.4), 75.0 (+7.2), and 78.1 (+10.3) respectively.
  > Re-training the larger model L with Edge\-Boxes\-AR proposals improves mAP to 67.8 (compared to 66.7 using Se\-lec\-tive\-Search proposals as in \cite{Girshick2015arXiv}).

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
