# Audit Report: Mask R-CNN

## Executive Summary

- **Paper ID:** `10_1109_tpami_2018_2844175_c1785624c7`
- **Status:** `completed`
- **Authors:** Kaiming He, Georgia Gkioxari, Piotr Dollár, Ross Girshick
- **Year:** 2018
- **Venue:** IEEE Transactions on Pattern Analysis and Machine Intelligence
- **DOI:** `10.1109/tpami.2018.2844175`
- **Paper Type:** `methodological`
- **Identification Strategy:** Controlled benchmark evaluation and ablation experiments on COCO (trainval35k/minival/test-dev) and Cityscapes (val/test), comparing architectural variants (RoIAlign vs. RoIPool/RoIWarp, per-class sigmoid vs. multinomial softmax mask loss, FCN vs. MLP mask head, backbone depth/FPN/ResNeXt) and multi-task training against prior state-of-the-art baselines.
- **Generated At:** 2026-11-28 23:06:57 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-hydrogen-medium`
- **`reviewer`:** `gemini-4-neon-high`
- **`meta_reviewer`:** `gemini-4-neon-high`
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

- **`C1`** [Abstract, Section 1 (p. 1), Section 4.1 (p. 5), Table 1] (Tables: Table 1): Mask R-CNN outperforms all prior single-model state-of-the-art entries on COCO test-dev instance segmentation, achieving 35.7 mask AP with ResNet-101-FPN (at ~5 fps) and 37.1 mask AP with ResNeXt-101-FPN, surpassing the COCO 2016 winner FCIS+++ +OHEM (33.6 AP).
  > Without bells and whistles, Mask R-CNN surpasses all previous state-of-the-art single-model results on the COCO instance segmentation task [28]
- **`C2`** [Section 1 (p. 1), Section 3 (p. 3), Section 4.2 (p. 6), Table 2c, Table 2d] (Tables: Table 2c, Table 2d): Replacing quantization-based RoIPool (or RoIWarp) with quantization-free RoIAlign substantially improves mask and box accuracy, yielding ~3.3 mask AP gain on stride-16 ResNet-50-C4 features and +7.3 mask AP (+10.5 AP75, a 50% relative improvement) on stride-32 ResNet-50-C5 features.
  > Table 2d shows that RoIAlign improves mask AP by a massive 7.3 points, and mask AP75 by 10.5 points
- **`C3`** [Section 1 (p. 1), Section 4.2 (p. 6), Table 2b] (Tables: Table 2b): Decoupling mask and class prediction via per-class binary masks with sigmoid and binary cross-entropy loss outperforms coupled per-pixel softmax with multinomial loss by 5.5 mask AP on COCO minival (30.3 vs. 24.8 AP).
  > This alternative couples the tasks of mask and class prediction, and results in a severe loss in mask AP (5.5 points).
- **`C4`** [Section 4.3 (pp. 6-7), Table 3] (Tables: Table 3): Mask R-CNN also advances COCO test-dev bounding-box object detection, achieving 38.2 APbb with ResNet-101-FPN (+0.9 APbb from multi-task mask training over Faster R-CNN with RoIAlign at 37.3 APbb) and 39.8 APbb with ResNeXt-101-FPN (+3.0 APbb over prior best single-model Faster R-CNN w TDM).
  > with a margin of 3.0 points box AP over the best previous single model entry from [39] (which used Inception-ResNet-v2-TDM).
- **`C5`** [Section 5 (pp. 7-8), Section 6 / Appendix A (pp. 8-9), Table 4, Table 5, Table 6, Table 7] (Tables: Table 4, Table 5, Table 6, Table 7): Mask R-CNN generalizes to human pose estimation on COCO keypoints (achieving 62.7 APkp keypoint-only and 63.1 APkp joint keypoint & mask on test-dev at 5 fps, surpassing COCO 2016 winner CMU-Pose+++ at 61.8 APkp) and to Cityscapes instance segmentation (26.2 AP fine-only and 32.0 AP with COCO pre-training).
  > Table 4 shows that our result (62.7 APkp) is 0.9 points higher than the COCO 2016 keypoint detection winner [6]

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
