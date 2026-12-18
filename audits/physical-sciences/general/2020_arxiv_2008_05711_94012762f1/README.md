# Audit Report: Lift, Splat, Shoot: Encoding Images From Arbitrary Camera Rigs by Implicitly Unprojecting to 3D

## Executive Summary

- **Paper ID:** `arxiv_2008_05711_94012762f1`
- **Status:** `in_review`
- **Authors:** Jonah Philion, Sanja Fidler
- **Year:** 2020
- **Venue:** Lecture notes in computer science
- **Discipline:** Physical Sciences
- **DOI:** `10.1007/978-3-030-58568-6_12`
- **arXiv ID:** `2008.05711`
- **Paper Type:** `methodological`
- **Identification Strategy:** No causal identification strategy; supervised deep-learning benchmark comparison on nuScenes and Lyft Level 5, evaluating bird's-eye-view IoU and motion-planning top-k accuracy against CNN, frozen-encoder, OFT, and lidar-oracle baselines
- **Generated At:** 2026-12-18 01:26:18 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 6 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 3 |
| Total Tickets | 9 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Experiments and Results > Segmentation; table_1 (tab:obj)] (Tables: table_1): Lift-Splat outperforms the CNN, frozen-encoder, and OFT baselines on bird's-eye-view object segmentation on both datasets, reaching IoU 32.06 (nuScenes Car), 32.07 (nuScenes Vehicles), 43.09 (Lyft Car), and 44.64 (Lyft Vehicles).
  > On all benchmarks, we outperform our baselines.
- **`C2`** [Experiments and Results > Zero-Shot Camera Rig Transfer; table_2 (tab:newcams)] (Tables: table_2): A model trained using only 4 of the 6 nuScenes cameras improves car-segmentation IoU at test time when unseen cameras are added without retraining, from 26.53 with 4 cameras to 27.94 with all 6.
  > we show that the performance of our model for car segmentation improves when additional cameras are available at test time without any retraining
- **`C3`** [Experiments and Results > Zero-Shot Camera Rig Transfer; table_3 (tab:zeroshot)] (Tables: table_3): Trained on nuScenes and evaluated zero-shot on Lyft, Lift-Splat generalizes to the entirely different Lyft camera rig far better than the baselines, reaching Lyft Car IoU 21.35 and Lyft Vehicle IoU 22.59.
  > We train the model on nuScenes then evaluate it on Lyft.
- **`C4`** [Experiments and Results > Benchmarking Against Oracle Depth; table_4 (tab:maplidar)] (Tables: table_4): Compared with lidar-oracle PointPillars models, camera-only Lift-Splat performs worse on all reported tasks but approaches single-scan lidar on drivable-area segmentation (IoU 70.81 vs 74.91), while lagging more on lane boundary (19.58 vs 25.12) and vehicle segmentation.
  > across all tasks, our architecture performs slightly worse than pointpillars trained with a single scan of LIDAR.
- **`C5`** [Experiments and Results > Motion Planning; table_5 (tab:planning)] (Tables: table_5): For end-to-end motion planning over 1K template trajectories, Lift-Splat still lags lidar-based approaches, with top-5/top-10/top-20 accuracy of 15.52/19.94/27.99 versus 19.27/28.88/41.93 for lidar with 1 scan.
  > We find that our model is still lagging behind lidar-based approaches in generalization.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 6)

### [HIGH] Reported planning score does not measure the trajectory that would actually be driven (`tkt_9f4e85b52583`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper says that at test time it chooses the highest-probability (argmax) template and acts on it, but Table 5 reports only whether the correct template appears somewhere in the top 5, top 10 or top 20. It does not report the accuracy or the geometric distance error of the single argmax trajectory that would actually be driven, and a miss by a few centimetres counts exactly the same as a miss by many metres. The numbers therefore support a relative ranking on this top-k score, but they do not by themselves show how well the driven trajectory matches the expert trajectory or whether it is safe.

**Evidence Anchors:**
- **Location:** Shoot: Motion Planning, trajectory-template figure caption (`text`, file `parsed/paper.md`)
> During testing, we choose the argmax of this distribution and act according to the chosen template.
- **Location:** Table 5 (tab:planning) caption (`table`, file `parsed/paper.md`)
> Since planning is framed as classification among a set of 1K template trajectories, we measure top-5, top-10, and top-20 accuracy.
- **Location:** Experiments and Results > Motion Planning (`text`, file `parsed/paper.md`)
> At test time, we measure how well the network is able to predict the template that is closest to the ground truth trajectory under the L2 norm.
- **Location:** Table 5 (tab:planning), Lift-Splat row (`table`, file `parsed/paper.md`)
> | Lift-Splat (Us) | 15.52 | 19.94 | 27.99 |

**Math / Logic Trace:**

Let A1 be the event that the argmax (top-1) template is the nearest template to the ground truth, and A5 and A20 the corresponding top-5/top-20 events. Then A1 is a subset of A5, which is a subset of A20, so P(A1) <= P(A5). From Table 5, P(A5) is 15.52% for Lift-Splat, 19.27% for lidar with 1 scan and 24.99% for lidar with 10 scans; hence the exact-template accuracy of the trajectory actually acted on is at most those values and is never reported. The top-20 miss rate for Lift-Splat is 100 - 27.99 = 72.01%. No distance (for example mean or final displacement error in metres), collision or rule-compliance measure for the argmax template is given, so a near-miss template and a far or unsafe template are indistinguishable in the reported score. This distorts the evidence for usable end-to-end planning, although it does not by itself overturn the reported top-k ordering.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper says that at test time it chooses the highest-probability (argmax) template and acts on it, but Table 5 reports only whether the correct template appears somewhere in the top 5, top 10 or top 20. It does not report the accuracy or the geometric distance error of the single argmax trajectory that would actually be driven, and a miss by a few centimetres counts exactly the same as a miss by many metres. The numbers therefore support a relative ranking on this top-k score, but they do not by themselves show how well the driven trajectory matches the expert trajectory or whether it is safe.
  - **Anchor (Shoot: Motion Planning, trajectory-template figure caption, `text`, `parsed/paper.md`):**
    > During testing, we choose the argmax of this distribution and act according to the chosen template.
  - **Anchor (Table 5 (tab:planning) caption, `table`, `parsed/paper.md`):**
    > Since planning is framed as classification among a set of 1K template trajectories, we measure top-5, top-10, and top-20 accuracy.
  - **Anchor (Experiments and Results > Motion Planning, `text`, `parsed/paper.md`):**
    > At test time, we measure how well the network is able to predict the template that is closest to the ground truth trajectory under the L2 norm.
  - **Anchor (Table 5 (tab:planning), Lift-Splat row, `table`, `parsed/paper.md`):**
    > | Lift-Splat (Us) | 15.52 | 19.94 | 27.99 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against the full paper text, Table 5, and the Conclusion, with no defense found in any section, table, footnote, or figure caption. The Shoot caption states that at test time the argmax template is chosen and acted on, while Table 5 and the Motion Planning text report only whether the nearest-to-ground-truth template appears in the top 5, 10, or 20. I searched the full text and found no top-1 accuracy and no geometric distance, displacement, collision, or rule-compliance measure for the argmax trajectory; the qualitative top-10 figure is not a quantitative measure of the driven trajectory. Recomputing from Table 5, the argmax exact-template accuracy is bounded above by the top-5 values (15.52% Lift-Splat, 19.27% lidar 1 scan, 24.99% lidar 10 scans) because top-1 is a subset of top-5, and the Lift-Splat top-20 miss rate is 100 - 27.99 = 72.01%. The ticket is correctly scoped: it does not overturn the reported top-k ordering, but the reported score does not measure the accuracy or geometric error of the single trajectory that would actually be driven.
  - **Anchor (Shoot: Motion Planning, trajectory-template figure caption, `text`, `parsed/paper.md`):**
    > During testing, we choose the argmax of this distribution and act according to the chosen template.
  - **Anchor (Table 5 (tab:planning) caption, `table`, `parsed/paper.md`):**
    > Since planning is framed as classification among a set of 1K template trajectories, we measure top-5, top-10, and top-20 accuracy.
  - **Anchor (Experiments and Results > Motion Planning, `text`, `parsed/paper.md`):**
    > At test time, we measure how well the network is able to predict the template that is closest to the ground truth trajectory under the L2 norm.
  - **Anchor (Table 5 (tab:planning), Lift-Splat row, `table`, `parsed/paper.md`):**
    > | Lift-Splat (Us) | 15.52 | 19.94 | 27.99 |

### [HIGH] Sub-one-point unseen-camera and dropout gains are reported with no run-to-run variation, while the same full-camera setup appears about a point lower in the robustness chart than in the main table (`tkt_a42c1dc600ea`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper calls the unseen-camera result a strict improvement and calls the camera-dropout-trained model the best performer at full cameras, but the margins involved are under one IoU point: adding either unseen camera gains 0.82 or 0.74 points, and the dropout chart puts the drop-one model only about 0.8 points ahead of the no-dropout model when all cameras are present. No seeds, repeat runs or uncertainty ranges are reported for any result in the paper. Worse, in that same robustness chart the no-dropout model at full cameras sits at roughly 31.1-31.2, about 0.9 points below the 32.06 reported for the full-camera Lift-Splat model in the main segmentation table, so two runs of essentially the same setup inside the paper differ by more than the gains being interpreted. The large zero-shot gaps in the cross-dataset table (over 5 points against the strongest baseline) are not threatened by this; what is not established is that these particular sub-one-point differences are real rather than ordinary run-to-run or evaluation variation.

**Evidence Anchors:**
- **Location:** Table 1 (tab:obj), Lift-Splat row (`table`, file `parsed/paper.md`)
> | Lift-Splat (Us) | 32.06 | 32.07 | 43.09 | 44.64 |
- **Location:** Experiments and Results > Robustness (`text`, file `parsed/paper.md`)
> In fact, the best performing model when all 6 cameras are present is the model that is trained with 1 camera being randomly dropped from every sample during training.
- **Location:** Experiments and Results > Zero-Shot Camera Rig Transfer (`text`, file `parsed/paper.md`)
> we show that the performance of our model for car segmentation improves when additional cameras are available at test time without any retraining
- **Location:** Robustness figure (fig:robust) caption (`text`, file `parsed/paper.md`)
> On the right, we show that randomly dropping cameras from each batch during training (red) increases robustness to sensor dropout at test time.

**Math / Logic Trace:**

Main table (tab:obj) reports Lift-Splat nuScenes Car IoU 32.06 for the full 6-camera model. Digitizing the robustness chart's right panel (test-time camera dropout) by calibrating its axes (horizontal ticks 6,5,4,3 cameras; vertical gridlines 0.200 to 0.325 in 0.025 steps) and reading the blue curve (legend value 6, i.e. trained with all 6 cameras and no dropout) near the 6-camera tick gives approximately 31.16 (pixel-reading uncertainty roughly +/-0.2 does not change the conclusion), a gap of 32.06-31.16 = 0.90 points for essentially the same configuration; the corroborating full-rig values plotted in the paper's other two robustness/dropout charts are both about 32.0, so the dropout chart's no-dropout curve is the outlier. The drop-one-trained (orange) curve reads about 31.99 at 6 test cameras, only 0.83 points above the blue curve. In the unseen-camera table the gains are 27.35-26.53 = 0.82 (front-left), 27.27-26.53 = 0.74 (back-left) and 27.94-26.53 = 1.41 (both). A full-text search finds no seeds, repeated training runs, confidence intervals or any other variation measure anywhere in the paper, so differences smaller than the paper's own same-configuration discrepancy cannot be distinguished from run-to-run variation. This weakens the evidence for the strict-increase and best-performing-model interpretations; it does not overturn the multi-point zero-shot ordering against OFT in the cross-dataset table.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper calls the unseen-camera result a strict improvement and calls the camera-dropout-trained model the best performer at full cameras, but the margins involved are under one IoU point: adding either unseen camera gains 0.82 or 0.74 points, and the dropout chart puts the drop-one model only about 0.8 points ahead of the no-dropout model when all cameras are present. No seeds, repeat runs or uncertainty ranges are reported for any result in the paper. Worse, in that same robustness chart the no-dropout model at full cameras sits at roughly 31.1-31.2, about 0.9 points below the 32.06 reported for the full-camera Lift-Splat model in the main segmentation table, so two runs of essentially the same setup inside the paper differ by more than the gains being interpreted. The large zero-shot gaps in the cross-dataset table (over 5 points against the strongest baseline) are not threatened by this; what is not established is that these particular sub-one-point differences are real rather than ordinary run-to-run or evaluation variation.
  - **Anchor (Table 1 (tab:obj), Lift-Splat row, `table`, `parsed/paper.md`):**
    > | Lift-Splat (Us) | 32.06 | 32.07 | 43.09 | 44.64 |
  - **Anchor (Experiments and Results > Robustness, `text`, `parsed/paper.md`):**
    > In fact, the best performing model when all 6 cameras are present is the model that is trained with 1 camera being randomly dropped from every sample during training.
  - **Anchor (Experiments and Results > Zero-Shot Camera Rig Transfer, `text`, `parsed/paper.md`):**
    > we show that the performance of our model for car segmentation improves when additional cameras are available at test time without any retraining
  - **Anchor (Robustness figure (fig:robust) caption, `text`, `parsed/paper.md`):**
    > On the right, we show that randomly dropping cameras from each batch during training (red) increases robustness to sensor dropout at test time.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. Table 2 gains are 27.35-26.53=0.82, 27.27-26.53=0.74 and 27.94-26.53=1.41 IoU points, so each single unseen camera adds under one point. I re-digitized the source robustness figure (raw/latex/imgs/dropout.png) by calibrating the 0.200-0.325 gridlines: the blue legend-6 (trained with all 6 cameras, no dropout) curve extrapolates to about 31.3 at 6 test cameras (its leftmost segment is partly overplotted, reading uncertainty roughly +/-0.2) and the orange legend-5 (drop-1) curve sits at about 32.0, within about 0.1-0.15 points of the reviewer's 31.16/31.99 readings. That puts the no-dropout full-rig curve about 0.8 points below the 32.06 in Table 1 and the drop-1 advantage at about 0.8 points, while the paper's other full-rig charts (imgs/drop.png 'full' bar about 32.0, imgs/extrins.png clean-trained curve at zero noise about 32.1) corroborate Table 1. The implementation section states a single 300k-step recipe 'in all cases', and a full-text search finds no seeds, repeat runs, confidence intervals or error bars anywhere, with no footnote, appendix or limitations discussion addressing this. The Table 2 rows are a paired same-checkpoint comparison, which limits how far a training-seed argument alone reaches, but the cross-run 'best performing model' dropout claim and the strict unseen-camera improvement are still presented from single runs with sub-point margins smaller than the paper's own same-configuration discrepancy, so they cannot be distinguished from ordinary variation as written. This weakens the C2 interpretation; it does not overturn the multi-point zero-shot ordering in Table 3.
  - **Anchor (Table 1 (tab:obj), Lift-Splat row, `table`, `parsed/paper.md`):**
    > | Lift-Splat (Us) | 32.06 | 32.07 | 43.09 | 44.64 |
  - **Anchor (Table 2 (tab:newcams), 4-camera row, `table`, `parsed/paper.md`):**
    > | 4 | 26.53 |
  - **Anchor (Table 2 (tab:newcams), both unseen cameras row, `table`, `parsed/paper.md`):**
    > | $4 + 1_{bl} + 1_{fl}$ | 27.94 |
  - **Anchor (Experiments and Results > Zero-Shot Camera Rig Transfer, `text`, `parsed/paper.md`):**
    > we show that the performance of our model for car segmentation improves when additional cameras are available at test time without any retraining
  - **Anchor (Experiments and Results > Robustness, `text`, `parsed/paper.md`):**
    > In fact, the best performing model when all 6 cameras are present is the model that is trained with 1 camera being randomly dropped from every sample during training.

### [MEDIUM] Ten-scan lidar comparison mixes sensor type with extra time information the camera model is denied (`tkt_12784df15766`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The camera model uses observations from a single timestamp and explicitly has no access to the car's speed, yet it must rank templates for 5-second trajectories, which encode how position evolves over time. The lidar with 10 scans row uses ten scans rather than one, so its larger gap to Lift-Splat partly reflects having repeated measurements over time (motion cues) that the single-timestamp camera model cannot use, not camera sensing alone. Lift-Splat still lags the 1-scan lidar row, so this does not erase the single-scan gap; it limits how the 10-scan gap should be interpreted.

**Evidence Anchors:**
- **Location:** Table 5 (tab:planning), Lidar (10 scans) row (`table`, file `parsed/paper.md`)
> | Lidar (10 scans) | 24.99 | 35.39 | 49.84 |
- **Location:** Table 5 (tab:planning), Lidar (1 scan) row (`table`, file `parsed/paper.md`)
> | Lidar (1 scan) | 19.27 | 28.88 | 41.93 |
- **Location:** Motion Planning, qualitative-results figure caption (`text`, file `parsed/paper.md`)
> Our model does not have access to the speed of the car
- **Location:** Conclusion (`text`, file `parsed/paper.md`)
> instead of a single time step as we consider in this work.
- **Location:** Experiments and Results > Motion Planning (`text`, file `parsed/paper.md`)
> The trajectories that we generate are 5 seconds long spaced by 0.25 seconds.

**Math / Logic Trace:**

From Table 5, moving lidar from 1 scan to 10 scans gains 24.99-19.27=5.72 pp at top-5, 35.39-28.88=6.51 pp at top-10 and 49.84-41.93=7.91 pp at top-20. The Lift-Splat gap grows accordingly: to 1-scan lidar it is 3.75, 8.94 and 13.94 pp, whereas to 10-scan lidar it is 9.47, 15.45 and 21.85 pp. The paper states the camera model works from a single time step and has no speed input, while a 5-second template encodes position as a function of time. The extra gain in the 10-scan row therefore bundles repeated temporal measurements together with the change of sensor, so the 10-scan gap cannot be attributed to camera versus lidar sensing alone. The 1-scan comparison remains like-for-like on this dimension and still shows a lag.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The camera model uses observations from a single timestamp and explicitly has no access to the car's speed, yet it must rank templates for 5-second trajectories, which encode how position evolves over time. The lidar with 10 scans row uses ten scans rather than one, so its larger gap to Lift-Splat partly reflects having repeated measurements over time (motion cues) that the single-timestamp camera model cannot use, not camera sensing alone. Lift-Splat still lags the 1-scan lidar row, so this does not erase the single-scan gap; it limits how the 10-scan gap should be interpreted.
  - **Anchor (Table 5 (tab:planning), Lidar (10 scans) row, `table`, `parsed/paper.md`):**
    > | Lidar (10 scans) | 24.99 | 35.39 | 49.84 |
  - **Anchor (Table 5 (tab:planning), Lidar (1 scan) row, `table`, `parsed/paper.md`):**
    > | Lidar (1 scan) | 19.27 | 28.88 | 41.93 |
  - **Anchor (Motion Planning, qualitative-results figure caption, `text`, `parsed/paper.md`):**
    > Our model does not have access to the speed of the car
  - **Anchor (Conclusion, `text`, `parsed/paper.md`):**
    > instead of a single time step as we consider in this work.
  - **Anchor (Experiments and Results > Motion Planning, `text`, `parsed/paper.md`):**
    > The trajectories that we generate are 5 seconds long spaced by 0.25 seconds.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified from Table 5 and the surrounding text, and the Conclusion statement supports rather than refutes the premise. The camera model is single-timestamp and explicitly has no access to the car's speed, yet it must rank templates for 5-second trajectories. Recomputing Table 5: moving lidar from 1 scan to 10 scans gains 5.72 pp at top-5, 6.51 pp at top-10, and 7.91 pp at top-20; the Lift-Splat gap is 3.75/8.94/13.94 pp against 1 scan but 9.47/15.45/21.85 pp against 10 scans. Ten scans necessarily bundle repeated measurements over time (denser geometry and motion cues from moving objects and ego motion) with the sensor change, so the 10-scan gap cannot be attributed to camera versus lidar sensing alone. The Conclusion's generic remark that future camera work should use multiple time steps confirms the single-timestamp limitation but does not decompose or warn about the 10-scan planning row, whose caption lumps together lidar-based approaches. The ticket is correctly scoped and not overstated: the like-for-like 1-scan comparison remains and Lift-Splat still lags it, so this limits only the interpretation of the 10-scan gap.
  - **Anchor (Table 5 (tab:planning), Lidar (10 scans) row, `table`, `parsed/paper.md`):**
    > | Lidar (10 scans) | 24.99 | 35.39 | 49.84 |
  - **Anchor (Table 5 (tab:planning), Lidar (1 scan) row, `table`, `parsed/paper.md`):**
    > | Lidar (1 scan) | 19.27 | 28.88 | 41.93 |
  - **Anchor (Motion Planning, qualitative-results figure caption, `text`, `parsed/paper.md`):**
    > Our model does not have access to the speed of the car
  - **Anchor (Conclusion, `text`, `parsed/paper.md`):**
    > instead of a single time step as we consider in this work.
  - **Anchor (Experiments and Results > Motion Planning, `text`, `parsed/paper.md`):**
    > The trajectories that we generate are 5 seconds long spaced by 0.25 seconds.

### [MEDIUM] Cost-map scoring is undefined in the paper for template points outside the stated 50-metre grid (`tkt_58fdcdfbe4c5`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The implementation section states a bird's-eye-view grid from -50 to 50 metres in both axes, and planning scores a trajectory by looking up cost-map values at its points. But the trajectories are 5 seconds long and the template figure plots forward points past the 80-metre tick, well outside that square. The paper never states whether out-of-grid points are clipped to the edge, ignored, padded as zero, or scored on a larger planning map. As written, the scoring formula cannot be reproduced for those long templates, and the undisclosed choice could change their scores.

**Evidence Anchors:**
- **Location:** Implementation > Architecture Details (`text`, file `parsed/paper.md`)
> we set bins in both $x$ and $y$ from -50 meters to 50 meters with cells of size 0.5 meters $\times$ 0.5 meters.
- **Location:** Shoot: Motion Planning, cost-map probability definition (`text`, file `parsed/paper.md`)
> where $c_o(x, y)$ is defined by indexing into the cost map predicted given observations $o$ at location $x,y$
- **Location:** Experiments and Results > Motion Planning (`text`, file `parsed/paper.md`)
> The trajectories that we generate are 5 seconds long spaced by 0.25 seconds.
- **Location:** Shoot: Motion Planning, trajectory-template figure introduction (`text`, file `parsed/paper.md`)
> The set of template trajectories used for ``shooting'' onto the cost map that we use in our experiments are visualized in Figure \ref{fig:trajs}.

**Math / Logic Trace:**

The stated grid covers 100 metres / 0.5 metres = 200 cells per axis, so a cost value c_o(x, y) exists in the stated setup only for x and y in [-50, 50] metres. A straight 5-second trajectory reaches the 50-metre forward edge at an average speed of only 50/5 = 10.00 m/s, and the template figure (introduced by the last anchor) plots forward template points past its 80-metre tick, at least 30 metres beyond the stated limit. The probability formula sums c_o over points of each template with no masking, clipping or padding term, and the paper gives no rule for points outside the square. Different undisclosed rules (drop the points, clamp to the edge cell, zero-padding, or a larger planning-only map) give different summed costs and hence different softmax probabilities and top-k outcomes for long/fast templates. This is a localized reproducibility gap; it does not by itself show the reported ordering is wrong.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The implementation section states a bird's-eye-view grid from -50 to 50 metres in both axes, and planning scores a trajectory by looking up cost-map values at its points. But the trajectories are 5 seconds long and the template figure plots forward points past the 80-metre tick, well outside that square. The paper never states whether out-of-grid points are clipped to the edge, ignored, padded as zero, or scored on a larger planning map. As written, the scoring formula cannot be reproduced for those long templates, and the undisclosed choice could change their scores.
  - **Anchor (Implementation > Architecture Details, `text`, `parsed/paper.md`):**
    > we set bins in both $x$ and $y$ from -50 meters to 50 meters with cells of size 0.5 meters $\times$ 0.5 meters.
  - **Anchor (Shoot: Motion Planning, cost-map probability definition, `text`, `parsed/paper.md`):**
    > where $c_o(x, y)$ is defined by indexing into the cost map predicted given observations $o$ at location $x,y$
  - **Anchor (Experiments and Results > Motion Planning, `text`, `parsed/paper.md`):**
    > The trajectories that we generate are 5 seconds long spaced by 0.25 seconds.
  - **Anchor (Shoot: Motion Planning, trajectory-template figure introduction, `text`, `parsed/paper.md`):**
    > The set of template trajectories used for ``shooting'' onto the cost map that we use in our experiments are visualized in Figure \ref{fig:trajs}.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified from the Implementation grid specification, the Shoot cost-map equation, and direct inspection of the template figure image (raw/latex/imgs/clusters.png, introduced by the last anchor), whose forward x-axis points extend past the 80-metre tick to roughly 86 metres, with many points also between 50 and 80 metres. The stated bird's-eye-view grid covers only -50 to 50 metres in both axes (200 x 200 cells at 0.5 metres), so c_o(x, y) as defined by indexing into that cost map is undefined outside the square; a straight 5-second template reaches the 50-metre edge at an average speed of only 50/5 = 10.00 m/s. I searched the full text, equations, tables, and Conclusion and found no rule for out-of-grid points (no clipping, masking, dropping, padding, or separate larger planning grid). Different undisclosed rules change the summed cost, softmax probabilities, and top-k outcomes for long templates, so the scoring cannot be reproduced as written. The ticket correctly scopes this as a localized minor reproducibility gap that does not by itself show the reported ordering is wrong.
  - **Anchor (Implementation > Architecture Details, `text`, `parsed/paper.md`):**
    > we set bins in both $x$ and $y$ from -50 meters to 50 meters with cells of size 0.5 meters $\times$ 0.5 meters.
  - **Anchor (Shoot: Motion Planning, cost-map probability definition, `text`, `parsed/paper.md`):**
    > where $c_o(x, y)$ is defined by indexing into the cost map predicted given observations $o$ at location $x,y$
  - **Anchor (Experiments and Results > Motion Planning, `text`, `parsed/paper.md`):**
    > The trajectories that we generate are 5 seconds long spaced by 0.25 seconds.
  - **Anchor (Shoot: Motion Planning, trajectory-template figure introduction, `text`, `parsed/paper.md`):**
    > The set of template trajectories used for ``shooting'' onto the cost map that we use in our experiments are visualized in Figure \ref{fig:trajs}.

### [MEDIUM] Extrinsic-noise robustness experiment never defines what its noise values mean (`tkt_e22804d45158`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The robustness chart plots performance against extrinsic noise from 0 up to 0.6, with training-noise levels of 0.0, 0.1, 0.2 and 0.5, and the text concludes that training with noisy camera calibration improves test-time performance under high noise. But nowhere does the paper say what is being perturbed (rotation, translation, or all extrinsic entries), whether the noise is Gaussian or uniform, whether it is applied per sample or fixed per camera, or what units the numbers are in. A level of 0.5 could mean half a radian (about 28.6 degrees of rotation error), half a metre of translation, or a normalized quantity, which are wildly different experiments. As written, this robustness result cannot be reproduced or compared with other calibration-noise studies, although the qualitative crossover visible in the chart (clean-trained best at low test noise, noise-trained best at high test noise) is unaffected.

**Evidence Anchors:**
- **Location:** Experiments and Results > Robustness (`text`, file `parsed/paper.md`)
> We show on the left of Figure \ref{fig:robust} that training the model with noisy extrinsics can lead to better test-time performance.
- **Location:** Robustness figure (fig:robust) caption (`text`, file `parsed/paper.md`)
> On the left, we show that by training with a large amount of noise in the extrinsics (blue), the network becomes more robust to extrinsic noise at test time.

**Math / Logic Trace:**

The chart (left panel of fig:robust) labels its horizontal axis 'Extrinsic Parameter Noise' from 0.0 to 0.6 and its legend with training levels 0.0, 0.1, 0.2 and 0.5. A full-text search finds no definition of this parameter: the only mentions of noise are the two anchored sentences, which give neither the perturbed quantities (the extrinsics include both rotation and translation entries), nor a distribution or scale, nor units. The ambiguity is material because the same number 0.5 corresponds to 28.65 degrees if read as radians but to 0.5 m if read as a translation, and 0.6 to 34.38 degrees versus 0.6 m; these produce very different splat displacements over the 50-metre-wide bird's-eye-view grid. The qualitative ordering in the chart can be read off without the definition, so this is a localized reproducibility gap rather than evidence that the plotted ordering is wrong.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The robustness chart plots performance against extrinsic noise from 0 up to 0.6, with training-noise levels of 0.0, 0.1, 0.2 and 0.5, and the text concludes that training with noisy camera calibration improves test-time performance under high noise. But nowhere does the paper say what is being perturbed (rotation, translation, or all extrinsic entries), whether the noise is Gaussian or uniform, whether it is applied per sample or fixed per camera, or what units the numbers are in. A level of 0.5 could mean half a radian (about 28.6 degrees of rotation error), half a metre of translation, or a normalized quantity, which are wildly different experiments. As written, this robustness result cannot be reproduced or compared with other calibration-noise studies, although the qualitative crossover visible in the chart (clean-trained best at low test noise, noise-trained best at high test noise) is unaffected.
  - **Anchor (Experiments and Results > Robustness, `text`, `parsed/paper.md`):**
    > We show on the left of Figure \ref{fig:robust} that training the model with noisy extrinsics can lead to better test-time performance.
  - **Anchor (Robustness figure (fig:robust) caption, `text`, `parsed/paper.md`):**
    > On the left, we show that by training with a large amount of noise in the extrinsics (blue), the network becomes more robust to extrinsic noise at test time.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified by full-text search of parsed/paper.md and all raw LaTeX sources (the paper has no appendix and no defining footnote, and the replication directory is empty). The only descriptions of the extrinsic-noise experiment are the two anchored sentences, which state neither which entries of the 3x4 extrinsic matrices are perturbed (rotation, translation, or all entries), nor a noise distribution or scale, nor whether noise is per-sample or fixed per camera, nor units. Inspecting imgs/extrins.png directly confirms the chart's axis runs 0.0 to 0.6 with training levels 0.0, 0.1, 0.2 and 0.5 under the label 'Extrinsic Parameter Noise' with no units; 0.5 read as radians is 28.65 degrees while read as metres it is half a metre, materially different experiments over a 100m-wide bird's-eye-view grid. No valid defense in the discussion, limitations, footnotes, appendices or replication code (none present) supplies the missing definition, so the experiment is not reproducible as written. The qualitative crossover in the chart is unaffected, which is why the reviewer's minor impact tier is correct.
  - **Anchor (Experiments and Results > Robustness, `text`, `parsed/paper.md`):**
    > We show on the left of Figure \ref{fig:robust} that training the model with noisy extrinsics can lead to better test-time performance.
  - **Anchor (Robustness figure (fig:robust) caption, `text`, `parsed/paper.md`):**
    > On the left, we show that by training with a large amount of noise in the extrinsics (blue), the network becomes more robust to extrinsic noise at test time.

### [LOW] Caption claim that the lead widened after zero-shot transfer does not hold against every baseline (`tkt_e144b8fb6ce5`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The cross-dataset transfer table's caption states that the authors' model has widened its gap relative to the standard benchmark. That is true against OFT, the strongest baseline: the gap grows from 3.61 to 5.10 points on Lyft Car and from 4.21 to 6.32 on Lyft Vehicle. But it is not true in general: against the Frozen Encoder the gap narrows on both tasks (7.81 to 6.27 on Car, and sharply from 12.22 to 6.77 on Vehicle, because the Frozen Encoder keeps far more of its in-domain performance after transfer than the CNN does). Averaged over all three baselines and both tasks, the gap is essentially unchanged (8.83 points before transfer versus 8.89 after). The unqualified widening claim therefore overstates the tables, even though the ordering after transfer (the authors' model first on both tasks) is unaffected.

**Evidence Anchors:**
- **Location:** Zero-shot transfer table (tab:zeroshot) caption (`table`, file `parsed/paper.md`)
> Note that our model has widened the gap from the standard benchmark in Tables \ref{tab:obj} and \ref{tab:map}.
- **Location:** Table 1 (tab:obj), Lift-Splat row (Lyft Car/Vehicles columns) (`table`, file `parsed/paper.md`)
> | Lift-Splat (Us) | 32.06 | 32.07 | 43.09 | 44.64 |
- **Location:** Table 1 (tab:obj), Frozen Encoder row (`table`, file `parsed/paper.md`)
> | Frozen Encoder | 25.51 | 26.83 | 35.28 | 32.42 |
- **Location:** Table 1 (tab:obj), OFT row (`table`, file `parsed/paper.md`)
> | OFT | 29.72 | 30.05 | 39.48 | 40.43 |
- **Location:** Zero-shot transfer table (tab:zeroshot), Lift-Splat row (`table`, file `parsed/paper.md`)
> | Lift-Splat (Us) | 21.35 | 22.59 |
- **Location:** Zero-shot transfer table (tab:zeroshot), Frozen Encoder row (`table`, file `parsed/paper.md`)
> | Frozen Encoder | 15.08 | 15.82 |

**Math / Logic Trace:**

Standard-benchmark Lyft gaps for Lift-Splat (43.09 Car / 44.64 Vehicle) are: vs CNN (30.71/31.91) 12.38/12.73; vs Frozen Encoder (35.28/32.42) 7.81/12.22; vs OFT (39.48/40.43) 3.61/4.21. Zero-shot gaps (21.35/22.59 minus 7.00/8.06, 15.08/15.82, 16.25/16.27) are: vs CNN 14.35/14.53 (+1.97/+1.80); vs Frozen Encoder 6.27/6.77 (-1.54/-5.45); vs OFT 5.10/6.32 (+1.49/+2.11). The mean of the six gaps moves from 52.96/6 = 8.83 to 53.34/6 = 8.89, a change of only +0.06 points. So the caption's unqualified widening statement is correct only for the gap to the best baseline (OFT); as a statement about the gap to the baselines collectively it is contradicted by the paper's own tables. The distortion is localized to that caption sentence and does not affect the reported ordering.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The cross-dataset transfer table's caption states that the authors' model has widened its gap relative to the standard benchmark. That is true against OFT, the strongest baseline: the gap grows from 3.61 to 5.10 points on Lyft Car and from 4.21 to 6.32 on Lyft Vehicle. But it is not true in general: against the Frozen Encoder the gap narrows on both tasks (7.81 to 6.27 on Car, and sharply from 12.22 to 6.77 on Vehicle, because the Frozen Encoder keeps far more of its in-domain performance after transfer than the CNN does). Averaged over all three baselines and both tasks, the gap is essentially unchanged (8.83 points before transfer versus 8.89 after). The unqualified widening claim therefore overstates the tables, even though the ordering after transfer (the authors' model first on both tasks) is unaffected.
  - **Anchor (Zero-shot transfer table (tab:zeroshot) caption, `table`, `parsed/paper.md`):**
    > Note that our model has widened the gap from the standard benchmark in Tables \ref{tab:obj} and \ref{tab:map}.
  - **Anchor (Table 1 (tab:obj), Lift-Splat row (Lyft Car/Vehicles columns), `table`, `parsed/paper.md`):**
    > | Lift-Splat (Us) | 32.06 | 32.07 | 43.09 | 44.64 |
  - **Anchor (Table 1 (tab:obj), Frozen Encoder row, `table`, `parsed/paper.md`):**
    > | Frozen Encoder | 25.51 | 26.83 | 35.28 | 32.42 |
  - **Anchor (Table 1 (tab:obj), OFT row, `table`, `parsed/paper.md`):**
    > | OFT | 29.72 | 30.05 | 39.48 | 40.43 |
  - **Anchor (Zero-shot transfer table (tab:zeroshot), Lift-Splat row, `table`, `parsed/paper.md`):**
    > | Lift-Splat (Us) | 21.35 | 22.59 |
  - **Anchor (Zero-shot transfer table (tab:zeroshot), Frozen Encoder row, `table`, `parsed/paper.md`):**
    > | Frozen Encoder | 15.08 | 15.82 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed from Tables 1 and 3. Standard-benchmark Lyft gaps for Lift-Splat (43.09 Car / 44.64 Vehicle) are 3.61/4.21 vs OFT, 7.81/12.22 vs Frozen Encoder and 12.38/12.73 vs CNN. Zero-shot gaps (21.35/22.59 minus the Table 3 baselines) are 5.10/6.32 vs OFT (+1.49/+2.11, widened), 6.27/6.77 vs Frozen Encoder (-1.54/-5.45, narrowed) and 14.35/14.53 vs CNN (+1.97/+1.80, widened); the mean of the six gaps moves only from 8.83 to 8.89 (+0.06). Nowhere in the text, table footnotes or elsewhere does the paper define 'the standard benchmark' as OFT alone or restrict the caption sentence to the strongest baseline: the caption is unqualified and points to the benchmark tables containing all three baselines, so as written to a reader it claims a widened gap generally, which the Frozen Encoder rows contradict on both tasks. That makes the ticket's arithmetic and its minor, localized characterization correct and no valid textual defense was found. The flaw is confined to that caption sentence; the zero-shot ordering (Lift-Splat first on both tasks) is unaffected.
  - **Anchor (Zero-shot transfer table (tab:zeroshot) caption, `table`, `parsed/paper.md`):**
    > Note that our model has widened the gap from the standard benchmark in Tables \ref{tab:obj} and \ref{tab:map}.
  - **Anchor (Table 1 (tab:obj), Lift-Splat row (Lyft Car/Vehicles columns), `table`, `parsed/paper.md`):**
    > | Lift-Splat (Us) | 32.06 | 32.07 | 43.09 | 44.64 |
  - **Anchor (Table 1 (tab:obj), Frozen Encoder row, `table`, `parsed/paper.md`):**
    > | Frozen Encoder | 25.51 | 26.83 | 35.28 | 32.42 |
  - **Anchor (Table 1 (tab:obj), OFT row, `table`, `parsed/paper.md`):**
    > | OFT | 29.72 | 30.05 | 39.48 | 40.43 |
  - **Anchor (Zero-shot transfer table (tab:zeroshot), Lift-Splat row, `table`, `parsed/paper.md`):**
    > | Lift-Splat (Us) | 21.35 | 22.59 |
  - **Anchor (Zero-shot transfer table (tab:zeroshot), Frozen Encoder row, `table`, `parsed/paper.md`):**
    > | Frozen Encoder | 15.08 | 15.82 |
  - **Anchor (Zero-shot transfer table (tab:zeroshot), OFT row, `table`, `parsed/paper.md`):**
    > | OFT | 16.25 | 16.27 |


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (3)

### [HIGH] Claim of outperforming all prior work conflicts with the paper's own comparison table and its own comparability caveat (`tkt_b804da78da7c`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The abstract and the baselines section say the model outperforms all prior and concurrent work, but the object-segmentation table lists a rival score of 56.00 for Lyft Vehicles against 44.64 for Lift-Splat, a higher number on the same-looking scale. The results text then admits the rival works used a different bird's-eye-view grid definition and a different Lyft validation split, so a true comparison is not yet possible. Both cannot stand together: if the settings differ, superiority over prior work is not established, and on the one headline cell shown the rival number is higher anyway. Beats over the paper's own CNN, Frozen Encoder and OFT baselines in the same table are a separate, internally consistent claim.

**Evidence Anchors:**
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> On standard bird's-eye-view tasks such as object segmentation and map segmentation, our model outperforms all baselines and prior work.
- **Location:** Experiments and Results > Description of Baselines (`text`, file `parsed/paper.md`)
> We also outperform concurrent work that benchmarks on the same segmentation tasks \cite{zoox} \cite{roddick}.
- **Location:** Table 1 (tab:obj), FISHING row (`table`, file `parsed/paper.md`)
> | FISHING$^*$ \cite{zoox} | - | 30.0 | - | 56.0 |
- **Location:** Table 1 (tab:obj), Lift-Splat row (`table`, file `parsed/paper.md`)
> | Lift-Splat (Us) | 32.06 | 32.07 | 43.09 | 44.64 |
- **Location:** Experiments and Results > Segmentation (`text`, file `parsed/paper.md`)
> although both of these papers use different definitions of the bird's-eye-view grid and a different validation split for the Lyft dataset so a true comparison is not yet possible.

**Math / Logic Trace:**

From Table 1 (tab:obj): FISHING Lyft Vehicles = 56.00 and Lift-Splat Lyft Vehicles = 44.64, so the rival score exceeds Lift-Splat by 56.00 - 44.64 = 11.36 points, i.e. 25.4% relative to the Lift-Splat score. The other two available rival cells go the other way (PON nuScenes Car 24.70 vs 32.06; FISHING nuScenes Vehicles 30.00 vs 32.07), so the table shows one rival win out of three reported rival cells. The paper itself states the rival numbers use a different bird's-eye-view grid definition and a different Lyft validation split and that a true comparison is not yet possible. Therefore the unqualified statements that the model outperforms all prior work and outperforms concurrent work are not supported: under non-identical settings no superiority ranking over prior work can be drawn, and the single largest-cell comparison shown points in the opposite direction. This weakens the prior-work part of claim C1; it does not overturn the internally-run comparisons against CNN, Frozen Encoder and OFT.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The abstract and the baselines section say the model outperforms all prior and concurrent work, but the object-segmentation table lists a rival score of 56.00 for Lyft Vehicles against 44.64 for Lift-Splat, a higher number on the same-looking scale. The results text then admits the rival works used a different bird's-eye-view grid definition and a different Lyft validation split, so a true comparison is not yet possible. Both cannot stand together: if the settings differ, superiority over prior work is not established, and on the one headline cell shown the rival number is higher anyway. Beats over the paper's own CNN, Frozen Encoder and OFT baselines in the same table are a separate, internally consistent claim.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > On standard bird's-eye-view tasks such as object segmentation and map segmentation, our model outperforms all baselines and prior work.
  - **Anchor (Experiments and Results > Description of Baselines, `text`, `parsed/paper.md`):**
    > We also outperform concurrent work that benchmarks on the same segmentation tasks \cite{zoox} \cite{roddick}.
  - **Anchor (Table 1 (tab:obj), FISHING row, `table`, `parsed/paper.md`):**
    > | FISHING$^*$ \cite{zoox} | - | 30.0 | - | 56.0 |
  - **Anchor (Table 1 (tab:obj), Lift-Splat row, `table`, `parsed/paper.md`):**
    > | Lift-Splat (Us) | 32.06 | 32.07 | 43.09 | 44.64 |
  - **Anchor (Experiments and Results > Segmentation, `text`, `parsed/paper.md`):**
    > although both of these papers use different definitions of the bird's-eye-view grid and a different validation split for the Lyft dataset so a true comparison is not yet possible.

### [MEDIUM] 'Slightly worse than lidar across all tasks' understates the Table 4 gaps, especially on Lyft (`tkt_26a72f0b2ef9`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Discussing the comparison with single-scan lidar, the paper says its camera-only model performs slightly worse across all tasks and only notes that it approaches lidar on drivable-area segmentation. The table itself shows the drivable-area gap is indeed small (70.81 versus 74.91), but the other gaps are much larger: lane boundary trails by about a fifth, nuScenes car and vehicle by roughly a fifth to a quarter, and Lyft car and vehicle by about 31 to 32 points, over 40% below the single-scan lidar scores. Describing that pattern as slightly worse across all tasks misstates how close the camera model is to lidar outside the one favourable task the text singles out.

**Evidence Anchors:**
- **Location:** Experiments and Results > Benchmarking Against Oracle Depth (`text`, file `parsed/paper.md`)
> across all tasks, our architecture performs slightly worse than pointpillars trained with a single scan of LIDAR.
- **Location:** Experiments and Results > Benchmarking Against Oracle Depth (`text`, file `parsed/paper.md`)
> at least on drivable area segmentation, we note that we approach the performance of LIDAR.
- **Location:** Table 4 (tab:maplidar), Oracle Depth (1 scan) row (`table`, file `parsed/paper.md`)
> | Oracle Depth (1 scan) | 74.91 | 25.12 | 40.26 | 44.48 | 74.96 | 76.16 |
- **Location:** Table 4 (tab:maplidar), Lift-Splat row (`table`, file `parsed/paper.md`)
> | Lift-Splat (Us) | 70.81 | 19.58 | 32.06 | 32.07 | 43.09 | 44.64 |

**Math / Logic Trace:**

Subtracting Lift-Splat from the single-scan oracle in Table 4 (tab:maplidar) gives gaps of 4.10 points on Drivable Area (5.47% below), 5.54 on Lane Boundary (22.05% below), 8.20 on nuScenes Car (20.37% below), 12.41 on nuScenes Vehicle (27.90% below), 31.87 on Lyft Car (42.52% below) and 31.52 on Lyft Vehicle (41.39% below). The Lyft Car gap is 31.87 / 4.10 = 7.77 times the Drivable Area gap that the text highlights as approaching lidar. A single description of being slightly worse across all tasks therefore fits only the drivable-area task; on the remaining five tasks the shortfall is between roughly one fifth and two fifths of the lidar score. The table numbers themselves support the conclusion that the camera model trails lidar on every task, so this distorts the size of the gap rather than reversing its direction.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Discussing the comparison with single-scan lidar, the paper says its camera-only model performs slightly worse across all tasks and only notes that it approaches lidar on drivable-area segmentation. The table itself shows the drivable-area gap is indeed small (70.81 versus 74.91), but the other gaps are much larger: lane boundary trails by about a fifth, nuScenes car and vehicle by roughly a fifth to a quarter, and Lyft car and vehicle by about 31 to 32 points, over 40% below the single-scan lidar scores. Describing that pattern as slightly worse across all tasks misstates how close the camera model is to lidar outside the one favourable task the text singles out.
  - **Anchor (Experiments and Results > Benchmarking Against Oracle Depth, `text`, `parsed/paper.md`):**
    > across all tasks, our architecture performs slightly worse than pointpillars trained with a single scan of LIDAR.
  - **Anchor (Experiments and Results > Benchmarking Against Oracle Depth, `text`, `parsed/paper.md`):**
    > at least on drivable area segmentation, we note that we approach the performance of LIDAR.
  - **Anchor (Table 4 (tab:maplidar), Oracle Depth (1 scan) row, `table`, `parsed/paper.md`):**
    > | Oracle Depth (1 scan) | 74.91 | 25.12 | 40.26 | 44.48 | 74.96 | 76.16 |
  - **Anchor (Table 4 (tab:maplidar), Lift-Splat row, `table`, `parsed/paper.md`):**
    > | Lift-Splat (Us) | 70.81 | 19.58 | 32.06 | 32.07 | 43.09 | 44.64 |

### [MEDIUM] Map-segmentation wins over the internal baselines are claimed but no baseline map scores are shown anywhere (`tkt_a94f705c9bbe`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper says it outperforms its baselines on all tasks, pointing to the object-segmentation table and a second table for map tasks, and repeats that the map results are in that second table. No such baseline map table appears in the paper: the only table containing the two map tasks (drivable area and lane boundary) compares Lift-Splat solely with the lidar oracle rows, with no CNN, Frozen Encoder or OFT scores for those tasks. As presented, the claim of beating the internal baselines on map segmentation has no supporting numbers anywhere in the paper, even though the object-segmentation wins and the lidar comparison are shown.

**Evidence Anchors:**
- **Location:** Experiments and Results > Description of Baselines (`text`, file `parsed/paper.md`)
> We outperform these baselines on all tasks, as shown in Tables \ref{tab:obj} and \ref{tab:map}.
- **Location:** Experiments and Results > Segmentation (`text`, file `parsed/paper.md`)
> while results on the map segmentation tasks are in Table \ref{tab:map}.
- **Location:** Experiments and Results > Segmentation (`text`, file `parsed/paper.md`)
> On all benchmarks, we outperform our baselines.
- **Location:** Table 4 (tab:maplidar), header row (`table`, file `parsed/paper.md`)
> |  | Drivable Area | Lane Boundary | Car | Vehicle | Car | Vehicle |
- **Location:** Table 4 (tab:maplidar), Oracle Depth (1 scan) row (`table`, file `parsed/paper.md`)
> | Oracle Depth (1 scan) | 74.91 | 25.12 | 40.26 | 44.48 | 74.96 | 76.16 |

**Math / Logic Trace:**

The baselines section attributes the all-tasks claim to two tables, the object table and a map table, and the Segmentation section repeats that the map results are in the map table. The paper contains five tables in total; the only one with Drivable Area and Lane Boundary columns is the oracle-depth table (tab:maplidar), whose rows are Oracle Depth (1 scan), Oracle Depth (>1 scan) and Lift-Splat (Us). CNN, Frozen Encoder and OFT have no row there and no map scores appear in any other table. Hence the set of reported map-task comparisons is {Lift-Splat vs lidar oracle} only, and the proposition that Lift-Splat outperforms CNN, Frozen Encoder and OFT on map tasks is asserted with no supporting numbers. This does not affect the object-segmentation ordering in Table 1 or the oracle gaps in Table 4, which are shown; it leaves the all-tasks part of the claim unverifiable as written.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper says it outperforms its baselines on all tasks, pointing to the object-segmentation table and a second table for map tasks, and repeats that the map results are in that second table. No such baseline map table appears in the paper: the only table containing the two map tasks (drivable area and lane boundary) compares Lift-Splat solely with the lidar oracle rows, with no CNN, Frozen Encoder or OFT scores for those tasks. As presented, the claim of beating the internal baselines on map segmentation has no supporting numbers anywhere in the paper, even though the object-segmentation wins and the lidar comparison are shown.
  - **Anchor (Experiments and Results > Description of Baselines, `text`, `parsed/paper.md`):**
    > We outperform these baselines on all tasks, as shown in Tables \ref{tab:obj} and \ref{tab:map}.
  - **Anchor (Experiments and Results > Segmentation, `text`, `parsed/paper.md`):**
    > while results on the map segmentation tasks are in Table \ref{tab:map}.
  - **Anchor (Experiments and Results > Segmentation, `text`, `parsed/paper.md`):**
    > On all benchmarks, we outperform our baselines.
  - **Anchor (Table 4 (tab:maplidar), header row, `table`, `parsed/paper.md`):**
    > |  | Drivable Area | Lane Boundary | Car | Vehicle | Car | Vehicle |
  - **Anchor (Table 4 (tab:maplidar), Oracle Depth (1 scan) row, `table`, `parsed/paper.md`):**
    > | Oracle Depth (1 scan) | 74.91 | 25.12 | 40.26 | 44.48 | 74.96 | 76.16 |


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
