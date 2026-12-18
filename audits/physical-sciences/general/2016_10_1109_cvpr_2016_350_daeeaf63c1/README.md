# Audit Report: The Cityscapes Dataset for Semantic Urban Scene Understanding

## Executive Summary

- **Paper ID:** `10_1109_cvpr_2016_350_daeeaf63c1`
- **Status:** `in_review`
- **Authors:** Marius Cordts, Mohamed Omran, Sebastian Ramos, Timo Rehfeld, Markus Enzweiler, Rodrigo Benenson, Uwe Franke, Stefan Roth, Bernt Schiele
- **Year:** 2016
- **Venue:** IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings - IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/cvpr.2016.350`
- **arXiv ID:** `1604.01685v2`
- **Paper Type:** `methodological`
- **Identification Strategy:** No causal identification strategy; empirical dataset/benchmark study with a city-disjoint train/validation/test split, control and oracle experiments, and baseline model comparisons using IoU, iIoU and AP
- **Generated At:** 2026-12-18 00:46:43 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 4 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 1 |
| Total Tickets | 5 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Sections 2.1-2.4; Tables 1, 2 and 7; Figures 1-4] (Tables: Table 1, Table 2, Table 7): Cityscapes is a larger, more diverse and more complex urban street-scene dataset than prior autonomous-driving semantic-labeling datasets, with 5000 fine-annotated and 20000 coarse-annotated images from 50 cities and a city-disjoint split.
  > weakly-labeled data. Crucially, our effort exceeds previous attempts in terms of dataset size, annotation richness,
- **`C2`** [Section 2.2. Classes and annotations]: Cityscapes fine annotations are reproducible across annotators and coarse annotations largely agree with fine annotations.
  > found that 97 % of all labeled pixels in the coarse annotations were assigned the same class as in the fine annotations.
- **`C3`** [Sections 3.1-3.4; Tables 3 and 4; Appendix D.1 Tables 11 and 12] (Tables: Table 3, Table 4, Table 11, Table 12): On Cityscapes pixel-level semantic labeling, the best baseline reaches only 67.1% IoUclass, downscaling consistently hurts performance, and the method ranking differs notably from PASCAL VOC.
  > currently far from being solved. The best performing baseline for pixel-level semantic segmentation obtains an IoU
- **`C4`** [Section 3.5. Cross-dataset evaluation; Table 5] (Tables: Table 5): A half-resolution FCN-8s trained only on Cityscapes, with no fine-tuning on the target dataset, matches or outperforms specialized methods on CamVid and one KITTI subset, but trails the best reported result on another KITTI subset.
  > outperforming methods that are specifically trained on another benchmark and specialized for its test data. Further,
- **`C5`** [Sections 4.1-4.3; Table 6; Appendix D.2 Tables 13-16] (Tables: Table 6, Table 13, Table 14, Table 15, Table 16): Cityscapes instance-level semantic labeling is especially hard for the tested baselines: the best non-oracle result is only 4.6% AP and performance is bound by MCG region proposals rather than by the classifier.
  > instance-level performance of our baseline is bound by the region proposals.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 4)

### [HIGH] Perfect-classifier gain minimised as only slightly better despite more than doubling the score (`tkt_f71ef9c7faa8`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `meta_reviewer` / `muse-ember-1.1-max`

**Summary:** The baseline using MCG hulls with the learned classifier scores 4.6% AP and 12.9% AP50% in Table 6. Keeping those same hulls and switching to a perfect classifier raises the scores to 11.6% and 29.1%, gains of 7.0 and 16.2 points (about 2.5x and 2.3x). The text calls this only slightly better and calls the learned classifier with perfect regions (41.3%) decent, supporting the message that performance is bound by the proposals. The proposal ceiling is indeed lower, but the classifier effect is large in both absolute and relative terms, and perfect regions with the learned classifier still leave a 58.7-point gap to a perfect score. The one-at-a-time oracle swaps therefore do not justify presenting the classifier as a minor factor rather than a substantial bottleneck alongside the proposals.

**Evidence Anchors:**
- **Location:** Section 4.3, discussion of the Table 6 oracle experiments (`text`, file `parsed/paper.md`)
> only slightly better than FRCN. On the other hand, when the
- **Location:** Section 4.3, conclusion of the Table 6 oracle experiments (`text`, file `parsed/paper.md`)
> proposals are perfect, FRCN achieves decent results. Over-all, these observations unveil that the instance-level performance of our baseline is bound by the region proposals.
- **Location:** Table 6 (`table`, file `parsed/paper.md`)
> | MCG hulls | FRCN | 4.6 | 12.9 | 7.7 | 10.3 |
- **Location:** Table 6 (`table`, file `parsed/paper.md`)
> | MCG hulls | GT | 11.6 | 29.1 | 17.7 | 21.4 |
- **Location:** Table 6 (`table`, file `parsed/paper.md`)
> | GT regions | FRCN | 41.3 | 41.3 | 58.1 | 64.9 |

**Math / Logic Trace:**

Baseline (MCG hulls + learned classifier): AP 4.6, AP50 12.9. Perfect-classifier swap: AP 11.6 (+7.0 points, x2.52, +152.2%), AP50 29.1 (+16.2 points, x2.26, +125.6%) - not a slight improvement by either absolute or relative standards. Perfect-proposal swap: AP 41.3 (+36.7 points, x8.98), so the proposal ceiling (11.6 with a perfect classifier, only 28.1% of 41.3) is the stricter cap and that part of the authors' interpretation holds. However, the learned classifier with perfect proposals reaches only 41.3 on the 0-100 scale, leaving 58.7 points unused, so calling that decent and minimising the classifier effect misattributes the bottleneck. Logic: the classifier gain is measured only under the poor MCG proposals (classification gains are gated by proposal quality), and no perfect-proposals-plus-perfect-classifier cell is reported, so the reported one-at-a-time swaps cannot support an exclusive bound-by-proposals-rather-than-classifier conclusion; both factors are substantial bottlenecks, proposals being the stricter one.

**Deliberation Transcript (R1–R4):**
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED_BY_META`
  - **Rationale:** The baseline using MCG hulls with the learned classifier scores 4.6% AP and 12.9% AP50% in Table 6. Keeping those same hulls and switching to a perfect classifier raises the scores to 11.6% and 29.1%, gains of 7.0 and 16.2 points (about 2.5x and 2.3x). The text calls this only slightly better and calls the learned classifier with perfect regions (41.3%) decent, supporting the message that performance is bound by the proposals. The proposal ceiling is indeed lower, but the classifier effect is large in both absolute and relative terms, and perfect regions with the learned classifier still leave a 58.7-point gap to a perfect score. The one-at-a-time oracle swaps therefore do not justify presenting the classifier as a minor factor rather than a substantial bottleneck alongside the proposals.
  - **Anchor (Section 4.3, discussion of the Table 6 oracle experiments, `text`, `parsed/paper.md`):**
    > only slightly better than FRCN. On the other hand, when the
  - **Anchor (Section 4.3, conclusion of the Table 6 oracle experiments, `text`, `parsed/paper.md`):**
    > proposals are perfect, FRCN achieves decent results. Over-all, these observations unveil that the instance-level performance of our baseline is bound by the region proposals.
  - **Anchor (Table 6, `table`, `parsed/paper.md`):**
    > | MCG hulls | FRCN | 4.6 | 12.9 | 7.7 | 10.3 |
  - **Anchor (Table 6, `table`, `parsed/paper.md`):**
    > | MCG hulls | GT | 11.6 | 29.1 | 17.7 | 21.4 |
  - **Anchor (Table 6, `table`, `parsed/paper.md`):**
    > | GT regions | FRCN | 41.3 | 41.3 | 58.1 | 64.9 |
- **R3 — `reviewer` (muse-ember-1.1-max):** `PROPOSED_BY_META` → `CONSENSUS_FLAW`
  - **Rationale:** I agree with the meta-reviewer's ticket, with the narrow scope it states. Independently recomputing from Table 6: keeping MCG hulls fixed and swapping the learned classifier for a perfect one raises AP from 4.6 to 11.6 (+7.0 points, x2.52, +152.2%), AP50% from 12.9 to 29.1 (+16.2 points, x2.26), AP100m from 7.7 to 17.7 (x2.30) and AP50m from 10.3 to 21.4 (x2.08). A gain that more than doubles every reported score is not 'only slightly better' in either absolute or relative terms. The proposal side is still the stricter ceiling: perfect proposals with the learned classifier reach 41.3 AP (+36.7 points, x8.98 over baseline), and the perfect-classifier ceiling of 11.6 is only 28.1% of that, so proposals are indeed the tighter bottleneck. But that does not make the classifier a minor factor: with perfect proposals the learned classifier still reaches only 41.3 on a 0-100 scale, leaving a 58.7-point gap, so calling that 'decent' and concluding performance is bound by proposals overstates an exclusive attribution. The classifier gain is also measured only under the poor MCG proposals (its effect is gated by proposal quality) and no perfect-proposals-plus-perfect-classifier cell is reported, so the one-at-a-time swaps support 'both are substantial bottlenecks, proposals tighter' rather than 'proposals rather than the classifier'.
  - **Anchor (Section 4.3, discussion of the Table 6 oracle experiments, `text`, `parsed/paper.md`):**
    > only slightly better than FRCN. On the other hand, when the
  - **Anchor (Section 4.3, conclusion of the Table 6 oracle experiments, `text`, `parsed/paper.md`):**
    > proposals are perfect, FRCN achieves decent results. Over-all, these observations unveil that the instance-level performance of our baseline is bound by the region proposals.
  - **Anchor (Table 6, `table`, `parsed/paper.md`):**
    > | MCG hulls | FRCN | 4.6 | 12.9 | 7.7 | 10.3 |
  - **Anchor (Table 6, `table`, `parsed/paper.md`):**
    > | MCG hulls | GT | 11.6 | 29.1 | 17.7 | 21.4 |
  - **Anchor (Table 6, `table`, `parsed/paper.md`):**
    > | GT regions | FRCN | 41.3 | 41.3 | 58.1 | 64.9 |
  - **Verification Command (`analysis`):** `python3 verify_tkt_f71ef9c7faa8.py` (exit `0` — Perfect classifier vs baseline AP: +7.0 points, x2.52 (+152.2%); AP50: +16.2 points, x2.26 (+125.6%); AP100m: +10.0 points, x2.30; AP50m: +11.1 points, x2.08; Perfect proposals vs baseline AP: +36.7 points, x8.98; Learned classifier with perfect proposals, gap to 100: 58.7 points; Perfect-classifier ceiling as share of perfect-proposals score: 28.1%)

### [HIGH] Downscaling ranking is strict only inside one block and confounding is not separated (`tkt_8b14cb5ef4af`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.4 conclusion (1) says the amount of downscaling has a strong and consistent negative influence and that the IoUclass ranking is strictly consistent with the degree of downscaling. That strict ordering does hold inside the third-party block of Table 4, but it does not hold across the whole table: full-resolution FCN-16s scores 64.3, FCN-32s scores 61.3 and the two full-resolution FCN-8s training-data variants score 58.3 and 58.0, all below the best half-resolution third-party method [48] at 64.8 (and FCN-32s and the two FCN-8s variants are also below [9] at 63.1 and [81] at 62.5). Even inside the third-party block, the shrinking factor goes together with a different method, a different architecture and different training data (for example [48] in Appendix Table 11 uses train, validation and coarse data at sub=2, while [37] uses train only at full resolution), so the ranking does not isolate shrinking as the cause. The authors' own full-versus-half FCN-8s pair (65.3 to 61.9) and the ground-truth subsampling controls in Table 3 do support the direction of the effect, but the cross-method ranking is not the clean, strictly consistent evidence claimed.

**Evidence Anchors:**
- **Location:** Section 3.4, conclusion (1) (`text`)
> From studying these results, we draw several conclusions: (1) The amount of downscaling applied during training and testing has a strong and consistent negative influence on performance (c.f. FCN-8s vs. FCN-8s at half resolution, as well as the 2nd half of the table). The ranking
- **Location:** Section 3.4, conclusion (1) (`text`)
> according to IoUclass is strictly consistent with the degree
- **Location:** Table 4, FCN-32s row (`table`)
> | FCN-32s | ✓ ✓ |  |  | 61.3 | 38.2 | 82.2 | 65.4 |
- **Location:** Table 4, row for reference [48] (`table`)
> | [48] | ✓ ✓ ✓ 2 |  |  | 64.8 | 34.9 | 81.3 | 58.7 |
- **Location:** Appendix Table 11, row for reference [48] (`table`)
> | [48] | ✓ | ✓ | ✓ | 2 | 97.4 78.3 | 88.1 | 47.5 | 44.2 | 29.5 | 44.4 | 55.4 | 89.4 | 67.3 | 92.8 | 71.0 | 49.3 | 91.4 | 55.9 | 66.6 | 56.7 | 48.1 | 58.1 | 64.8 |
- **Location:** Appendix Table 11, row for reference [37] (`table`)
> | [37] | ✓ |  |  |  | 97.3 78.5 | 88.4 | 44.5 | 48.3 | 34.1 | 55.5 | 61.7 | 90.1 | 69.5 | 92.2 | 72.5 | 52.3 | 91.0 | 54.6 | 61.6 | 51.6 | 55.0 | 63.1 | 66.4 |

**Math / Logic Trace:**

From Table 4 and Appendix Table 11: the controlled FCN-8s pair falls from 65.3 at full resolution to 61.9 at sub=2 (-3.4 points), which supports a harmful effect for that one model. Across the whole of Table 4, however, full-resolution rows FCN-16s (64.3), FCN-32s (61.3), FCN-8s row 5 (58.3) and FCN-8s row 6 (58.0) all lie below the best sub=2 row [48] (64.8), and FCN-32s and the two FCN-8s variants also lie below [9] (63.1) and [81] (62.5), so the whole-table ranking is not strictly ordered by shrinking factor. Inside the third-party block the group ranges are ordered (full: 66.4-67.1; sub=2: 62.5-64.8; sub=3: 59.1; sub=4: 56.1-57.0), but each group is a different method with different training data and architecture, as the train/validation/coarse indicators in Tables 4 and 11 show. A strict group ordering under those conditions does not identify shrinking as the cause.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.4 conclusion (1) says the amount of downscaling has a strong and consistent negative influence and that the IoUclass ranking is strictly consistent with the degree of downscaling. That strict ordering does hold inside the third-party block of Table 4, but it does not hold across the whole table: full-resolution FCN-16s scores 64.3, FCN-32s scores 61.3 and the two full-resolution FCN-8s training-data variants score 58.3 and 58.0, all below the best half-resolution third-party method [48] at 64.8 (and FCN-32s and the two FCN-8s variants are also below [9] at 63.1 and [81] at 62.5). Even inside the third-party block, the shrinking factor goes together with a different method, a different architecture and different training data (for example [48] in Appendix Table 11 uses train, validation and coarse data at sub=2, while [37] uses train only at full resolution), so the ranking does not isolate shrinking as the cause. The authors' own full-versus-half FCN-8s pair (65.3 to 61.9) and the ground-truth subsampling controls in Table 3 do support the direction of the effect, but the cross-method ranking is not the clean, strictly consistent evidence claimed.
  - **Anchor (Section 3.4, conclusion (1), `text`):**
    > From studying these results, we draw several conclusions: (1) The amount of downscaling applied during training and testing has a strong and consistent negative influence on performance (c.f. FCN-8s vs. FCN-8s at half resolution, as well as the 2nd half of the table). The ranking
  - **Anchor (Section 3.4, conclusion (1), `text`):**
    > according to IoUclass is strictly consistent with the degree
  - **Anchor (Table 4, FCN-32s row, `table`):**
    > | FCN-32s | ✓ ✓ |  |  | 61.3 | 38.2 | 82.2 | 65.4 |
  - **Anchor (Table 4, row for reference [48], `table`):**
    > | [48] | ✓ ✓ ✓ 2 |  |  | 64.8 | 34.9 | 81.3 | 58.7 |
  - **Anchor (Appendix Table 11, row for reference [48], `table`):**
    > | [48] | ✓ | ✓ | ✓ | 2 | 97.4 78.3 | 88.1 | 47.5 | 44.2 | 29.5 | 44.4 | 55.4 | 89.4 | 67.3 | 92.8 | 71.0 | 49.3 | 91.4 | 55.9 | 66.6 | 56.7 | 48.1 | 58.1 | 64.8 |
  - **Anchor (Appendix Table 11, row for reference [37], `table`):**
    > | [37] | ✓ |  |  |  | 97.3 78.5 | 88.4 | 44.5 | 48.3 | 34.1 | 55.5 | 61.7 | 90.1 | 69.5 | 92.2 | 72.5 | 52.3 | 91.0 | 54.6 | 61.6 | 51.6 | 55.0 | 63.1 | 66.4 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 4 and Appendix Table 11: the strict IoUclass ordering by downscaling factor holds only inside the third-party block (full 66.4-67.1; sub=2 62.5-64.8; sub=3 59.1; sub=4 56.1-57.0), not across the whole table, where full-resolution FCN-16s (64.3), FCN-32s (61.3) and the two full-resolution FCN-8s variants (58.3, 58.0) all fall below the sub=2 method [48] at 64.8. The parenthetical citing the second half of the table does not qualify the following unqualified sentence that the ranking is strictly consistent with the degree of downscaling. Even scoped to the second half, shrinking covaries with a different method, architecture and training data (e.g. [48] uses train, validation and coarse data at sub=2 in Appendix Table 11 while [37] uses train only at full resolution), so the ranking does not isolate shrinking as the cause. The authors' own FCN-8s full-to-half pair (65.3 to 61.9) supports the direction for that one model, but it does not rescue the strict cross-method ranking claim. Checked Section 3.4, Table 4 and Appendix D.1/Tables 11-12; no footnote or appendix text separates these confounds.
  - **Anchor (Section 3.4, conclusion (1), `text`):**
    > From studying these results, we draw several conclusions: (1) The amount of downscaling applied during training and testing has a strong and consistent negative influence on performance (c.f. FCN-8s vs. FCN-8s at half resolution, as well as the 2nd half of the table). The ranking
  - **Anchor (Section 3.4, conclusion (1), `text`):**
    > according to IoUclass is strictly consistent with the degree
  - **Anchor (Table 4, FCN-32s row, `table`):**
    > | FCN-32s | ✓ ✓ |  |  | 61.3 | 38.2 | 82.2 | 65.4 |
  - **Anchor (Table 4, row for reference [48], `table`):**
    > | [48] | ✓ ✓ ✓ 2 |  |  | 64.8 | 34.9 | 81.3 | 58.7 |
  - **Anchor (Appendix Table 11, row for reference [48], `table`):**
    > | [48] | ✓ | ✓ | ✓ | 2 | 97.4 78.3 | 88.1 | 47.5 | 44.2 | 29.5 | 44.4 | 55.4 | 89.4 | 67.3 | 92.8 | 71.0 | 49.3 | 91.4 | 55.9 | 66.6 | 56.7 | 48.1 | 58.1 | 64.8 |
  - **Anchor (Appendix Table 11, row for reference [37], `table`):**
    > | [37] | ✓ |  |  |  | 97.3 78.5 | 88.4 | 44.5 | 48.3 | 34.1 | 55.5 | 61.7 | 90.1 | 69.5 | 92.2 | 72.5 | 52.3 | 91.0 | 54.6 | 61.6 | 51.6 | 55.0 | 63.1 | 66.4 |

### [HIGH] CRF oversmoothing claim is not separated from image shrinking (`tkt_c969c6e17b0b`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.4 conclusion (2) says the listed CRF methods tend to oversmooth small objects and hence show a larger drop from IoU to iIoU than [4] or FCN-8s, with [37] as the only exception. The drop pattern itself is printed correctly, but the attribution to the CRF component is not isolated: [9], [48] and [81] run at sub=2 and [40] at sub=3 in Appendix Tables 11 and 12, whereas the FCN-8s comparator is full resolution and the [37] exception is also full resolution. The paper's own FCN-8s model, which has no CRF step in this comparison, shows its IoU-to-iIoU drop rising from 23.6 points at full resolution to 28.3 points at half resolution - an increase of 4.7 points from shrinking alone, comparable to the gap between full-resolution FCN-8s and the CRF-list methods. With no same-model comparison at the same resolution with and without the CRF step, the larger drop cannot be credited specifically to CRF oversmoothing.

**Evidence Anchors:**
- **Location:** Section 3.4, conclusion (2) (`text`)
> that leverage a CRF for regularization [9, 40, 48, 81] tend
- **Location:** Section 3.4, conclusion (2) (`text`)
> to over smooth small objects, c.f. Fig. 5, hence show a
- **Location:** Section 3.4, conclusion (2) (`text`)
> larger drop from IoU to iIoU than [4] or FCN-8s [41]. [37]
- **Location:** Table 4, full-resolution FCN-8s row (`table`)
> | FCN-8s | ✓ ✓ |  |  | 65.3 | 41.7 | 85.7 | 70.1 |
- **Location:** Table 4, half-resolution FCN-8s row (`table`)
> | FCN-8s | ✓ ✓ |  | 2 | 61.9 | 33.6 | 81.6 | 60.9 |
- **Location:** Appendix Table 11, row for reference [40] (`table`)
> | [40] | ✓ | ✓ | ✓ | 3 | 96.3 71.7 | 86.7 | 43.7 | 31.7 | 29.2 | 35.8 | 47.4 | 88.4 | 63.1 | 93.9 | 64.7 | 38.7 | 88.8 | 48.0 | 56.4 | 49.4 | 38.3 | 50.0 | 59.1 |

**Math / Logic Trace:**

Drops (IoUclass minus iIoUclass) from Table 4: FCN-8s full 65.3-41.7=23.6; FCN-8s half 61.9-33.6=28.3 (increase 4.7 with no CRF change); CRF-list methods [40] 31.0 at sub=3, [81] 28.1, [9] 28.6 and [48] 29.9 at sub=2; [37] exception 19.7 at full resolution; [4] 21.9 and 25.0 at sub=4. Because shrinking alone reproduces a drop increase of the same size in the authors' own controlled pair, and because every CRF-list method except the full-resolution exception is shrunk while the FCN comparator is not, the comparison does not separate a CRF effect from a shrinking effect.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.4 conclusion (2) says the listed CRF methods tend to oversmooth small objects and hence show a larger drop from IoU to iIoU than [4] or FCN-8s, with [37] as the only exception. The drop pattern itself is printed correctly, but the attribution to the CRF component is not isolated: [9], [48] and [81] run at sub=2 and [40] at sub=3 in Appendix Tables 11 and 12, whereas the FCN-8s comparator is full resolution and the [37] exception is also full resolution. The paper's own FCN-8s model, which has no CRF step in this comparison, shows its IoU-to-iIoU drop rising from 23.6 points at full resolution to 28.3 points at half resolution - an increase of 4.7 points from shrinking alone, comparable to the gap between full-resolution FCN-8s and the CRF-list methods. With no same-model comparison at the same resolution with and without the CRF step, the larger drop cannot be credited specifically to CRF oversmoothing.
  - **Anchor (Section 3.4, conclusion (2), `text`):**
    > that leverage a CRF for regularization [9, 40, 48, 81] tend
  - **Anchor (Section 3.4, conclusion (2), `text`):**
    > to over smooth small objects, c.f. Fig. 5, hence show a
  - **Anchor (Section 3.4, conclusion (2), `text`):**
    > larger drop from IoU to iIoU than [4] or FCN-8s [41]. [37]
  - **Anchor (Table 4, full-resolution FCN-8s row, `table`):**
    > | FCN-8s | ✓ ✓ |  |  | 65.3 | 41.7 | 85.7 | 70.1 |
  - **Anchor (Table 4, half-resolution FCN-8s row, `table`):**
    > | FCN-8s | ✓ ✓ |  | 2 | 61.9 | 33.6 | 81.6 | 60.9 |
  - **Anchor (Appendix Table 11, row for reference [40], `table`):**
    > | [40] | ✓ | ✓ | ✓ | 3 | 96.3 71.7 | 86.7 | 43.7 | 31.7 | 29.2 | 35.8 | 47.4 | 88.4 | 63.1 | 93.9 | 64.7 | 38.7 | 88.8 | 48.0 | 56.4 | 49.4 | 38.3 | 50.0 | 59.1 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** The printed drop pattern is correct, but the attribution to CRF oversmoothing is not isolated. From Table 4, the authors' FCN-8s model with no CRF step in this comparison rises from a 23.6-point IoU-to-iIoU drop at full resolution (65.3-41.7) to 28.3 points at half resolution (61.9-33.6), an increase of 4.7 points from shrinking alone, comparable to the excess drop of the CRF-list methods ([81] 28.1, [9] 28.6, [48] 29.9 at sub=2; [40] 31.0 at sub=3 in Appendix Tables 11-12). Every CRF-list method is downscaled while the FCN-8s comparator and the [37] full-resolution exception are not, and the paper and Appendix D.1 contain no same-model, same-resolution with-versus-without-CRF comparison; Figure 5 is a qualitative example involving different methods and cannot isolate the CRF component. The larger drop therefore cannot be credited specifically to CRF oversmoothing as stated.
  - **Anchor (Section 3.4, conclusion (2), `text`):**
    > that leverage a CRF for regularization [9, 40, 48, 81] tend
  - **Anchor (Section 3.4, conclusion (2), `text`):**
    > to over smooth small objects, c.f. Fig. 5, hence show a
  - **Anchor (Section 3.4, conclusion (2), `text`):**
    > larger drop from IoU to iIoU than [4] or FCN-8s [41]. [37]
  - **Anchor (Table 4, full-resolution FCN-8s row, `table`):**
    > | FCN-8s | ✓ ✓ |  |  | 65.3 | 41.7 | 85.7 | 70.1 |
  - **Anchor (Table 4, half-resolution FCN-8s row, `table`):**
    > | FCN-8s | ✓ ✓ |  | 2 | 61.9 | 33.6 | 81.6 | 60.9 |
  - **Anchor (Appendix Table 11, row for reference [40], `table`):**
    > | [40] | ✓ | ✓ | ✓ | 3 | 96.3 71.7 | 86.7 | 43.7 | 31.7 | 29.2 | 35.8 | 47.4 | 88.4 | 63.1 | 93.9 | 64.7 | 38.7 | 88.8 | 48.0 | 56.4 | 49.4 | 38.3 | 50.0 | 59.1 |

### [LOW] Category-score inference does not follow from the printed scores (`tkt_c0b700d0658f`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.4 conclusion (3) says Dilated10 and FCN-8s perform particularly well on IoUcategory, indicating that they produce comparatively many confusions between classes within the same category. The first half is correct as an absolute ranking (86.5 and 85.7 are the top two category scores in Table 4), but a high absolute category score mainly shows overall good performance. Confusions that stay inside a category are instead reflected in the gap between the category score and the class score. Those gaps are 19.4 points for Dilated10 and 20.4 points for full-resolution FCN-8s, which sit in the middle of Table 4: the FCN-8s row 5 gap is 25.1, [4] extended is 23.7 and [4] basic is 22.1, while [37] and [48] are lower at 16.4 and 16.5. So by the gap measure the two named methods do not produce comparatively many within-category confusions, and the qualitative bus example in Figure 5 cannot establish a comparative claim.

**Evidence Anchors:**
- **Location:** Section 3.4, conclusion (3) (`text`)
> (3) When considering IoUcategory, Dilated10 [79] and FCN-
- **Location:** Section 3.4, conclusion (3) (`text`)
> 8s [41] perform particularly well, indicating that these approaches produce comparatively many confusions between
- **Location:** Table 4, Dilated10 row (`table`)
> | [79] | ✓ |  |  | 67.1 | 42.0 | 86.5 | 71.1 |
- **Location:** Table 4, full-resolution FCN-8s row (`table`)
> | FCN-8s | ✓ ✓ |  |  | 65.3 | 41.7 | 85.7 | 70.1 |
- **Location:** Table 4, FCN-8s row with IoUcategory 83.4 (`table`)
> | FCN-8s | ✓ |  |  | 58.3 | 37.4 | 83.4 | 67.2 |

**Math / Logic Trace:**

Compute gap = IoUcategory - IoUclass from Table 4 for every row. Sorted gaps (points): FCN-8s row5 25.1, [4] extended 23.7, [4] basic 22.1, FCN-32s 20.9, FCN-8s full 20.4, [40] 20.4, FCN-8s row6 20.2, FCN-16s 20.2, [81] 20.2, FCN-8s half 19.7, Dilated10 19.4, [9] 18.1, [48] 16.5, [37] 16.4. Dilated10 (19.4) and FCN-8s full (20.4) are therefore not the largest-gap methods. Absolute category rank (1st and 2nd) does not imply a comparatively large within-category confusion gap, so the stated indication does not follow.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.4 conclusion (3) says Dilated10 and FCN-8s perform particularly well on IoUcategory, indicating that they produce comparatively many confusions between classes within the same category. The first half is correct as an absolute ranking (86.5 and 85.7 are the top two category scores in Table 4), but a high absolute category score mainly shows overall good performance. Confusions that stay inside a category are instead reflected in the gap between the category score and the class score. Those gaps are 19.4 points for Dilated10 and 20.4 points for full-resolution FCN-8s, which sit in the middle of Table 4: the FCN-8s row 5 gap is 25.1, [4] extended is 23.7 and [4] basic is 22.1, while [37] and [48] are lower at 16.4 and 16.5. So by the gap measure the two named methods do not produce comparatively many within-category confusions, and the qualitative bus example in Figure 5 cannot establish a comparative claim.
  - **Anchor (Section 3.4, conclusion (3), `text`):**
    > (3) When considering IoUcategory, Dilated10 [79] and FCN-
  - **Anchor (Section 3.4, conclusion (3), `text`):**
    > 8s [41] perform particularly well, indicating that these approaches produce comparatively many confusions between
  - **Anchor (Table 4, Dilated10 row, `table`):**
    > | [79] | ✓ |  |  | 67.1 | 42.0 | 86.5 | 71.1 |
  - **Anchor (Table 4, full-resolution FCN-8s row, `table`):**
    > | FCN-8s | ✓ ✓ |  |  | 65.3 | 41.7 | 85.7 | 70.1 |
  - **Anchor (Table 4, FCN-8s row with IoUcategory 83.4, `table`):**
    > | FCN-8s | ✓ |  |  | 58.3 | 37.4 | 83.4 | 67.2 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified from Table 4: Dilated10 (86.5) and full-resolution FCN-8s (85.7) do have the top two absolute IoUcategory scores, but a high absolute category score mainly reflects overall good performance, since both also have top IoUclass scores. Within-category confusions are instead reflected in the IoUcategory-IoUclass gap, which is 19.4 points for Dilated10 and 20.4 points for FCN-8s, placing both in the middle of Table 4 (FCN-8s row 5 gap 25.1; [4] extended 23.7; [4] basic 22.1; [37] 16.4; [48] 16.5). No confusion matrix in the paper or appendix supports a comparative frequency claim, and the single qualitative bus example in Figure 5 cannot establish that these two approaches produce comparatively many within-category confusions. The stated indication therefore does not follow from the printed scores. This is a minor interpretive flaw.
  - **Anchor (Section 3.4, conclusion (3), `text`):**
    > (3) When considering IoUcategory, Dilated10 [79] and FCN-
  - **Anchor (Section 3.4, conclusion (3), `text`):**
    > 8s [41] perform particularly well, indicating that these approaches produce comparatively many confusions between
  - **Anchor (Table 4, Dilated10 row, `table`):**
    > | [79] | ✓ |  |  | 67.1 | 42.0 | 86.5 | 71.1 |
  - **Anchor (Table 4, full-resolution FCN-8s row, `table`):**
    > | FCN-8s | ✓ ✓ |  |  | 65.3 | 41.7 | 85.7 | 70.1 |
  - **Anchor (Table 4, FCN-8s row with IoUcategory 83.4, `table`):**
    > | FCN-8s | ✓ |  |  | 58.3 | 37.4 | 83.4 | 67.2 |


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (1)

### [HIGH] Cross-dataset averages are not shown to be counted the same way (`tkt_bd049251843d`)

- **Verdict:** `CHALLENGED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.5 and Table 5 compare the Cityscapes-trained half-resolution FCN-8s with the best reported results from [4] and [73] on CamVid and two KITTI subsets, and say the evaluation of the respective dataset was followed. The paper does not report how its 19 evaluation classes were mapped onto each target dataset or which classes were averaged, even though Table 7 lists 32 classes for CamVid and 8 dense classes for KITTI. That mapping decides the denominator of an average-recall score, so a reader cannot check from the paper that the authors' numbers and the cited best results were computed the same way. The printed differences are also not uniformly favourable: CamVid is +9.7 points and KITTI [58] is +9.3 points, but KITTI [64] is 81.2 against a best reported 82.2 (-1.0 point), with no uncertainty reported for any of the three. The broad statement that the model is on a par with or outperforms the specialised methods, and the Conclusion wording that the state of the art is easily reached, therefore go beyond what is documented for all three comparisons.

**Evidence Anchors:**
- **Location:** Section 3.5, Cross-dataset evaluation (`text`)
> KITTI [58, 64]. We use the half-resolution model (c.f. 4th
- **Location:** Section 3.5, Cross-dataset evaluation (`text`)
> we follow the evaluation of the respective dataset to be able
- **Location:** Section 3.5, Cross-dataset evaluation (`text`)
> enables us to train models that are on a par with or even
- **Location:** Section 2.2, Classes and annotations (`text`)
> are excluded from our benchmark, leaving 19 classes for
- **Location:** Table 5, KITTI [64] row (`table`)
> | KITTI [64] | 82.2 [73] | 81.2 |
- **Location:** Table 7, CamVid row (`table`)
> | [7] | D | ✓ | ✓ | × | Car | Urban | 701 | 32 |
- **Location:** Table 7, KITTI row (`table`)
> | [19] | B, Da | ✓ | ✓ | Laser, Stereo | Car | Suburban | 15 k (B), 700 (D) | 3 (B), 8 (D) |

**Math / Logic Trace:**

Table 5 differences (authors minus best reported): CamVid 72.6-62.9=+9.7 points; KITTI [58] 70.9-61.6=+9.3 points; KITTI [64] 81.2-82.2=-1.0 points. Section 3.5 gives no class mapping and no list of averaged classes, while the paper itself prints different class counts that a mapping must reconcile: 19 Cityscapes evaluation classes (Section 2.2), 32 CamVid classes and 8 dense KITTI classes (Table 7). Without that mapping, and without any uncertainty for a -1.0 point gap described as on a par, like-for-like comparability of all three average-recall numbers cannot be verified from the paper.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.5 and Table 5 compare the Cityscapes-trained half-resolution FCN-8s with the best reported results from [4] and [73] on CamVid and two KITTI subsets, and say the evaluation of the respective dataset was followed. The paper does not report how its 19 evaluation classes were mapped onto each target dataset or which classes were averaged, even though Table 7 lists 32 classes for CamVid and 8 dense classes for KITTI. That mapping decides the denominator of an average-recall score, so a reader cannot check from the paper that the authors' numbers and the cited best results were computed the same way. The printed differences are also not uniformly favourable: CamVid is +9.7 points and KITTI [58] is +9.3 points, but KITTI [64] is 81.2 against a best reported 82.2 (-1.0 point), with no uncertainty reported for any of the three. The broad statement that the model is on a par with or outperforms the specialised methods, and the Conclusion wording that the state of the art is easily reached, therefore go beyond what is documented for all three comparisons.
  - **Anchor (Section 3.5, Cross-dataset evaluation, `text`):**
    > KITTI [58, 64]. We use the half-resolution model (c.f. 4th
  - **Anchor (Section 3.5, Cross-dataset evaluation, `text`):**
    > we follow the evaluation of the respective dataset to be able
  - **Anchor (Section 3.5, Cross-dataset evaluation, `text`):**
    > enables us to train models that are on a par with or even
  - **Anchor (Section 2.2, Classes and annotations, `text`):**
    > are excluded from our benchmark, leaving 19 classes for
  - **Anchor (Table 5, KITTI [64] row, `table`):**
    > | KITTI [64] | 82.2 [73] | 81.2 |
  - **Anchor (Table 7, CamVid row, `table`):**
    > | [7] | D | ✓ | ✓ | × | Car | Urban | 701 | 32 |
  - **Anchor (Table 7, KITTI row, `table`):**
    > | [19] | B, Da | ✓ | ✓ | Laser, Stereo | Car | Suburban | 15 k (B), 700 (D) | 3 (B), 8 (D) |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** This ticket overstates a documentation brevity as a comparability failure. Section 3.5 explicitly states the protocol the ticket demands: the authors followed the evaluation of the respective dataset in order to compare to the previously reported results [4, 73], with no target-dataset training or fine-tuning. Table 5 transparently prints the KITTI [64] row (81.2 versus best reported 82.2), and the text claims only that the model is on a par with or even outperforming specialised methods, wording that accommodates a 1.0-point deficit described as parity rather than a claim of outperforming on all three rows. The ticket also treats the Table 7 dataset-level label counts (32 for CamVid, 8 dense for KITTI) as if the authors presented them as the evaluation denominators, which they do not; those counts are entries in a related-datasets comparison table, while the evaluation protocol is expressly deferred to each respective dataset. The absence of a reproduced class-mapping table is a reproducibility detail, but given the explicit follow-the-respective-evaluation statement and citations, it does not show that the three average-recall numbers were computed differently or that the on-a-par wording is unsupported. Checked Section 3.5, Table 5, Table 7 and the Conclusion; no text contradicts this reading.
  - **Anchor (Section 3.5, Cross-dataset evaluation, `text`):**
    > we follow the evaluation of the respective dataset to be able
  - **Anchor (Section 3.5, Cross-dataset evaluation, `text`):**
    > enables us to train models that are on a par with or even
  - **Anchor (Table 5, KITTI [64] row, `table`):**
    > | KITTI [64] | 82.2 [73] | 81.2 |
  - **Anchor (Table 7, CamVid row, `table`):**
    > | [7] | D | ✓ | ✓ | × | Car | Urban | 701 | 32 |


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
