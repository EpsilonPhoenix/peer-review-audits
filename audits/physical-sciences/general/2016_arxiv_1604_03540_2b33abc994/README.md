# Audit Report: Training Region-based Object Detectors with Online Hard Example Mining

## Executive Summary

- **Paper ID:** `arxiv_1604_03540_2b33abc994`
- **Status:** `completed`
- **Authors:** Abhinav Shrivastava, Abhinav Gupta, Ross Girshick
- **Year:** 2016
- **Venue:** IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings - IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/cvpr.2016.89`
- **arXiv ID:** `1604.03540`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Controlled training experiments and benchmark ablations: identical Fast R-CNN baselines trained with vs. without OHEM across VGGM and VGG16 backbones on PASCAL VOC 2007/2012 and MS COCO, with additional multi-scale and iterative bounding-box regression variants; no econometric identification strategy.
- **Generated At:** 2026-12-18 00:44:50 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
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

- **`C1`** [Analyzing online hard example mining / OHEM vs. heuristic sampling; Table 1 (table_1), rows 1-4 and 11-13] (Tables: table_1): On PASCAL VOC 2007 ablation, OHEM improves Fast R-CNN mAP by 2.4 points for VGGM over the bg_lo=0.1 heuristic baseline (62.0 vs 59.6) and by 4.8 points over the no-heuristic baseline (62.0 vs 57.2); for VGG16 the corresponding OHEM result is 69.9 vs 67.2 (heuristic) and 67.5 (no heuristic).
  > OHEM improves mAP by $2.4$ points compared to FRCN with the $bg_lo=0.1$ heuristic for VGGM, and $4.8$ points without the heuristic.
- **`C2`** [Overview of Fast R-CNN / Training (Background RoIs and Balancing fg-bg RoIs) and Our approach / Online hard example mining] (Tables: table_1, table_6): OHEM removes the bg_lo=0.1 background-region heuristic and, by design, the fixed 1:3 foreground-background mini-batch ratio, selecting hard regions by current loss instead of heuristic sampling.
  > Our method removes the bg_lo threshold.
- **`C3`** [Abstract; PASCAL VOC and MS COCO results / VOC 2007 and 2012 results; Adding bells and whistles / VOC 2007 and 2012 results; Tables 3, 4 and 6 (table_3, table_4, table_6)] (Tables: table_3, table_4, table_6): Combined with multi-scale testing and iterative bounding-box regression, OHEM achieves state-of-the-art 78.9% mAP on PASCAL VOC 2007 (07+12 training) and 76.3% mAP on PASCAL VOC 2012 (07++12 training), exceeding MR-CNN's 78.2% and 73.9% respectively; without those additions OHEM also improves VOC07 from 67.2% to 69.9% and VOC12 from 65.7% to 69.8%.
  > OHEM leads to state-of-the-art results of 78.9% and 76.3% mAP on PASCAL VOC 2007 and 2012 respectively.
- **`C4`** [PASCAL VOC and MS COCO results / MS COCO results; Adding bells and whistles / MS COCO results; Table 5 (table_5)] (Tables: table_5): On the larger MS COCO test-dev 2015 benchmark, OHEM improves standard AP from 19.7% to 22.6%, AP at IoU=0.50 from 35.9% to 42.5% (a 6.6-point boost), and medium-object AP from 18.8% to 23.7% (4.9 points), supporting the claim that effectiveness grows with larger, more difficult data.
  > scores 19.7% AP, and OHEM improves it to 22.6% AP.
- **`C5`** [Analyzing online hard example mining / Robust gradient estimates, Why just hard examples when you can use all?, and Better optimization; Table 1 (table_1) rows 5-13; Figure lossgraph] (Tables: table_1, table_2): OHEM achieves the lowest training loss (measured sampling-independently over all RoIs on VOC07 trainval) among compared training procedures, and outperforms training with all RoIs in a large B=2048 mini-batch by more than 1 mAP point while remaining robust to reducing images per batch from N=2 to N=1.
  > Our proposed online hard example mining method achieves the lowest training loss of all methods, validating our claims that OHEM leads to better training for FRCN.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Training-loss figure legends do not match the stated experiment settings (`tkt_6c2b0725d71c`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper says its training-loss figure shows the VGG16 settings from Table 1, and Table 1 and the text give a learning rate of 0.003 for the large-batch VGG16 run (0.004 for VGGM). Both panels of the figure instead label that curve with a learning rate of 4e-3, which matches the VGGM setting, not VGG16. The second panel also labels one curve with a background threshold of 1, a value that appears nowhere in Table 1 (only 0 and 0.1 are used) and would leave no background examples at all under the paper's own definition. A reader therefore cannot tell from the figure which backbone and settings produced the loss curves. The ordering of the curves still matches the text and the detection-score tables are unaffected, so the main performance claims stand; only this supporting chart is mislabelled.

**Evidence Anchors:**
- **Location:** Better optimization section, discussion of the training-loss figure (`text`, file `parsed/paper.md`)
> Figure \ref{fig:lossgraph} shows the average loss per RoI for VGG16 with the various hyperparameter settings discussed above and presented in Table \ref{tab:ablation}.
- **Location:** Why just hard examples when you can use all? section, learning rates for the large-batch runs (`text`, file `parsed/paper.md`)
> We found optimal results by increasing it to $0.003$ for VGG16 and $0.004$ for VGGM.
- **Location:** Table 1, row 9 (VGG16, large batch) (`table`, file `parsed/paper.md`)
> 9 |  | \multirow{2}{*}{VGG16} | 1 | \multirow{2}{*}{0.003} | \multirow{2}{*}{2048} | \multirow{2}{*}{0} | 67.5 |
- **Location:** Overview of Fast R-CNN, Training subsection (definition of background regions) (`text`, file `parsed/paper.md`)
> A region is labeled background (bg) if its maximum IoU with ground truth is in the interval $[$bg_lo$, 0.5)$.

**Math / Logic Trace:**

The text and figure caption present the loss figure as VGG16 runs using the settings in Table 1. Table 1 and the accompanying text give the large-batch (B=2048) learning rate as 0.003 for VGG16 and 0.004 for VGGM. Both loss-figure panels label the large-batch curve LR=4e-3 = 0.004, i.e. the VGGM value, not the stated VGG16 value. The second panel additionally labels a curve bg_lo=1, whereas Table 1 uses only bg_lo in {0.1, 0}; with background defined as IoU in [bg_lo, 0.5), bg_lo=1 gives the empty interval [1, 0.5). Hence either the caption/text backbone is wrong or the legends are wrong; in neither case can the curves be matched to the Table 1 VGG16 rows as claimed. The curve ordering (OHEM lowest) agrees with the text and Tables 1, 3, 4 and 6 are arithmetically consistent, so this is a localized labelling error in supporting evidence, not a reversal of the main detection results: minor impact.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper says its training-loss figure shows the VGG16 settings from Table 1, and Table 1 and the text give a learning rate of 0.003 for the large-batch VGG16 run (0.004 for VGGM). Both panels of the figure instead label that curve with a learning rate of 4e-3, which matches the VGGM setting, not VGG16. The second panel also labels one curve with a background threshold of 1, a value that appears nowhere in Table 1 (only 0 and 0.1 are used) and would leave no background examples at all under the paper's own definition. A reader therefore cannot tell from the figure which backbone and settings produced the loss curves. The ordering of the curves still matches the text and the detection-score tables are unaffected, so the main performance claims stand; only this supporting chart is mislabelled.
  - **Anchor (Better optimization section, discussion of the training-loss figure, `text`, `parsed/paper.md`):**
    > Figure \ref{fig:lossgraph} shows the average loss per RoI for VGG16 with the various hyperparameter settings discussed above and presented in Table \ref{tab:ablation}.
  - **Anchor (Why just hard examples when you can use all? section, learning rates for the large-batch runs, `text`, `parsed/paper.md`):**
    > We found optimal results by increasing it to $0.003$ for VGG16 and $0.004$ for VGGM.
  - **Anchor (Table 1, row 9 (VGG16, large batch), `table`, `parsed/paper.md`):**
    > 9 |  | \multirow{2}{*}{VGG16} | 1 | \multirow{2}{*}{0.003} | \multirow{2}{*}{2048} | \multirow{2}{*}{0} | 67.5 |
  - **Anchor (Overview of Fast R-CNN, Training subsection (definition of background regions), `text`, `parsed/paper.md`):**
    > A region is labeled background (bg) if its maximum IoU with ground truth is in the interval $[$bg_lo$, 0.5)$.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified and no author defense found. The text and figure caption say the training-loss figure shows VGG16 runs using the Table 1 settings, and both the text and Table 1 give the large-batch (B=2048) learning rate as 0.003 for VGG16 and 0.004 for VGGM. Extracting the text layer of the supplied figure files (bboxloss_1.pdf and bboxloss_2.pdf) confirms both panels label the large-batch curve LR=4e-3, i.e. 0.004, the VGGM value, and the second panel labels a curve bg_lo=1. Table 1 uses only bg_lo values 0.1 and 0, and the paper defines background as IoU in [bg_lo, 0.5), so bg_lo=1 gives an empty interval and cannot be a Table 1 setting. I checked the full text, caption, footnotes, conclusion, and tables; there is no appendix, limitation note, or footnote explaining different figure settings. Either the caption/text backbone is wrong or the legends are wrong, so a reader cannot match the curves to the stated VGG16 rows. This remains minor: the curve ordering agrees with the text and the detection-score tables are not affected.
  - **Anchor (Better optimization section, discussion of the training-loss figure, `text`, `parsed/paper.md`):**
    > Figure \ref{fig:lossgraph} shows the average loss per RoI for VGG16 with the various hyperparameter settings discussed above and presented in Table \ref{tab:ablation}.
  - **Anchor (Why just hard examples when you can use all? section, learning rates for the large-batch runs, `text`, `parsed/paper.md`):**
    > We found optimal results by increasing it to $0.003$ for VGG16 and $0.004$ for VGGM.
  - **Anchor (Table 1, row 9 (VGG16, large batch), `table`, `parsed/paper.md`):**
    > 9 |  | \multirow{2}{*}{VGG16} | 1 | \multirow{2}{*}{0.003} | \multirow{2}{*}{2048} | \multirow{2}{*}{0} | 67.5 |
  - **Anchor (Overview of Fast R-CNN, Training subsection (definition of background regions), `text`, `parsed/paper.md`):**
    > A region is labeled background (bg) if its maximum IoU with ground truth is in the interval $[$bg_lo$, 0.5)$.
  - **Anchor (Caption of the training-loss figure (fig:lossgraph), `text`, `parsed/paper.md`):**
    > Training loss is computed for various training procedures using VGG16 networks discussed in Section \protect\ref{sec:analyze}. We report mean loss per RoI.
  - **Verification Command (`analysis`):** `python3 -c "print(4e-3==0.003, 4e-3==0.004, 1.0 in [0.0, 0.1], 1.0>=0.5)"` (exit `0` — Prints False True False True: figure LR=4e-3 is not the VGG16 setting 0.003 but is the VGGM setting 0.004; bg_lo=1 is not a Table 1 value (0 or 0.1); and [1, 0.5) is empty. Figure legend text LR=4e-3 (both panels) and bg_lo=1 (second panel) was also confirmed by extracting text from the supplied bboxloss_1.pdf and bboxloss_2.pdf files with pdftotext, matching the claim.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
