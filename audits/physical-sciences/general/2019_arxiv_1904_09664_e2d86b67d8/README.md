# Audit Report: Deep Hough Voting for 3D Object Detection in Point Clouds

## Executive Summary

- **Paper ID:** `arxiv_1904_09664_e2d86b67d8`
- **Status:** `completed`
- **Authors:** Charles R. Qi, Or Litany, Kaiming He, Leonidas J. Guibas
- **Year:** 2019
- **Venue:** IEEE/CVF International Conference on Computer Vision (ICCV)
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/iccv.2019.00937`
- **arXiv ID:** `1904.09664`
- **Paper Type:** `methodological`
- **Identification Strategy:** Empirical benchmark evaluation on SUN RGB-D and ScanNetV2 with ablation study (VoteNet vs BoxNet direct-proposal baseline, aggregation method, seed context, number of votes per seed, proposal sampling, height feature)
- **Generated At:** 2026-12-28 21:47:07 UTC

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
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 4.1 (Comparing with State-of-the-art Methods), Table 3] (Tables: table_3): VoteNet achieves state-of-the-art 3D object detection on SUN RGB-D val set with 57.7 mAP@0.25 using purely geometric point cloud input, outperforming F-PointNet (54.0 mAP, Geo+RGB) by 3.7 mAP.
  > outperforms all previous methods by at least 3.7 and 18.4 mAP increase in SUN RGB-D and ScanNet respectively.
- **`C2`** [Section 4.1 (Comparing with State-of-the-art Methods), Table 4, Table 12, Table 13] (Tables: table_4, table_12, table_13): VoteNet achieves 58.6 mAP@0.25 and 33.5 mAP@0.5 on ScanNetV2 val set using geometric input only, outperforming 3D-SIS (5 views, Geo+RGB) by 18.4 mAP@0.25 and 3D-SIS (Geo only) by >33 mAP@0.25.
  > Table \ref{tab:scannet} shows that when taking geometric input only, our method outperforms 3D CNN based method 3D-SIS by more than 33 AP.
- **`C3`** [Section 4.2.1 (To Vote or Not To Vote?), Table 6] (Tables: table_6): The deep Hough voting mechanism boosts 3D detection performance over the direct-proposal BoxNet baseline (same backbone, no voting) by ~5 mAP on SUN RGB-D (53.0 to 57.7, +4.7) and >13 mAP on ScanNetV2 (45.4 to 58.6, +13.2).
  > Table \ref{tab:vote_or_not} shows voting boosts the performance by a significant margin of ${\sim}$5 mAP on SUN RGB-D and $>$13 mAP on ScanNet.
- **`C4`** [Section 4.2.1 (Effect of Vote Aggregation), inline figure table]: Learned vote aggregation with PointNet (max pooling: 57.7 mAP, avg pooling: 56.5 mAP) substantially outperforms fixed manual feature pooling (avg: 47.2, max: 47.8, RBF avg: 49.0) on SUN RGB-D.
  > In Fig. \ref{fig:vote_pooling} (right), we show that vote aggregation with a learned Pointnet and max pooling achieves far better results than manually aggregating the vote features in the local regions due to the existence of clutter votes
- **`C5`** [Section 4.2.1 (Model Size and Speed), Table 9] (Tables: table_9): VoteNet is more than 4x smaller than F-PointNet in model size (11.2MB vs 47.0MB, 4.20x) and more than 20x faster than 3D-SIS on ScanNetV2 (0.14s vs 2.85s per scan, 20.36x).
  > Compared to previous best methods (Table \ref{tab:size_speed}), our model is more than $4 \times$ smaller than F-PointNet (the prior art on SUN RGB-D) in size and more than $20 \times$ times faster than 3D-SIS (the prior art on ScanNetV2) in speed.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_89a81f63e8b5` | `sample_drift` | `HIGH` | document | max_N=2048 | min_analysis_N=256 (-1792, -87.5%) | Unexplained sample size drop from 2048 (document) to 256 (document): drop of 1792 observations (87.5%) with no nearby exclusion/attrition explanation. (`n=2048 (document) -> n=256 (document)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
