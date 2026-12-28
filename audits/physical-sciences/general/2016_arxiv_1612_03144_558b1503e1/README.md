# Audit Report: Feature Pyramid Networks for Object Detection

## Executive Summary

- **Paper ID:** `arxiv_1612_03144_558b1503e1`
- **Status:** `completed`
- **Authors:** Tsung-Yi Lin, Piotr Dollár, Ross Girshick, Kaiming He, Bharath Hariharan, Serge Belongie
- **Year:** 2016
- **Venue:** arXiv
- **Discipline:** Physical Sciences
- **DOI:** `10.48550/arxiv.1612.03144`
- **arXiv ID:** `1612.03144`
- **Paper Type:** `methodological`
- **Identification Strategy:** Controlled ablation and benchmark evaluation on COCO detection (trainval35k, minival, test-dev, test-std) and instance segmentation proposals
- **Generated At:** 2026-12-28 21:57:44 UTC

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

- **`C1`** [Introduction, Section 4.1 (Region Proposal with RPN), Table 1] (Tables: table_1): Using FPN in RPN improves COCO minival AR^{1k} by 8.0 points (48.3 to 56.3) and small-object AR^{1k}_s by 12.9 points (32.0 to 44.9) over the single-scale C4 baseline.
  > Placing FPN in RPN improves AR$^{1k}$ to 56.3 (Table \ref{tab:rpn} (c)), which is 8.0 points increase over the single-scale RPN baseline (Table \ref{tab:rpn} (a)).
- **`C2`** [Section 4.2.3 (Comparing with COCO Competition Winners), Table 2] (Tables: table_2): Faster R-CNN with ResNet-101 FPN achieves state-of-the-art single-model COCO test-dev results of 36.2 AP and 59.1 AP@.5 (35.8 AP / 58.5 AP@.5 on test-std), surpassing prior competition winners without image pyramids.
  > On the test-dev set, our method increases over the existing best results by 0.5 points of AP (36.2 \vs 35.7) and 3.4 points of AP@0.5 (59.1 \vs 55.7).
- **`C3`** [Section 4.2.2 (Faster R-CNN), Table 3] (Tables: table_3): Sharing features between RPN and Fast R-CNN improves minival AP from 33.9 to 34.3 (ResNet-50, 0.148 s/img = 6.76 FPS) and from 35.0 to 35.2 (ResNet-101, 0.172 s/img = 5.81 FPS).
  > With feature sharing, our FPN-based Faster R-CNN system has inference time of 0.148 seconds per image on a single NVIDIA M40 GPU for ResNet-50, and 0.172 seconds for ResNet-101.
- **`C4`** [Section 5.1 (Segmentation Proposal Results), Table 4] (Tables: table_4): For instance segmentation proposals on COCO val (5k), FPN achieves 48.1 AR (+8.3 over SharpMask's 39.8 AR), with the single 5x5 MLP baseline running in 0.15s/img (6.7 FPS) and the best model in 0.25s/img (4.0 FPS).
  > We outperform the accuracy of these approaches by over \bd{8.3} points AR.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
