# Audit Report: Associative Embedding: End-to-End Learning for Joint Detection and Grouping

## Executive Summary

- **Paper ID:** `10_48550_arxiv_1611_05424_3fa3f40ebb`
- **Status:** `completed`
- **Authors:** Alejandro Newell, Zhiao Huang, Jia Deng
- **Year:** 2017
- **Venue:** neural information processing systems
- **Discipline:** Physical Sciences
- **DOI:** `10.48550/arxiv.1611.05424`
- **arXiv ID:** `1611.05424`
- **Paper Type:** `methodological`
- **Identification Strategy:** Experimental benchmark evaluation of a proposed neural network supervision method (associative embedding) on stacked hourglass networks across MPII Multi-Person, MS-COCO (test-std, test-dev, and 500-image held-out diagnostic), and PASCAL VOC 2012 val, plus an ablation table (Table 4).
- **Generated At:** 2026-12-28 22:11:37 UTC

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

- **`C1`** [Section 4.1, Table 1 (p. 7)] (Tables: table_1): Associative embedding achieves state-of-the-art overall AP of 77.5 on the MPII Multi-Person pose estimation benchmark (1,758 groups), outperforming the prior best method (Fang et al., arXiv17) at 76.7.
  > Average precision results can be seen in Table 1 demonstrating an improvement over state-of-the-art methods in overall AP.
- **`C2`** [Section 4.1, Tables 2 & 3 (p. 8)] (Tables: table_2, table_3): On MS-COCO test-std and test-dev (excluding systems trained with external data), associative embedding achieves state-of-the-art AP of 0.663 (test-std) and 0.655 (test-dev).
  > Table 2 and Table 3 report our re-sults on MS-COCO. We report results on both test-std and test-dev because not all recent methods report on test-std. We see that on both sets we achieve the state of the art performance.
- **`C3`** [Section 4.1, Table 4 (p. 8)] (Tables: table_4): Ablation on MS-COCO test-dev shows single-scale AP 0.566, single-scale + refine 0.628, multi-scale 0.630, and multi-scale + refine 0.655; replacing predicted detections with ground-truth detections on a held-out 500-image set raises AP from 59.2 to 94.0.
  > Using the ground truth detections improves AP from 59.2 to 94.0. This shows that keypoint detection is the main bottleneck of our system, whereas the network has learned to produce high quality grouping.
- **`C4`** [Section 4.2, Table 5 (p. 9)] (Tables: table_5): As a proof of concept for instance segmentation on PASCAL VOC 2012 val (1,449 images), associative embedding achieves 35.1 mAP at IOU=0.5 and 26.0 mAP at IOU=0.7 (below prior specialized baselines such as MNC at 63.5 / 41.5).
  > We offer these results as a proof of concept that associative embeddings can be used in this manner.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
