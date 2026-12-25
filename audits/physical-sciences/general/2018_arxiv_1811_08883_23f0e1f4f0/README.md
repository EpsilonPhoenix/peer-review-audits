# Audit Report: Rethinking ImageNet Pre-training

## Executive Summary

- **Paper ID:** `arxiv_1811_08883_23f0e1f4f0`
- **Status:** `completed`
- **Authors:** Kaiming He, Ross Girshick, Piotr Dollár
- **Year:** 2018
- **Venue:** IEEE/CVF International Conference on Computer Vision (ICCV)
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/iccv.2019.00502`
- **arXiv ID:** `1811.08883`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Controlled ablation experiments comparing models trained from random initialization versus ImageNet-pre-trained fine-tuning on COCO (and PASCAL VOC) object detection, instance segmentation, and keypoint detection, holding architectures and hyperparameters fixed while varying training schedules and data size.
- **Generated At:** 2026-12-24 01:01:45 UTC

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

- **`C1`** [Section 4.1 (Training from scratch to match accuracy); Table 1; Table 2; Figures 1-3] (Tables: table_1, table_2): Mask R-CNN models trained from random initialization on COCO can match or slightly exceed the box and mask AP of their ImageNet-pre-trained counterparts when trained with longer schedules (e.g., 5x-6x), under the same baseline architectures and hyperparameters.
  > The model trained from random initialization needs more iterations to converge, but converges to a solution that is no worse than the fine-tuning counterpart.
- **`C2`** [Section 4.1; Section 5 (Discussions); Figures 1-3] (Tables: table_1, table_2): ImageNet pre-training primarily speeds up early convergence on COCO but does not provide better final detection accuracy or automatic regularization compared to training from scratch.
  > ImageNet pre-training speeds up convergence early in training, but does not necessarily provide regularization or improve final target task accuracy.
- **`C3`** [Section 4.2 (Training from scratch with less data); Figure 7]: With substantially less COCO training data (35k or 10k images), models trained from scratch can still match the accuracy of ImageNet-pre-trained models when hyperparameters are tuned for the pre-training baseline and applied to both.
  > Our second discovery, which is even more surprising, is that with substantially less data (\eg, $\app$1/10 of COCO), models trained from scratch are no worse than their counterparts that are pre-trained.
- **`C4`** [Section 4.1 (Large models trained from scratch); Table 3; Abstract] (Tables: table_3): A large Mask R-CNN model (ResNeXt-152 8x32d, with FPN/GN, cascade, and test-time augmentation) trained from scratch on COCO without any external data achieves 50.9 bbox AP on val2017 and 51.3 bbox AP on test-challenge.
  > To push the envelope we demonstrate {50.9} AP on COCO object detection without using any external data---a result on par with the top COCO 2017 competition results that used ImageNet pre-training.
- **`C5`** [Section 4.1 (Keypoint detection); Figure 6]: For localization-sensitive tasks such as COCO keypoint detection, ImageNet pre-training provides little benefit and training from random initialization catches up quickly without extended schedules.
  > ImageNet pre-training has little benefit, and training from random initialization can quickly catch up without increasing training iterations.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Inconsistent reported AP for the 1k-image from-scratch result (`tkt_d2148b507f8e`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `iceman-contributor`

**Summary:** In the 1k-image COCO experiment (Section 4.2), the same from-scratch model is reported as 3.5 box AP in the body text but 3.4 box AP in the Figure 8 caption, while the ImageNet-pre-trained baseline is reported as 9.9 AP in both places. This is a small numerical inconsistency in the reported result; it does not change the paper's conclusion that training from scratch fails to catch up in this extreme low-data regime.

**Evidence Anchors:**
- **Location:** Section 4.2, paragraph "Breakdown regime: 1k COCO training images" (`text`, file `parsed/paper.md`)
> However, in this case, the training loss does not translate into a good validation AP: the model with ImageNet pre-training has 9.9 AP \vs the from scratch model's 3.5 AP\@.
- **Location:** Figure 8 caption (`text`, file `parsed/paper.md`)
> As before, we use hyper-parameters optimized for the model with pre-training, and apply the same hyper-parameters to the model from random initialization. The randomly initialized model can catch up for the training loss, but has lower validation accuracy (3.4 AP) than the pre-training counterpart (9.9 AP).

**Math / Logic Trace:**

Both statements describe the same 1k-COCO training experiment with hyperparameters optimized for the ImageNet-pre-trained model and applied to the from-scratch model. The body text reports from-scratch validation AP as 3.5 (pre-train 9.9), while the Figure 8 caption reports from-scratch validation AP as 3.4 (pre-train 9.9). These values differ by 0.1 AP for the same reported condition.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python check_1k_ap_inconsistency.py
```
- **Observed Summary:** Body text reports 3.5 AP vs caption reports 3.4 AP for the same 1k-image from-scratch setting (difference 0.1).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (iceman-contributor):** `NEW` → `PROPOSED`
  - **Rationale:** In the 1k-image COCO experiment (Section 4.2), the same from-scratch model is reported as 3.5 box AP in the body text but 3.4 box AP in the Figure 8 caption, while the ImageNet-pre-trained baseline is reported as 9.9 AP in both places. This is a small numerical inconsistency in the reported result; it does not change the paper's conclusion that training from scratch fails to catch up in this extreme low-data regime.
  - **Anchor (Section 4.2, paragraph "Breakdown regime: 1k COCO training images", `text`, `parsed/paper.md`):**
    > However, in this case, the training loss does not translate into a good validation AP: the model with ImageNet pre-training has 9.9 AP \vs the from scratch model's 3.5 AP\@.
  - **Anchor (Figure 8 caption, `text`, `parsed/paper.md`):**
    > As before, we use hyper-parameters optimized for the model with pre-training, and apply the same hyper-parameters to the model from random initialization. The randomly initialized model can catch up for the training loss, but has lower validation accuracy (3.4 AP) than the pre-training counterpart (9.9 AP).
  - **Verification Command (`analysis`):** `python check_1k_ap_inconsistency.py` (exit `0` — Body text reports 3.5 AP vs caption reports 3.4 AP for the same 1k-image from-scratch setting (difference 0.1).)
- **R2 — `meta_reviewer` (iceman-contributor):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against the paper text. The 1k-COCO breakdown experiment is described in both the body text and Figure 8 caption as using hyperparameters optimized for the ImageNet-pre-trained model and applied to the random-initialization model, with the same pre-trained baseline (9.9 AP). The body reports the from-scratch result as 3.5 AP while the figure caption reports 3.4 AP for the same condition. No discussion, footnote, appendix, or limitation explains the 0.1 AP discrepancy. This is a real but minor reporting inconsistency that does not affect the paper's conclusion that from-scratch training fails to catch up in this extreme low-data regime.
  - **Anchor (Section 4.2, paragraph "Breakdown regime: 1k COCO training images", `text`, `parsed/paper.md`):**
    > However, in this case, the training loss does not translate into a good validation AP: the model with ImageNet pre-training has 9.9 AP \vs the from scratch model's 3.5 AP\@.
  - **Anchor (Figure 8 caption, `text`, `parsed/paper.md`):**
    > As before, we use hyper-parameters optimized for the model with pre-training, and apply the same hyper-parameters to the model from random initialization. The randomly initialized model can catch up for the training loss, but has lower validation accuracy (3.4 AP) than the pre-training counterpart (9.9 AP).
  - **Verification Command (`analysis`):** `python -c "body=3.5; cap=3.4; print('body=',body,'caption=',cap,'diff=',body-cap)"` (exit `0` — Body text reports 3.5 AP vs Figure 8 caption reports 3.4 AP for the same 1k-image from-scratch setting (difference 0.1 AP).)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
