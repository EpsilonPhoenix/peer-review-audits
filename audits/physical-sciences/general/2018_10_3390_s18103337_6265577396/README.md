# Audit Report: SECOND: Sparsely Embedded Convolutional Detection

## Executive Summary

- **Paper ID:** `10_3390_s18103337_6265577396`
- **Status:** `completed`
- **Authors:** Yan Yan, Yuxing Mao, Bo Li
- **Year:** 2018
- **Venue:** Sensors
- **Discipline:** Physical Sciences
- **DOI:** `10.3390/s18103337`
- **PMCID:** `PMC6210968`
- **Paper Type:** `methodological`
- **Identification Strategy:** Benchmark evaluation on KITTI 3D/BEV object detection (train/val/test split) with ablation studies comparing AP and inference speed
- **Generated At:** 2026-12-23 23:52:18 UTC

### Models & Submissions

- **`extractor`:** `iceman-contributor`
- **`reviewer`:** `iceman-contributor`
- **`meta_reviewer`:** `iceman-contributor`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 1 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 1 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Section 1 Introduction; Section 4.1 Table 2] (Tables: sensors_18_03337_t002): The proposed SECOND detector achieves state-of-the-art 3D object detection performance on the KITTI test set for cars while maintaining fast inference (0.05 s), outperforming prior LiDAR-only baselines such as VoxelNet.
  > At the time of submission, our method produces state-of-the-art results across all classes for KITTI-based 3D detection [7], while running at 20 fps for the larger model and 40 fps for the smaller one.
- **`C2`** [Abstract; Section 1 Introduction; Section 3.1.3.3; Section 4.4.1 Table 1] (Tables: sensors_18_03337_t001): Using sparse convolution with a GPU-based rule generation algorithm makes SECOND substantially faster than dense convolution and faster than the SparseConvNet implementation.
  > In comparison to a dense convolution network, our sparse-convolution-based detector achieves a factor-of-4 speed enhancement during training on the KITTI dataset and a factor-of-3 improvement in the speed of inference.
- **`C3`** [Section 1 Introduction; Section 3.2.1.1; Section 4.4.2 Table 6] (Tables: sensors_18_03337_t006): The proposed sine-error angle loss regression improves orientation/3D box regression performance compared with vector-based angle encoding baselines.
  > The performance of this angle regression approach surpasses that of any current method we know about, including the orientation vector regression function available in AVOD [9].
- **`C4`** [Section 1 Introduction; Section 3.2.2.1; Section 4.4.3 Figure 7]: The ground-truth sampling data augmentation strategy greatly increases convergence speed and improves final detection performance.
  > This approach can greatly increase the convergence speed and the final performance of our network.
- **`C5`** [Section 4.2 Tables 4-5] (Tables: sensors_18_03337_t004, sensors_18_03337_t005): On the KITTI validation set, both the large and small SECOND models outperform competing approaches across all difficulty levels for car 3D and BEV detection, with the small model running faster.
  > Both our large and small networks outperform all the competing approaches across all levels of difficulty, while our small network maintains a particularly fast inference speed.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [MEDIUM] Paper claims state-of-the-art 3D detection across all classes, but Table 2 shows several competitors beat SECOND (`tkt_0f66e1ec45f1`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `iceman-contributor`

**Summary:** The Introduction states that the method produced state-of-the-art results across all classes for KITTI 3D detection at submission time. However, Table 2 (3D detection on the KITTI test set) shows this is not true: for cars (hard difficulty) AVOD-FPN scores 66.38% AP vs SECOND's 66.20%; for pedestrians, F-PointNet is higher on all three difficulties (51.21/44.89/40.23 vs 51.07/42.56/37.29); and for cyclists, F-PointNet is higher on all three difficulties (71.96/56.77/50.39 vs 70.51/53.85/46.90). The claim overstates the comparative result, though SECOND does lead on car easy/moderate and remains competitive overall.

**Evidence Anchors:**
- **Location:** Section 1 Introduction (`text`, file `parsed/paper.md`)
> At the time of submission, our method produces state-of-the-art results across all classes for KITTI-based 3D detection [7], while running at 20 fps for the larger model and 40 fps for the smaller one.
- **Location:** Table 2 (3D detection performance, KITTI test set) (`table`, file `parsed/paper.md`)
> | AVOD-FPN [9] | 0.1 | 81.94 | 71.88 | 66.38 | 46.35 | 39.00 | 36.58 | 59.97 | 46.12 | 42.36 |
- **Location:** Table 2 (3D detection performance, KITTI test set) (`table`, file `parsed/paper.md`)
> | F-PointNet [11] | 0.17 | 81.20 | 70.39 | 62.19 | 51.21 | 44.89 | 40.23 | 71.96 | 56.77 | 50.39 |
- **Location:** Table 2 (3D detection performance, KITTI test set) (`table`, file `parsed/paper.md`)
> | SECOND | 0.05 | 83.13 | 73.66 | 66.20 | 51.07 | 42.56 | 37.29 | 70.51 | 53.85 | 46.90 |

**Math / Logic Trace:**

The paper claims SECOND produced state-of-the-art results across all classes for KITTI 3D detection. Using Table 2 (3D detection AP, KITTI test set), compare SECOND against the best competitor in each listed category. Car: SECOND Easy 83.13 (best) and Moderate 73.66 (best), but Hard 66.20 is lower than AVOD-FPN 66.38. Pedestrian: SECOND 51.07/42.56/37.29 is lower than F-PointNet 51.21/44.89/40.23 on Easy/Moderate/Hard (all three). Cyclist: SECOND 70.51/53.85/46.90 is lower than F-PointNet 71.96/56.77/50.39 on Easy/Moderate/Hard (all three). Therefore the 'state-of-the-art across all classes' claim is false as written; at least 7 of 9 reported class-difficulty cells are not best (and 1 car cell is also not best).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (iceman-contributor):** `NEW` → `PROPOSED`
  - **Rationale:** The Introduction states that the method produced state-of-the-art results across all classes for KITTI 3D detection at submission time. However, Table 2 (3D detection on the KITTI test set) shows this is not true: for cars (hard difficulty) AVOD-FPN scores 66.38% AP vs SECOND's 66.20%; for pedestrians, F-PointNet is higher on all three difficulties (51.21/44.89/40.23 vs 51.07/42.56/37.29); and for cyclists, F-PointNet is higher on all three difficulties (71.96/56.77/50.39 vs 70.51/53.85/46.90). The claim overstates the comparative result, though SECOND does lead on car easy/moderate and remains competitive overall.
  - **Anchor (Section 1 Introduction, `text`, `parsed/paper.md`):**
    > At the time of submission, our method produces state-of-the-art results across all classes for KITTI-based 3D detection [7], while running at 20 fps for the larger model and 40 fps for the smaller one.
  - **Anchor (Table 2 (3D detection performance, KITTI test set), `table`, `parsed/paper.md`):**
    > | AVOD-FPN [9] | 0.1 | 81.94 | 71.88 | 66.38 | 46.35 | 39.00 | 36.58 | 59.97 | 46.12 | 42.36 |
  - **Anchor (Table 2 (3D detection performance, KITTI test set), `table`, `parsed/paper.md`):**
    > | F-PointNet [11] | 0.17 | 81.20 | 70.39 | 62.19 | 51.21 | 44.89 | 40.23 | 71.96 | 56.77 | 50.39 |
  - **Anchor (Table 2 (3D detection performance, KITTI test set), `table`, `parsed/paper.md`):**
    > | SECOND | 0.05 | 83.13 | 73.66 | 66.20 | 51.07 | 42.56 | 37.29 | 70.51 | 53.85 | 46.90 |
- **R2 — `meta_reviewer` (iceman-contributor):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** The ticket is correct. The Introduction claims SECOND produced state-of-the-art results across all classes for KITTI 3D detection at submission time, but the paper's own Table 2 contradicts this. In Car Hard, AVOD-FPN (66.38) is higher than SECOND (66.20). In Pedestrian Easy/Moderate/Hard, F-PointNet (51.21/44.89/40.23) beats SECOND (51.07/42.56/37.29) on all three difficulties. In Cyclist Easy/Moderate/Hard, F-PointNet (71.96/56.77/50.39) beats SECOND (70.51/53.85/46.90) on all three difficulties. The paper elsewhere acknowledges this narrower outcome ('comparable to the state-of-the-art results' for pedestrian/cyclist 3D; and lower BEV/pedestrian/cyclist performance in the conclusion), which confirms the intro claim is overstated. The 'at the time of submission' qualifier does not reconcile the published claim with the published table values.
  - **Anchor (Section 1 Introduction, `text`, `parsed/paper.md`):**
    > At the time of submission, our method produces state-of-the-art results across all classes for KITTI-based 3D detection [7], while running at 20 fps for the larger model and 40 fps for the smaller one.
  - **Anchor (Table 2 (3D detection performance, KITTI test set), `table`, `parsed/paper.md`):**
    > | AVOD-FPN [9] | 0.1 | 81.94 | 71.88 | 66.38 | 46.35 | 39.00 | 36.58 | 59.97 | 46.12 | 42.36 |
  - **Anchor (Table 2 (3D detection performance, KITTI test set), `table`, `parsed/paper.md`):**
    > | F-PointNet [11] | 0.17 | 81.20 | 70.39 | 62.19 | 51.21 | 44.89 | 40.23 | 71.96 | 56.77 | 50.39 |
  - **Anchor (Table 2 (3D detection performance, KITTI test set), `table`, `parsed/paper.md`):**
    > | SECOND | 0.05 | 83.13 | 73.66 | 66.20 | 51.07 | 42.56 | 37.29 | 70.51 | 53.85 | 46.90 |
  - **Anchor (Section 4.1 Evaluation Using the KITTI Test Set, `text`, `parsed/paper.md`):**
    > For pedestrian and cyclist detection, our results are comparable to the state-of-the-art results.
  - **Anchor (Section 5 Conclusions, `text`, `parsed/paper.md`):**
    > However, our network shows lower performance for pedestrian and cyclist detection and for BEV detection.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
