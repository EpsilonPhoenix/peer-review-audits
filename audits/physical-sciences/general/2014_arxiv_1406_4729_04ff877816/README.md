# Audit Report: Spatial Pyramid Pooling in Deep Convolutional Networks for Visual Recognition

## Executive Summary

- **Paper ID:** `arxiv_1406_4729_04ff877816`
- **Status:** `in_review`
- **Authors:** Kaiming He, Xiangyu Zhang, Shaoqing Ren, Jian Sun
- **Year:** 2014
- **Venue:** Lecture notes in computer science
- **Discipline:** Physical Sciences
- **DOI:** `10.1007/978-3-319-10578-9_23`
- **arXiv ID:** `1406.4729`
- **Paper Type:** `methodological`
- **Identification Strategy:** Controlled benchmark ablation experiments (not econometric identification): SPP-net vs matched no-SPP baselines across four CNN architectures (ZF-5, Convnet*-5, Overfeat-5, Overfeat-7) on ImageNet 2012, then transfer to Pascal VOC 2007 and Caltech101 classification and VOC 2007 detection vs R-CNN, holding training/testing protocols fixed within each comparison
- **Generated At:** 2026-12-18 01:38:49 UTC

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
| In Progress | 3 |
| Total Tickets | 6 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [SPP-net for Image Classification > Experiments on ImageNet 2012 Classification > Multi-level Pooling Improves Accuracy; Table 2 (table_2)] (Tables: table_2): Multi-level spatial pyramid pooling (single-size training, 10-view testing) improves ImageNet 2012 top-1 error for all four baseline architectures vs their no-SPP counterparts, with the largest gain for Overfeat-7 (32.01% to 30.36%, 1.65 points).
  > Our results in Table \ref{tab:imagenet0} (b) show considerable improvement over the no-SPP baselines in Table \ref{tab:imagenet0} (a). Interestingly, the largest gain of top-1 error (1.65%) is given by the most accurate architecture. Since we are still using the same 10 cropped views as in (a), these gains are solely because of multi-level pooling.
- **`C2`** [SPP-net for Image Classification > Experiments on ImageNet 2012 Classification > Multi-size Training Improves Accuracy; Table 2 (table_2)] (Tables: table_2): Multi-size training (224 and 180 inputs, alternating by epoch) further reduces ImageNet 2012 top-1 error for all architectures vs single-size SPP training; Overfeat-7 reaches 29.68% (2.33 points better than no-SPP, 0.68 points better than single-size SPP).
  > The top-1 error of SPP-net (Overfeat-7) drops to 29.68%, which is 2.33% better than its no-SPP counterpart and 0.68% better than its single-size trained counterpart.
- **`C3`** [SPP-net for Image Classification > Experiments on ImageNet 2012 Classification > Full-image Representations Improve Accuracy; Table 3 (table_3)] (Tables: table_3): On ImageNet 2012 single-view testing, a full-image SPP representation (min(w,h)=256, preserved aspect ratio) has lower top-1 error than the single center-crop view for both ZF-5 and Overfeat-7 under single-size and multi-size training.
  > The top-1 error rates are all reduced by the full-view representation. This shows the importance of maintaining the complete content.
- **`C4`** [SPP-net for Image Classification > Experiments on VOC 2007 Classification and Experiments on Caltech101; Tables 6, 7 and 8 (table_6, table_7, table_8)] (Tables: table_6, table_7, table_8): Pre-trained SPP-net full-image features, with only an SVM retrained and no network fine-tuning or multi-view testing, achieve 82.44% mAP on Pascal VOC 2007 classification and 93.42% accuracy on Caltech101, comparable to/above the listed state of the art.
  > Our result is comparable with the state of the art, using only a single full-image representation and without fine-tuning.
- **`C5`** [SPP-net for Object Detection > Detection Results and Complexity and Running Time; Table 9 (table_9); Abstract] (Tables: table_9): For Pascal VOC 2007 object detection, computing conv features once on the full image and SPP-pooling candidate windows is 24-102x faster than R-CNN feature computation while achieving comparable or better mAP (5-scale with fine-tuning and bounding-box regression: 59.2% vs R-CNN 58.5%).
  > In processing test images, our method is 24-102$\times$ faster than the R-CNN method, while achieving better or comparable accuracy on Pascal VOC 2007.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [MEDIUM] VOC architecture step is confounded by a simultaneous scale change (`tkt_d7bc5d8a1c5e`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Pascal VOC 2007 classification, column (d) is SPP ZF-5 on full images resized to a shorter side of 392, reaching 80.10 mAP at the fc7/9 layer, while column (e) is SPP Overfeat-7 on full images at a shorter side of 364, reaching 82.44 mAP. The text presents column (e) as the step where the architecture is replaced with Overfeat-7, but the table shows the input scale also changed from 392 to 364, and no matching result holds scale fixed across the two architectures. The 2.34-point rise from (d) to (e) therefore cannot be credited to architecture alone. This does not dispute that the combined Overfeat-7 at scale 364 configuration reached 82.44; it weakens the ablation evidence for why it improved.

**Evidence Anchors:**
- **Location:** Experiments on VOC 2007 Classification, paragraph discussing column (e) (`text`, file `parsed/paper.md`)
> In Table \ref{tab:voc2007} (e) the network architecture is replaced with our best model (Overfeat-7, multi-size trained), and the mAP increases to 82.44%.
- **Location:** Pascal VOC 2007 classification table, size row, columns (d) and (e) (`table`, file `parsed/paper.md`)
> | size | 224$\times$224 | 224$\times$224 | 224$\times$- | 392$\times$- | 364$\times$- |
- **Location:** Pascal VOC 2007 classification table, model row, columns (d) and (e) (`table`, file `parsed/paper.md`)
> | model | no SPP (ZF-5) | SPP (ZF-5) | SPP (ZF-5) | SPP (ZF-5) | SPP (Overfeat-7) |
- **Location:** Pascal VOC 2007 classification table, fc7/9 row, columns (d) and (e) (`table`, file `parsed/paper.md`)
> | fc$_{7/9}$ | 75.90 | 76.45 | 78.39 | 80.10 | 82.44 |

**Math / Logic Trace:**

Column (d): SPP ZF-5, size 392, fc7/9 mAP 80.10. Column (e): SPP Overfeat-7, size 364, fc7/9 mAP 82.44. Differences: architecture ZF-5 -> Overfeat-7, scale 392 -> 364 (-28), mAP 80.10 -> 82.44 (+2.34). Because two factors change together and neither a ZF-5-at-364 nor an Overfeat-7-at-392 result is reported, the +2.34 difference equals architecture effect plus scale effect plus any interaction and cannot be assigned to architecture alone.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Pascal VOC 2007 classification, column (d) is SPP ZF-5 on full images resized to a shorter side of 392, reaching 80.10 mAP at the fc7/9 layer, while column (e) is SPP Overfeat-7 on full images at a shorter side of 364, reaching 82.44 mAP. The text presents column (e) as the step where the architecture is replaced with Overfeat-7, but the table shows the input scale also changed from 392 to 364, and no matching result holds scale fixed across the two architectures. The 2.34-point rise from (d) to (e) therefore cannot be credited to architecture alone. This does not dispute that the combined Overfeat-7 at scale 364 configuration reached 82.44; it weakens the ablation evidence for why it improved.
  - **Anchor (Experiments on VOC 2007 Classification, paragraph discussing column (e), `text`, `parsed/paper.md`):**
    > In Table \ref{tab:voc2007} (e) the network architecture is replaced with our best model (Overfeat-7, multi-size trained), and the mAP increases to 82.44%.
  - **Anchor (Pascal VOC 2007 classification table, size row, columns (d) and (e), `table`, `parsed/paper.md`):**
    > | size | 224$\times$224 | 224$\times$224 | 224$\times$- | 392$\times$- | 364$\times$- |
  - **Anchor (Pascal VOC 2007 classification table, model row, columns (d) and (e), `table`, `parsed/paper.md`):**
    > | model | no SPP (ZF-5) | SPP (ZF-5) | SPP (ZF-5) | SPP (ZF-5) | SPP (Overfeat-7) |
  - **Anchor (Pascal VOC 2007 classification table, fc7/9 row, columns (d) and (e), `table`, `parsed/paper.md`):**
    > | fc$_{7/9}$ | 75.90 | 76.45 | 78.39 | 80.10 | 82.44 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the VOC 2007 classification table: column (d) is SPP ZF-5 on full images with shorter side 392 reaching 80.10 mAP at fc7/9, while column (e) is SPP Overfeat-7 on full images with shorter side 364 reaching 82.44 mAP. The text presents the steps as a sequential ablation ('the network architecture is replaced with our best model (Overfeat-7, multi-size trained), and the mAP increases to 82.44%'), yet the input scale also changes from 392 to 364 and no scale-fixed cross-architecture result (ZF-5 at 364 or Overfeat-7 at 392) is reported anywhere in the text; 364 appears only in the table, while 392 is described as the validation-best scale for ZF-5. The +2.34-point rise from (d) to (e) therefore bundles architecture, scale, and the multi-size-trained status of the Overfeat-7 model, and cannot be credited to architecture alone. No footnote, appendix passage, or other table supplies the missing comparison. This does not dispute that the combined Overfeat-7-at-364 configuration reached 82.44%; it weakens only the ablation attribution, as the ticket states.
  - **Anchor (Experiments on VOC 2007 Classification, paragraph discussing column (e), `text`, `parsed/paper.md`):**
    > In Table \ref{tab:voc2007} (e) the network architecture is replaced with our best model (Overfeat-7, multi-size trained), and the mAP increases to 82.44%.
  - **Anchor (Experiments on VOC 2007 Classification, paragraph discussing the ZF-5 scale choice for column (d), `text`, `parsed/paper.md`):**
    > We find that $s=392$ gives the best results (Table \ref{tab:voc2007} (d)) based on the validation set.
  - **Anchor (Pascal VOC 2007 classification table, size row, columns (d) and (e), `table`, `parsed/paper.md`):**
    > | size | 224$\times$224 | 224$\times$224 | 224$\times$- | 392$\times$- | 364$\times$- |
  - **Anchor (Pascal VOC 2007 classification table, model row, columns (d) and (e), `table`, `parsed/paper.md`):**
    > | model | no SPP (ZF-5) | SPP (ZF-5) | SPP (ZF-5) | SPP (ZF-5) | SPP (Overfeat-7) |
  - **Anchor (Pascal VOC 2007 classification table, fc7/9 row, columns (d) and (e), `table`, `parsed/paper.md`):**
    > | fc$_{7/9}$ | 75.90 | 76.45 | 78.39 | 80.10 | 82.44 |

### [LOW] Detection test-set runtime total does not match the stated per-image time (`tkt_a07f0ae17493`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the ILSVRC 2014 detection section the authors state that convolutional feature extraction takes 0.5 seconds per test image and that the test set has 40,000 images. Multiplying those two stated numbers gives 20,000 seconds, or about 5.6 GPU-hours, not the 8 GPU-hours stated in the same paragraph. The rival method total in the same sentence does match its per-image time: 32 seconds multiplied by 40,000 images is about 14.8 days, rounded to 15 days. Because the stated 8 hours is longer than the computed 5.6 hours, this error understates rather than exaggerates the speed advantage and does not change the accuracy or ranking conclusions.

**Evidence Anchors:**
- **Location:** ILSVRC 2014 Detection section (`text`)
> There are $\sim$450k/20k/40k images in the training/validation/testing sets.
- **Location:** ILSVRC 2014 Detection section (`text`)
> It takes our single model 0.6 seconds (0.5 for conv, 0.1 for fc, excluding proposals) per testing image on a GPU extracting convolutional features from all 5 scales.
- **Location:** ILSVRC 2014 Detection section (`text`)
> For the 40k testing images, our method requires 8 GPU$\cdot$hours to compute convolutional features, while RCNN would require 15 GPU$\cdot$days.

**Math / Logic Trace:**

Computed convolutional total = 0.5 seconds per image x 40,000 images = 20,000 seconds = 5.56 GPU-hours, which rounds to 5.6, not 8. Even using the full 0.6 seconds per image including the fully-connected step gives 24,000 seconds = 6.67 GPU-hours, still below 8. The claimed value is 1.440 times the computed convolutional total. As a control, the rival total in the same sentence is consistent: 32 x 40,000 / 86,400 = 14.81 GPU-days, rounded to the stated 15. The mismatch is therefore specific to the authors' convolutional total and, being an overstatement of their own runtime, does not inflate the claimed speed advantage.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the ILSVRC 2014 detection section the authors state that convolutional feature extraction takes 0.5 seconds per test image and that the test set has 40,000 images. Multiplying those two stated numbers gives 20,000 seconds, or about 5.6 GPU-hours, not the 8 GPU-hours stated in the same paragraph. The rival method total in the same sentence does match its per-image time: 32 seconds multiplied by 40,000 images is about 14.8 days, rounded to 15 days. Because the stated 8 hours is longer than the computed 5.6 hours, this error understates rather than exaggerates the speed advantage and does not change the accuracy or ranking conclusions.
  - **Anchor (ILSVRC 2014 Detection section, `text`):**
    > There are $\sim$450k/20k/40k images in the training/validation/testing sets.
  - **Anchor (ILSVRC 2014 Detection section, `text`):**
    > It takes our single model 0.6 seconds (0.5 for conv, 0.1 for fc, excluding proposals) per testing image on a GPU extracting convolutional features from all 5 scales.
  - **Anchor (ILSVRC 2014 Detection section, `text`):**
    > For the 40k testing images, our method requires 8 GPU$\cdot$hours to compute convolutional features, while RCNN would require 15 GPU$\cdot$days.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against the verbatim text, with no valid defense in the surrounding paragraph, footnotes, or appendix (the appendix covers only mean subtraction, pooling bins, and window-to-feature-map mapping, and states nothing about extra time overhead for this total). The paper states 0.5 seconds of convolutional time per test image and about 40,000 test images, so the convolutional total is 0.5 x 40,000 / 3,600 = 5.56 GPU-hours, not the stated 8 GPU-hours (a factor of 1.44). Even counting the full 0.6 seconds per image including the fully-connected step gives only 6.67 GPU-hours, still below 8. Reaching 8 hours would require 0.72 seconds per image or 57,600 images, which is far outside any rounding of the stated 0.5 seconds and 40k size (even the most generous rounding, 0.55 seconds x 45,000 images, gives only 6.88 hours). As a control, the rival total in the same sentence is consistent using the same 40,000 images: 32 x 40,000 / 86,400 = 14.81 GPU-days, rounded to the stated 15, which confirms the intended image count and isolates the mismatch to the authors' own convolutional total. Because the stated 8 hours overstates their own runtime, the error is conservative, does not inflate the claimed speed advantage, and does not change the hours-versus-days conclusion or any accuracy or ranking claim, so this is a genuine but minor flaw.
  - **Anchor (ILSVRC 2014 Detection section, `text`):**
    > There are $\sim$450k/20k/40k images in the training/validation/testing sets.
  - **Anchor (ILSVRC 2014 Detection section, `text`):**
    > It takes our single model 0.6 seconds (0.5 for conv, 0.1 for fc, excluding proposals) per testing image on a GPU extracting convolutional features from all 5 scales.
  - **Anchor (ILSVRC 2014 Detection section, `text`):**
    > For the 40k testing images, our method requires 8 GPU$\cdot$hours to compute convolutional features, while RCNN would require 15 GPU$\cdot$days.
  - **Verification Command (`analysis`):** `python3 -c "print(f'conv GPU-hours: {0.5*40000/3600:.2f}'); print(f'total incl fc GPU-hours: {0.6*40000/3600:.2f}'); print(f'RCNN GPU-days: {32*40000/86400:.2f}')"` (exit `0` — Standalone recomputation with the paper's stated numbers (0.5s conv, 0.6s total, 32s RCNN, 40,000 images) prints conv 5.56 GPU-hours (claimed 8), total incl fc 6.67 GPU-hours (still below 8), and RCNN 14.81 GPU-days (claimed 15, matches).)

### [LOW] Universal SPP-over-no-SPP claim contradicted by shallow layers (`tkt_7476f0977c7d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Caltech101 section calls it a common observation for Pascal VOC 2007 and Caltech101 that SPP-net is better than the no-SPP net when comparing column (b) with column (a). The improvement holds for the fully-connected layers, but not for every layer. On Caltech101, conv5 falls from 84.40 to 83.76 and the 6x6 pool falls from 87.98 to 87.60. On VOC 2007, conv4 falls from 59.96 to 57.28, conv5 from 66.34 to 65.43, and the 6x6 pool from 69.14 to 68.76. The headline fully-connected and SPP-pool results still improve, so this is a localized overstatement rather than a reversal of the main transfer finding.

**Evidence Anchors:**
- **Location:** Experiments on Caltech101, observations paragraph (`text`, file `parsed/paper.md`)
> There are some common observations in the Pascal VOC 2007 and Caltech101 results: SPP-net is better than the no-SPP net (Table \ref{tab:caltech101} (b) \vs (a)), and the full-view representation is better than the crop ((c) \vs (b)).
- **Location:** Caltech101 classification table, conv5 row, columns (a) and (b) (`table`, file `parsed/paper.md`)
> | conv$_5$ | 84.40 | 83.76 | - | - |
- **Location:** Caltech101 classification table, pool row, columns (a) and (b) (`table`, file `parsed/paper.md`)
> | pool$_{5/7}$ (6$\times$6) | 87.98 | 87.60 | 89.46 | 91.46 |
- **Location:** Pascal VOC 2007 classification table, conv4 row, columns (a) and (b) (`table`, file `parsed/paper.md`)
> | conv$_4$ | 59.96 | 57.28 | - | - | - |

**Math / Logic Trace:**

Caltech101 (b)-(a): conv4 +0.91, conv5 -0.64, pool 6x6 -0.38, fc6/8 +0.68, fc7/9 +0.80, so 2 of 5 comparable layers decrease. VOC 2007 (b)-(a): conv4 -2.68, conv5 -0.91, pool 6x6 -0.38, fc6/8 +0.69, fc7/9 +0.55, so 3 of 5 comparable layers decrease. A universal SPP-better-than-no-SPP statement is therefore false as written, even though the fully-connected layers do improve.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Caltech101 section calls it a common observation for Pascal VOC 2007 and Caltech101 that SPP-net is better than the no-SPP net when comparing column (b) with column (a). The improvement holds for the fully-connected layers, but not for every layer. On Caltech101, conv5 falls from 84.40 to 83.76 and the 6x6 pool falls from 87.98 to 87.60. On VOC 2007, conv4 falls from 59.96 to 57.28, conv5 from 66.34 to 65.43, and the 6x6 pool from 69.14 to 68.76. The headline fully-connected and SPP-pool results still improve, so this is a localized overstatement rather than a reversal of the main transfer finding.
  - **Anchor (Experiments on Caltech101, observations paragraph, `text`, `parsed/paper.md`):**
    > There are some common observations in the Pascal VOC 2007 and Caltech101 results: SPP-net is better than the no-SPP net (Table \ref{tab:caltech101} (b) \vs (a)), and the full-view representation is better than the crop ((c) \vs (b)).
  - **Anchor (Caltech101 classification table, conv5 row, columns (a) and (b), `table`, `parsed/paper.md`):**
    > | conv$_5$ | 84.40 | 83.76 | - | - |
  - **Anchor (Caltech101 classification table, pool row, columns (a) and (b), `table`, `parsed/paper.md`):**
    > | pool$_{5/7}$ (6$\times$6) | 87.98 | 87.60 | 89.46 | 91.46 |
  - **Anchor (Pascal VOC 2007 classification table, conv4 row, columns (a) and (b), `table`, `parsed/paper.md`):**
    > | conv$_4$ | 59.96 | 57.28 | - | - | - |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. The Caltech101 section states without any layer qualification that 'SPP-net is better than the no-SPP net (Table (b) vs (a))' as a common observation for both transfer datasets, but the tables contradict that statement layer by layer. On Caltech101 (b minus a): conv5 falls 84.40 to 83.76 (-0.64) and the 6x6 pool falls 87.98 to 87.60 (-0.38), while conv4 rises. On VOC 2007 (b minus a): conv4 falls 59.96 to 57.28 (-2.68), conv5 falls 66.34 to 65.43 (-0.91), and the 6x6 pool falls 69.14 to 68.76 (-0.38). The statement holds only for the fully-connected layers (e.g., VOC fc7/9 75.90 to 76.45; Caltech fc7/9 85.30 to 86.10), which is how the VOC paragraph itself scopes it ('The results of the fc layers improve') before the Caltech paragraph drops that qualifier. No footnote or appendix rescues the unqualified claim. As the ticket itself calibrates, this is a minor, localized overstatement: the headline fc-layer and Caltech SPP-pool results still improve, so the main transfer finding is intact.
  - **Anchor (Experiments on Caltech101, observations paragraph, `text`, `parsed/paper.md`):**
    > There are some common observations in the Pascal VOC 2007 and Caltech101 results: SPP-net is better than the no-SPP net (Table \ref{tab:caltech101} (b) \vs (a)), and the full-view representation is better than the crop ((c) \vs (b)).
  - **Anchor (Experiments on VOC 2007 Classification, paragraph discussing column (b) vs (a), `text`, `parsed/paper.md`):**
    > The results of the fc layers improve.
  - **Anchor (Caltech101 classification table, conv5 row, columns (a) and (b), `table`, `parsed/paper.md`):**
    > | conv$_5$ | 84.40 | 83.76 | - | - |
  - **Anchor (Caltech101 classification table, pool row, columns (a) and (b), `table`, `parsed/paper.md`):**
    > | pool$_{5/7}$ (6$\times$6) | 87.98 | 87.60 | 89.46 | 91.46 |
  - **Anchor (Pascal VOC 2007 classification table, conv4 row, columns (a) and (b), `table`, `parsed/paper.md`):**
    > | conv$_4$ | 59.96 | 57.28 | - | - | - |
  - **Anchor (Pascal VOC 2007 classification table, conv5 row, columns (a) and (b), `table`, `parsed/paper.md`):**
    > | conv$_5$ | 66.34 | 65.43 | - | - | - |
  - **Anchor (Pascal VOC 2007 classification table, pool row, columns (a) and (b), `table`, `parsed/paper.md`):**
    > | pool$_{5/7}$ (6$\times$6) | 69.14 | 68.76 | 70.82 | 71.67 | 76.09 |


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (3)

### [HIGH] Pooling comparison also adds 38.9% more weights to the next layer, with no capacity-matched check beyond ZF-5 (`tkt_e67da70475fa`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The reported error-rate drops are arithmetically correct, but the pooling comparison changes two things at once. The ordinary network feeds 36 pooled groups per final filter into the first 4096-wide fully-connected layer, whereas the 50-bin pyramid feeds 50 groups, adding about 14.7 million weights for ZF-5/Convnet*-5 and 29.4 million for Overfeat-5/Overfeat-7 (38.9% more in that layer). The paper's smaller 30-bin check, which uses fewer weights than the ordinary ZF-5 network and still improves top-1 error, is reported only for ZF-5. No equivalent capacity-matched check is shown for the other three architectures, so the statement that the gains for all four are solely due to multi-level pooling goes beyond the evidence presented. This does not dispute the measured error rates themselves; it weakens the causal attribution.

**Evidence Anchors:**
- **Location:** Baseline Network Architectures (`text`)
> the pooling layer after the last convolutional layer generates $6\times6$ feature maps, with two 4096-d fc layers
- **Location:** Multi-level Pooling Improves Accuracy (`text`)
> The pyramid is \{6$\times$6, 3$\times$3, 2$\times$2, 1$\times$1\} (totally 50 bins)
- **Location:** Network architectures table (`table`)
> Overfeat-5/7 | $96\times7^2$, str 2 | $256\times5^2$ | $512\times3^2$
- **Location:** Multi-level Pooling Improves Accuracy (`text`)
> these gains are solely because of multi-level pooling.
- **Location:** Multi-level Pooling Improves Accuracy (`text`)
> we train another ZF-5 network with a different 4-level pyramid: \{4$\times$4, 3$\times$3, 2$\times$2, 1$\times$1\} (totally 30 bins). This network has fewer parameters than its no-SPP counterpart, because its fc$_6$ layer has 30$\times$256-d inputs instead of 36$\times$256-d.

**Math / Logic Trace:**

Baseline input to the first fully-connected layer after pooling: 6x6=36 bins per last-conv filter. SPP input: 36+9+4+1=50 bins, i.e. 50/36-1=38.9% more weights into the same 4096 outputs. ZF-5/Convnet*-5 (256 last-conv filters): 36*256*4096=37,748,736 versus 50*256*4096=52,428,800 (+14,680,064). Overfeat-5/7 (512 filters): 36*512*4096=75,497,472 versus 50*512*4096=104,857,600 (+29,360,128). The only sub-baseline-parameter control described is the 30-bin ZF-5 network (30*256*4096=31,457,280 weights, fewer than the 36-bin baseline); no matched-parameter result is reported for Convnet*-5, Overfeat-5 or Overfeat-7. Hence capacity is ruled out as the explanation by direct evidence only for ZF-5, while the text attributes the gains for all four architectures solely to multi-level pooling.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The reported error-rate drops are arithmetically correct, but the pooling comparison changes two things at once. The ordinary network feeds 36 pooled groups per final filter into the first 4096-wide fully-connected layer, whereas the 50-bin pyramid feeds 50 groups, adding about 14.7 million weights for ZF-5/Convnet*-5 and 29.4 million for Overfeat-5/Overfeat-7 (38.9% more in that layer). The paper's smaller 30-bin check, which uses fewer weights than the ordinary ZF-5 network and still improves top-1 error, is reported only for ZF-5. No equivalent capacity-matched check is shown for the other three architectures, so the statement that the gains for all four are solely due to multi-level pooling goes beyond the evidence presented. This does not dispute the measured error rates themselves; it weakens the causal attribution.
  - **Anchor (Baseline Network Architectures, `text`):**
    > the pooling layer after the last convolutional layer generates $6\times6$ feature maps, with two 4096-d fc layers
  - **Anchor (Multi-level Pooling Improves Accuracy, `text`):**
    > The pyramid is \{6$\times$6, 3$\times$3, 2$\times$2, 1$\times$1\} (totally 50 bins)
  - **Anchor (Network architectures table, `table`):**
    > Overfeat-5/7 | $96\times7^2$, str 2 | $256\times5^2$ | $512\times3^2$
  - **Anchor (Multi-level Pooling Improves Accuracy, `text`):**
    > these gains are solely because of multi-level pooling.
  - **Anchor (Multi-level Pooling Improves Accuracy, `text`):**
    > we train another ZF-5 network with a different 4-level pyramid: \{4$\times$4, 3$\times$3, 2$\times$2, 1$\times$1\} (totally 30 bins). This network has fewer parameters than its no-SPP counterpart, because its fc$_6$ layer has 30$\times$256-d inputs instead of 36$\times$256-d.

### [MEDIUM] Stated pooling window/stride recipe yields 9x9 bins, not 6x6, for the stated 180-pixel network (`tkt_2775369bf76a`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper describes each pyramid level as sliding-window pooling with window size ceil(a/n) and stride floor(a/n), and says the same recipe is used for the 180-pixel network, whose final feature map is stated to be 10 by 10. For the finest 6 by 6 level that recipe gives window 2 and stride 1, which yields 9 positions along each side, not 6. The total would then be 95 bins per filter (81+9+4+1) instead of 50, contradicting the adjacent statement that the 180 and 224 networks have the same output length and exactly the same parameters in each layer. The recipe does give the intended counts for the 13 by 13 and 18 by 18 feature maps at 224 pixels, so this looks like a localized description error (some unstated cropping or adaptive pooling must have been used) rather than evidence that the reported error rates are wrong.

**Evidence Anchors:**
- **Location:** Single-size training (`text`)
> where the window size $win=\lceil a/n \rceil$ and stride $str=\lfloor a/n \rfloor$
- **Location:** Multi-size training (`text`)
> The feature map size after conv$_5$ is $a$$\times$$a=10\times$10 in this case.
- **Location:** Multi-size training (`text`)
> Then we still use $win=\lceil a/n \rceil$ and $str=\lfloor a/n \rfloor$ to implement each pyramid pooling level.
- **Location:** Multi-size training (`text`)
> The output of the spatial pyramid pooling layer of this 180-network has the same fixed length as the 224-network.

**Math / Logic Trace:**

For a sliding-window level with window win, stride str and input side a, the number of output positions along one side is floor((a-win)/str)+1. With a=10 and n=6: win=ceil(10/6)=2, str=floor(10/6)=1, so output=floor((10-2)/1)+1=9, not the intended 6. Other levels at a=10 give 3, 2 and 1 as intended, so the total per filter would be 81+9+4+1=95 bins rather than 36+9+4+1=50, which cannot share the same next-layer weights with the 224 network. By contrast a=13 gives 6,3,2,1 and a=18 gives 6,3,2,1, confirming the failure is specific to the stated 180-pixel case.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper describes each pyramid level as sliding-window pooling with window size ceil(a/n) and stride floor(a/n), and says the same recipe is used for the 180-pixel network, whose final feature map is stated to be 10 by 10. For the finest 6 by 6 level that recipe gives window 2 and stride 1, which yields 9 positions along each side, not 6. The total would then be 95 bins per filter (81+9+4+1) instead of 50, contradicting the adjacent statement that the 180 and 224 networks have the same output length and exactly the same parameters in each layer. The recipe does give the intended counts for the 13 by 13 and 18 by 18 feature maps at 224 pixels, so this looks like a localized description error (some unstated cropping or adaptive pooling must have been used) rather than evidence that the reported error rates are wrong.
  - **Anchor (Single-size training, `text`):**
    > where the window size $win=\lceil a/n \rceil$ and stride $str=\lfloor a/n \rfloor$
  - **Anchor (Multi-size training, `text`):**
    > The feature map size after conv$_5$ is $a$$\times$$a=10\times$10 in this case.
  - **Anchor (Multi-size training, `text`):**
    > Then we still use $win=\lceil a/n \rceil$ and $str=\lfloor a/n \rfloor$ to implement each pyramid pooling level.
  - **Anchor (Multi-size training, `text`):**
    > The output of the spatial pyramid pooling layer of this 180-network has the same fixed length as the 224-network.

### [LOW] Multi-size text claims top-5 drops for all architectures, but the accompanying table reports top-1 only (`tkt_d9eb6c9c4eb5`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the multi-size training discussion the paper states that the top-1 and top-5 errors of all architectures further drop. The accompanying ImageNet validation table, however, has a single top-1 error heading and reports only top-1 values for the single-size and multi-size rows of all four architectures. A multi-size top-5 value is given elsewhere only for Overfeat-7 (10.95% in the single-network comparison table), so the all-architecture top-5 part of the sentence cannot be checked from the numbers presented. The top-1 part is supported and arithmetically correct; this is a minor reporting gap, not a contradiction of the top-1 results.

**Evidence Anchors:**
- **Location:** Multi-size Training Improves Accuracy (`text`)
> The top-1/top-5 errors of all architectures further drop.
- **Location:** ImageNet validation error table caption (`table`)
> Error rates in the validation set of ImageNet 2012. All the results are obtained using standard 10-view testing.
- **Location:** ImageNet validation error table heading (`table`)
> |  |  | top-1 error (%) |

**Math / Logic Trace:**

The validation table's only error heading is 'top-1 error (%)'. Hardcoding its eight SPP cells (single-size: 34.98, 34.38, 32.87, 30.36; multi-size: 34.60, 33.94, 32.26, 29.68) gives top-1 reported for 4 of 4 architectures in each row and top-5 reported for 0 of 4 in each row. The sentence extending the drop claim to top-5 for all architectures therefore has no supporting values in the table it accompanies; the single multi-size top-5 figure elsewhere in the paper is Overfeat-7 only (10.95%).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the multi-size training discussion the paper states that the top-1 and top-5 errors of all architectures further drop. The accompanying ImageNet validation table, however, has a single top-1 error heading and reports only top-1 values for the single-size and multi-size rows of all four architectures. A multi-size top-5 value is given elsewhere only for Overfeat-7 (10.95% in the single-network comparison table), so the all-architecture top-5 part of the sentence cannot be checked from the numbers presented. The top-1 part is supported and arithmetically correct; this is a minor reporting gap, not a contradiction of the top-1 results.
  - **Anchor (Multi-size Training Improves Accuracy, `text`):**
    > The top-1/top-5 errors of all architectures further drop.
  - **Anchor (ImageNet validation error table caption, `table`):**
    > Error rates in the validation set of ImageNet 2012. All the results are obtained using standard 10-view testing.
  - **Anchor (ImageNet validation error table heading, `table`):**
    > |  |  | top-1 error (%) |


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
