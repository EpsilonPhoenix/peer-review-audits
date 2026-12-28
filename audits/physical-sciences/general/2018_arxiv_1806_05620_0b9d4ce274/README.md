# Audit Report: DynaSLAM: Tracking, Mapping and Inpainting in Dynamic Scenes

## Executive Summary

- **Paper ID:** `arxiv_1806_05620_0b9d4ce274`
- **Status:** `completed`
- **Authors:** Berta Bescos, José M. Fácil, Javier Civera, José Neira
- **Year:** 2018
- **Venue:** IEEE Robotics and Automation Letters
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/lra.2018.2860039`
- **arXiv ID:** `1806.05620`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Controlled benchmark evaluation and ablation study of DynaSLAM (built on ORB-SLAM2 with Mask R-CNN and multi-view geometry) against ORB-SLAM2 and dynamic-SLAM baselines on TUM RGB-D (6 sequences, 10 runs each, median/min/max ATE RMSE), TUM monocular (4 sequences), and KITTI stereo/monocular (11/10 sequences, ATE/RPE/RRE).
- **Generated At:** 2026-12-28 21:48:49 UTC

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

- **`C1`** [Section 'TUM Dataset' & Table tab:intern (in raw/latex/root.tex)]: On TUM RGB-D dynamic sequences, DynaSLAM (N+G) combines Mask R-CNN and multi-view geometry to achieve the best ATE RMSE in most sequences compared to (N), (G), and (N+G+BI) variants.
  > According to Table \ref{tab:intern}, the system (N+G) that uses learning and geometry is the most accurate one in most sequences.
- **`C2`** [Section 'TUM Dataset' & Tables tab:RGB-D, tab:StateArt (in raw/latex/root.tex)]: On TUM RGB-D walking sequences, DynaSLAM (N+G) outperforms ORB-SLAM2 by 92.88% to 96.73% in ATE RMSE, reaching static-scene accuracy, while performing slightly worse on low-dynamic sitting_xyz (0.015m vs 0.009m).
  > Our method outperforms ORB-SLAM2 in highly dynamic scenarios ($walking$), reaching an error similar to that of the original \mbox{RGB-D} ORB-SLAM2 system in static scenarios.
- **`C3`** [Section 'TUM Dataset' & Table tab:monoTUM (in raw/latex/root.tex)]: In the monocular TUM case, DynaSLAM achieves slightly higher ATE RMSE than ORB-SLAM because it tracks a longer percentage of each sequence (e.g., 87.37% vs 57.63% on fr3/walking_xyz).
  > The reason why DynaSLAM is slightly less accurate is that the estimated trajectory is longer, and there is therefore room for accumulating errors.
- **`C4`** [Section 'KITTI Dataset' & Tables tab:stereo, tab:monoKITTI (in raw/latex/root.tex)]: On KITTI stereo and monocular sequences, DynaSLAM improves tracking when most vehicles are moving (e.g., KITTI 01, 04) and is slightly less accurate when vehicles are mostly parked (KITTI 00, 02, 06), while producing a static map.
  > In the sequences in which most of the recorded cars and vehicles are parked (hence static), the absolute trajectory RMSE is usually bigger since the keypoints used for tracking are more distant and usually belong to low-texture areas (KITTI 00, KITTI 02, KITTI 06).
- **`C5`** [Section 'Timing Analysis' & Table tab:Time (in raw/latex/root.tex)]: DynaSLAM is not real-time: multi-view geometry takes 235.98-333.68 ms/frame and background inpainting takes 183.56-208.09 ms/frame, in addition to Mask R-CNN (~195 ms/frame reported by He et al.).
  > Note that DynaSLAM is not optimized for real-time operation.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
