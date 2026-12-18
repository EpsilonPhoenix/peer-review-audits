# Audit Report: Accurate, Large Minibatch SGD: Training ImageNet in 1 Hour

## Executive Summary

- **Paper ID:** `arxiv_1706_02677_a77ab97a88`
- **Status:** `in_review`
- **Authors:** Priya Goyal, Piotr Dollár, Ross Girshick, Pieter Noordhuis, Lukasz Wesolowski, Aapo Kyrola, Andrew Tulloch, Yangqing Jia, Kaiming He
- **Year:** 2017
- **Venue:** arXiv
- **Discipline:** Physical Sciences
- **DOI:** `10.48550/arxiv.1706.02677`
- **arXiv ID:** `1706.02677`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Controlled training experiments and ablations varying minibatch size, learning-rate scaling rule, and warmup strategy (no econometric identification; ResNet-50/ImageNet training runs with 5 independent trials per condition)
- **Generated At:** 2026-12-18 00:36:56 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 0 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 0 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Section Main Results and Analysis / Optimization or Generalization Issues?; Table 1 (table_1)] (Tables: table_1, table_3): With linear learning-rate scaling and gradual warmup, ResNet-50 can be trained with minibatch size up to 8192 with no loss of accuracy versus the 256 minibatch baseline (top-1 validation error 23.74% +/- 0.09 vs 23.60% +/- 0.12).
  > we show no loss of accuracy when training with large minibatch sizes up to 8192 images.
- **`C2`** [Section Optimization or Generalization Issues? (Training error / Validation error paragraphs, Figure warmup); Table 1 (table_1)] (Tables: table_1): Large-minibatch failure without warmup is an early-training optimization problem, not a generalization problem: gradual warmup matches both training curves and validation error, while no warmup (24.84% +/- 0.37) and constant warmup (25.88% +/- 0.56) are worse at 8k.
  > The gradual warmup variant has a validation error within 0.14% of the baseline
- **`C3`** [Section Large Minibatch SGD / Learning Rates for Large Minibatches; Section Analysis Experiments / Alternative learning rate rules; Table 2 (table_2)] (Tables: table_2): The hyperparameter-free linear scaling rule (eta proportional to minibatch size) is validated: at 8k the optimum is at eta = 0.1 x 32 = 3.2, while fixed eta=0.1 gives 41.67% error and square-root scaling eta = 0.1 x sqrt(32) gives 26.22% error.
  > When applying the linear scaling rule with a minibatch of 8k images, the optimum error is also achieved with $\eta=0.1 \cdot 32$, showing the successful application of the linear scaling rule.
- **`C4`** [Section Generalization to Detection and Segmentation / Transfer learning from large minibatch pre-training; Table 3 (table_3)] (Tables: table_3): Features learned with large minibatches transfer as well as small-minibatch features to COCO detection/segmentation via Mask R-CNN up to 8k pre-training (box AP 35.8% and mask AP 33.9% at 8k vs 35.9%/33.9% at 256), degrading only at 16k.
  > generalization to object detection matches the AP of the small minibatch baseline.
- **`C5`** [Abstract; Section Introduction; Section Run Time (Figures time/throughput)]: The distributed system trains ResNet-50 with minibatch 8192 on 256 GPUs in one hour while matching small-minibatch accuracy, achieving approximately 90% scaling efficiency when moving from 8 to 256 GPUs on commodity Ethernet hardware.
  > our Caffe2-based system trains ResNet-50 with a minibatch size of 8192 on 256 GPUs in one hour, while matching small minibatch accuracy.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
