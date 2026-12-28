# Audit Report: arXiv:1603.08678

## Executive Summary

- **Paper ID:** `arxiv_1603_08678_1eca637653`
- **Status:** `completed`
- **Authors:** Jifeng Dai, Kaiming He, Yi Li, Shaoqing Ren, Jian Sun
- **Year:** 2016
- **Venue:** Lecture notes in computer science
- **Discipline:** Physical Sciences
- **DOI:** `10.1007/978-3-319-46466-4_32`
- **arXiv ID:** `1603.08678`
- **Paper Type:** `methodological`
- **Identification Strategy:** Empirical benchmark evaluation of Instance-sensitive Fully Convolutional Networks (InstanceFCN) for instance segment proposals on PASCAL VOC 2012 validation and MS COCO validation (first 5k images), reporting Average Recall (AR@10, AR@100, AR@1000) and instance semantic segmentation mAP@0.5 / mAP@0.7.
- **Generated At:** 2026-12-28 22:15:53 UTC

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

- **`C1`** [Table 1, Table 2, Table 3 (fcsp.pdf pp. 8, 10-11)] (Tables: Table 1, Table 2, Table 3): On PASCAL VOC 2012 validation, InstanceFCN (k=5, fully conv.) achieves AR@10=38.9%, AR@100=49.7%, and AR@1000=52.6%, outperforming ~DeepMask (31.2%, 42.9%, 47.0%) and beating MNC by 5.5% AR@10.
- **`C2`** [Section 4.1, Footnotes 1-2 (fcsp.pdf p. 10)]: InstanceFCN's final k^2-channel convolutional layer has 0.1M parameters (512*3*3*25 = 115,200) vs 53M parameters in ~DeepMask's two fc layers (512*14*14*512 + 512*56^2 = 52,985,856), roughly 1/500 as many parameters.
- **`C3`** [Table 4, Table 5 (fcsp.pdf pp. 11-12)] (Tables: Table 4, Table 5): On PASCAL VOC 2012 instance semantic segmentation with MNC's stage-3 classifier, InstanceFCN achieves 61.5% mAP@0.5 and 43.0% mAP@0.7 (1.5% above MNC's 41.5%). On MS COCO (first 5k val images), InstanceFCN achieves AR@10=16.6%, AR@100=31.7%, AR@1000=39.2%.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
