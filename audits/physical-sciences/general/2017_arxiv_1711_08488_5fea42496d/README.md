# Audit Report: Frustum PointNets for 3D Object Detection from RGB-D Data

## Executive Summary

- **Paper ID:** `arxiv_1711_08488_5fea42496d`
- **Status:** `in_review`
- **Authors:** Charles R. Qi, Wei Liu, Chenxia Wu, Hao Su, Leonidas J. Guibas
- **Year:** 2017
- **Venue:** IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings - IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/cvpr.2018.00102`
- **arXiv ID:** `1711.08488`
- **Paper Type:** `methodological`
- **Identification Strategy:** No causal identification; supervised deep-learning benchmark evaluation on KITTI and SUN-RGBD (AP at stated 3D/BEV IoU thresholds), with KITTI car train/val ablations using ground-truth 2D boxes and 3D box estimation accuracy at IoU 0.7
- **Generated At:** 2026-12-18 01:30:22 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 3 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 4 |
| Total Tickets | 7 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Introduction; Comparing with state-of-the-art Methods, KITTI paragraph; table_1 and table_2] (Tables: table_1, table_2, table_3, table_4, table_5, table_18): Frustum PointNets outperform the previous state of the art (MV3D) on the KITTI test set for 3D object detection and bird's-eye-view localization across cars, pedestrians and cyclists, while running at real-time speed (reported as 5 fps).
  > Compared with the previous state of the art \cite{cvpr17chen}, our method is 8.04% better on 3D car AP with high efficiency (running at 5 fps).
- **`C2`** [Abstract; Introduction; Comparing with state-of-the-art Methods, SUN-RGBD paragraph; table_6 and table_20] (Tables: table_6, table_20): The same Frustum PointNet pipeline generalizes to indoor SUN-RGBD data, achieving state-of-the-art 3D detection mAP (IoU 0.25) and much faster inference than DSS, COG and 2D-driven baselines.
  > By applying the same pipeline we used for KITTI data set, we've achieved state-of-the-art performance on SUN-RGBD benchmark (Tab. \ref{tab:sunrgbd}) with significantly higher mAP as well as much faster (10x-1000x) inference speed.
- **`C3`** [Architecture Design Analysis, Comparing with alternative approaches for 3D detection; table_7] (Tables: table_7): On KITTI val cars with ground-truth 2D boxes, direct 3D instance segmentation in the frustum point cloud (PointNet with 3D mask) greatly outperforms CNN baselines on RGB-D/depth images and PointNet variants using no mask or a 2D mask, for 3D box estimation accuracy at IoU 0.7.
  > However, both CNN baselines get far worse results compared to our main method.
- **`C4`** [Architecture Design Analysis, Effects of point cloud normalization; 3D Instance Segmentation and Amodal 3D Box Estimation sections; table_9 (table_8 is the commented duplicate)] (Tables: table_9): Point-cloud coordinate normalization is critical for KITTI 3D box estimation: frustum rotation to center view, mask-centroid subtraction, and T-Net alignment to the object center each improve accuracy, jointly raising it from 12.5 to 74.3.
  > We see that both frustum rotation (such that frustum points have more similar XYZ distributions) and mask centroid subtraction (such that object points have smaller and more canonical XYZ) are critical.
- **`C5`** [Training with Multi-task Losses, Corner Loss paragraph; Architecture Design Analysis, Effects of regression loss formulation and corner loss; table_10] (Tables: table_10): For KITTI 3D box regression, a normalized classification-plus-residual (cls-reg) formulation for size and heading combined with the proposed corner-loss regularization achieves the best 3D box estimation accuracy, improving over regression-only training.
  > In Tab. \ref{tab:corner_loss} we compare different loss options and show that a combination of ``cls-reg'' loss (the classification and residual regression approach for heading and size regression) and a regularizing corner loss achieves the best result.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [MEDIUM] Combined bird's-eye-view gain is confined to the Hard subset (`tkt_8a264b9e9ac6`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The supplement presents bird's-eye-view proposals as giving better overall detection when combined with camera-frustum proposals, and calls the improvement significant. In the KITTI validation bird's-eye-view results table, the combined system is unchanged on Easy (83.76 versus 83.76), slightly lower on Moderate (70.91 versus 70.92), and higher only on Hard (67.47 versus 63.65, a gain of 3.82 points). The average gain across the three difficulty levels is only 1.27 points and comes entirely from Hard, with no uncertainty estimate or significance test reported. The main KITTI test results for the frustum-only system are unaffected, but the supplement's combined-system improvement is overstated as a general gain.

**Evidence Anchors:**
- **Location:** Bird's Eye View PointNets section (supplement), opening paragraph (`text`, file `parsed/paper.md`)
> which adds another orthogonal proposal source to achieve better overall 3D detection performance
- **Location:** Caption of the KITTI validation 3D AP table for bird's-eye-view proposals (supplement) (`text`, file `parsed/paper.md`)
> we see a significant improvement in 3D AP (3.82%) on hard cases compared with our frustum only method
- **Location:** KITTI validation 3D AP table for bird's-eye-view proposals, Ours (Frustum) row (`table`, file `parsed/paper.md`)
> | Ours (Frustum) | 83.76 | 70.92 | 63.65 |
- **Location:** KITTI validation 3D AP table for bird's-eye-view proposals, Ours (Frustum + BV) row (`table`, file `parsed/paper.md`)
> | Ours (Frustum + BV) | 83.76 | 70.91 | 67.47 |

**Math / Logic Trace:**

Hard: 67.47 - 63.65 = 3.82 points. Easy: 83.76 - 83.76 = 0.00. Moderate: 70.91 - 70.92 = -0.01. Mean across the three levels: (0.00 - 0.01 + 3.82) / 3 = 1.27 points. Two of three difficulty levels show no improvement, which contradicts the unqualified 'better overall' framing, and the word 'significant' is used with no variance, confidence interval, or statistical test anywhere in the section.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The supplement presents bird's-eye-view proposals as giving better overall detection when combined with camera-frustum proposals, and calls the improvement significant. In the KITTI validation bird's-eye-view results table, the combined system is unchanged on Easy (83.76 versus 83.76), slightly lower on Moderate (70.91 versus 70.92), and higher only on Hard (67.47 versus 63.65, a gain of 3.82 points). The average gain across the three difficulty levels is only 1.27 points and comes entirely from Hard, with no uncertainty estimate or significance test reported. The main KITTI test results for the frustum-only system are unaffected, but the supplement's combined-system improvement is overstated as a general gain.
  - **Anchor (Bird's Eye View PointNets section (supplement), opening paragraph, `text`, `parsed/paper.md`):**
    > which adds another orthogonal proposal source to achieve better overall 3D detection performance
  - **Anchor (Caption of the KITTI validation 3D AP table for bird's-eye-view proposals (supplement), `text`, `parsed/paper.md`):**
    > we see a significant improvement in 3D AP (3.82%) on hard cases compared with our frustum only method
  - **Anchor (KITTI validation 3D AP table for bird's-eye-view proposals, Ours (Frustum) row, `table`, `parsed/paper.md`):**
    > | Ours (Frustum) | 83.76 | 70.92 | 63.65 |
  - **Anchor (KITTI validation 3D AP table for bird's-eye-view proposals, Ours (Frustum + BV) row, `table`, `parsed/paper.md`):**
    > | Ours (Frustum + BV) | 83.76 | 70.91 | 67.47 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** The table arithmetic in the ticket is correct (Easy 0.00, Moderate -0.01, Hard +3.82, mean +1.27), but the ticket as written overstates and is already addressed by the authors' own scoping. The caption explicitly limits the 'significant improvement' wording to hard cases, and the Results paragraph likewise presents the combined gain as '(3.8% AP improvement on hard cases)', not as a uniform gain at every difficulty. The section also discloses that BV boxes are down-weighted because BV is the weaker detector, which is consistent with Hard-only rescue. The mean across the three levels is still positive (+1.27), so the introductory 'better overall' phrase is not contradicted in the mean sense, and this supplementary validation-only extension does not affect the main KITTI test claim C1 (as the ticket itself concedes). A major-tier general-gain spin flaw is therefore not established.
  - **Anchor (Caption of the KITTI validation 3D AP table for bird's-eye-view proposals (supplement) - claim scoped to hard cases, `text`, `parsed/paper.md`):**
    > we see a significant improvement in 3D AP (3.82%) on hard cases compared with our frustum only method
  - **Anchor (Bird's Eye View PointNets Results paragraph (supplement) - gain explicitly scoped to hard cases, `text`, `parsed/paper.md`):**
    > can be combined to achieve an even better performance (3.8% AP improvement on hard cases)
  - **Anchor (Bird's Eye View PointNets section (supplement), paragraph on combining frustum and BV detections with 3D NMS, `text`, `parsed/paper.md`):**
    > We also apply a weight (0.5) to 3D boxes from BV PointNets since it is a weaker detector compared with our frustum one
  - **Anchor (KITTI validation 3D AP table for bird's-eye-view proposals, Ours (Frustum) row, `table`, `parsed/paper.md`):**
    > | Ours (Frustum) | 83.76 | 70.92 | 63.65 |
  - **Anchor (KITTI validation 3D AP table for bird's-eye-view proposals, Ours (Frustum + BV) row, `table`, `parsed/paper.md`):**
    > | Ours (Frustum + BV) | 83.76 | 70.91 | 67.47 |
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `DEFENDED`
  - **Rationale:** DEFENDED in narrowed form. I accept the meta-reviewer's points that the caption and the Results parenthetical place the 3.82-point figure on Hard, that a simple three-level mean is positive, and that the main KITTI test claim is untouched - so I no longer defend any suggestion that the Hard location was hidden. The remaining spin is in the section's own framing and in one word the challenge never addresses. The opening sentence promises 'better overall 3D detection performance' with no difficulty qualifier, and the Results lead-in announces 'even better performance' before its Hard parenthetical; neither statement reports the simple mean the meta-reviewer later uses to rescue 'overall', and at Moderate the combined row sits below frustum-only. New evidence in the same section explains why: the stated mechanism is rescuing highly occluded cars missed by the 2D detector, and the BV-only row trails frustum-only by 14.26 points on Easy and 8.62 on Moderate but only 3.92 on Hard (27.49% of the Easy deficit), i.e. a Hard-rescue pattern rather than a general lift. Summed across levels the net is +3.81, of which Hard contributes 3.82 (100.26%); Easy plus Moderate sum to -0.01. Finally, the caption still calls this a 'significant improvement' while the table gives one AP value per level per method and the section reports no spread, repeat run, interval or test, so Hard-scoping the point estimate does not justify the statistical word. That unqualified framing plus untested 'significant' is the narrowed flaw I defend.
  - **Anchor (Bird's Eye View PointNets section (supplement), opening paragraph - unqualified overall framing, `text`, `parsed/paper.md`):**
    > which adds another orthogonal proposal source to achieve better overall 3D detection performance
  - **Anchor (Caption of the KITTI validation 3D AP table for bird's-eye-view proposals (supplement) - full caption sentence, `text`, `parsed/paper.md`):**
    > By using both proposals from RGB view (frustum) and bird's eye view (BV), we see a significant improvement in 3D AP (3.82%) on hard cases compared with our frustum only method
  - **Anchor (Bird's Eye View PointNets Results paragraph (supplement) - full lead-in sentence, `text`, `parsed/paper.md`):**
    > we show in the last row of Tab. \ref{tab:td_re} that bird's eye view and RGB view proposals can be combined to achieve an even better performance (3.8% AP improvement on hard cases)
  - **Anchor (Bird's Eye View PointNets Results paragraph (supplement) - stated rescue mechanism for missed highly occluded cars, `text`, `parsed/paper.md`):**
    > while our 2D detector misses some highly occluded cars
  - **Anchor (KITTI validation 3D AP table for bird's-eye-view proposals, Ours (BV) row, `table`, `parsed/paper.md`):**
    > | Ours (BV) | 69.50 | 62.30 | 59.73 |
  - **Anchor (KITTI validation 3D AP table for bird's-eye-view proposals, Ours (Frustum) row, `table`, `parsed/paper.md`):**
    > | Ours (Frustum) | 83.76 | 70.92 | 63.65 |
  - **Anchor (KITTI validation 3D AP table for bird's-eye-view proposals, Ours (Frustum + BV) row, `table`, `parsed/paper.md`):**
    > | Ours (Frustum + BV) | 83.76 | 70.91 | 67.47 |
  - **Verification Command (`analysis`):** `/home/epsilon/Desktop/auto-peer-review/.venv/bin/python verify_bv_r3.py` (exit `0` — BV-only minus Frustum-only: Easy -14.26, Moderate -8.62, Hard -3.92; combined Easy+Moderate summed change = -0.01; net summed gain = 3.81 with Hard gain 3.82 = 100.26% of net; Hard BV-only deficit = 27.49% of Easy BV-only deficit; 1 AP value per difficulty level per method in the table.)
- **R4 — `meta_reviewer` (muse-ember-1.1-max):** `DEFENDED` → `CONSENSUS_FLAW`
  - **Rationale:** Uphold only in the narrowed form defended in Round 3. I accept the Round 2 challenge on three points: the caption and the Results parenthetical do scope the 3.82-point figure to Hard cases, the simple mean across Easy/Moderate/Hard is positive (+1.27 points), and the main KITTI test claim C1 is unaffected - so this is not a finding that the authors hid where the gain occurs or that C1 fails. What remains conclusively shown by the table and the section wording is a framing flaw. The section opens by promising 'better overall 3D detection performance' with no difficulty qualifier, and the Results sentence announces 'even better performance' before its Hard parenthetical, yet the combined system is unchanged on Easy (83.76 vs 83.76), slightly lower on Moderate (70.91 vs 70.92, -0.01), and higher only on Hard (67.47 vs 63.65, +3.82). Summed across the three levels the net is +3.81, of which Hard contributes 3.82 (100.26%), while Easy plus Moderate sum to -0.01. The authors' own explanation fits a Hard-rescue pattern: the stated purpose is rescuing highly occluded cars missed by the 2D detector, and the BV-only row trails frustum-only by 14.26 points on Easy and 8.62 on Moderate but only 3.92 on Hard (27.49% of the Easy deficit). Finally, the caption calls this a 'significant improvement' while the table gives one AP value per level per method and the section reports no repeat run, spread, interval or test, so placing the point estimate on Hard does not justify the word 'significant'. The unqualified overall framing plus the untested 'significant' is the flaw sustained; it is confined to this supplementary validation extension.
  - **Anchor (Bird's Eye View PointNets section (supplement), opening paragraph - unqualified overall framing, `text`, `parsed/paper.md`):**
    > which adds another orthogonal proposal source to achieve better overall 3D detection performance
  - **Anchor (Caption of the KITTI validation 3D AP table for bird's-eye-view proposals (supplement) - full caption sentence, `text`, `parsed/paper.md`):**
    > By using both proposals from RGB view (frustum) and bird's eye view (BV), we see a significant improvement in 3D AP (3.82%) on hard cases compared with our frustum only method
  - **Anchor (Bird's Eye View PointNets Results paragraph (supplement) - full lead-in sentence, `text`, `parsed/paper.md`):**
    > we show in the last row of Tab. \ref{tab:td_re} that bird's eye view and RGB view proposals can be combined to achieve an even better performance (3.8% AP improvement on hard cases)
  - **Anchor (Bird's Eye View PointNets Results paragraph (supplement) - stated rescue mechanism for missed highly occluded cars, `text`, `parsed/paper.md`):**
    > while our 2D detector misses some highly occluded cars
  - **Anchor (KITTI validation 3D AP table for bird's-eye-view proposals, Ours (BV) row, `table`, `parsed/paper.md`):**
    > | Ours (BV) | 69.50 | 62.30 | 59.73 |
  - **Anchor (KITTI validation 3D AP table for bird's-eye-view proposals, Ours (Frustum) row, `table`, `parsed/paper.md`):**
    > | Ours (Frustum) | 83.76 | 70.92 | 63.65 |
  - **Anchor (KITTI validation 3D AP table for bird's-eye-view proposals, Ours (Frustum + BV) row, `table`, `parsed/paper.md`):**
    > | Ours (Frustum + BV) | 83.76 | 70.91 | 67.47 |
  - **Verification Command (`analysis`):** `/home/epsilon/Desktop/auto-peer-review/.venv/bin/python verify_bv_r4.py` (exit `0` — Combined minus Frustum-only: Easy 0.0, Moderate -0.01, Hard 3.82; mean difference 1.27; Easy+Moderate summed change -0.01; net summed change 3.81 with Hard gain 3.82 = 100.26% of net; BV-only minus Frustum-only Easy -14.26, Moderate -8.62, Hard -3.92; Hard BV-only deficit 27.49% of Easy deficit; 1 AP value per difficulty level per method in the table.)

### [LOW] 167 ms timing implies about 6 frames per second, not 5 (`tkt_27245a994544`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper repeatedly describes the PointNet++ (v2) system as running at 5 frames per second, including a figure caption that links 5 frames per second to the v2 test scores. The runtime table in the supplement, measured with 32 proposals, gives a v2 total of 167 milliseconds (60 + 88 + 19), which converts to 1000/167 = 5.99 frames per second, not 5. At exactly 5 frames per second the per-frame budget is 200 milliseconds, 33 milliseconds more than the v2 total in the table. Either the speed is understated by about one frame per second or about 33 milliseconds of end-to-end overhead is missing from the decomposition. The direction is conservative and the real-time conclusion still holds under the table numbers, so this is a minor numerical inconsistency rather than a threat to the main accuracy claim.

**Evidence Anchors:**
- **Location:** Figure caption for Frustum PointNet visualizations on KITTI validation set (PointNet++ results) (`text`, file `parsed/paper.md`)
> running at 5 fps and achieving test set 3D AP of 70.39
- **Location:** Caption of the supplement runtime table (3D detector runtime) (`table`, file `parsed/paper.md`)
> Thirty-two region proposals used for frustum-based PointNets
- **Location:** Supplement runtime table, v2 row (`table`, file `parsed/paper.md`)
> | v2 | 60 ms | 88 ms | 19 ms | 167 ms |
- **Location:** Supplement runtime table, v1 row (`table`, file `parsed/paper.md`)
> | v1 | 60 ms | 18 ms | 10 ms | 88 ms |

**Math / Logic Trace:**

v2: 60 + 88 + 19 = 167 ms; 1000 / 167 = 5.99 frames per second. v1: 60 + 18 + 10 = 88 ms; 1000 / 88 = 11.36 frames per second. A rate of exactly 5 frames per second implies 1000 / 5 = 200 ms per frame, a gap of 200 - 167 = 33 ms from the printed v2 total. The component sums themselves are correct; the inconsistency is between the printed total and the printed 5 frames-per-second rate for the same v2 system.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper repeatedly describes the PointNet++ (v2) system as running at 5 frames per second, including a figure caption that links 5 frames per second to the v2 test scores. The runtime table in the supplement, measured with 32 proposals, gives a v2 total of 167 milliseconds (60 + 88 + 19), which converts to 1000/167 = 5.99 frames per second, not 5. At exactly 5 frames per second the per-frame budget is 200 milliseconds, 33 milliseconds more than the v2 total in the table. Either the speed is understated by about one frame per second or about 33 milliseconds of end-to-end overhead is missing from the decomposition. The direction is conservative and the real-time conclusion still holds under the table numbers, so this is a minor numerical inconsistency rather than a threat to the main accuracy claim.
  - **Anchor (Figure caption for Frustum PointNet visualizations on KITTI validation set (PointNet++ results), `text`, `parsed/paper.md`):**
    > running at 5 fps and achieving test set 3D AP of 70.39
  - **Anchor (Caption of the supplement runtime table (3D detector runtime), `table`, `parsed/paper.md`):**
    > Thirty-two region proposals used for frustum-based PointNets
  - **Anchor (Supplement runtime table, v2 row, `table`, `parsed/paper.md`):**
    > | v2 | 60 ms | 88 ms | 19 ms | 167 ms |
  - **Anchor (Supplement runtime table, v1 row, `table`, `parsed/paper.md`):**
    > | v1 | 60 ms | 18 ms | 10 ms | 88 ms |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed from the printed runtime table: v2 components 60 + 88 + 19 = 167 ms, and 1000/167 = 5.99 frames per second, not 5. Exactly 5 frames per second implies a 200 ms per-frame budget, leaving an unexplained 33 ms gap from the printed v2 total for the same PointNet++ (v2) system whose test scores the figure caption links to the 5 fps rate. The Runtime and Model Size text presents this decomposition as the v2 inference time on a GTX 1080 with a single CPU core and offers no overhead term, different proposal-count condition, or other explanation for the gap. The error is conservative (it understates speed and the real-time conclusion still holds), so impact is minor, but the printed total and printed rate remain numerically inconsistent.
  - **Anchor (Figure caption for Frustum PointNet visualizations on KITTI validation set (PointNet++ results), `text`, `parsed/paper.md`):**
    > running at 5 fps and achieving test set 3D AP of 70.39
  - **Anchor (Caption of the supplement runtime table (3D detector runtime), `table`, `parsed/paper.md`):**
    > Thirty-two region proposals used for frustum-based PointNets
  - **Anchor (Supplement runtime table, v2 row, `table`, `parsed/paper.md`):**
    > | v2 | 60 ms | 88 ms | 19 ms | 167 ms |
  - **Anchor (Supplement runtime table, v1 row, `table`, `parsed/paper.md`):**
    > | v1 | 60 ms | 18 ms | 10 ms | 88 ms |

### [LOW] Claim that the custom 2D detector is competitive or better is not supported by its own table (`tkt_54043ce23643`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The supplement says the custom image detector achieved competitive or better results than the leading entries on the KITTI leaderboard. In the KITTI test 2D detection table, its nine-cell average AP is 80.38, the lowest of the three systems compared (SWC 81.46, RRC 80.56). It beats the best competitor in only 2 of 9 category-and-difficulty cells, beats SWC in 3 of 9 cells and RRC in 4 of 9 cells, and trails the best competitor by 6.64 points on cars Hard (80.80 versus 87.44) and by 5.33 points on cyclists Moderate (72.25 versus 77.58). Being within about a point on average might be called competitive, but the 'or better' part is unsupported in most cells. This wording does not change the main 3D test scores, so the impact is minor.

**Evidence Anchors:**
- **Location:** Details on RGB Detector section (supplement), paragraph discussing the KITTI test 2D results (`text`, file `parsed/paper.md`)
> Our detector has achieved competitive or better results than current leading players on KITTI leader board
- **Location:** KITTI test 2D detection AP table (supplement), SWC row (`table`, file `parsed/paper.md`)
> | SWC | 90.82 | 90.05 | 80.59 | 87.06 | 78.65 | 73.92 | 86.02 | 77.58 | 68.44 |
- **Location:** KITTI test 2D detection AP table (supplement), RRC row (`table`, file `parsed/paper.md`)
> | RRC \cite{Ren17CVPR} | 90.61 | 90.22 | 87.44 | 84.14 | 75.33 | 70.39 | 84.96 | 76.47 | 65.46 |
- **Location:** KITTI test 2D detection AP table (supplement), Ours row (`table`, file `parsed/paper.md`)
> | Ours | 90.78 | 90.00 | 80.80 | 87.81 | 77.25 | 74.46 | 84.90 | 72.25 | 65.14 |

**Math / Logic Trace:**

Nine-cell means: SWC 733.13/9 = 81.46, RRC 725.02/9 = 80.56, Ours 723.39/9 = 80.38 (lowest). Ours exceeds max(SWC, RRC) in only Pedestrians Easy (+0.75) and Pedestrians Hard (+0.54): 2 of 9 cells. Wins head-to-head: 3 of 9 against SWC, 4 of 9 against RRC. Largest deficits to the best competitor: Cars Hard 80.80 - 87.44 = -6.64 and Cyclists Moderate 72.25 - 77.58 = -5.33. These recomputations contradict an unqualified 'competitive or better' characterization.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The supplement says the custom image detector achieved competitive or better results than the leading entries on the KITTI leaderboard. In the KITTI test 2D detection table, its nine-cell average AP is 80.38, the lowest of the three systems compared (SWC 81.46, RRC 80.56). It beats the best competitor in only 2 of 9 category-and-difficulty cells, beats SWC in 3 of 9 cells and RRC in 4 of 9 cells, and trails the best competitor by 6.64 points on cars Hard (80.80 versus 87.44) and by 5.33 points on cyclists Moderate (72.25 versus 77.58). Being within about a point on average might be called competitive, but the 'or better' part is unsupported in most cells. This wording does not change the main 3D test scores, so the impact is minor.
  - **Anchor (Details on RGB Detector section (supplement), paragraph discussing the KITTI test 2D results, `text`, `parsed/paper.md`):**
    > Our detector has achieved competitive or better results than current leading players on KITTI leader board
  - **Anchor (KITTI test 2D detection AP table (supplement), SWC row, `table`, `parsed/paper.md`):**
    > | SWC | 90.82 | 90.05 | 80.59 | 87.06 | 78.65 | 73.92 | 86.02 | 77.58 | 68.44 |
  - **Anchor (KITTI test 2D detection AP table (supplement), RRC row, `table`, `parsed/paper.md`):**
    > | RRC \cite{Ren17CVPR} | 90.61 | 90.22 | 87.44 | 84.14 | 75.33 | 70.39 | 84.96 | 76.47 | 65.46 |
  - **Anchor (KITTI test 2D detection AP table (supplement), Ours row, `table`, `parsed/paper.md`):**
    > | Ours | 90.78 | 90.00 | 80.80 | 87.81 | 77.25 | 74.46 | 84.90 | 72.25 | 65.14 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed from the printed KITTI test 2D table: nine-cell means are SWC 81.46, RRC 80.56, and Ours 80.38 (lowest of the three). Ours beats the best competitor in only 2 of 9 cells (Pedestrians Easy and Hard), beats SWC in 3 of 9 cells and RRC in 4 of 9 cells, and trails the best competitor by 6.64 points on Cars Hard (80.80 vs 87.44) and 5.33 points on Cyclists Moderate (72.25 vs 77.58). Being within about a point on average could support 'competitive', but no text in the section defines an aggregate on which 'or better' holds, and the table contradicts an unqualified 'competitive or better than current leading players' characterization. Impact is minor because this is supplement wording about the 2D detector and does not change the main 3D test scores.
  - **Anchor (Details on RGB Detector section (supplement), paragraph discussing the KITTI test 2D results, `text`, `parsed/paper.md`):**
    > Our detector has achieved competitive or better results than current leading players on KITTI leader board
  - **Anchor (KITTI test 2D detection AP table (supplement), SWC row, `table`, `parsed/paper.md`):**
    > | SWC | 90.82 | 90.05 | 80.59 | 87.06 | 78.65 | 73.92 | 86.02 | 77.58 | 68.44 |
  - **Anchor (KITTI test 2D detection AP table (supplement), RRC row, `table`, `parsed/paper.md`):**
    > | RRC \cite{Ren17CVPR} | 90.61 | 90.22 | 87.44 | 84.14 | 75.33 | 70.39 | 84.96 | 76.47 | 65.46 |
  - **Anchor (KITTI test 2D detection AP table (supplement), Ours row, `table`, `parsed/paper.md`):**
    > | Ours | 90.78 | 90.00 | 80.80 | 87.81 | 77.25 | 74.46 | 84.90 | 72.25 | 65.14 |


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (4)

### [HIGH] Small ablation gains presented as firm improvements without repeat runs or any measure of variability (`tkt_ea90f626fada`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The validation ablation tables report a single accuracy for each variant, with no repeat training runs, no spread or interval, and no count of validation cars for those tables. Yet close calls are treated as settled wins: adding the alignment step (T-Net) is said to contribute significantly for a 71.5 to 74.3 gain, normalizing the cls-reg loss gains only 71.8 to 72.2 (0.4 points), and the corner loss gains 72.2 to 74.3 (2.1 points). A simple scale check (script) shows the 0.4-point gain is far inside ordinary sampling noise and the 2.1-point gain also falls short at an illustrative validation size, while the 2.8-point T-Net gain is only borderline before any run-to-run training variation (random point sampling, augmentation and a single early-stopped snapshot) is even considered. The proper paired counts needed for a matched comparison are not reported either. Large gaps, such as regression-only 62.9 versus cls-reg 71.8, are not challenged here; what is not established is the ordering and attribution of the close variants that the text calls significant, critical or best.

**Evidence Anchors:**
- **Location:** Architecture Design Analysis, Effects of point cloud normalization paragraph (`text`, file `parsed/paper.md`)
> extra alignment of object point cloud to object center by T-Net also contributes significantly to the performance
- **Location:** Normalization ablation table, frustum rotation + mask centralize row (`table`, file `parsed/paper.md`)
> | $\surd$ | $\surd$ | - | 71.5 |
- **Location:** Normalization ablation table, all three steps row (`table`, file `parsed/paper.md`)
> | $\surd$ | $\surd$ | $\surd$ | 74.3 |
- **Location:** Loss-formulation ablation table, plain cls-reg row (`table`, file `parsed/paper.md`)
> | cls-reg | - | 71.8 |
- **Location:** Loss-formulation ablation table, normalized cls-reg row (`table`, file `parsed/paper.md`)
> | cls-reg (normalized) | - | 72.2 |
- **Location:** Loss-formulation ablation table, normalized cls-reg plus corner loss row (`table`, file `parsed/paper.md`)
> | cls-reg (normalized) | corner loss | 74.3 |
- **Location:** Supplement, KITTI Training paragraph (`text`, file `parsed/paper.md`)
> We picked the early stopped (200 epochs) snapshot models for evaluation.

**Math / Logic Trace:**

Gaps recomputed from the printed accuracies: 74.3-71.5=2.8 pp (T-Net on top), 72.2-71.8=0.4 pp (normalization of cls-reg), 74.3-72.2=2.1 pp (corner loss on top). For two proportions near 0.72 the unpaired standard error of a difference at N=1929 is about 1.4-1.5 pp, giving z=0.28 for the 0.4 pp gap and z=1.47 for the 2.1 pp gap; the 2.8 pp gap gives z=1.96, i.e. borderline on sampling noise alone, with training-run variation entirely unreported (single early-stopped snapshot, no repeats). No paired discordant counts are given, so a matched test cannot be reconstructed from the tables.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The validation ablation tables report a single accuracy for each variant, with no repeat training runs, no spread or interval, and no count of validation cars for those tables. Yet close calls are treated as settled wins: adding the alignment step (T-Net) is said to contribute significantly for a 71.5 to 74.3 gain, normalizing the cls-reg loss gains only 71.8 to 72.2 (0.4 points), and the corner loss gains 72.2 to 74.3 (2.1 points). A simple scale check (script) shows the 0.4-point gain is far inside ordinary sampling noise and the 2.1-point gain also falls short at an illustrative validation size, while the 2.8-point T-Net gain is only borderline before any run-to-run training variation (random point sampling, augmentation and a single early-stopped snapshot) is even considered. The proper paired counts needed for a matched comparison are not reported either. Large gaps, such as regression-only 62.9 versus cls-reg 71.8, are not challenged here; what is not established is the ordering and attribution of the close variants that the text calls significant, critical or best.
  - **Anchor (Architecture Design Analysis, Effects of point cloud normalization paragraph, `text`, `parsed/paper.md`):**
    > extra alignment of object point cloud to object center by T-Net also contributes significantly to the performance
  - **Anchor (Normalization ablation table, frustum rotation + mask centralize row, `table`, `parsed/paper.md`):**
    > | $\surd$ | $\surd$ | - | 71.5 |
  - **Anchor (Normalization ablation table, all three steps row, `table`, `parsed/paper.md`):**
    > | $\surd$ | $\surd$ | $\surd$ | 74.3 |
  - **Anchor (Loss-formulation ablation table, plain cls-reg row, `table`, `parsed/paper.md`):**
    > | cls-reg | - | 71.8 |
  - **Anchor (Loss-formulation ablation table, normalized cls-reg row, `table`, `parsed/paper.md`):**
    > | cls-reg (normalized) | - | 72.2 |
  - **Anchor (Loss-formulation ablation table, normalized cls-reg plus corner loss row, `table`, `parsed/paper.md`):**
    > | cls-reg (normalized) | corner loss | 74.3 |
  - **Anchor (Supplement, KITTI Training paragraph, `text`, `parsed/paper.md`):**
    > We picked the early stopped (200 epochs) snapshot models for evaluation.

### [HIGH] 2D-versus-3D mask comparison mixes mask type with backbone, input representation and mask-model training data (`tkt_d5933d3ed835`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the comparison table for ways to get a 3D box, the PointNet with a 3D mask scores 74.3 against 61.6 for PointNet with a 2D mask, and the text attributes the gap to 2D masks being unable to cleanly segment the object in 3D. But the rows differ in more than mask type. The image-based baselines are VGG models on RGB-D image patches, while the proposed rows use PointNet on point clouds; and crucially the 2D mask is produced by an FCN trained from the COCO dataset, whereas the 3D mask PointNet is trained on KITTI with labels taken as all points inside the ground-truth 3D box. Training data, supervision source, architecture and input form therefore all change together with mask type. The size of these non-mask factors is comparable to the mask gap itself: with no mask at all, PointNet (33.5) already beats ConvNet (18.3) by 15.2 points, larger than the 12.7-point 3D-versus-2D mask gap. The table does show these particular implementations scoring in that order, and the authors fairly note the CNN baselines share the same box parameterization and losses; it does not isolate a clean causal advantage of 3D over 2D masking.

**Evidence Anchors:**
- **Location:** Architecture Design Analysis, Comparing with alternative approaches paragraph, description of the second CNN baseline (`text`, file `parsed/paper.md`)
> uses a FCN trained from the COCO dataset for 2D mask estimation
- **Location:** Architecture Design Analysis, Comparing with alternative approaches paragraph, CNN baseline setup (`text`, file `parsed/paper.md`)
> The baseline methods trained VGG \cite{simonyan2014very} models on ground truth boxes of RGB-D images and adopt the same box parameter and loss functions as our main method.
- **Location:** Supplement, KITTI Training paragraph, 3D segmentation labels (`text`, file `parsed/paper.md`)
> To get ground truth for 3D instance segmentation we simply consider all points that fall into the ground truth 3D bounding box as object points.
- **Location:** Comparison table for 2D and 3D approaches, ConvNet no-mask row (`table`, file `parsed/paper.md`)
> | ConvNet | - | image | 18.3 |
- **Location:** Comparison table for 2D and 3D approaches, PointNet no-mask row (`table`, file `parsed/paper.md`)
> | PointNet | - | point cloud | 33.5 |
- **Location:** Comparison table for 2D and 3D approaches, PointNet 2D-mask row (`table`, file `parsed/paper.md`)
> | PointNet | 2D | point cloud | 61.6 |
- **Location:** Comparison table for 2D and 3D approaches, PointNet 3D-mask row (`table`, file `parsed/paper.md`)
> | PointNet | 3D | point cloud | 74.3 |
- **Location:** Architecture Design Analysis, Comparing with alternative approaches paragraph (`text`, file `parsed/paper.md`)
> since a 2D mask is not able to cleanly segment the 3D object, the performance is more than 12% worse than that with the 3D segmentation

**Math / Logic Trace:**

Printed accuracies: PointNet 3D mask 74.3 minus PointNet 2D mask 61.6 = 12.7 pp (the attributed mask effect). With mask label held at 'none', PointNet 33.5 minus ConvNet 18.3 = 15.2 pp, which is purely an architecture-plus-representation change and is larger than 12.7 pp. The 2D mask source is an FCN trained from COCO while the 3D mask is trained with KITTI ground-truth-box labels, so mask dimensionality is not the only thing varying across the decisive rows.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the comparison table for ways to get a 3D box, the PointNet with a 3D mask scores 74.3 against 61.6 for PointNet with a 2D mask, and the text attributes the gap to 2D masks being unable to cleanly segment the object in 3D. But the rows differ in more than mask type. The image-based baselines are VGG models on RGB-D image patches, while the proposed rows use PointNet on point clouds; and crucially the 2D mask is produced by an FCN trained from the COCO dataset, whereas the 3D mask PointNet is trained on KITTI with labels taken as all points inside the ground-truth 3D box. Training data, supervision source, architecture and input form therefore all change together with mask type. The size of these non-mask factors is comparable to the mask gap itself: with no mask at all, PointNet (33.5) already beats ConvNet (18.3) by 15.2 points, larger than the 12.7-point 3D-versus-2D mask gap. The table does show these particular implementations scoring in that order, and the authors fairly note the CNN baselines share the same box parameterization and losses; it does not isolate a clean causal advantage of 3D over 2D masking.
  - **Anchor (Architecture Design Analysis, Comparing with alternative approaches paragraph, description of the second CNN baseline, `text`, `parsed/paper.md`):**
    > uses a FCN trained from the COCO dataset for 2D mask estimation
  - **Anchor (Architecture Design Analysis, Comparing with alternative approaches paragraph, CNN baseline setup, `text`, `parsed/paper.md`):**
    > The baseline methods trained VGG \cite{simonyan2014very} models on ground truth boxes of RGB-D images and adopt the same box parameter and loss functions as our main method.
  - **Anchor (Supplement, KITTI Training paragraph, 3D segmentation labels, `text`, `parsed/paper.md`):**
    > To get ground truth for 3D instance segmentation we simply consider all points that fall into the ground truth 3D bounding box as object points.
  - **Anchor (Comparison table for 2D and 3D approaches, ConvNet no-mask row, `table`, `parsed/paper.md`):**
    > | ConvNet | - | image | 18.3 |
  - **Anchor (Comparison table for 2D and 3D approaches, PointNet no-mask row, `table`, `parsed/paper.md`):**
    > | PointNet | - | point cloud | 33.5 |
  - **Anchor (Comparison table for 2D and 3D approaches, PointNet 2D-mask row, `table`, `parsed/paper.md`):**
    > | PointNet | 2D | point cloud | 61.6 |
  - **Anchor (Comparison table for 2D and 3D approaches, PointNet 3D-mask row, `table`, `parsed/paper.md`):**
    > | PointNet | 3D | point cloud | 74.3 |
  - **Anchor (Architecture Design Analysis, Comparing with alternative approaches paragraph, `text`, `parsed/paper.md`):**
    > since a 2D mask is not able to cleanly segment the 3D object, the performance is more than 12% worse than that with the 3D segmentation

### [MEDIUM] Normalization and corner-loss ablations test key ingredients only inside the full combination (`tkt_223e5e9e94d5`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The normalization table tests only 5 of the 8 possible combinations of frustum rotation, mask centering and the T-Net alignment step. The T-Net appears only with both other steps already on, so its 2.8-point gain is a purely conditional, on-top-of-everything-else effect, yet the text says the table shows how each normalization step helps. The two parameter-free steps also interact strongly: rotation alone gains 35.6 points over no normalization, but only 6.9 points once centering is already applied (interaction -28.7 points), so separate credit for each step cannot be read off. The loss table has the same structure: the corner loss appears in exactly one of four rows, only together with normalized cls-reg, with no corner-loss-plus-regression-only or corner-loss-plus-unnormalized row. The tables do support 'full pipeline beats no normalization / regression-only', but not independent contributions of every ingredient or a general benefit of the corner loss.

**Evidence Anchors:**
- **Location:** Architecture Design Analysis, Effects of point cloud normalization paragraph (`text`, file `parsed/paper.md`)
> Tab. \ref{tab:pc_normalization} shows how each normalization step helps for 3D detection
- **Location:** Normalization ablation table, no-steps row (`table`, file `parsed/paper.md`)
> | - | - | - | 12.5 |
- **Location:** Normalization ablation table, rotation-only row (`table`, file `parsed/paper.md`)
> | $\surd$ | - | - | 48.1 |
- **Location:** Normalization ablation table, centering-only row (`table`, file `parsed/paper.md`)
> | - | $\surd$ | - | 64.6 |
- **Location:** Normalization ablation table, rotation + centering row (`table`, file `parsed/paper.md`)
> | $\surd$ | $\surd$ | - | 71.5 |
- **Location:** Normalization ablation table, all three steps row (`table`, file `parsed/paper.md`)
> | $\surd$ | $\surd$ | $\surd$ | 74.3 |
- **Location:** Loss-formulation ablation table, regression-only row (`table`, file `parsed/paper.md`)
> | regression only | - | 62.9 |
- **Location:** Loss-formulation ablation table, only corner-loss row (`table`, file `parsed/paper.md`)
> | cls-reg (normalized) | corner loss | 74.3 |

**Math / Logic Trace:**

All 2^3=8 combinations enumerated; tested set is {(0,0,0),(1,0,0),(0,1,0),(1,1,0),(1,1,1)}, missing {(0,0,1),(0,1,1),(1,0,1)} i.e. every T-Net combination except the full one. Conditional gains: rotation 48.1-12.5=35.6 alone vs 71.5-64.6=6.9 after centering; centering 64.6-12.5=52.1 alone vs 71.5-48.1=23.4 after rotation; interaction 71.5-48.1-64.6+12.5=-28.7 pp. In the loss table, corner loss occurs in 1 of 4 rows, always paired with normalized cls-reg.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The normalization table tests only 5 of the 8 possible combinations of frustum rotation, mask centering and the T-Net alignment step. The T-Net appears only with both other steps already on, so its 2.8-point gain is a purely conditional, on-top-of-everything-else effect, yet the text says the table shows how each normalization step helps. The two parameter-free steps also interact strongly: rotation alone gains 35.6 points over no normalization, but only 6.9 points once centering is already applied (interaction -28.7 points), so separate credit for each step cannot be read off. The loss table has the same structure: the corner loss appears in exactly one of four rows, only together with normalized cls-reg, with no corner-loss-plus-regression-only or corner-loss-plus-unnormalized row. The tables do support 'full pipeline beats no normalization / regression-only', but not independent contributions of every ingredient or a general benefit of the corner loss.
  - **Anchor (Architecture Design Analysis, Effects of point cloud normalization paragraph, `text`, `parsed/paper.md`):**
    > Tab. \ref{tab:pc_normalization} shows how each normalization step helps for 3D detection
  - **Anchor (Normalization ablation table, no-steps row, `table`, `parsed/paper.md`):**
    > | - | - | - | 12.5 |
  - **Anchor (Normalization ablation table, rotation-only row, `table`, `parsed/paper.md`):**
    > | $\surd$ | - | - | 48.1 |
  - **Anchor (Normalization ablation table, centering-only row, `table`, `parsed/paper.md`):**
    > | - | $\surd$ | - | 64.6 |
  - **Anchor (Normalization ablation table, rotation + centering row, `table`, `parsed/paper.md`):**
    > | $\surd$ | $\surd$ | - | 71.5 |
  - **Anchor (Normalization ablation table, all three steps row, `table`, `parsed/paper.md`):**
    > | $\surd$ | $\surd$ | $\surd$ | 74.3 |
  - **Anchor (Loss-formulation ablation table, regression-only row, `table`, `parsed/paper.md`):**
    > | regression only | - | 62.9 |
  - **Anchor (Loss-formulation ablation table, only corner-loss row, `table`, `parsed/paper.md`):**
    > | cls-reg (normalized) | corner loss | 74.3 |

### [LOW] Corner-loss weight is never given as a number and the printed corner-loss equation binds the wrong index (`tkt_31d89ee22699`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The combined training loss includes the corner loss multiplied by a weight written only as the symbol gamma, and the ablation text credits the combination with the best result without ever stating the numeric weight used for the headline 74.3 score. A commented-out sweep in the paper source (weights 0.1, 1, 10, 50 scoring 72.4, 73.2, 74.3, 73.9) shows the choice moves the score by up to 1.9 points, comparable to the entire claimed corner-loss gain of 2.1 points, so the exact configuration behind the headline number cannot be reproduced from the rendered text. In addition, as printed, the second inner sum of the corner-loss equation runs over index i (already used for the size class) while its terms are written with corner index k, which is bound only in the first inner sum; the intended meaning is obvious from context, so this is a localized notation error rather than a results-changing one.

**Evidence Anchors:**
- **Location:** Training with Multi-task Losses, combined loss equation (`text`, file `parsed/paper.md`)
> & L_{h-reg} + L_{s-cls} + L_{s-reg} + \gamma L_{corner})
- **Location:** Training with Multi-task Losses, corner-loss equation as printed (`text`, file `parsed/paper.md`)
> L_{corner} = \sum_{i=1}^{NS} \sum_{j=1}^{NH} \delta_{ij} min \{ \sum_{k=1}^{8} \| P_{k}^{ij} - P_{k}^{*}\|, \sum_{i=1}^{8} \| P_{k}^{ij} - P_{k}^{**} \| \}
- **Location:** Architecture Design Analysis, Effects of regression loss formulation and corner loss paragraph (`text`, file `parsed/paper.md`)
> a combination of ``cls-reg'' loss (the classification and residual regression approach for heading and size regression) and a regularizing corner loss achieves the best result
- **Location:** Loss-formulation ablation table, corner-loss row (`table`, file `parsed/paper.md`)
> | cls-reg (normalized) | corner loss | 74.3 |
- **Location:** Commented-out corner-loss weight sweep in the paper source, gamma=10 row (`table`, file `parsed/paper.md`)
> | % | 10 | 74.3 |

**Math / Logic Trace:**

Commented sweep values hard-coded in the script: max-min = 74.3-72.4 = 1.9 pp across gamma in {0.1,1,10,50}, versus the claimed corner gain 74.3-72.2=2.1 pp. Equation inspection: outer sums bind i=1..NS and j=1..NH; first inner sum binds k=1..8; second inner sum is printed as sum_{i=1}^{8} over terms P_k^{ij}, so its bound index (i) does not match the corner index (k) used in the summand, and it rebinds the size-class index i.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The combined training loss includes the corner loss multiplied by a weight written only as the symbol gamma, and the ablation text credits the combination with the best result without ever stating the numeric weight used for the headline 74.3 score. A commented-out sweep in the paper source (weights 0.1, 1, 10, 50 scoring 72.4, 73.2, 74.3, 73.9) shows the choice moves the score by up to 1.9 points, comparable to the entire claimed corner-loss gain of 2.1 points, so the exact configuration behind the headline number cannot be reproduced from the rendered text. In addition, as printed, the second inner sum of the corner-loss equation runs over index i (already used for the size class) while its terms are written with corner index k, which is bound only in the first inner sum; the intended meaning is obvious from context, so this is a localized notation error rather than a results-changing one.
  - **Anchor (Training with Multi-task Losses, combined loss equation, `text`, `parsed/paper.md`):**
    > & L_{h-reg} + L_{s-cls} + L_{s-reg} + \gamma L_{corner})
  - **Anchor (Training with Multi-task Losses, corner-loss equation as printed, `text`, `parsed/paper.md`):**
    > L_{corner} = \sum_{i=1}^{NS} \sum_{j=1}^{NH} \delta_{ij} min \{ \sum_{k=1}^{8} \| P_{k}^{ij} - P_{k}^{*}\|, \sum_{i=1}^{8} \| P_{k}^{ij} - P_{k}^{**} \| \}
  - **Anchor (Architecture Design Analysis, Effects of regression loss formulation and corner loss paragraph, `text`, `parsed/paper.md`):**
    > a combination of ``cls-reg'' loss (the classification and residual regression approach for heading and size regression) and a regularizing corner loss achieves the best result
  - **Anchor (Loss-formulation ablation table, corner-loss row, `table`, `parsed/paper.md`):**
    > | cls-reg (normalized) | corner loss | 74.3 |
  - **Anchor (Commented-out corner-loss weight sweep in the paper source, gamma=10 row, `table`, `parsed/paper.md`):**
    > | % | 10 | 74.3 |


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
