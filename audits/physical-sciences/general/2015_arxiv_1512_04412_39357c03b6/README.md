# Audit Report: Instance-aware Semantic Segmentation via Multi-task Network Cascades

## Executive Summary

- **Paper ID:** `arxiv_1512_04412_39357c03b6`
- **Status:** `completed`
- **Authors:** Jifeng Dai, Kaiming He, Jian Sun
- **Year:** 2015
- **Venue:** IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings - IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/cvpr.2016.343`
- **arXiv ID:** `1512.04412`
- **Paper Type:** `methodological`
- **Identification Strategy:** Supervised benchmark evaluation of a proposed multi-stage CNN (Multi-task Network Cascades) trained end-to-end with SGD; performance measured by mAP^r/mAP^b on PASCAL VOC 2012 and MS COCO segmentation/detection benchmarks (ablations compare training strategies).
- **Generated At:** 2026-12-24 01:02:42 UTC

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
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Sec. 1 Introduction; Sec. 6.1 Experiments on PASCAL VOC 2012; Table 2] (Tables: table_2, table_3): MNC achieves state-of-the-art instance-aware semantic segmentation on PASCAL VOC 2012 validation, reaching 63.5% mAP^r@0.5 (and 41.5% @0.7) while running in ~360ms per image with VGG-16, outperforming prior CNN-based methods.
  > Our method results in 63.5% mean Average Precision (mAP$^r$), about 3.0% higher than the previous best results \cite{Hariharan2015,Dai2015} using the same VGG network \cite{Simonyan2015}. Remarkably, this result is obtained at a test-time speed of 360ms per image, which is two orders of magnitudes faster than previous systems \cite{Hariharan2015,Dai2015}.
- **`C2`** [Sec. 4 End-to-End Training; Sec. 5 Cascades with More Stages; Sec. 6.1 Ablation Experiments on Training Strategies; Table 1] (Tables: table_1): End-to-end joint training of the multi-task cascade improves segmentation accuracy over stepwise/no-sharing baselines, and training a 5-stage cascade consistent with inference yields the best ablation result (63.5% mAP^r@0.5 with VGG-16).
  > Table \ref{tab:ablation_result} (d) shows the result of end-to-end training a 5-stage cascade. The mAP$^r$ is further improved to 63.5%.
- **`C3`** [Sec. 6.2 Experiments on MS COCO Segmentation; Table 5] (Tables: table_5): The MNC framework benefits from deeper networks on MS COCO: replacing VGG-16 with ResNet-101 improves test-dev segmentation from 19.5%/39.7% to 24.6%/44.3% (mAP@[.5:.95]/mAP@.5).
  > By replacing VGG-16 with an extremely deep 101-layer network (ResNet-101) \cite{He2015a}, we achieve 24.6%/44.3% on the MS COCO test-dev set (Table \ref{tab:coco_result}).
- **`C4`** [Sec. 6.1 Object Detection Evaluations; Table 4] (Tables: table_4): MNC also yields strong box-level object detection on PASCAL VOC 2012 test: 70.9% mAP^b (VOC12 train) and 75.9% mAP^b when trained on 07++12, surpassing Fast/Faster R-CNN baselines reported.
  > Under this setting, we obtain an mAP$^b$ of 75.9% (Table \ref{tab:det_result}), substantially better than Fast/Faster R-CNN \cite{Girshick2015,Ren2015}.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_9ad4c10ae017` | `table_math` | `HIGH` | table:table_3 | 0.36 | 0.21 | Row total mismatch in table_3 (0.15): reported total is 0.36, but row cells sum to 0.21 (tolerance ±0.025). (`0.15 [total]: 0.36`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
