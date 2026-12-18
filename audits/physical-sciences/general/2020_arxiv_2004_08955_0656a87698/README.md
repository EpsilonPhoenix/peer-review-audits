# Audit Report: ResNeSt: Split-Attention Networks

## Executive Summary

- **Paper ID:** `arxiv_2004_08955_0656a87698`
- **Status:** `completed`
- **Authors:** Hang Zhang, Chongruo Wu, Zhongyue Zhang, Yi Zhu, Haibin Lin, Zhi Zhang, Yue Sun, Tong He, Jonas Mueller, R. Manmatha, Mu Li, Alexander Smola
- **Year:** 2020
- **Venue:** IEEE/CVF Conference on Computer Vision and Pattern Recognition Workshops (CVPRW)
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/cvprw56347.2022.00309`
- **arXiv ID:** `2004.08955`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Experimental benchmarking: controlled training and evaluation comparisons of the proposed ResNeSt architecture against baseline architectures (e.g., EfficientNet) on public image-classification and transfer-learning benchmarks, with architectural ablations; no quasi-experimental causal identification strategy (DiD/IV/RDD/RCT) applies.
- **Generated At:** 2026-12-18 00:18:57 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 3 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 3 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract]: ResNeSt is a modularized architecture that applies channel-wise attention on different network branches to capture cross-feature interactions and learn diverse representations.
  > we present a modularized architecture, which applies the channel-wise attention on different network branches to leverage their success in capturing cross-feature interactions and learning diverse representations
- **`C2`** [Abstract]: The ResNeSt design is a simple, unified computation block parameterized using only a few variables.
  > Our design results in a simple and unified computation block, which can be parameterized using only a few variables.
- **`C3`** [Abstract]: ResNeSt outperforms EfficientNet on the accuracy and latency trade-off for image classification.
  > Our model, named ResNeSt, outperforms EfficientNet in accuracy and latency trade-off on image classification.
- **`C4`** [Abstract]: ResNeSt achieves superior transfer-learning results on several public benchmarks when used as a backbone, and was adopted by the winning entries of the COCO-LVIS challenge.
  > ResNeSt has achieved superior transfer learning results on several public benchmarks serving as the backbone, and has been adopted by the winning entries of COCO-LVIS challenge.
- **`C5`** [Abstract]: The complete ResNeSt system source code and pretrained models are publicly available.
  > The source code for complete system and pretrained models are publicly available.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [MEDIUM] ResNeSt-101 accuracy differs between Figure 1 and Table 2 at the same speed (`tkt_30d49bcef6fd`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `code_table_mismatch`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 2 lists ResNeSt-101 at 83.0% top-1 accuracy, crop 256 and 291.3 images per second, level on accuracy with EfficientNet-B4 while running about twice as fast. The Figure 1 point for ResNeSt-101 has the same speed (3.4328 ms per image, which is 291.3 images per second) but an accuracy of 82.832%, which rounds to 82.8%, not 83.0%. For the five other models that appear in both displays, the chart accuracy rounds exactly to the table accuracy, so the ResNeSt-101 gap of about 0.17 points is not a rounding difference. On the chart values, ResNeSt-101 trails EfficientNet-B4 slightly on accuracy instead of tying it, although it remains much faster, and the broader speed-accuracy advantage is still supported by the ResNeSt-200 and ResNeSt-269 rows.

**Evidence Anchors:**
- **Location:** Table 2, ResNeSt-101 row (ImageNet classification state-of-the-art table) (`table`, file `raw/latex/eccv2020kit/tables/img_cls_sota.tex`)
> ResNeSt-101(\TextRed{\small ours}) & 48M %& 20 
> 			& 256 & \best 291.3 & \best 83.0 \\
- **Location:** Table 2, EfficientNet-B4 row (`table`, file `raw/latex/eccv2020kit/tables/img_cls_sota.tex`)
> EfficientNet-B4~\cite{efficientnet} & 19M %& 4.2 
> 			& 380 &  149.3 &  83.0 \\
- **Location:** Figure 1 plotted data, ResNeSt-101 point (latency in ms, accuracy %, model) (`text`, file `raw/latex/eccv2020kit/tables/tabstract_tab.tex`)
> 3.4328,82.832,101
- **Location:** Figure 1, horizontal axis label (`text`, file `raw/latex/eccv2020kit/tables/tabstract_tab.tex`)
> xlabel={avg latency (ms)},

**Math / Logic Trace:**

Throughput in images/sec equals 1000 divided by latency in ms. For ResNeSt-101, 1000/3.4328 = 291.34, matching Table 2's 291.3 images/sec, yet round(82.832, 1) = 82.8, not Table 2's 83.0; the 0.168-point gap exceeds the 0.05-point maximum possible from one-decimal rounding. The remaining overlapping models pair up within rounding: ResNeSt-200 (1000/9.496 = 105.3 images/sec, 83.9 vs 83.9), ResNeSt-269 (1000/19.5 = 51.3 vs 51.2, round(84.54,1) = 84.5), EfficientNet-B4 (149.3, 83.0), EfficientNet-B5 (84.3, 83.7) and EfficientNet-B7 (34.9, 84.4). Five of six pairings match, identifying a single shared measurement series with one inconsistent accuracy.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 2 lists ResNeSt-101 at 83.0% top-1 accuracy, crop 256 and 291.3 images per second, level on accuracy with EfficientNet-B4 while running about twice as fast. The Figure 1 point for ResNeSt-101 has the same speed (3.4328 ms per image, which is 291.3 images per second) but an accuracy of 82.832%, which rounds to 82.8%, not 83.0%. For the five other models that appear in both displays, the chart accuracy rounds exactly to the table accuracy, so the ResNeSt-101 gap of about 0.17 points is not a rounding difference. On the chart values, ResNeSt-101 trails EfficientNet-B4 slightly on accuracy instead of tying it, although it remains much faster, and the broader speed-accuracy advantage is still supported by the ResNeSt-200 and ResNeSt-269 rows.
  - **Anchor (Table 2, ResNeSt-101 row (ImageNet classification state-of-the-art table), `table`, `raw/latex/eccv2020kit/tables/img_cls_sota.tex`):**
    > ResNeSt-101(\TextRed{\small ours}) & 48M %& 20 
    > 			& 256 & \best 291.3 & \best 83.0 \\
  - **Anchor (Table 2, EfficientNet-B4 row, `table`, `raw/latex/eccv2020kit/tables/img_cls_sota.tex`):**
    > EfficientNet-B4~\cite{efficientnet} & 19M %& 4.2 
    > 			& 380 &  149.3 &  83.0 \\
  - **Anchor (Figure 1 plotted data, ResNeSt-101 point (latency in ms, accuracy %, model), `text`, `raw/latex/eccv2020kit/tables/tabstract_tab.tex`):**
    > 3.4328,82.832,101
  - **Anchor (Figure 1, horizontal axis label, `text`, `raw/latex/eccv2020kit/tables/tabstract_tab.tex`):**
    > xlabel={avg latency (ms)},
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the source files and found no defense in captions, text, appendix or footnotes. Figure 1 data give ResNeSt-101 at 3.4328 ms per image; 1000/3.4328 = 291.34 images/sec, matching Table 2's 291.3 images/sec for the same model. Yet the figure accuracy is 82.832%, which rounds to 82.8% at one decimal, not Table 2's 83.0% at crop 256. The gap is 0.168 points, exceeding the 0.05-point maximum possible from one-decimal rounding. The five other models appearing in both displays (ResNeSt-200, ResNeSt-269, EfficientNet-B4/B5/B7) match within rounding, so this is not a systematic rounding or units difference, and no text explains a different crop or configuration for the figure point at identical speed. On figure values ResNeSt-101 trails rather than ties EfficientNet-B4 (83.0%) on accuracy, though it remains much faster and the broader trade-off claim is still supported by ResNeSt-200/-269.
  - **Anchor (Table 2, ResNeSt-101 row (ImageNet classification state-of-the-art table), `table`, `raw/latex/eccv2020kit/tables/img_cls_sota.tex`):**
    > ResNeSt-101(\TextRed{\small ours}) & 48M %& 20 
    > 			& 256 & \best 291.3 & \best 83.0 \\
  - **Anchor (Table 2, EfficientNet-B4 row, `table`, `raw/latex/eccv2020kit/tables/img_cls_sota.tex`):**
    > EfficientNet-B4~\cite{efficientnet} & 19M %& 4.2 
    > 			& 380 &  149.3 &  83.0 \\
  - **Anchor (Figure 1 plotted data, ResNeSt-101 point (latency in ms, accuracy %, model), `text`, `raw/latex/eccv2020kit/tables/tabstract_tab.tex`):**
    > 3.4328,82.832,101
  - **Anchor (Figure 1, horizontal axis label, `text`, `raw/latex/eccv2020kit/tables/tabstract_tab.tex`):**
    > xlabel={avg latency (ms)},

### [LOW] Mask R-CNN ResNeSt-101 box gain overstated by 0.06 points (`tkt_443ed6dd12b8`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The text describing Table 4 says that, for Mask R-CNN, the ResNeSt-101 backbone improves box mAP over the ResNet-101 baseline by 4.03 points. Table 4 itself gives 45.75 for ResNeSt-101 and 41.78 for the baseline, a difference of 3.97 points. Allowing each two-decimal table value its full rounding range, the true difference must lie between 3.96 and 3.98, so 4.03 cannot be reached by rounding. The other seven gains quoted in the same paragraph agree with the table within rounding, and the ranking of models is unchanged; only this one gain is overstated, by 0.06 points.

**Evidence Anchors:**
- **Location:** Section 6.2, paragraph reporting Mask R-CNN gains from Table 4 (`text`, file `raw/latex/eccv2020kit/results.tex`)
> ResNeSt101 exhibits even better improvement of 4.03\%/3.14\%
- **Location:** Table 4, Mask R-CNN ResNet101 baseline row (box and mask mAP) (`table`, file `raw/latex/eccv2020kit/tables/instance_segmentation.tex`)
> ResNet101~\cite{wu2019detectron2} & 41.78  & 37.51
- **Location:** Table 4, Mask R-CNN ResNeSt101 row (box and mask mAP) (`table`, file `raw/latex/eccv2020kit/tables/instance_segmentation.tex`)
> ResNeSt101 (\TextRed{\small ours}) & \best 45.75 & \best 40.65

**Math / Logic Trace:**

45.75 - 41.78 = 3.97, not the stated 4.03. With two-decimal rounding, ResNeSt-101 lies in [45.745, 45.755) and the baseline in [41.775, 41.785), so their difference lies in (3.96, 3.98]; 4.03 is outside this interval by 0.05-0.07. The script recomputes all eight quoted gains: the other seven (including ResNeSt-50 box, 42.81 - 39.97 = 2.84 vs stated 2.85, whose rounding range reaches 2.85) are rounding-compatible, isolating this single arithmetic error.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The text describing Table 4 says that, for Mask R-CNN, the ResNeSt-101 backbone improves box mAP over the ResNet-101 baseline by 4.03 points. Table 4 itself gives 45.75 for ResNeSt-101 and 41.78 for the baseline, a difference of 3.97 points. Allowing each two-decimal table value its full rounding range, the true difference must lie between 3.96 and 3.98, so 4.03 cannot be reached by rounding. The other seven gains quoted in the same paragraph agree with the table within rounding, and the ranking of models is unchanged; only this one gain is overstated, by 0.06 points.
  - **Anchor (Section 6.2, paragraph reporting Mask R-CNN gains from Table 4, `text`, `raw/latex/eccv2020kit/results.tex`):**
    > ResNeSt101 exhibits even better improvement of 4.03\%/3.14\%
  - **Anchor (Table 4, Mask R-CNN ResNet101 baseline row (box and mask mAP), `table`, `raw/latex/eccv2020kit/tables/instance_segmentation.tex`):**
    > ResNet101~\cite{wu2019detectron2} & 41.78  & 37.51
  - **Anchor (Table 4, Mask R-CNN ResNeSt101 row (box and mask mAP), `table`, `raw/latex/eccv2020kit/tables/instance_segmentation.tex`):**
    > ResNeSt101 (\TextRed{\small ours}) & \best 45.75 & \best 40.65
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed from Table 4: Mask R-CNN ResNeSt101 box mAP 45.75 minus ResNet101 baseline 41.78 equals 3.97, not the 4.03 stated in the results text. Allowing full two-decimal rounding for both inputs, the true difference lies in (3.96, 3.98], so 4.03 is unreachable by rounding (overstatement 0.06 points). The supplementary instance-segmentation table repeats the same 41.78 baseline, and no footnote or alternative baseline in the text, appendix or tables supports 4.03. The other seven gains quoted in the same paragraph are rounding-compatible, isolating this single arithmetic error; model rankings are unchanged, consistent with a minor impact.
  - **Anchor (Section 6.2, paragraph reporting Mask R-CNN gains from Table 4, `text`, `raw/latex/eccv2020kit/results.tex`):**
    > ResNeSt101 exhibits even better improvement of 4.03\%/3.14\%
  - **Anchor (Table 4, Mask R-CNN ResNet101 baseline row (box and mask mAP), `table`, `raw/latex/eccv2020kit/tables/instance_segmentation.tex`):**
    > ResNet101~\cite{wu2019detectron2} & 41.78  & 37.51
  - **Anchor (Table 4, Mask R-CNN ResNeSt101 row (box and mask mAP), `table`, `raw/latex/eccv2020kit/tables/instance_segmentation.tex`):**
    > ResNeSt101 (\TextRed{\small ours}) & \best 45.75 & \best 40.65

### [LOW] Citations for the ADE20K and COCO detection tables point to the wrong tables (`tkt_7911ce269f7e`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The ADE20K paragraph cites the table intended for ADE20K and says it shows pixel accuracy and mean intersection-over-union, but that citation label is attached to the following Cityscapes table, which reports only mean intersection-over-union; the ADE20K table with the pixel-accuracy column (and the quoted 82.07% pixel accuracy and 46.91% score) is the preceding table. Separately, one citation label is reused for three different COCO tables: the validation-set detection table, the appendix test-dev detection table and the appendix test-dev instance-segmentation table. Citations meant for the first two therefore resolve to the last of the three. The numbers inside the tables are themselves consistent with the text, so this misdirects readers rather than changing any result.

**Evidence Anchors:**
- **Location:** Section 6.3, ADE20K paragraph citing its results table (`text`, file `raw/latex/eccv2020kit/results.tex`)
> Table~\ref{tab:ade20k} shows the resulting pixel accuracy (pixAcc) and mean intersection-of-union (mIoU).
- **Location:** Cityscapes semantic-segmentation table caption and its label (`table`, file `raw/latex/eccv2020kit/tables/semantic_segmentation.tex`)
> \caption{Semantic segmentation results on validation set of Citscapes. Models are trained without coarse labels or extra data.  
> }
> \vspace{-1em}
> \label{tab:ade20k}
- **Location:** ADE20K semantic-segmentation table caption (preceding table) (`table`, file `raw/latex/eccv2020kit/tables/semantic_segmentation.tex`)
> \caption{Semantic segmentation results on validation set of: ADE20K.
- **Location:** Section 6.1, opening sentence citing the COCO detection results table (`text`, file `raw/latex/eccv2020kit/results.tex`)
> We report our detection result on MS-COCO\cite{lin2014microsoft} in Table~\ref{tab:mscoco_det}.
- **Location:** COCO validation object-detection table caption and its label (`table`, file `raw/latex/eccv2020kit/tables/object_detection.tex`)
> \caption{Object detection results on the MS-COCO validation set. Both Faster-RCNN and Cascade-RCNN are significantly improved by our ResNeSt backbone. }
> \vspace{-2em}
> \label{tab:mscoco_det}
- **Location:** Appendix COCO test-dev instance-segmentation table caption and its label (last reuse of the same label) (`table`, file `raw/latex/eccv2020kit/appendix.tex`)
> \caption{Instance Segmentation results on the MS-COCO test-dev set. * denote multi-scale inference.}
> %\vspace{-2em}
> \label{tab:mscoco_det}

**Math / Logic Trace:**

In document order the semantic-segmentation tables are: (1) ADE20K table with pixAcc and mIoU columns and no citation label, then (2) Cityscapes table with mIoU only, carrying the ADE20K label. A reference to that label therefore lands on table (2), contradicting the sentence that promises pixAcc and mIoU. For detection, the identical label is attached in order to the validation detection table, the test-dev detection table and the test-dev instance-segmentation table; when a label is defined more than once, the last definition is the one references resolve to, so citations intended for the first two tables land on the third (Table 9 in the rendered numbering, in place of Tables 3 and 8). The script replays this label resolution and prints each intended-versus-actual target.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The ADE20K paragraph cites the table intended for ADE20K and says it shows pixel accuracy and mean intersection-over-union, but that citation label is attached to the following Cityscapes table, which reports only mean intersection-over-union; the ADE20K table with the pixel-accuracy column (and the quoted 82.07% pixel accuracy and 46.91% score) is the preceding table. Separately, one citation label is reused for three different COCO tables: the validation-set detection table, the appendix test-dev detection table and the appendix test-dev instance-segmentation table. Citations meant for the first two therefore resolve to the last of the three. The numbers inside the tables are themselves consistent with the text, so this misdirects readers rather than changing any result.
  - **Anchor (Section 6.3, ADE20K paragraph citing its results table, `text`, `raw/latex/eccv2020kit/results.tex`):**
    > Table~\ref{tab:ade20k} shows the resulting pixel accuracy (pixAcc) and mean intersection-of-union (mIoU).
  - **Anchor (Cityscapes semantic-segmentation table caption and its label, `table`, `raw/latex/eccv2020kit/tables/semantic_segmentation.tex`):**
    > \caption{Semantic segmentation results on validation set of Citscapes. Models are trained without coarse labels or extra data.  
    > }
    > \vspace{-1em}
    > \label{tab:ade20k}
  - **Anchor (ADE20K semantic-segmentation table caption (preceding table), `table`, `raw/latex/eccv2020kit/tables/semantic_segmentation.tex`):**
    > \caption{Semantic segmentation results on validation set of: ADE20K.
  - **Anchor (Section 6.1, opening sentence citing the COCO detection results table, `text`, `raw/latex/eccv2020kit/results.tex`):**
    > We report our detection result on MS-COCO\cite{lin2014microsoft} in Table~\ref{tab:mscoco_det}.
  - **Anchor (COCO validation object-detection table caption and its label, `table`, `raw/latex/eccv2020kit/tables/object_detection.tex`):**
    > \caption{Object detection results on the MS-COCO validation set. Both Faster-RCNN and Cascade-RCNN are significantly improved by our ResNeSt backbone. }
    > \vspace{-2em}
    > \label{tab:mscoco_det}
  - **Anchor (Appendix COCO test-dev instance-segmentation table caption and its label (last reuse of the same label), `table`, `raw/latex/eccv2020kit/appendix.tex`):**
    > \caption{Instance Segmentation results on the MS-COCO test-dev set. * denote multi-scale inference.}
    > %\vspace{-2em}
    > \label{tab:mscoco_det}
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified label placement in document order. In semantic_segmentation.tex the ADE20K table (caption 'Semantic segmentation results on validation set of: ADE20K.', with pixAcc and mIoU columns) carries no label, while the following Cityscapes table (mIoU only) carries \label{tab:ade20k}; the ADE20K paragraph citing tab:ade20k therefore resolves to the Cityscapes table, contradicting its own promise of pixAcc and mIoU and the quoted 82.07% pixAcc / 46.91% mIoU values which are in the preceding ADE20K table. Separately, \label{tab:mscoco_det} is attached in order to the COCO validation object-detection table, the appendix COCO test-dev object-detection table, and the appendix COCO test-dev instance-segmentation table; with repeated labels the last definition wins, so references intended for the first two resolve to the third. No footnote or appendix note corrects these labels. The underlying numbers are consistent, so this is a minor misdirection flaw as described.
  - **Anchor (Section 6.3, ADE20K paragraph citing its results table, `text`, `raw/latex/eccv2020kit/results.tex`):**
    > Table~\ref{tab:ade20k} shows the resulting pixel accuracy (pixAcc) and mean intersection-of-union (mIoU).
  - **Anchor (Cityscapes semantic-segmentation table caption and its label, `table`, `raw/latex/eccv2020kit/tables/semantic_segmentation.tex`):**
    > \caption{Semantic segmentation results on validation set of Citscapes. Models are trained without coarse labels or extra data.  
    > }
    > \vspace{-1em}
    > \label{tab:ade20k}
  - **Anchor (ADE20K semantic-segmentation table caption (preceding table), `table`, `raw/latex/eccv2020kit/tables/semantic_segmentation.tex`):**
    > \caption{Semantic segmentation results on validation set of: ADE20K.
  - **Anchor (Section 6.1, opening sentence citing the COCO detection results table, `text`, `raw/latex/eccv2020kit/results.tex`):**
    > We report our detection result on MS-COCO\cite{lin2014microsoft} in Table~\ref{tab:mscoco_det}.
  - **Anchor (COCO validation object-detection table caption and its label, `table`, `raw/latex/eccv2020kit/tables/object_detection.tex`):**
    > \caption{Object detection results on the MS-COCO validation set. Both Faster-RCNN and Cascade-RCNN are significantly improved by our ResNeSt backbone. }
    > \vspace{-2em}
    > \label{tab:mscoco_det}
  - **Anchor (Appendix COCO test-dev instance-segmentation table caption and its label (last reuse of the same label), `table`, `raw/latex/eccv2020kit/appendix.tex`):**
    > \caption{Instance Segmentation results on the MS-COCO test-dev set. * denote multi-scale inference.}
    > %\vspace{-2em}
    > \label{tab:mscoco_det}


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
