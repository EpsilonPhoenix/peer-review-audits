# Audit Report: Learning to Segment Object Candidates

## Executive Summary

- **Paper ID:** `10_48550_arxiv_1506_06204_4707129ea9`
- **Status:** `completed`
- **Authors:** Pedro H. O. Pinheiro, Ronan Collobert, Piotr Dollár
- **Year:** 2015
- **Venue:** neural information processing systems
- **Discipline:** Physical Sciences
- **DOI:** `10.48550/arxiv.1506.06204`
- **arXiv ID:** `1506.06204`
- **Paper Type:** `methodological`
- **Identification Strategy:** Controlled empirical benchmark comparing DeepMask (and ablations) against 5 object proposal baselines on MS COCO 2014 val (first 5000 images) and PASCAL VOC 2007 test using Average Recall (AR) across IoU 0.5-1.0, plus downstream Fast R-CNN mAP on PASCAL VOC 2007.
- **Generated At:** 2026-12-28 22:12:02 UTC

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
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Experimental Results and Table 1] (Tables: table_1): On MS COCO segmentation proposals, DeepMask achieves AR@100 = 0.245, AR@1000 = 0.331, and AUC = 0.183, outperforming MCG (AUC = 0.137), Geodesic (0.085), Rigor (0.074), and SelectiveSearch (0.074).
  > For example, with 100 segmentation proposals DeepMask achieves an AR of .245 on COCO while competing methods require nearly 1000 segmentation proposals to achieve similar AR.
- **`C2`** [Table 2] (Tables: table_2): On PASCAL VOC 2007 test box proposals, DeepMask achieves AR@10 = 0.337, AR@100 = 0.561, AR@1000 = 0.690, and AUC = 0.433, outperforming MCG (AUC = 0.344) and EdgeBoxes (AUC = 0.309).
  > achieves substantially better AR for all numbers of proposals considered.
- **`C3`** [Experimental Results ('Generalization') and Table 1] (Tables: table_1): DeepMask generalizes to unseen categories: DeepMask20* (segmentation branch trained only on 20 PASCAL categories, paired with full DeepMask scoring branch) achieves 0.175 segm AUC on all 80 COCO categories (vs. 0.183 for full DeepMask and 0.164 for DeepMask20).
  > Compared to DeepMask, DeepMask20 exhibits a drop in AR (but still outperforms all previous methods). DeepMask20∗, however, matches the performance of DeepMask.
- **`C4`** [Experimental Results ('Detection') and Figure 5]: Coupled with Fast R-CNN on PASCAL VOC 2007 test, 100 DeepMask proposals achieve 68.2% mAP (exceeding 2000 SelectiveSearch proposals at 66.9% mAP), and 500 DeepMask proposals achieve 69.9% mAP.
  > Most notably, with just 100 DeepMask proposals Fast R-CNN achieves mAP of 68.2% and outperforms the best results obtained with 2000 SelectiveSearch proposals (mAP of 66.9%).

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
