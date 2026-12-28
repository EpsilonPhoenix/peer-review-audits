# Audit Report: Hypercolumns for object segmentation and fine-grained localization

## Executive Summary

- **Paper ID:** `10_1109_cvpr_2015_7298642_c59f40635f`
- **Status:** `completed`
- **Authors:** Bharath Hariharan, Pablo Arbeláez, Ross B. Girshick, Jitendra Malik
- **Year:** 2015
- **Venue:** IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings - IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/cvpr.2015.7298642`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Empirical benchmark evaluation and ablation study of CNN hypercolumn pixel descriptors on PASCAL VOC2012 (SDS, semantic segmentation, part labeling) and VOC2009 val (keypoint prediction), using paired sample permutation tests for selected ablations.
- **Generated At:** 2026-12-28 22:16:09 UTC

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

- **`C1`** [sec:4_1_system_1_refinement_using_hypercolumns / table_1] (Tables: table_3): On VOC2012 val SDS, System 1 (Hyp) improves mAPr@0.5 by 1.5 points (49.7 to 51.2) and mAPr@0.7 by 6.3 points (25.3 to 31.6) over [22], and Hyp+FT+bbox-reg reaches 52.8 (+3.1) and 33.7 (+8.4).
  > Our mean APr at 0.5 is 1.5 points higher, and at 0.7 is 6.3 points higher, indicating that our refinement is much better than that of [22] and is a large improvement over the original candidate.
- **`C2`** [sec:abstract / sec:4_2_system_2_sds_from_bounding_box_detections / table_2] (Tables: table_2): On VOC2012 val SDS, System 2 with O-Net+Hyp+Rescore achieves 60.0 mAPr@0.5 and 40.4 mAPr@0.7, improving over prior state-of-the-art 49.7 mAPr@0.5.
  > We get 60.0 mean APr at 0.5, and 40.4 mean APr at
- **`C3`** [sec:abstract / sec:5_experiments_on_part_localization / table_3] (Tables: table_3): On VOC2009 val Person keypoint prediction (13 keypoints), Hyp+FT achieves mean APK of 18.5, a 3.3 point gain over [20] (15.2).
  > Finetuning the network as described in Section 3 gives an additional 1.5 point gain, raising mean APK to 18.5.
- **`C4`** [sec:abstract / sec:5_experiments_on_part_localization / table_4] (Tables: table_4): On PASCAL VOC part labeling across 7 articulated categories, hypercolumns achieve a 6.6 point average APr_part@0.5 gain over the fc7-only baseline.
  > and part labeling, where we show a 6.6 point gain over a strong baseline.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
