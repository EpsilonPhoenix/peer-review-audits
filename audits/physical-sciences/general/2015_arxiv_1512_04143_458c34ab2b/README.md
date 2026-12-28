# Audit Report: Inside-Outside Net: Detecting Objects in Context with Skip Pooling and Recurrent Neural Networks

## Executive Summary

- **Paper ID:** `arxiv_1512_04143_458c34ab2b`
- **Status:** `completed`
- **Authors:** Sean Bell, C. Lawrence Zitnick, Kavita Bala, Ross Girshick
- **Year:** 2015
- **Venue:** IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings - IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/cvpr.2016.314`
- **arXiv ID:** `1512.04143`
- **Paper Type:** `methodological`
- **Identification Strategy:** Controlled empirical ablation and benchmark evaluation on PASCAL VOC 2007, PASCAL VOC 2012, and MS COCO 2015 object detection datasets, using fixed random seeds and a re-run Fast R-CNN VGG16 baseline trained with matched hyperparameters and training schedules.
- **Generated At:** 2026-12-28 21:47:43 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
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

- **`C1`** [Section Results > PASCAL VOC 2007; Table 1 (table_1)] (Tables: table_1): ION achieves 76.5% mAP on PASCAL VOC 2007 test (trained on 07+12+S), rising to 78.5% with two-stage bounding box regression and weighted voting (W), and to 79.2% after removing all dropout layers (D), surpassing MR-CNN (78.2%) while running in 0.8s/image without W and 1.15s/image with W.
  > Applying our method described above, we obtain a mAP of 76.5%. We then make some simple modifications, as described below, to achieve a higher score of 79.2%.
- **`C2`** [Abstract; Section Results > PASCAL VOC 2012]: ION improves state-of-the-art on PASCAL VOC 2012 object detection from 73.9% to 76.4% mAP on the public evaluation server.
  > ION improves state-of-the-art on PASCAL VOC 2012 object detection from 73.9% to 76.4% mAP.
- **`C3`** [Abstract; Section Results > MS COCO; Appendix: 2015 MS COCO Competition; Table 9 (table_9)] (Tables: table_9): On MS COCO 2015 test-dev (IoU 0.5:0.95), ION improves over the published Fast R-CNN baseline (19.7%) and re-trained baseline (20.5%) to 24.9% with selective search, 31.0%/31.2% (test-challenge/test-dev) in the 2015 MS COCO Detection Challenge submission, and 33.1% post-competition with MCG+RPN proposals, conv7, box refinement, flipping, and longer training on trainval35k.
  > On the new and more challenging MS COCO dataset, we improve state-of-art-the from 19.7% to \newtext{33.1% mAP}. \newtext{In the 2015 MS COCO Detection Challenge, our ION model won the Best Student Entry and finished $3^rd$ place overall.}
- **`C4`** [Section Results > Improvement for small objects]: On MS COCO small objects (area <= 32^2 px), average precision improves from 4.1% to 7.0% and average recall improves from 7.3% to 10.7% relative to the baseline.
  > For COCO, if we look at small\footnote{``Small'' means area $\le 32^2$ px; about 40% of COCO is ``small.''} objects, average precision and average recall improve from 4.1% to \newtext{7.0%} and from 7.3% to \newtext{10.7%} respectively.
- **`C5`** [Section Design evaluation; Tables 2, 3, 4, 5, 6, 7, 8] (Tables: table_2, table_3, table_4, table_5, table_6, table_7, table_8): Naive multi-layer ROI pooling with 1x1 convolution degrades VOC 2007 test mAP from 70.8% (C5 only) to 59.3% (C2-C5), whereas L2 normalization + scaling (init 1000) + 1x1 conv improves it to 74.6%. Adding a 2x stacked 4-dir IRNN outperforms stacked 3x3/5x5 convolutions and global average pooling, and semantic segmentation regularization adds ~+1 mAP.
  > In VGG16, the convolutional features at different layers can have very different amplitudes, so that naively combining them leads to unstable learning.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Receptive-field prose misstates context added by two stacked 5x5 convolutions as 6 cells instead of 4 per side (8 total per axis) (`tkt_eda909ae72e1`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Section 'How should we incorporate context?', the text states that 'stacked 3x3 convolutions add two cells worth of context, and stacked 5x5 convolutions add 6 cells.' However, two stacked stride-1 5x5 convolutions have an effective receptive field of 9x9 (radius 4 cells per side, or 8 total extra cells per axis), not 6. The accompanying figure caption in the same section correctly states a 5x5 window for two stacked 3x3 convolutions and a 9x9 window for 5x5 convolutions. This is a localized prose error and does not affect any reported experiments or conclusions.

**Evidence Anchors:**
- **Location:** Section Design evaluation > How should we incorporate context? (`text`, file `parsed/paper.md`)
> As shown in
> Figure \ref{fig:global}, stacked 3x3 convolutions add two cells worth of
> context, and stacked 5x5 convolutions add 6 cells.
- **Location:** Figure caption (fig:global), Section Design evaluation > How should we incorporate context? (`text`, file `parsed/paper.md`)
> (a) If we add two stacked 3x3 convolutions on top of conv5, then a cell in
> the input influences a 5x5 window in the output. (b) Similarly, for a 5x5
> convolution, one cell influences a 9x9 window in the output.

**Math / Logic Trace:**

For L stacked stride-1 convolutions with kernel size k x k, the effective receptive field side length is RF = 1 + L*(k - 1), adding (RF - 1)/2 cells of context on each side (RF - 1 total extra cells per axis). For L = 2, k = 3: RF = 1 + 2*2 = 5 (2 cells per side, 4 total per axis). For L = 2, k = 5: RF = 1 + 2*4 = 9 (4 cells per side, 8 total per axis). Neither convention equals 6 cells (which would correspond to L = 3 stacked 5x5 convolutions, RF = 13, radius 6).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 -c "def rf(L,k): return 1+L*(k-1); print(f'2x 3x3: RF={rf(2,3)}x{rf(2,3)}, per_side={(rf(2,3)-1)//2}, total={rf(2,3)-1}'); print(f'2x 5x5: RF={rf(2,5)}x{rf(2,5)}, per_side={(rf(2,5)-1)//2}, total={rf(2,5)-1}')"
```
- **Observed Summary:** 2x 3x3 gives RF 5x5 (2 per side, 4 total); 2x 5x5 gives RF 9x9 (4 per side, 8 total), contradicting the text claim of 6 cells.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 'How should we incorporate context?', the text states that 'stacked 3x3 convolutions add two cells worth of context, and stacked 5x5 convolutions add 6 cells.' However, two stacked stride-1 5x5 convolutions have an effective receptive field of 9x9 (radius 4 cells per side, or 8 total extra cells per axis), not 6. The accompanying figure caption in the same section correctly states a 5x5 window for two stacked 3x3 convolutions and a 9x9 window for 5x5 convolutions. This is a localized prose error and does not affect any reported experiments or conclusions.
  - **Anchor (Section Design evaluation > How should we incorporate context?, `text`, `parsed/paper.md`):**
    > As shown in
    > Figure \ref{fig:global}, stacked 3x3 convolutions add two cells worth of
    > context, and stacked 5x5 convolutions add 6 cells.
  - **Anchor (Figure caption (fig:global), Section Design evaluation > How should we incorporate context?, `text`, `parsed/paper.md`):**
    > (a) If we add two stacked 3x3 convolutions on top of conv5, then a cell in
    > the input influences a 5x5 window in the output. (b) Similarly, for a 5x5
    > convolution, one cell influences a 9x9 window in the output.
  - **Verification Command (`analysis`):** `python3 -c "def rf(L,k): return 1+L*(k-1); print(f'2x 3x3: RF={rf(2,3)}x{rf(2,3)}, per_side={(rf(2,3)-1)//2}, total={rf(2,3)-1}'); print(f'2x 5x5: RF={rf(2,5)}x{rf(2,5)}, per_side={(rf(2,5)-1)//2}, total={rf(2,5)-1}')"` (exit `0` — 2x 3x3 gives RF 5x5 (2 per side, 4 total); 2x 5x5 gives RF 9x9 (4 per side, 8 total), contradicting the text claim of 6 cells.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against both the main text and the accompanying Figure fig:global caption. For two stacked stride-1 k x k convolutions, the effective receptive field side length is 1 + 2*(k-1), adding k-1 cells per side (2*(k-1) total per axis). For k=3 this is 5x5 (2 cells per side), and for k=5 this is 9x9 (4 cells per side, 8 total per axis), not 6 cells. The figure caption correctly states 5x5 and 9x9 windows. No footnote or appendix explanation alters this arithmetic. Correctly classified as a minor localized prose error with no impact on any empirical results.
  - **Anchor (Section Design evaluation > How should we incorporate context?, `text`, `parsed/paper.md`):**
    > As shown in
    > Figure \ref{fig:global}, stacked 3x3 convolutions add two cells worth of
    > context, and stacked 5x5 convolutions add 6 cells.
  - **Verification Command (`analysis`):** `python3 -c "print(1+2*(3-1), (1+2*(3-1)-1)//2, 1+2*(5-1), (1+2*(5-1)-1)//2)"` (exit `0` — Outputs '5 2 9 4', confirming 2x 5x5 adds 4 cells per side (8 total per axis), not 6.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
