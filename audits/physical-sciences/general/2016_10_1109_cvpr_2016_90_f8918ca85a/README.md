# Audit Report: Deep Residual Learning for Image Recognition

## Executive Summary

- **Paper ID:** `10_1109_cvpr_2016_90_f8918ca85a`
- **Status:** `completed`
- **Authors:** Kaiming He, Xiangyu Zhang, Shaoqing Ren, Jian Sun
- **Year:** 2016
- **Venue:** IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings - IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/cvpr.2016.90`
- **arXiv ID:** `1512.03385v1`
- **Paper Type:** `methodological`
- **Identification Strategy:** Controlled benchmark experiments comparing plain vs. residual architectures on ImageNet and CIFAR-10 with matched training settings; ablations over depth and shortcut type; reported top-1/top-5 error rates and training/test curves.
- **Generated At:** 2026-12-23 23:34:06 UTC

### Models & Submissions

- **`extractor`:** `iceman-contributor`
- **`reviewer`:** `iceman-contributor`
- **`meta_reviewer`:** `iceman-contributor`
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

- **`C1`** [Section 4.1 ImageNet Classification; Table 2; Figure 4] (Tables: table_2): Residual learning mitigates the degradation problem on ImageNet: a 34-layer plain network has higher validation error than an 18-layer plain network, while the 34-layer ResNet achieves lower top-1 validation error than both the 18-layer plain/ResNet baselines.
  > We have three major observations from Table 2 and
Fig. 4. First, the situation is reversed with residual learning – the 34-layer ResNet is better than the 18-layer ResNet
(by 2.8%). More importantly, the 34-layer ResNet exhibits
considerably lower training error and is generalizable to the
validation data. This indicates that the degradation problem
is well addressed in this setting and we manage to obtain
accuracy gains from increased depth.
- **`C2`** [Abstract; Section 4.1; Tables 4-5] (Tables: table_4, table_5): Very deep ResNets improve ImageNet accuracy and the submitted ensemble achieved 3.57% top-5 error on the ImageNet test set, winning 1st place in ILSVRC 2015 classification.
  > An ensemble of these residual nets achieves 3.57% error
on the ImageNet test set. This result won the 1st place on the
ILSVRC 2015 classification task.
- **`C3`** [Section 4.2 CIFAR-10 and Analysis; Table 6; Figure 6] (Tables: table_6): On CIFAR-10, residual networks are easier to optimize than plain networks as depth increases; ResNet-110 achieves 6.43% test error (best of 5 runs, mean 6.61±0.16), while an aggressively deep 1202-layer ResNet still optimizes to <0.1% training error but has higher 7.93% test error.
  > We further explore n = 18 that leads to a 110-layer
ResNet. In this case, we find that the initial learning rate
of 0.1 is slightly too large to start converging5. So we use
0.01 to warm up the training until the training error is below
80% (about 400 iterations), and then go back to 0.1 and continue training.
- **`C4`** [Abstract; Section 4.3 Object Detection (PASCAL VOC and MS COCO); Tables 7-8 in paper] (Tables: table_7, table_8): The learned deep residual representations generalize to object detection, yielding large improvements on PASCAL VOC and COCO and supporting 1st-place results in ILSVRC & COCO 2015 detection/segmentation competitions.
  > Solely due to our extremely deep representations, we obtain a 28% relative improvement on the COCO object detection dataset. Deep
residual nets are foundations of our submissions to ILSVRC
& COCO 2015 competitions1, where we also won the 1st
places on the tasks of ImageNet detection, ImageNet localization, COCO detection, and COCO segmentation.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
