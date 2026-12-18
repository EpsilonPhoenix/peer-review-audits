# Audit Report: Enhancing Geometric Factors in Model Learning and Inference for Object Detection and Instance Segmentation

## Executive Summary

- **Paper ID:** `arxiv_2005_03572_7b1941f6ea`
- **Status:** `in_review`
- **Authors:** Zhaohui Zheng, Ping Wang, Dongwei Ren, Wei Liu, Rongguang Ye, Qinghua Hu, Wangmeng Zuo
- **Year:** 2020
- **Venue:** IEEE Transactions on Cybernetics
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/tcyb.2021.3095305`
- **arXiv ID:** `2005.03572`
- **Paper Type:** `methodological`
- **Identification Strategy:** Controlled benchmark ablation, not causal identification: the same detector/segmenter is retrained swapping only the bounding-box regression loss (Smooth-l1/MSE/IoU/GIoU/DIoU vs CIoU) and, separately, a fixed trained model is evaluated swapping only the NMS strategy (Fast/Original/Weighted-NMS vs Cluster-NMS variants), on MS COCO 2017 and PASCAL VOC 2007; plus a synthetic simulation experiment with 1,715,000 anchor-target regression cases run for T=200 SGD iterations to compare loss convergence.
- **Generated At:** 2026-12-18 01:26:30 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 7 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 6 |
| Total Tickets | 13 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Introduction; Experimental Results (YOLO v3, SSD, Faster R-CNN, YOLACT, BlendMask-RT)] (Tables: table_1, table_3, table_4, table_6, table_7): Training deep object detectors and instance segmenters with CIoU loss, which combines overlap area, normalized central-point distance and aspect-ratio consistency, consistently improves AP and AR over l_n-norm losses (Smooth-l1, MSE) and IoU-based losses (IoU, GIoU, DIoU).
  > The training of deep models using CIoU loss results in consistent AP and AR improvements in comparison to widely adopted $\ell_n$-norm loss and IoU-based loss.
- **`C2`** [Abstract; Experimental Results - Instance Segmentation - YOLACT (Tables table_1 and table_2)] (Tables: table_1, table_2): On YOLACT on MS COCO, combining CIoU loss training with Cluster-NMS geometric variants gives +1.7 AP and +6.2 AR100 for object detection and +1.1 AP and +3.5 AR100 for instance segmentation, at 27.1 FPS on one NVIDIA GTX 1080Ti GPU.
  > Taking YOLACT on MS COCO as an example, our method achieves performance gains as +1.7 AP and +6.2 AR$_{100}$ for object detection, and +1.1 AP and +3.5 AR$_{100}$ for instance segmentation, with 27.1 FPS on one NVIDIA GTX 1080Ti GPU.
- **`C3`** [Complete-IoU Loss - Analysis to IoU and GIoU Losses / Simulation Experiment / CIoU Loss (Figs. regression steps, 1715k sampling, final error)]: In the synthetic simulation experiment, CIoU loss converges much faster than GIoU loss (and IoU loss fails for non-overlapping boxes), because minimizing normalized central-point distance rapidly moves the predicted box toward the target, including inclusion and extreme-aspect-ratio cases where GIoU degrades toward IoU.
  > (i) As shown in Fig. \ref{fig:regression steps} and Fig. \ref{fig:1715ksampling}, CIoU loss can rapidly minimize the distance of two boxes, and thus converges much faster than GIoU loss.
- **`C4`** [Cluster-NMS section and Theoretical Analysis (proposition/proof); Experimental Results - YOLACT] (Tables: table_1, table_2, table_3, table_5): Cluster-NMS degrades to Fast NMS at one iteration and, with T=N iterations, gives exactly the same suppression result as original (sequential) NMS, while usually stopping in far fewer iterations and running in parallel on GPU at speed comparable to Fast NMS.
  > When $T=1$, Cluster-NMS degrades to Fast NMS, and when $T=N$, the result of Cluster-NMS is totally same with original NMS.
- **`C5`** [Cluster-NMS - Incorporating Geometric Factors into Cluster-NMS; Experimental Results (YOLACT, BlendMask-RT, YOLO v3, SSD, Faster R-CNN)] (Tables: table_1, table_2, table_3, table_5, table_7): Adding geometric factors to Cluster-NMS (score penalty S, weighted coordinates W, and normalized central-point distance D) improves AP and AR over the underlying NMS; Cluster-NMS_W reproduces Weighted-NMS results about 6.1x faster, and Cluster-NMS_{W+D} / Cluster-NMS_{S+D} give the best AP/AR trade-offs on YOLO v3, YOLACT and BlendMask-RT.
  > Cluster-NMS$_W$ has the same result with Weighted-NMS as well as 6.1 times faster efficiency, and Cluster-NMS$_{W+D}$ contributes to consistent improvements in both AP and AR (see Table \ref{tab:yolonms}).

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 7)

### [HIGH] Abstract YOLACT detection gain (+1.7 AP, +6.2 AR100) appears in no presented results table (`tkt_45d9421d1005`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The abstract promises two gains for YOLACT on MS COCO: +1.7 AP and +6.2 AR100 for object detection, and +1.1 AP and +3.5 AR100 for instance segmentation, at 27.1 FPS. The segmentation half matches exactly one presented pair (re-trained Smooth-l1 with Fast suppression at 29.1 AP / 40.3 AR100 versus CIoU with the S+D variant at 30.2 / 43.8). No pair among the 17 YOLACT and BlendMask-RT rows in the presented tables gives +1.7 AP together with +6.2 AR100, and both YOLACT tables are captioned as instance-segmentation results with a single AP/AR set, so there is no separate detection table to trace the detection half to. The detection half of this headline claim is therefore unverifiable from the evidence as presented.

**Evidence Anchors:**
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> Taking YOLACT on MS COCO as an example, our method achieves performance gains as +1.7 AP and +6.2 AR$_{100}$ for object detection, and +1.1 AP and +3.5 AR$_{100}$ for instance segmentation, with 27.1 FPS on one NVIDIA GTX 1080Ti GPU.
- **Location:** Table 1 caption (YOLACT re-trained results) (`table`, file `parsed/paper.md`)
> ### table_1: Instance segmentation results of YOLACT \cite{yolact}. The models are re-trained using Smooth-$\ell_1$ loss and CIoU loss by us, and the results are reported on MS COCO 2017 validation set \cite{coco}.
- **Location:** Table 2 caption (released YOLACT results) (`table`, file `parsed/paper.md`)
> ### table_2: Instance segmentation results of YOLACT \cite{yolact}. The model is borrowed from the original paper \cite{yolact}, and the results are reported on MS COCO 2017 validation set \cite{coco}.
- **Location:** Table 1 first row (Smooth-l1, Fast) (`table`, file `parsed/paper.md`)
> |  |  | Smooth-$\ell_1$ |  | Fast NMS |  | {\bf 30.6} | {\bf 32.7} |  | 29.1 | 47.4 | 30.5 |  | 9.4 | 32.0 | 48.5 |  | 27.5 | 39.2 | 40.3 |  | 18.8 | 44.7 | 59.8 |
- **Location:** Table 1 last row (CIoU, Cluster-NMS S+D) (`table`, file `parsed/paper.md`)
> |  |  |  |  | Cluster-NMS$_{S+D}$ |  | 27.1 | 36.9 |  | 30.2 | 48.9 | {\bf 31.7} |  | 9.6 | 32.8 | 50.7 |  | 27.6 | 41.3 | {\bf 43.8} |  | 19.5 | {\bf 47.8} | {\bf 66.4} |

**Math / Logic Trace:**

Segmentation identity: 30.2-29.1=1.1 AP and 43.8-40.3=3.5 AR100, which also matches the 27.1 FPS row, identifying the abstract baseline pair. Exhaustive ordered-pair search over all 17 hardcoded AP/AR100 rows from the YOLACT and BlendMask-RT tables (Tables 1-3) finds zero pairs with both differences (+1.7, +6.2) at the printed one-decimal precision. The two YOLACT captions describe instance segmentation with one AP/AR set each, so the missing detection result cannot be a second panel of those tables as printed. This does not prove the detection numbers were never measured; it proves they are not supported by any table in the paper.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The abstract promises two gains for YOLACT on MS COCO: +1.7 AP and +6.2 AR100 for object detection, and +1.1 AP and +3.5 AR100 for instance segmentation, at 27.1 FPS. The segmentation half matches exactly one presented pair (re-trained Smooth-l1 with Fast suppression at 29.1 AP / 40.3 AR100 versus CIoU with the S+D variant at 30.2 / 43.8). No pair among the 17 YOLACT and BlendMask-RT rows in the presented tables gives +1.7 AP together with +6.2 AR100, and both YOLACT tables are captioned as instance-segmentation results with a single AP/AR set, so there is no separate detection table to trace the detection half to. The detection half of this headline claim is therefore unverifiable from the evidence as presented.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > Taking YOLACT on MS COCO as an example, our method achieves performance gains as +1.7 AP and +6.2 AR$_{100}$ for object detection, and +1.1 AP and +3.5 AR$_{100}$ for instance segmentation, with 27.1 FPS on one NVIDIA GTX 1080Ti GPU.
  - **Anchor (Table 1 caption (YOLACT re-trained results), `table`, `parsed/paper.md`):**
    > ### table_1: Instance segmentation results of YOLACT \cite{yolact}. The models are re-trained using Smooth-$\ell_1$ loss and CIoU loss by us, and the results are reported on MS COCO 2017 validation set \cite{coco}.
  - **Anchor (Table 2 caption (released YOLACT results), `table`, `parsed/paper.md`):**
    > ### table_2: Instance segmentation results of YOLACT \cite{yolact}. The model is borrowed from the original paper \cite{yolact}, and the results are reported on MS COCO 2017 validation set \cite{coco}.
  - **Anchor (Table 1 first row (Smooth-l1, Fast), `table`, `parsed/paper.md`):**
    > |  |  | Smooth-$\ell_1$ |  | Fast NMS |  | {\bf 30.6} | {\bf 32.7} |  | 29.1 | 47.4 | 30.5 |  | 9.4 | 32.0 | 48.5 |  | 27.5 | 39.2 | 40.3 |  | 18.8 | 44.7 | 59.8 |
  - **Anchor (Table 1 last row (CIoU, Cluster-NMS S+D), `table`, `parsed/paper.md`):**
    > |  |  |  |  | Cluster-NMS$_{S+D}$ |  | 27.1 | 36.9 |  | 30.2 | 48.9 | {\bf 31.7} |  | 9.6 | 32.8 | 50.7 |  | 27.6 | 41.3 | {\bf 43.8} |  | 19.5 | {\bf 47.8} | {\bf 66.4} |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed after checking the abstract, all seven tables, the Discussion, figure captions and footnotes. The segmentation half matches exactly the retrained Smooth-l1 with Fast NMS row (29.1 AP / 40.3 AR100) to the CIoU with Cluster-NMS_S+D row (30.2 / 43.8, 27.1 FPS): +1.1 AP and +3.5 AR100. An exhaustive ordered-pair search over all 17 YOLACT and BlendMask-RT rows in Tables 1-3 finds zero pairs differing by both +1.7 AP and +6.2 AR100 at printed precision. Both YOLACT tables are captioned as instance-segmentation results with a single AP/AR set, and the YOLACT text presents detection and segmentation results only qualitatively in a figure, with no detection numbers. No footnote, appendix or Discussion passage supplies the missing detection result, so the detection half of the headline claim is unsupported as presented (this does not prove it was never measured).
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > Taking YOLACT on MS COCO as an example, our method achieves performance gains as +1.7 AP and +6.2 AR$_{100}$ for object detection, and +1.1 AP and +3.5 AR$_{100}$ for instance segmentation, with 27.1 FPS on one NVIDIA GTX 1080Ti GPU.
  - **Anchor (Table 1 caption (YOLACT re-trained results), `table`, `parsed/paper.md`):**
    > ### table_1: Instance segmentation results of YOLACT \cite{yolact}. The models are re-trained using Smooth-$\ell_1$ loss and CIoU loss by us, and the results are reported on MS COCO 2017 validation set \cite{coco}.
  - **Anchor (Table 2 caption (released YOLACT results), `table`, `parsed/paper.md`):**
    > ### table_2: Instance segmentation results of YOLACT \cite{yolact}. The model is borrowed from the original paper \cite{yolact}, and the results are reported on MS COCO 2017 validation set \cite{coco}.
  - **Anchor (Table 1 first row (Smooth-l1, Fast), `table`, `parsed/paper.md`):**
    > |  |  | Smooth-$\ell_1$ |  | Fast NMS |  | {\bf 30.6} | {\bf 32.7} |  | 29.1 | 47.4 | 30.5 |  | 9.4 | 32.0 | 48.5 |  | 27.5 | 39.2 | 40.3 |  | 18.8 | 44.7 | 59.8 |
  - **Anchor (Table 1 last row (CIoU, Cluster-NMS S+D), `table`, `parsed/paper.md`):**
    > |  |  |  |  | Cluster-NMS$_{S+D}$ |  | 27.1 | 36.9 |  | 30.2 | 48.9 | {\bf 31.7} |  | 9.6 | 32.8 | 50.7 |  | 27.6 | 41.3 | {\bf 43.8} |  | 19.5 | {\bf 47.8} | {\bf 66.4} |
  - **Anchor (Experimental Results, YOLACT subsection (qualitative figure presentation), `text`, `parsed/paper.md`):**
    > Finally, we present the results of detection and segmentation in Fig. \ref{fig:yolact}, from which one can easily find the more accurate detected boxes and segmentation masks by our CIoU loss and Cluster-NMS$_{S+D}$.

### [HIGH] YOLO v3 suppression table contradicts same-result, 6.1x speedup, FPS/time, and fastest-method statements (`tkt_57154104d96a`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** For the weighted-coordinates variant, the paper says it has the same result as Weighted-NMS and is 6.1 times faster. Its own YOLO v3 table shows 7 of 12 accuracy/recall metrics differ (for example AR100 63.0 versus 63.8 and AR for medium objects 68.3 versus 69.1; only headline AP is identical at 43.6). The speedup from the printed numbers is 9.21x by frames per second (57.1/6.2) or 10.27x by time (162.3/15.8), never 6.1x. The two recommended rows also break the table's own frames-times-time relation: 57.1 x 15.8 = 902.2 and 53.5 x 17.1 = 914.9, while the other six rows give about 997-1006, so at least one printed number in each of those rows is wrong. Separately, the text calls the TorchVision original method the most efficient and faster than Fast suppression, but the Fast row is faster (71.9 FPS, 13.9 ms versus 69.0 FPS, 14.5 ms).

**Evidence Anchors:**
- **Location:** Cluster-NMS section, weighted coordinates paragraph (`text`, file `parsed/paper.md`)
> Cluster-NMS$_W$ has the same result with Weighted-NMS as well as 6.1 times faster efficiency, and Cluster-NMS$_{W+D}$ contributes to consistent improvements in both AP and AR (see Table \ref{tab:yolonms}).
- **Location:** Experimental Results, YOLO v3 subsection (`text`, file `parsed/paper.md`)
> Our Cluster-NMS$_W$ can guarantee the same results with Weighted-NMS, but is much more efficient.
- **Location:** Experimental Results, YOLO v3 subsection (`text`, file `parsed/paper.md`)
> We note that original NMS (TorchVision) is the most efficient due to CUDA implementation and engineering acceleration in TorchVision.
- **Location:** Cluster-NMS section (`text`, file `parsed/paper.md`)
> TorchVision NMS is faster than Fast NMS and our Cluster-NMS (see Table \ref{tab:yolonms}), due to engineering accelerations.
- **Location:** YOLO v3 table, Weighted-NMS row (`table`, file `parsed/paper.md`)
> |  |  | Weighted-NMS |  | 6.2 | 162.3 |  | 43.6 | \bf{63.4} | 47.4 |  | \bf{29.0} | 48.9 | 53.7 |  | \bf{34.9} | 58.1 | 63.0 |  | 47.6 | 68.3 | 75.5 |
- **Location:** YOLO v3 table, Cluster-NMS W row (`table`, file `parsed/paper.md`)
> |  |  | Cluster-NMS$_W$ |  | 57.1 | 15.8 |  | 43.6 | 63.3 | 47.5 |  | \bf{29.0} | 48.9 | 53.7 |  | \bf{34.9} | 58.4 | 63.8 |  | 48.0 | 69.1 | 76.0 |
- **Location:** YOLO v3 table, Cluster-NMS W+D row (`table`, file `parsed/paper.md`)
> |  |  | Cluster-NMS$_{W+D}$ |  | 53.5 | 17.1 |  | \bf{43.8} | 63.0 | \bf{47.9} |  | \bf{29.0} | \bf{49.0} | \bf{54.0} |  | \bf{34.9} | \bf{58.8} | \bf{64.6} |  | \bf{48.7} | \bf{69.8} | \bf{77.1} |
- **Location:** YOLO v3 table, Fast row (`table`, file `parsed/paper.md`)
> | \multirow{8}{*}{YOLO v3} |  | Fast NMS |  | \bf{71.9} | \bf{13.9} |  | 42.7 | 63.0 | 45.8 |  | 27.9 | 47.8 | 53.2 |  | 34.7 | 56.4 | 60.1 |  | 44.7 | 64.8 | 73.4 |
- **Location:** YOLO v3 table, TorchVision original row (`table`, file `parsed/paper.md`)
> |  |  | Original NMS (TorchVision) |  | 69.0 | 14.5 |  | 43.2 | 63.2 | 46.5 |  | 28.3 | 48.4 | 53.7 |  | 34.7 | 57.7 | 62.7 |  | 46.9 | 67.8 | 75.8 |

**Math / Logic Trace:**

1) Equivalence: Cluster-W minus Weighted-NMS is non-zero in 7 of 12 printed metrics: AP50 -0.1, AP75 +0.1, AR10 +0.3, AR100 +0.8, AR_S +0.4, AR_M +0.8, AR_L +0.5, so same result is false as printed (AP/AP_S/AP_M/AP_L/AR1 are equal). 2) Speedup: 57.1/6.2=9.21 and 162.3/15.8=10.27, neither equals the claimed 6.1. 3) Internal consistency: FPS x Time should be 1000; the W row gives 902.2 (implied 63.29 FPS from 15.8 ms) and W+D gives 914.9 (implied 58.48 FPS from 17.1 ms), versus 997.4-1006.3 for the other six rows, far outside one-decimal rounding. 4) Fastest: 71.9 FPS (Fast) exceeds 69.0 FPS (TorchVision), contradicting most-efficient/faster-than-Fast wording. Direction of Cluster-W being much faster than slow Weighted-NMS survives, but the exact equivalence, exact speedup, and two rows' speed numbers as printed cannot all be true.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** For the weighted-coordinates variant, the paper says it has the same result as Weighted-NMS and is 6.1 times faster. Its own YOLO v3 table shows 7 of 12 accuracy/recall metrics differ (for example AR100 63.0 versus 63.8 and AR for medium objects 68.3 versus 69.1; only headline AP is identical at 43.6). The speedup from the printed numbers is 9.21x by frames per second (57.1/6.2) or 10.27x by time (162.3/15.8), never 6.1x. The two recommended rows also break the table's own frames-times-time relation: 57.1 x 15.8 = 902.2 and 53.5 x 17.1 = 914.9, while the other six rows give about 997-1006, so at least one printed number in each of those rows is wrong. Separately, the text calls the TorchVision original method the most efficient and faster than Fast suppression, but the Fast row is faster (71.9 FPS, 13.9 ms versus 69.0 FPS, 14.5 ms).
  - **Anchor (Cluster-NMS section, weighted coordinates paragraph, `text`, `parsed/paper.md`):**
    > Cluster-NMS$_W$ has the same result with Weighted-NMS as well as 6.1 times faster efficiency, and Cluster-NMS$_{W+D}$ contributes to consistent improvements in both AP and AR (see Table \ref{tab:yolonms}).
  - **Anchor (Experimental Results, YOLO v3 subsection, `text`, `parsed/paper.md`):**
    > Our Cluster-NMS$_W$ can guarantee the same results with Weighted-NMS, but is much more efficient.
  - **Anchor (Experimental Results, YOLO v3 subsection, `text`, `parsed/paper.md`):**
    > We note that original NMS (TorchVision) is the most efficient due to CUDA implementation and engineering acceleration in TorchVision.
  - **Anchor (Cluster-NMS section, `text`, `parsed/paper.md`):**
    > TorchVision NMS is faster than Fast NMS and our Cluster-NMS (see Table \ref{tab:yolonms}), due to engineering accelerations.
  - **Anchor (YOLO v3 table, Weighted-NMS row, `table`, `parsed/paper.md`):**
    > |  |  | Weighted-NMS |  | 6.2 | 162.3 |  | 43.6 | \bf{63.4} | 47.4 |  | \bf{29.0} | 48.9 | 53.7 |  | \bf{34.9} | 58.1 | 63.0 |  | 47.6 | 68.3 | 75.5 |
  - **Anchor (YOLO v3 table, Cluster-NMS W row, `table`, `parsed/paper.md`):**
    > |  |  | Cluster-NMS$_W$ |  | 57.1 | 15.8 |  | 43.6 | 63.3 | 47.5 |  | \bf{29.0} | 48.9 | 53.7 |  | \bf{34.9} | 58.4 | 63.8 |  | 48.0 | 69.1 | 76.0 |
  - **Anchor (YOLO v3 table, Cluster-NMS W+D row, `table`, `parsed/paper.md`):**
    > |  |  | Cluster-NMS$_{W+D}$ |  | 53.5 | 17.1 |  | \bf{43.8} | 63.0 | \bf{47.9} |  | \bf{29.0} | \bf{49.0} | \bf{54.0} |  | \bf{34.9} | \bf{58.8} | \bf{64.6} |  | \bf{48.7} | \bf{69.8} | \bf{77.1} |
  - **Anchor (YOLO v3 table, Fast row, `table`, `parsed/paper.md`):**
    > | \multirow{8}{*}{YOLO v3} |  | Fast NMS |  | \bf{71.9} | \bf{13.9} |  | 42.7 | 63.0 | 45.8 |  | 27.9 | 47.8 | 53.2 |  | 34.7 | 56.4 | 60.1 |  | 44.7 | 64.8 | 73.4 |
  - **Anchor (YOLO v3 table, TorchVision original row, `table`, `parsed/paper.md`):**
    > |  |  | Original NMS (TorchVision) |  | 69.0 | 14.5 |  | 43.2 | 63.2 | 46.5 |  | 28.3 | 48.4 | 53.7 |  | 34.7 | 57.7 | 62.7 |  | 46.9 | 67.8 | 75.8 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed; no footnote, Discussion or appendix passage reconciles the statements with Table 5. The paper twice claims the same result as Weighted-NMS and cites Table 5 for a 6.1x speedup, but 7 of 12 printed metrics differ (e.g. AR100 63.0 vs 63.8, AR_M 68.3 vs 69.1; only headline AP is identical at 43.6). The printed speedup is 57.1/6.2 = 9.21x by FPS or 162.3/15.8 = 10.27x by time, never 6.1x. The W and W+D rows also break the table's own FPS x Time ~ 1000 relation (902.2 and 914.9 vs about 997-1006 for the other six rows), so at least one printed speed number in each is wrong. Fast NMS (71.9 FPS) is faster than TorchVision Original (69.0 FPS), contradicting the most-efficient and faster-than-Fast wording. The direction (much faster than slow Weighted-NMS) survives, but the exact equivalence, exact speedup and two rows' speed numbers as printed cannot all be true.
  - **Anchor (Cluster-NMS section, weighted coordinates paragraph, `text`, `parsed/paper.md`):**
    > Cluster-NMS$_W$ has the same result with Weighted-NMS as well as 6.1 times faster efficiency, and Cluster-NMS$_{W+D}$ contributes to consistent improvements in both AP and AR (see Table \ref{tab:yolonms}).
  - **Anchor (Experimental Results, YOLO v3 subsection, `text`, `parsed/paper.md`):**
    > Our Cluster-NMS$_W$ can guarantee the same results with Weighted-NMS, but is much more efficient.
  - **Anchor (Experimental Results, YOLO v3 subsection, `text`, `parsed/paper.md`):**
    > We note that original NMS (TorchVision) is the most efficient due to CUDA implementation and engineering acceleration in TorchVision.
  - **Anchor (Cluster-NMS section, `text`, `parsed/paper.md`):**
    > TorchVision NMS is faster than Fast NMS and our Cluster-NMS (see Table \ref{tab:yolonms}), due to engineering accelerations.
  - **Anchor (YOLO v3 table, Weighted-NMS row, `table`, `parsed/paper.md`):**
    > |  |  | Weighted-NMS |  | 6.2 | 162.3 |  | 43.6 | \bf{63.4} | 47.4 |  | \bf{29.0} | 48.9 | 53.7 |  | \bf{34.9} | 58.1 | 63.0 |  | 47.6 | 68.3 | 75.5 |
  - **Anchor (YOLO v3 table, Cluster-NMS W row, `table`, `parsed/paper.md`):**
    > |  |  | Cluster-NMS$_W$ |  | 57.1 | 15.8 |  | 43.6 | 63.3 | 47.5 |  | \bf{29.0} | 48.9 | 53.7 |  | \bf{34.9} | 58.4 | 63.8 |  | 48.0 | 69.1 | 76.0 |
  - **Anchor (YOLO v3 table, Cluster-NMS W+D row, `table`, `parsed/paper.md`):**
    > |  |  | Cluster-NMS$_{W+D}$ |  | 53.5 | 17.1 |  | \bf{43.8} | 63.0 | \bf{47.9} |  | \bf{29.0} | \bf{49.0} | \bf{54.0} |  | \bf{34.9} | \bf{58.8} | \bf{64.6} |  | \bf{48.7} | \bf{69.8} | \bf{77.1} |
  - **Anchor (YOLO v3 table, Fast row, `table`, `parsed/paper.md`):**
    > | \multirow{8}{*}{YOLO v3} |  | Fast NMS |  | \bf{71.9} | \bf{13.9} |  | 42.7 | 63.0 | 45.8 |  | 27.9 | 47.8 | 53.2 |  | 34.7 | 56.4 | 60.1 |  | 44.7 | 64.8 | 73.4 |
  - **Anchor (YOLO v3 table, TorchVision original row, `table`, `parsed/paper.md`):**
    > |  |  | Original NMS (TorchVision) |  | 69.0 | 14.5 |  | 43.2 | 63.2 | 46.5 |  | 28.3 | 48.4 | 53.7 |  | 34.7 | 57.7 | 62.7 |  | 46.9 | 67.8 | 75.8 |

### [HIGH] Consistent AP and AR claim overstates mixed, missing, and very small single-run differences (`tkt_6ed52a136c61`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The abstract says the new training loss gives consistent AP and AR improvements over older losses. Holding the suppression method fixed, YOLACT recall at 100 boxes is unchanged (+0.0) and recall for small and medium objects falls (-0.8 and -0.7); BlendMask-RT accuracy for small objects falls (-0.3); Faster R-CNN accuracy for small objects falls (-0.4), which the discussion itself acknowledges for small/medium objects. The YOLO v3, SSD and Faster R-CNN tables report only AP/AP75-type columns with no recall columns at all, so the AR half of the claim is unreported for three of five models. The remaining headline AP margins over the nearest predecessor are +0.2 to +0.6 from single runs with no repeated-run spread reported, smaller than the paper's own 0.7 AP gap between the released and re-trained Smooth-l1 YOLACT models. The main AP ranking is positive in each table, so this weakens the consistent/AR wording rather than reversing the AP direction.

**Evidence Anchors:**
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> The training of deep models using CIoU loss results in consistent AP and AR improvements in comparison to widely adopted $\ell_n$-norm loss and IoU-based loss.
- **Location:** Discussion (`text`, file `parsed/paper.md`)
> One may notice that CIoU loss yields lower metrics for small objects by Faster-RCNN (Table \ref{table:faster-rcnn-cocoval}), small&median objects by YOLACT (Table \ref{tab:clusternms1}) and small objects by BlendMask-RT (Table \ref{tab:blendsegmentation}).
- **Location:** Experimental Results, YOLACT subsection (`text`, file `parsed/paper.md`)
> One may notice that our re-trained YOLACT model using Smooth-$\ell_1$ loss is a little inferior to the results reported in their original paper \cite{yolact}.
- **Location:** Experimental Results, YOLACT subsection (`text`, file `parsed/paper.md`)
> This is because batchsize in \cite{yolact} is set as 8, which causes out of memory on our GTX 1080Ti GPU.
- **Location:** YOLO v3 VOC table header (AP/AP75 only) (`table`, file `parsed/paper.md`)
> | \raisebox{-1.5ex}{Loss / Evaluation} | AP |  |  | AP75 |  |
- **Location:** SSD table header (AP/AP75 only) (`table`, file `parsed/paper.md`)
> | {Loss / Evaluation} | AP | AP$_{75}$ |
- **Location:** Table 1 first row (Smooth-l1, Fast) (`table`, file `parsed/paper.md`)
> |  |  | Smooth-$\ell_1$ |  | Fast NMS |  | {\bf 30.6} | {\bf 32.7} |  | 29.1 | 47.4 | 30.5 |  | 9.4 | 32.0 | 48.5 |  | 27.5 | 39.2 | 40.3 |  | 18.8 | 44.7 | 59.8 |
- **Location:** Table 1 second row (CIoU, Fast) (`table`, file `parsed/paper.md`)
> | \cline{3-24} |  | \multirow{5}{*}{$\calL_{CIoU}$} |  | Fast NMS |  | {\bf 30.6} | {\bf 32.7} |  | 29.6 | 48.1 | 30.9 |  | 9.4 | 32.0 | 49.7 |  | 27.6 | 39.3 | 40.3 |  | 18.0 | 44.0 | 60.8 |

**Math / Logic Trace:**

Fixed-suppression differences computed from hardcoded table values: YOLACT CIoU minus Smooth-l1 AP +0.5, AR100 +0.0, AR_S -0.8, AR_M -0.7; BlendMask-RT CIoU minus GIoU AP +0.5, AR100 +0.2, AP_S -0.3; SSD CIoU minus DIoU AP +0.2, AP75 +0.7; Faster R-CNN CIoU minus DIoU AP +0.6, AP_S -0.4. The VOC, SSD and Faster R-CNN tables have no AR columns (headers shown in anchors/script notes), so AR consistency is unreported there. Released minus re-trained Smooth-l1 YOLACT AP with Fast suppression is 29.8-29.1=+0.7, larger than the +0.5 AP attributed to CIoU in the re-trained comparison, and no seed/repeat spread is reported anywhere in the tables, so +0.2 to +0.6 single-run margins cannot by themselves establish a consistent improvement. No significance test is claimed here because no variance is printed; the flaw is presenting ties, falls, missing recall, and sub-0.7 single-run margins under a consistent AP-and-AR headline.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The abstract says the new training loss gives consistent AP and AR improvements over older losses. Holding the suppression method fixed, YOLACT recall at 100 boxes is unchanged (+0.0) and recall for small and medium objects falls (-0.8 and -0.7); BlendMask-RT accuracy for small objects falls (-0.3); Faster R-CNN accuracy for small objects falls (-0.4), which the discussion itself acknowledges for small/medium objects. The YOLO v3, SSD and Faster R-CNN tables report only AP/AP75-type columns with no recall columns at all, so the AR half of the claim is unreported for three of five models. The remaining headline AP margins over the nearest predecessor are +0.2 to +0.6 from single runs with no repeated-run spread reported, smaller than the paper's own 0.7 AP gap between the released and re-trained Smooth-l1 YOLACT models. The main AP ranking is positive in each table, so this weakens the consistent/AR wording rather than reversing the AP direction.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > The training of deep models using CIoU loss results in consistent AP and AR improvements in comparison to widely adopted $\ell_n$-norm loss and IoU-based loss.
  - **Anchor (Discussion, `text`, `parsed/paper.md`):**
    > One may notice that CIoU loss yields lower metrics for small objects by Faster-RCNN (Table \ref{table:faster-rcnn-cocoval}), small&median objects by YOLACT (Table \ref{tab:clusternms1}) and small objects by BlendMask-RT (Table \ref{tab:blendsegmentation}).
  - **Anchor (Experimental Results, YOLACT subsection, `text`, `parsed/paper.md`):**
    > One may notice that our re-trained YOLACT model using Smooth-$\ell_1$ loss is a little inferior to the results reported in their original paper \cite{yolact}.
  - **Anchor (Experimental Results, YOLACT subsection, `text`, `parsed/paper.md`):**
    > This is because batchsize in \cite{yolact} is set as 8, which causes out of memory on our GTX 1080Ti GPU.
  - **Anchor (YOLO v3 VOC table header (AP/AP75 only), `table`, `parsed/paper.md`):**
    > | \raisebox{-1.5ex}{Loss / Evaluation} | AP |  |  | AP75 |  |
  - **Anchor (SSD table header (AP/AP75 only), `table`, `parsed/paper.md`):**
    > | {Loss / Evaluation} | AP | AP$_{75}$ |
  - **Anchor (Table 1 first row (Smooth-l1, Fast), `table`, `parsed/paper.md`):**
    > |  |  | Smooth-$\ell_1$ |  | Fast NMS |  | {\bf 30.6} | {\bf 32.7} |  | 29.1 | 47.4 | 30.5 |  | 9.4 | 32.0 | 48.5 |  | 27.5 | 39.2 | 40.3 |  | 18.8 | 44.7 | 59.8 |
  - **Anchor (Table 1 second row (CIoU, Fast), `table`, `parsed/paper.md`):**
    > | \cline{3-24} |  | \multirow{5}{*}{$\calL_{CIoU}$} |  | Fast NMS |  | {\bf 30.6} | {\bf 32.7} |  | 29.6 | 48.1 | 30.9 |  | 9.4 | 32.0 | 49.7 |  | 27.6 | 39.3 | 40.3 |  | 18.0 | 44.0 | 60.8 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed in the calibrated form stated in the ticket. The abstract and conclusion claim consistent AP and AR improvements, but holding suppression fixed YOLACT AR100 is unchanged (+0.0) with AR_S -0.8 and AR_M -0.7, BlendMask-RT AP_S falls -0.3, and Faster R-CNN AP_S falls -0.4 (CIoU minus DIoU). The Discussion acknowledges lower small/medium metrics yet retains the superiority/consistent framing and does not address the missing recall evidence: the YOLO v3 VOC, SSD and Faster R-CNN tables report only AP/AP75-type columns with no AR columns, so the AR half is unreported for three of five models. The remaining AP margins over the nearest predecessor are +0.2 to +0.6 from single runs with no repeated-run spread reported; the paper's own +0.7 AP gap between released and retrained Smooth-l1 YOLACT (batchsize 8 vs 4) shows protocol/run differences at a scale exceeding the +0.5 attributed to CIoU, used here only as a scale indicator. The main AP ranking is positive in each table, so this weakens the consistent AP-and-AR wording rather than reversing the AP direction, as the ticket states.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > The training of deep models using CIoU loss results in consistent AP and AR improvements in comparison to widely adopted $\ell_n$-norm loss and IoU-based loss.
  - **Anchor (Conclusion, `text`, `parsed/paper.md`):**
    > Comprehensive experiments have validated that the proposed methods contribute to consistent improvements of AP and AR, and the high efficiency of Cluster-NMS can guarantee the real-time inference.
  - **Anchor (Discussion, `text`, `parsed/paper.md`):**
    > One may notice that CIoU loss yields lower metrics for small objects by Faster-RCNN (Table \ref{table:faster-rcnn-cocoval}), small&median objects by YOLACT (Table \ref{tab:clusternms1}) and small objects by BlendMask-RT (Table \ref{tab:blendsegmentation}).
  - **Anchor (Experimental Results, YOLACT subsection, `text`, `parsed/paper.md`):**
    > One may notice that our re-trained YOLACT model using Smooth-$\ell_1$ loss is a little inferior to the results reported in their original paper \cite{yolact}.
  - **Anchor (Experimental Results, YOLACT subsection, `text`, `parsed/paper.md`):**
    > This is because batchsize in \cite{yolact} is set as 8, which causes out of memory on our GTX 1080Ti GPU.
  - **Anchor (YOLO v3 VOC table header (AP/AP75 only), `table`, `parsed/paper.md`):**
    > | \raisebox{-1.5ex}{Loss / Evaluation} | AP |  |  | AP75 |  |
  - **Anchor (SSD table header (AP/AP75 only), `table`, `parsed/paper.md`):**
    > | {Loss / Evaluation} | AP | AP$_{75}$ |
  - **Anchor (Faster R-CNN table header (AP columns only, no AR), `table`, `parsed/paper.md`):**
    > | \multirow{2}{*}{Loss / Evaluation} | \multirow{2}{*}{AP} | \multirow{2}{*}{AP$_{75}$} | \multirow{2}{*}{AP$_S$} | \multirow{2}{*}{AP$_M$} | \multirow{2}{*}{AP$_L$} |
  - **Anchor (Table 1 first row (Smooth-l1, Fast), `table`, `parsed/paper.md`):**
    > |  |  | Smooth-$\ell_1$ |  | Fast NMS |  | {\bf 30.6} | {\bf 32.7} |  | 29.1 | 47.4 | 30.5 |  | 9.4 | 32.0 | 48.5 |  | 27.5 | 39.2 | 40.3 |  | 18.8 | 44.7 | 59.8 |
  - **Anchor (Table 1 second row (CIoU, Fast), `table`, `parsed/paper.md`):**
    > | \cline{3-24} |  | \multirow{5}{*}{$\calL_{CIoU}$} |  | Fast NMS |  | {\bf 30.6} | {\bf 32.7} |  | 29.6 | 48.1 | 30.9 |  | 9.4 | 32.0 | 49.7 |  | 27.6 | 39.3 | 40.3 |  | 18.0 | 44.0 | 60.8 |
  - **Anchor (Table 3 first row (GIoU, Fast), `table`, `parsed/paper.md`):**
    > |  |  | $\mathcal{L}_{GIoU}$ |  | Fast NMS |  | {\bf 42.7} | {\bf 23.4} |  | 34.4 | 54.3 | 36.3 |  | {\bf14.4} | 38.3 | 51.9 |  | 29.3 | 45.2 | 46.8 |  | 25.6 | 53.0 | 63.4 |
  - **Anchor (Table 3 second row (CIoU, Fast), `table`, `parsed/paper.md`):**
    > | \cline{3-24} |  | \multirow{5}{*}{$\mathcal{L}_{CIoU}$} |  | Fast NMS |  | {\bf 42.7} | {\bf 23.4} |  | 34.9 | 55.2 | 37.0 |  | 14.1 | 38.9 | 51.9 |  | 29.6 | 45.3 | 47.0 |  | 25.5 | 53.2 | 63.8 |
  - **Anchor (Faster R-CNN table, DIoU row, `table`, `parsed/paper.md`):**
    > | $\calL_{DIoU}$ | 38.1 | 41.1 | 21.7 | 41.2 | 50.3 |
  - **Anchor (Faster R-CNN table, CIoU row, `table`, `parsed/paper.md`):**
    > | $\calL_{CIoU}$ | 38.7 | 42.0 | 21.3 | 41.9 | 51.5 |

### [MEDIUM] SSD improvement claimed in text has no NMS rows, scores, or timings in its table (`tkt_6df55ee6f8fa`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The SSD section says its table reports both accuracy and an evaluation of suppression methods, and then states that the W+D variant leads to significant accuracy improvements while efficiency is maintained. The printed SSD table, whose caption also promises loss-function and suppression-method evaluation, contains only three columns (loss, AP, AP75) and four loss rows. There is no W+D or any other suppression-method row, and no speed or time column at all. The SSD loss comparison in that table is present, but the SSD suppression-method improvement and its efficiency claim have no presented evidence.

**Evidence Anchors:**
- **Location:** Experimental Results, SSD subsection (`text`, file `parsed/paper.md`)
> Table \ref{table:SSD-VOC} gives the quantitative comparison, in which AP metrics based on IoU and evaluation of NMS methods are reported.
- **Location:** Experimental Results, SSD subsection (`text`, file `parsed/paper.md`)
> As for NMS, Cluster-NMS$_{W+D}$ leads to significant improvements in AP metrics, and its efficiency is still well maintained.
- **Location:** SSD table caption (`table`, file `parsed/paper.md`)
> ### table_6: Quantitative comparison of SSD \cite{SSD} for evaluating different loss functions and NMS methods. The results are reported on the test set of PASCAL VOC 2007.
- **Location:** SSD table header (`table`, file `parsed/paper.md`)
> | {Loss / Evaluation} | AP | AP$_{75}$ |
- **Location:** SSD table last row (CIoU loss) (`table`, file `parsed/paper.md`)
> | $\calL_{CIoU}$ | 51.5 | 56.4 |

**Math / Logic Trace:**

Enumerating the printed SSD table as hardcoded in the verification script: columns are exactly [Loss / Evaluation, AP, AP75]; rows are exactly the IoU, GIoU, DIoU and CIoU loss rows (51.0/54.7, 51.1/55.4, 51.3/55.7, 51.5/56.4). A label search finds zero rows naming any NMS/Cluster/W+D method and zero FPS/Time columns. Hence neither the significant-improvement sentence nor the efficiency-maintained sentence for SSD can be checked against, or derived from, the table the text points to.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The SSD section says its table reports both accuracy and an evaluation of suppression methods, and then states that the W+D variant leads to significant accuracy improvements while efficiency is maintained. The printed SSD table, whose caption also promises loss-function and suppression-method evaluation, contains only three columns (loss, AP, AP75) and four loss rows. There is no W+D or any other suppression-method row, and no speed or time column at all. The SSD loss comparison in that table is present, but the SSD suppression-method improvement and its efficiency claim have no presented evidence.
  - **Anchor (Experimental Results, SSD subsection, `text`, `parsed/paper.md`):**
    > Table \ref{table:SSD-VOC} gives the quantitative comparison, in which AP metrics based on IoU and evaluation of NMS methods are reported.
  - **Anchor (Experimental Results, SSD subsection, `text`, `parsed/paper.md`):**
    > As for NMS, Cluster-NMS$_{W+D}$ leads to significant improvements in AP metrics, and its efficiency is still well maintained.
  - **Anchor (SSD table caption, `table`, `parsed/paper.md`):**
    > ### table_6: Quantitative comparison of SSD \cite{SSD} for evaluating different loss functions and NMS methods. The results are reported on the test set of PASCAL VOC 2007.
  - **Anchor (SSD table header, `table`, `parsed/paper.md`):**
    > | {Loss / Evaluation} | AP | AP$_{75}$ |
  - **Anchor (SSD table last row (CIoU loss), `table`, `parsed/paper.md`):**
    > | $\calL_{CIoU}$ | 51.5 | 56.4 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed after checking the SSD text, Table 6, the Discussion, footnotes and appendices. The text says Table 6 reports an evaluation of NMS methods and states that Cluster-NMS_W+D leads to significant AP improvements with efficiency maintained, and the caption also promises loss-function and NMS-method evaluation. The printed table has only three columns (Loss / Evaluation, AP, AP75) and four loss rows (IoU, GIoU, DIoU, CIoU), with no NMS-method row and no FPS/Time column anywhere. The SSD loss comparison is present, but the SSD suppression-method improvement and efficiency claims have no presented evidence in the table the text points to.
  - **Anchor (Experimental Results, SSD subsection, `text`, `parsed/paper.md`):**
    > Table \ref{table:SSD-VOC} gives the quantitative comparison, in which AP metrics based on IoU and evaluation of NMS methods are reported.
  - **Anchor (Experimental Results, SSD subsection, `text`, `parsed/paper.md`):**
    > As for NMS, Cluster-NMS$_{W+D}$ leads to significant improvements in AP metrics, and its efficiency is still well maintained.
  - **Anchor (SSD table caption, `table`, `parsed/paper.md`):**
    > ### table_6: Quantitative comparison of SSD \cite{SSD} for evaluating different loss functions and NMS methods. The results are reported on the test set of PASCAL VOC 2007.
  - **Anchor (SSD table header, `table`, `parsed/paper.md`):**
    > | {Loss / Evaluation} | AP | AP$_{75}$ |
  - **Anchor (SSD table last row (CIoU loss), `table`, `parsed/paper.md`):**
    > | $\calL_{CIoU}$ | 51.5 | 56.4 |

### [MEDIUM] SSD text reports suppression-method results that the SSD table does not contain (`tkt_4cd00d9e65c4`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `code_table_mismatch`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The SSD subsection says its table reports both the loss comparison and an evaluation of suppression methods, and then states that the authors' Cluster-NMS variant leads to significant improvements while keeping efficiency. The SSD table itself contains exactly four rows, one for each training loss, and no row, score or timing for any suppression method. The claimed suppression improvement for SSD is therefore asserted in the text with no supporting numbers in the cited table. The four loss rows themselves are intact, so this does not by itself overturn the SSD loss comparison.

**Evidence Anchors:**
- **Location:** Object Detection, SSD subsection (what the SSD table is said to report) (`text`, file `parsed/paper.md`)
> Table \ref{table:SSD-VOC} gives the quantitative comparison, in which AP metrics based on IoU and evaluation of NMS methods are reported.
- **Location:** Object Detection, SSD subsection (suppression-method claim) (`text`, file `parsed/paper.md`)
> As for NMS, Cluster-NMS$_{W+D}$ leads to significant improvements in AP metrics, and its efficiency is still well maintained.
- **Location:** SSD results table caption (PASCAL VOC 2007) (`table`, file `parsed/paper.md`)
> ### table_6: Quantitative comparison of SSD \cite{SSD} for evaluating different loss functions and NMS methods. The results are reported on the test set of PASCAL VOC 2007.
- **Location:** SSD results table, IoU-loss row (`table`, file `parsed/paper.md`)
> | $\calL_{IoU}$ | 51.0 | 54.7 |
- **Location:** SSD results table, GIoU-loss row (`table`, file `parsed/paper.md`)
> | $\calL_{GIoU}$ | 51.1 | 55.4 |
- **Location:** SSD results table, DIoU-loss row (`table`, file `parsed/paper.md`)
> | $\calL_{DIoU}$ | 51.3 | 55.7 |
- **Location:** SSD results table, CIoU-loss row (`table`, file `parsed/paper.md`)
> | $\calL_{CIoU}$ | 51.5 | 56.4 |

**Math / Logic Trace:**

Enumerate the printed SSD table: it has four data rows (IoU loss 51.0/54.7, GIoU loss 51.1/55.4, DIoU loss 51.3/55.7, CIoU loss 51.5/56.4 in AP/AP75). None names Cluster-NMS or any other suppression method, and no timing/efficiency value for a suppression method is printed. The verification script hardcodes those four printed rows and counts suppression-method rows: 0 of 4. Hence the sentences claiming that the table reports a suppression-method evaluation and that Cluster-NMS with the distance factor significantly improves SSD AP at maintained efficiency have no corresponding evidence in the table they cite.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The SSD subsection says its table reports both the loss comparison and an evaluation of suppression methods, and then states that the authors' Cluster-NMS variant leads to significant improvements while keeping efficiency. The SSD table itself contains exactly four rows, one for each training loss, and no row, score or timing for any suppression method. The claimed suppression improvement for SSD is therefore asserted in the text with no supporting numbers in the cited table. The four loss rows themselves are intact, so this does not by itself overturn the SSD loss comparison.
  - **Anchor (Object Detection, SSD subsection (what the SSD table is said to report), `text`, `parsed/paper.md`):**
    > Table \ref{table:SSD-VOC} gives the quantitative comparison, in which AP metrics based on IoU and evaluation of NMS methods are reported.
  - **Anchor (Object Detection, SSD subsection (suppression-method claim), `text`, `parsed/paper.md`):**
    > As for NMS, Cluster-NMS$_{W+D}$ leads to significant improvements in AP metrics, and its efficiency is still well maintained.
  - **Anchor (SSD results table caption (PASCAL VOC 2007), `table`, `parsed/paper.md`):**
    > ### table_6: Quantitative comparison of SSD \cite{SSD} for evaluating different loss functions and NMS methods. The results are reported on the test set of PASCAL VOC 2007.
  - **Anchor (SSD results table, IoU-loss row, `table`, `parsed/paper.md`):**
    > | $\calL_{IoU}$ | 51.0 | 54.7 |
  - **Anchor (SSD results table, GIoU-loss row, `table`, `parsed/paper.md`):**
    > | $\calL_{GIoU}$ | 51.1 | 55.4 |
  - **Anchor (SSD results table, DIoU-loss row, `table`, `parsed/paper.md`):**
    > | $\calL_{DIoU}$ | 51.3 | 55.7 |
  - **Anchor (SSD results table, CIoU-loss row, `table`, `parsed/paper.md`):**
    > | $\calL_{CIoU}$ | 51.5 | 56.4 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. The SSD text and table caption promise both loss and suppression-method (NMS) evaluations and claim Cluster-NMS_W+D significantly improves SSD AP at maintained efficiency. The printed SSD table contains exactly four rows, one per training loss (IoU 51.0/54.7, GIoU 51.1/55.4, DIoU 51.3/55.7, CIoU 51.5/56.4), with no suppression-method row, score or timing anywhere in the SSD subsection or table. The four loss rows are intact, matching the ticket's minor impact rating.
  - **Anchor (Object Detection, SSD subsection (what the SSD table is said to report), `text`, `parsed/paper.md`):**
    > Table \ref{table:SSD-VOC} gives the quantitative comparison, in which AP metrics based on IoU and evaluation of NMS methods are reported.
  - **Anchor (Object Detection, SSD subsection (suppression-method claim), `text`, `parsed/paper.md`):**
    > As for NMS, Cluster-NMS$_{W+D}$ leads to significant improvements in AP metrics, and its efficiency is still well maintained.
  - **Anchor (SSD results table caption (PASCAL VOC 2007), `table`, `parsed/paper.md`):**
    > ### table_6: Quantitative comparison of SSD \cite{SSD} for evaluating different loss functions and NMS methods. The results are reported on the test set of PASCAL VOC 2007.
  - **Anchor (SSD results table, IoU-loss row, `table`, `parsed/paper.md`):**
    > | $\calL_{IoU}$ | 51.0 | 54.7 |
  - **Anchor (SSD results table, GIoU-loss row, `table`, `parsed/paper.md`):**
    > | $\calL_{GIoU}$ | 51.1 | 55.4 |
  - **Anchor (SSD results table, DIoU-loss row, `table`, `parsed/paper.md`):**
    > | $\calL_{DIoU}$ | 51.3 | 55.7 |
  - **Anchor (SSD results table, CIoU-loss row, `table`, `parsed/paper.md`):**
    > | $\calL_{CIoU}$ | 51.5 | 56.4 |

### [MEDIUM] Simulation update adds the loss gradient instead of subtracting it (`tkt_b0a7c1364203`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The simulation algorithm defines its update symbol as the gradient of the loss, then moves each box by adding that gradient (scaled by a positive step size and a positive overlap factor), while the text calls the procedure gradient descent. Adding the gradient climbs uphill, away from the target, so the equations as printed cannot produce the converging regressions shown in the figures. The authors' code presumably used the correct downhill sign, but a reader implementing the printed algorithm literally gets divergence instead of the reported simulation.

**Evidence Anchors:**
- **Location:** Simulation Experiment (procedure called gradient descent) (`text`, file `parsed/paper.md`)
> Then given a loss function $\mathcal{L}$, we can simulate the procedure of bounding box regression for each case using stochastic gradient descent algorithm.
- **Location:** Simulation Experiment, Algorithm 1 (gradient definition) (`text`, file `parsed/paper.md`)
> \State{\!\!\!\! $\nabla \mathcal{B}_{n,s}^{t-1}$ is gradient of $\mathcal{L}(\mathcal{B}_{n,s}^{t-1},\mathcal{B}^{gt}_i)$ w.r.t. $\mathcal{B}_{n,s}^{t-1}$}
- **Location:** Simulation Experiment, Algorithm 1 (update rule) (`text`, file `parsed/paper.md`)
> \State{$\mathcal{B}_{n,s}^{t}=\mathcal{B}_{n,s}^{t-1}+\eta(2-IoU_{n,s}^{t-1})\nabla \mathcal{B}_{n,s}^{t-1}$}
- **Location:** Simulation Experiment (update equation in text) (`text`, file `parsed/paper.md`)
> \mathcal{B}_{i}^{t}=\mathcal{B}_{i}^{t-1}+\eta(2-IoU_{i}^{t-1})\nabla \mathcal{B}_{i}^{t-1},
- **Location:** Simulation Experiment (gradient definition in text) (`text`, file `parsed/paper.md`)
> where $\mathcal{B}_i^t$ is the predicted box at iteration $t$, $\nabla \mathcal{B}_i^{t-1}$ denotes the gradient of loss $\mathcal{L}$ w.r.t. $\mathcal{B}_i^{t-1}$ at iteration $t-1$, and $\eta$ is the learning rate.

**Math / Logic Trace:**

Minimizing a loss L by gradient descent requires the step B_new = B - eta * (positive factor) * grad(L), because the gradient points uphill. The paper defines nabla B as the gradient of L with respect to B and then writes B^t = B^{t-1} + eta*(2-IoU)*nabla B^{t-1} with eta>0 and (2-IoU)>0, i.e. the uphill step, while calling the procedure stochastic gradient descent. The verification script illustrates the sign condition with the paper's own constants (target at 10, start 3 units away within the radius-3 circle, eta=0.1, non-overlap factor 2): the printed plus-gradient step raises a quadratic loss from 9.00 to 17.64, whereas the descent step lowers it to 3.24. The conclusion is sign-only and holds for any differentiable loss: as written, Algorithm 1 maximizes rather than minimizes the loss it is meant to simulate.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The simulation algorithm defines its update symbol as the gradient of the loss, then moves each box by adding that gradient (scaled by a positive step size and a positive overlap factor), while the text calls the procedure gradient descent. Adding the gradient climbs uphill, away from the target, so the equations as printed cannot produce the converging regressions shown in the figures. The authors' code presumably used the correct downhill sign, but a reader implementing the printed algorithm literally gets divergence instead of the reported simulation.
  - **Anchor (Simulation Experiment (procedure called gradient descent), `text`, `parsed/paper.md`):**
    > Then given a loss function $\mathcal{L}$, we can simulate the procedure of bounding box regression for each case using stochastic gradient descent algorithm.
  - **Anchor (Simulation Experiment, Algorithm 1 (gradient definition), `text`, `parsed/paper.md`):**
    > \State{\!\!\!\! $\nabla \mathcal{B}_{n,s}^{t-1}$ is gradient of $\mathcal{L}(\mathcal{B}_{n,s}^{t-1},\mathcal{B}^{gt}_i)$ w.r.t. $\mathcal{B}_{n,s}^{t-1}$}
  - **Anchor (Simulation Experiment, Algorithm 1 (update rule), `text`, `parsed/paper.md`):**
    > \State{$\mathcal{B}_{n,s}^{t}=\mathcal{B}_{n,s}^{t-1}+\eta(2-IoU_{n,s}^{t-1})\nabla \mathcal{B}_{n,s}^{t-1}$}
  - **Anchor (Simulation Experiment (update equation in text), `text`, `parsed/paper.md`):**
    > \mathcal{B}_{i}^{t}=\mathcal{B}_{i}^{t-1}+\eta(2-IoU_{i}^{t-1})\nabla \mathcal{B}_{i}^{t-1},
  - **Anchor (Simulation Experiment (gradient definition in text), `text`, `parsed/paper.md`):**
    > where $\mathcal{B}_i^t$ is the predicted box at iteration $t$, $\nabla \mathcal{B}_i^{t-1}$ denotes the gradient of loss $\mathcal{L}$ w.r.t. $\mathcal{B}_i^{t-1}$ at iteration $t-1$, and $\eta$ is the learning rate.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified as written. Both Algorithm 1 and the simulation text define the nabla symbol as the gradient of the loss with respect to the box and write the next box as the current box plus eta times (2-IoU) times that gradient, while calling the procedure stochastic gradient descent. The learning rate eta is positive in the printed schedule and (2-IoU) is positive for IoU in [0,1], so the printed step is uphill/ascent; descent requires subtracting the gradient. The figures presumably used a correct implementation, so the impact is minor, exactly as the ticket states, but a literal implementation of the printed algorithm diverges.
  - **Anchor (Simulation Experiment (procedure called gradient descent), `text`, `parsed/paper.md`):**
    > Then given a loss function $\mathcal{L}$, we can simulate the procedure of bounding box regression for each case using stochastic gradient descent algorithm.
  - **Anchor (Simulation Experiment, Algorithm 1 (gradient definition), `text`, `parsed/paper.md`):**
    > \State{\!\!\!\! $\nabla \mathcal{B}_{n,s}^{t-1}$ is gradient of $\mathcal{L}(\mathcal{B}_{n,s}^{t-1},\mathcal{B}^{gt}_i)$ w.r.t. $\mathcal{B}_{n,s}^{t-1}$}
  - **Anchor (Simulation Experiment, Algorithm 1 (update rule), `text`, `parsed/paper.md`):**
    > \State{$\mathcal{B}_{n,s}^{t}=\mathcal{B}_{n,s}^{t-1}+\eta(2-IoU_{n,s}^{t-1})\nabla \mathcal{B}_{n,s}^{t-1}$}
  - **Anchor (Simulation Experiment (update equation in text), `text`, `parsed/paper.md`):**
    > \mathcal{B}_{i}^{t}=\mathcal{B}_{i}^{t-1}+\eta(2-IoU_{i}^{t-1})\nabla \mathcal{B}_{i}^{t-1},
  - **Anchor (Simulation Experiment (gradient definition in text), `text`, `parsed/paper.md`):**
    > where $\mathcal{B}_i^t$ is the predicted box at iteration $t$, $\nabla \mathcal{B}_i^{t-1}$ denotes the gradient of loss $\mathcal{L}$ w.r.t. $\mathcal{B}_i^{t-1}$ at iteration $t-1$, and $\eta$ is the learning rate.

### [LOW] Simulation behind the speed claim cannot be rebuilt exactly from the report (`tkt_a985655ffe15`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The synthetic experiment that motivates the new loss is reported only through figures: no numeric error table, no random seed, and no sampling formula are given for the 5,000 anchor positions, which are merely described as uniformly scattered or chosen. The two natural readings of 'uniform' inside the radius-3 circle give mean centre distances of 1.5 and 2.0, so the anchor distribution itself is ambiguous, and the final-error comparison is taken at a fixed 200 iterations under a decaying step size and an extra overlap-dependent step multiplier that is not part of any of the compared losses. The paper also notes that the rival GIoU loss would converge given sufficient iterations, so the 200-iteration snapshot is a protocol-dependent speed comparison that a reader cannot audit exactly.

**Evidence Anchors:**
- **Location:** Simulation Experiment, Algorithm 1 (anchor sampling description) (`text`, file `parsed/paper.md`)
> \newline $\mathbb{B}=\{\{\mathcal{B}_{n,s}\}_{s=1}^{S}\}_{n=1}^{N}$ is the set of anchor boxes at $N=5,000$ uniformly scattered points within the circular region with center $(10,10)$ and radius $3$, and $S=7\times 7$ covers $7$ scales and $7$ aspect ratios of anchor boxes.
- **Location:** Simulation Experiment (anchor sampling description in text) (`text`, file `parsed/paper.md`)
> (i) Distance: In the circular region centered at $(10,10)$ with radius 3, 5,000 points are uniformly chosen to place anchor boxes with 7 scales and 7 aspect ratios.
- **Location:** Simulation Experiment, Algorithm 1 (learning-rate schedule) (`text`, file `parsed/paper.md`)
> \State{$\eta = \begin{cases}0.1 &if\quad t<=0.8T \\0.01 &if\quad 0.8T<t<=0.9T \\0.001 &if\quad t>0.9T\end{cases}$}
- **Location:** Simulation Experiment (overlap-dependent step multiplier) (`text`, file `parsed/paper.md`)
> It is worth noting that in our implementation, the gradient is multiplied by $2-IoU_i^{t-1}$ to accelerate the convergence.
- **Location:** Simulation Experiment (200-iteration stopping point and figure-only curves) (`text`, file `parsed/paper.md`)
> For each loss function, the simulation experiment is terminated when reaching iteration $T=200$, and the error curves are shown in Fig. \ref{fig:1715ksampling}(b).
- **Location:** Limitations of IoU and GIoU Losses (rival loss converges with sufficient iterations) (`text`, file `parsed/paper.md`)
> GIoU loss would converge to good solution as long as running sufficient iterations with proper learning rates, but the convergence rate is indeed very slow.

**Math / Logic Trace:**

The printed protocol fixes 7x7x7x5000=1,715,000 cases (which checks out), step sizes 0.1/0.01/0.001 and an extra (2-IoU) multiplier ranging from 2 (no overlap) to 1 (perfect overlap), and stopping at T=200; it never states the sampling density or seed for the 5,000 positions in the radius-3 circle. Uniform-in-radius sampling on [0,3] has mean distance 3/2=1.5, while uniform-in-area sampling (density proportional to radius) has mean distance 2*3/3=2.0, a 0.5 difference in the very distance distribution the experiment varies. Outcomes are presented only as error curves and final-error maps at T=200, with no numeric table against which a rebuild could be checked, and the text concedes GIoU would converge with sufficient iterations. The verification script computes the two mean distances and the protocol constants from the printed values. The qualitative speed story may be robust, but the reported simulation is not exactly reproducible as specified.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The synthetic experiment that motivates the new loss is reported only through figures: no numeric error table, no random seed, and no sampling formula are given for the 5,000 anchor positions, which are merely described as uniformly scattered or chosen. The two natural readings of 'uniform' inside the radius-3 circle give mean centre distances of 1.5 and 2.0, so the anchor distribution itself is ambiguous, and the final-error comparison is taken at a fixed 200 iterations under a decaying step size and an extra overlap-dependent step multiplier that is not part of any of the compared losses. The paper also notes that the rival GIoU loss would converge given sufficient iterations, so the 200-iteration snapshot is a protocol-dependent speed comparison that a reader cannot audit exactly.
  - **Anchor (Simulation Experiment, Algorithm 1 (anchor sampling description), `text`, `parsed/paper.md`):**
    > \newline $\mathbb{B}=\{\{\mathcal{B}_{n,s}\}_{s=1}^{S}\}_{n=1}^{N}$ is the set of anchor boxes at $N=5,000$ uniformly scattered points within the circular region with center $(10,10)$ and radius $3$, and $S=7\times 7$ covers $7$ scales and $7$ aspect ratios of anchor boxes.
  - **Anchor (Simulation Experiment (anchor sampling description in text), `text`, `parsed/paper.md`):**
    > (i) Distance: In the circular region centered at $(10,10)$ with radius 3, 5,000 points are uniformly chosen to place anchor boxes with 7 scales and 7 aspect ratios.
  - **Anchor (Simulation Experiment, Algorithm 1 (learning-rate schedule), `text`, `parsed/paper.md`):**
    > \State{$\eta = \begin{cases}0.1 &if\quad t<=0.8T \\0.01 &if\quad 0.8T<t<=0.9T \\0.001 &if\quad t>0.9T\end{cases}$}
  - **Anchor (Simulation Experiment (overlap-dependent step multiplier), `text`, `parsed/paper.md`):**
    > It is worth noting that in our implementation, the gradient is multiplied by $2-IoU_i^{t-1}$ to accelerate the convergence.
  - **Anchor (Simulation Experiment (200-iteration stopping point and figure-only curves), `text`, `parsed/paper.md`):**
    > For each loss function, the simulation experiment is terminated when reaching iteration $T=200$, and the error curves are shown in Fig. \ref{fig:1715ksampling}(b).
  - **Anchor (Limitations of IoU and GIoU Losses (rival loss converges with sufficient iterations), `text`, `parsed/paper.md`):**
    > GIoU loss would converge to good solution as long as running sufficient iterations with proper learning rates, but the convergence rate is indeed very slow.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified at minor impact. The full Algorithm 1 and Simulation Experiment text describe the 5,000 anchor positions only as uniformly scattered/chosen in the radius-3 circle, with no sampling formula and no random seed anywhere in the paper; they disclose the 0.1/0.01/0.001 schedule and (2-IoU) multiplier, stop at T=200, report outcomes only in figures, and note GIoU would converge with sufficient iterations. An exact rebuild/audit of the reported simulation is therefore impossible from the report as specified, while the ticket correctly does not claim this alone overturns the qualitative trend.
  - **Anchor (Simulation Experiment, Algorithm 1 (anchor sampling description), `text`, `parsed/paper.md`):**
    > \newline $\mathbb{B}=\{\{\mathcal{B}_{n,s}\}_{s=1}^{S}\}_{n=1}^{N}$ is the set of anchor boxes at $N=5,000$ uniformly scattered points within the circular region with center $(10,10)$ and radius $3$, and $S=7\times 7$ covers $7$ scales and $7$ aspect ratios of anchor boxes.
  - **Anchor (Simulation Experiment (anchor sampling description in text), `text`, `parsed/paper.md`):**
    > (i) Distance: In the circular region centered at $(10,10)$ with radius 3, 5,000 points are uniformly chosen to place anchor boxes with 7 scales and 7 aspect ratios.
  - **Anchor (Simulation Experiment, Algorithm 1 (learning-rate schedule), `text`, `parsed/paper.md`):**
    > \State{$\eta = \begin{cases}0.1 &if\quad t<=0.8T \\0.01 &if\quad 0.8T<t<=0.9T \\0.001 &if\quad t>0.9T\end{cases}$}
  - **Anchor (Simulation Experiment (overlap-dependent step multiplier), `text`, `parsed/paper.md`):**
    > It is worth noting that in our implementation, the gradient is multiplied by $2-IoU_i^{t-1}$ to accelerate the convergence.
  - **Anchor (Simulation Experiment (200-iteration stopping point and figure-only curves), `text`, `parsed/paper.md`):**
    > For each loss function, the simulation experiment is terminated when reaching iteration $T=200$, and the error curves are shown in Fig. \ref{fig:1715ksampling}(b).
  - **Anchor (Limitations of IoU and GIoU Losses (rival loss converges with sufficient iterations), `text`, `parsed/paper.md`):**
    > GIoU loss would converge to good solution as long as running sufficient iterations with proper learning rates, but the convergence rate is indeed very slow.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (6)

### [HIGH] CIoU loss is discontinuous at the IoU = 0.5 switch (`tkt_ae34729a31de`)

- **Verdict:** `CHALLENGED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The aspect-ratio part of the proposed loss is switched off completely below one-half overlap and switched on abruptly at one-half overlap. For any pair of boxes whose shapes differ, the loss therefore jumps upward by a positive amount at exactly the point where the overlap improves through one half, even though the overlap, centre distance and shape terms themselves have not jumped. For the paper's own extreme shape pair (4:1 target against 1:4 prediction) the jump is about 0.23 loss units, which is large on a loss whose main terms lie between 0 and 1. This also breaks the simulation's stated starting requirement that the loss be a continuous function.

**Evidence Anchors:**
- **Location:** Complete-IoU Loss, CIoU Loss (aspect-ratio term V) (`text`, file `parsed/paper.md`)
> V = \frac{4}{\pi^{2}}({\tt{arctan}}\frac{w^{gt}}{h^{gt}}-{\tt{arctan}}\frac{w}{h})^2.\\
- **Location:** Complete-IoU Loss, CIoU Loss (full loss) (`text`, file `parsed/paper.md`)
> \mathcal{L}_{CIoU} = 1-IoU + \frac{\rho^2(\bm{p},\bm{p}^{gt})}{c^2} + \alpha V.
- **Location:** Complete-IoU Loss, CIoU Loss (alpha switch, below one half) (`text`, file `parsed/paper.md`)
> 0, &if IoU < 0.5,\\
- **Location:** Complete-IoU Loss, CIoU Loss (alpha switch, at or above one half) (`text`, file `parsed/paper.md`)
> \frac{V}{(1-IoU)+ V}, &if IoU\geq 0.5. \\
- **Location:** Simulation Experiment, Algorithm 1 requirement (`text`, file `parsed/paper.md`)
> \Require{Loss $\mathcal{L}$ is a continuous bounded function defined on $\mathbb{R}^4_{+}$.
- **Location:** Simulation Experiment (target aspect ratios) (`text`, file `parsed/paper.md`)
> In particular, we choose 7 unit boxes (i.e., the area of each box is 1) with different aspect ratios (i.e., 1:4, 1:3, 1:2, 1:1, 2:1, 3:1 and 4:1) as target boxes.
- **Location:** Simulation Experiment (anchor aspect ratios) (`text`, file `parsed/paper.md`)
> (iii) Aspect ratio: For a given point and scale, 7 aspect ratios are adopted, i.e., following the same setting with target boxes (i.e., 1:4, 1:3, 1:2, 1:1, 2:1, 3:1 and 4:1).

**Math / Logic Trace:**

Hold the two boxes fixed except for a tiny change that moves overlap through 0.5. The overlap term 1-IoU, the normalized centre-distance term rho^2/c^2 and the aspect-ratio term V are all continuous functions of the box coordinates (c>0), so they have the same value from below and from above. The trade-off weight alpha does not: just below IoU=0.5 alpha=0, so alpha*V=0; at IoU=0.5 alpha=V/(0.5+V), so alpha*V=V^2/(0.5+V), which is strictly positive whenever V>0 (any aspect-ratio mismatch). The total loss therefore jumps up by V^2/(0.5+V) as overlap improves through one half. With the paper's shape sets, a 4:1 target against a 1:4 prediction gives V=0.473459 and a jump of 0.230275; a 4:1 target against 1:1 gives V=0.118365 and a jump of 0.022657. The verification script computes these values directly from the printed V and alpha formulas. A discontinuous loss also contradicts Algorithm 1's requirement that the loss be a continuous bounded function, the requirement under which the simulation comparison is presented.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The aspect-ratio part of the proposed loss is switched off completely below one-half overlap and switched on abruptly at one-half overlap. For any pair of boxes whose shapes differ, the loss therefore jumps upward by a positive amount at exactly the point where the overlap improves through one half, even though the overlap, centre distance and shape terms themselves have not jumped. For the paper's own extreme shape pair (4:1 target against 1:4 prediction) the jump is about 0.23 loss units, which is large on a loss whose main terms lie between 0 and 1. This also breaks the simulation's stated starting requirement that the loss be a continuous function.
  - **Anchor (Complete-IoU Loss, CIoU Loss (aspect-ratio term V), `text`, `parsed/paper.md`):**
    > V = \frac{4}{\pi^{2}}({\tt{arctan}}\frac{w^{gt}}{h^{gt}}-{\tt{arctan}}\frac{w}{h})^2.\\
  - **Anchor (Complete-IoU Loss, CIoU Loss (full loss), `text`, `parsed/paper.md`):**
    > \mathcal{L}_{CIoU} = 1-IoU + \frac{\rho^2(\bm{p},\bm{p}^{gt})}{c^2} + \alpha V.
  - **Anchor (Complete-IoU Loss, CIoU Loss (alpha switch, below one half), `text`, `parsed/paper.md`):**
    > 0, &if IoU < 0.5,\\
  - **Anchor (Complete-IoU Loss, CIoU Loss (alpha switch, at or above one half), `text`, `parsed/paper.md`):**
    > \frac{V}{(1-IoU)+ V}, &if IoU\geq 0.5. \\
  - **Anchor (Simulation Experiment, Algorithm 1 requirement, `text`, `parsed/paper.md`):**
    > \Require{Loss $\mathcal{L}$ is a continuous bounded function defined on $\mathbb{R}^4_{+}$.
  - **Anchor (Simulation Experiment (target aspect ratios), `text`, `parsed/paper.md`):**
    > In particular, we choose 7 unit boxes (i.e., the area of each box is 1) with different aspect ratios (i.e., 1:4, 1:3, 1:2, 1:1, 2:1, 3:1 and 4:1) as target boxes.
  - **Anchor (Simulation Experiment (anchor aspect ratios), `text`, `parsed/paper.md`):**
    > (iii) Aspect ratio: For a given point and scale, 7 aspect ratios are adopted, i.e., following the same setting with target boxes (i.e., 1:4, 1:3, 1:2, 1:1, 2:1, 3:1 and 4:1).
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** Overstated as quantified. The alpha switch is real, but the ticket treats IoU and V as independent variables. For axis-aligned boxes centred placement maximises overlap for given sizes; scanning predicted area 0.10-4.00 gives maximum IoU 0.1429 for a 4:1 target against a 1:4 prediction and 0.3333 for 4:1 against 1:1, both below the 0.5 switch, so the cited V=0.473459 formal jump of 0.230275 at IoU=0.5 cannot occur for that pair. A feasible moderate pair (2:1 against 1:1, maximum IoU 0.5469) gives V=0.041956 and a jump at IoU=0.5 of only 0.003248. The paper also states the switch is deliberate, degrading CIoU to DIoU below IoU=0.5. A tiny discontinuity for moderate mismatches is therefore not the major 0.23 effect claimed.
  - **Anchor (Complete-IoU Loss, CIoU Loss (aspect-ratio term V), `text`, `parsed/paper.md`):**
    > V = \frac{4}{\pi^{2}}({\tt{arctan}}\frac{w^{gt}}{h^{gt}}-{\tt{arctan}}\frac{w}{h})^2.\\
  - **Anchor (Complete-IoU Loss, CIoU Loss (full loss), `text`, `parsed/paper.md`):**
    > \mathcal{L}_{CIoU} = 1-IoU + \frac{\rho^2(\bm{p},\bm{p}^{gt})}{c^2} + \alpha V.
  - **Anchor (Complete-IoU Loss, CIoU Loss (alpha switch, below one half), `text`, `parsed/paper.md`):**
    > 0, &if IoU < 0.5,\\
  - **Anchor (Complete-IoU Loss, CIoU Loss (alpha switch, at or above one half), `text`, `parsed/paper.md`):**
    > \frac{V}{(1-IoU)+ V}, &if IoU\geq 0.5. \\
  - **Anchor (Simulation Experiment (target aspect ratios), `text`, `parsed/paper.md`):**
    > In particular, we choose 7 unit boxes (i.e., the area of each box is 1) with different aspect ratios (i.e., 1:4, 1:3, 1:2, 1:1, 2:1, 3:1 and 4:1) as target boxes.
  - **Anchor (Simulation Experiment (anchor aspect ratios), `text`, `parsed/paper.md`):**
    > (iii) Aspect ratio: For a given point and scale, 7 aspect ratios are adopted, i.e., following the same setting with target boxes (i.e., 1:4, 1:3, 1:2, 1:1, 2:1, 3:1 and 4:1).
  - **Anchor (Complete-IoU Loss, CIoU Loss (intended degradation below 0.5), `text`, `parsed/paper.md`):**
    > One can see that our CIoU loss will degrade to DIoU loss in our pioneer work \cite{diou} when $IoU<0.5$.
  - **Verification Command (`analysis`):** `python3 -c "import math; V=lambda a,b: 4/math.pi**2*(math.atan(a)-math.atan(b))**2; maxi=lambda rg,rp: max((lambda I,a: I/(1+a-I))(min(math.sqrt(rg),math.sqrt(a*rp))*min(1/math.sqrt(rg),math.sqrt(a/rp)),a) for a in [x/100 for x in range(10,401)]); print('maxIoU_4_vs_1over4', round(maxi(4,0.25),4)); print('maxIoU_4_vs_1', round(maxi(4,1),4)); print('maxIoU_2_vs_1', round(maxi(2,1),4)); v=V(4,0.25); print('claim_V_4_vs_1over4', round(v,6), 'formal_jump', round(v*v/(0.5+v),6)); v2=V(2,1); print('feasible_V_2_vs_1', round(v2,6), 'jump_at_IoU0.5', round(v2*v2/(0.5+v2),6))"` (exit `0` — maxIoU_4_vs_1over4 0.1429; maxIoU_4_vs_1 0.3333; maxIoU_2_vs_1 0.5469; claim_V_4_vs_1over4 0.473459 formal_jump 0.230275; feasible_V_2_vs_1 0.041956 jump_at_IoU0.5 0.003248)

### [HIGH] Weighted-coordinate formula cannot guarantee the same result as Weighted-NMS (`tkt_5b8cec93a564`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper says the weighted version gives the same result as Weighted-NMS. But its formula only uses higher-scored boxes, never the lower-scored boxes that a kept box is supposed to absorb, and the highest-scored box gets a total weight of zero, so its new coordinates are a division by zero. In the paper's own YOLO v3 table the two methods also differ, for example recall with up to 100 boxes is 63.0 for Weighted-NMS versus 63.8 for the weighted cluster version, so 'same result' is not what the table shows.

**Evidence Anchors:**
- **Location:** Cluster-NMS section: the overlap matrix is made upper-triangular with a zero diagonal (`text`, file `parsed/paper.md`)
> We note that $\bm{X}$ is a symmetric matrix, and we only need the upper triangular matrix of $\bm X$, i.e., $\bm{X}={\tt triu}(\bm{X})$ with $x_{ii}=0, \forall i$.
- **Location:** Incorporating Geometric Factors into Cluster-NMS, weighted coordinates: construction of the weighted matrix (`text`, file `parsed/paper.md`)
> In particular, given the matrix $\bm C$, we multiply its every column using the score vector $\bm{s} = [s_1,s_2,\cdots,s_N]^{T}$ in the entry-by-entry manner, resulting in $\bm{C}'$ to contain both the classification score and IoU.
- **Location:** Incorporating Geometric Factors into Cluster-NMS, weighted coordinates: updated-box equation (`text`, file `parsed/paper.md`)
> \bm{B}=\frac{\bm{C}'\times \bm{B}}{Repmat_4(\sum_i\bm{C}'(i,:))},
- **Location:** Experimental Results, YOLO v3: claim that the weighted version guarantees the same results as Weighted-NMS (`text`, file `parsed/paper.md`)
> Our Cluster-NMS$_W$ can guarantee the same results with Weighted-NMS, but is much more efficient.
- **Location:** YOLO v3 NMS comparison table: Weighted-NMS row (`table`, file `parsed/paper.md`)
> |  |  | Weighted-NMS |  | 6.2 | 162.3 |  | 43.6 | \bf{63.4} | 47.4 |  | \bf{29.0} | 48.9 | 53.7 |  | \bf{34.9} | 58.1 | 63.0 |  | 47.6 | 68.3 | 75.5 |
- **Location:** YOLO v3 NMS comparison table: Cluster-NMS_W row (`table`, file `parsed/paper.md`)
> |  |  | Cluster-NMS$_W$ |  | 57.1 | 15.8 |  | 43.6 | 63.3 | 47.5 |  | \bf{29.0} | 48.9 | 53.7 |  | \bf{34.9} | 58.4 | 63.8 |  | 48.0 | 69.1 | 76.0 |

**Math / Logic Trace:**

The overlap matrix used for suppression is upper-triangular with every diagonal entry set to 0, so column 1 is entirely zero and every entry below the diagonal is zero. The weighted-box equation divides each box's weighted sum by the sum of its column. (1) For the highest-scored box that column sum is 0, so the formula as written gives 0/0: its updated coordinates are undefined. This holds however the score vector is applied, because the zero pattern comes from the triangular matrix itself. (2) A kept box can only receive contributions from higher-scored boxes; the lower-scored boxes it suppresses, which Weighted-NMS is supposed to merge into it, sit below the diagonal and are multiplied by zero. (3) Concrete case in the script: two boxes with overlap 0.4 (below the 0.5 removal threshold, so both are kept) and scores 0.9 and 0.8. The formula leaves box 1 undefined and turns box 2 into an exact copy of box 1 ([0,0,10,10] instead of [4.2857,0,14.2857,10]), instead of leaving two distinct kept boxes unchanged. (4) The paper's own YOLO v3 table disagrees with exact equality: Weighted-NMS versus Cluster-NMS_W differ by 0.1 in AP50 (63.4 vs 63.3), 0.3 in AR10 (58.1 vs 58.4) and 0.8 in AR100 (63.0 vs 63.8). The exact-equivalence guarantee therefore fails as written, even though the weighted variant's empirical scores in the table remain high.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper says the weighted version gives the same result as Weighted-NMS. But its formula only uses higher-scored boxes, never the lower-scored boxes that a kept box is supposed to absorb, and the highest-scored box gets a total weight of zero, so its new coordinates are a division by zero. In the paper's own YOLO v3 table the two methods also differ, for example recall with up to 100 boxes is 63.0 for Weighted-NMS versus 63.8 for the weighted cluster version, so 'same result' is not what the table shows.
  - **Anchor (Cluster-NMS section: the overlap matrix is made upper-triangular with a zero diagonal, `text`, `parsed/paper.md`):**
    > We note that $\bm{X}$ is a symmetric matrix, and we only need the upper triangular matrix of $\bm X$, i.e., $\bm{X}={\tt triu}(\bm{X})$ with $x_{ii}=0, \forall i$.
  - **Anchor (Incorporating Geometric Factors into Cluster-NMS, weighted coordinates: construction of the weighted matrix, `text`, `parsed/paper.md`):**
    > In particular, given the matrix $\bm C$, we multiply its every column using the score vector $\bm{s} = [s_1,s_2,\cdots,s_N]^{T}$ in the entry-by-entry manner, resulting in $\bm{C}'$ to contain both the classification score and IoU.
  - **Anchor (Incorporating Geometric Factors into Cluster-NMS, weighted coordinates: updated-box equation, `text`, `parsed/paper.md`):**
    > \bm{B}=\frac{\bm{C}'\times \bm{B}}{Repmat_4(\sum_i\bm{C}'(i,:))},
  - **Anchor (Experimental Results, YOLO v3: claim that the weighted version guarantees the same results as Weighted-NMS, `text`, `parsed/paper.md`):**
    > Our Cluster-NMS$_W$ can guarantee the same results with Weighted-NMS, but is much more efficient.
  - **Anchor (YOLO v3 NMS comparison table: Weighted-NMS row, `table`, `parsed/paper.md`):**
    > |  |  | Weighted-NMS |  | 6.2 | 162.3 |  | 43.6 | \bf{63.4} | 47.4 |  | \bf{29.0} | 48.9 | 53.7 |  | \bf{34.9} | 58.1 | 63.0 |  | 47.6 | 68.3 | 75.5 |
  - **Anchor (YOLO v3 NMS comparison table: Cluster-NMS_W row, `table`, `parsed/paper.md`):**
    > |  |  | Cluster-NMS$_W$ |  | 57.1 | 15.8 |  | 43.6 | 63.3 | 47.5 |  | \bf{29.0} | 48.9 | 53.7 |  | \bf{34.9} | 58.4 | 63.8 |  | 48.0 | 69.1 | 76.0 |

### [MEDIUM] Consistent-gain headline is contradicted for small objects and rests on tiny single-run gaps (`tkt_778dd39024b9`)

- **Verdict:** `CHALLENGED`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The abstract promises consistent improvements from the new loss, but the paper's own Faster R-CNN breakdown gives the new loss the lowest small-object score of all four losses (21.3, against 21.6, 21.5 and 21.7), and the discussion itself notes lower small-object results. On SSD the new loss beats its nearest rival by only 0.2 AP points, and on Faster R-CNN by 0.6 AP points, with just one printed score per loss and no repeat runs, seeds or spread reported anywhere in these tables. Orderings separated by 0.1 to 0.2 points cannot be established as consistent from single unreplicated numbers, even though the larger YOLO v3 gap may well be real.

**Evidence Anchors:**
- **Location:** Abstract (consistent-improvement claim) (`text`, file `parsed/paper.md`)
> The training of deep models using CIoU loss results in consistent AP and AR improvements in comparison to widely adopted $\ell_n$-norm loss and IoU-based loss.
- **Location:** Discussion (lower small-object metrics acknowledged) (`text`, file `parsed/paper.md`)
> One may notice that CIoU loss yields lower metrics for small objects by Faster-RCNN (Table \ref{table:faster-rcnn-cocoval}), small&median objects by YOLACT (Table \ref{tab:clusternms1}) and small objects by BlendMask-RT (Table \ref{tab:blendsegmentation}).
- **Location:** SSD results table, DIoU-loss row (`table`, file `parsed/paper.md`)
> | $\calL_{DIoU}$ | 51.3 | 55.7 |
- **Location:** SSD results table, CIoU-loss row (`table`, file `parsed/paper.md`)
> | $\calL_{CIoU}$ | 51.5 | 56.4 |
- **Location:** Faster R-CNN results table, DIoU-loss row (`table`, file `parsed/paper.md`)
> | $\calL_{DIoU}$ | 38.1 | 41.1 | 21.7 | 41.2 | 50.3 |
- **Location:** Faster R-CNN results table, CIoU-loss row (small-object AP 21.3) (`table`, file `parsed/paper.md`)
> | $\calL_{CIoU}$ | 38.7 | 42.0 | 21.3 | 41.9 | 51.5 |
- **Location:** Faster R-CNN results table, IoU-loss row (small-object AP 21.6) (`table`, file `parsed/paper.md`)
> | $\calL_{IoU}$ | 37.9 | 40.8 | 21.6 | 40.8 | 50.1 |

**Math / Logic Trace:**

From the printed SSD table: CIoU minus DIoU is 51.5-51.3=0.2 AP points, CIoU minus GIoU is 0.4, and the adjacent chain IoU->GIoU->DIoU->CIoU rises by only 0.1, 0.2 and 0.2 points. From the Faster R-CNN table: CIoU minus DIoU is +0.6 AP and +0.9 AP75 overall, but small-object AP is 21.3 for CIoU versus 21.6 (IoU), 21.5 (GIoU) and 21.7 (DIoU), i.e. CIoU is lowest and 0.4 points below DIoU on small objects, matching the discussion's own admission. Each table prints exactly one number per loss with no replicate count, seed or variability measure, so gaps of 0.1-0.6 points have no demonstrated margin over run-to-run variation. The verification script recomputes every one of these gaps from the printed values. This weakens the unqualified 'consistent' claim without overturning the larger YOLO v3 advantage (CIoU ahead of DIoU by 1.1 AP and 1.5 AP75 points there).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The abstract promises consistent improvements from the new loss, but the paper's own Faster R-CNN breakdown gives the new loss the lowest small-object score of all four losses (21.3, against 21.6, 21.5 and 21.7), and the discussion itself notes lower small-object results. On SSD the new loss beats its nearest rival by only 0.2 AP points, and on Faster R-CNN by 0.6 AP points, with just one printed score per loss and no repeat runs, seeds or spread reported anywhere in these tables. Orderings separated by 0.1 to 0.2 points cannot be established as consistent from single unreplicated numbers, even though the larger YOLO v3 gap may well be real.
  - **Anchor (Abstract (consistent-improvement claim), `text`, `parsed/paper.md`):**
    > The training of deep models using CIoU loss results in consistent AP and AR improvements in comparison to widely adopted $\ell_n$-norm loss and IoU-based loss.
  - **Anchor (Discussion (lower small-object metrics acknowledged), `text`, `parsed/paper.md`):**
    > One may notice that CIoU loss yields lower metrics for small objects by Faster-RCNN (Table \ref{table:faster-rcnn-cocoval}), small&median objects by YOLACT (Table \ref{tab:clusternms1}) and small objects by BlendMask-RT (Table \ref{tab:blendsegmentation}).
  - **Anchor (SSD results table, DIoU-loss row, `table`, `parsed/paper.md`):**
    > | $\calL_{DIoU}$ | 51.3 | 55.7 |
  - **Anchor (SSD results table, CIoU-loss row, `table`, `parsed/paper.md`):**
    > | $\calL_{CIoU}$ | 51.5 | 56.4 |
  - **Anchor (Faster R-CNN results table, DIoU-loss row, `table`, `parsed/paper.md`):**
    > | $\calL_{DIoU}$ | 38.1 | 41.1 | 21.7 | 41.2 | 50.3 |
  - **Anchor (Faster R-CNN results table, CIoU-loss row (small-object AP 21.3), `table`, `parsed/paper.md`):**
    > | $\calL_{CIoU}$ | 38.7 | 42.0 | 21.3 | 41.9 | 51.5 |
  - **Anchor (Faster R-CNN results table, IoU-loss row (small-object AP 21.6), `table`, `parsed/paper.md`):**
    > | $\calL_{IoU}$ | 37.9 | 40.8 | 21.6 | 40.8 | 50.1 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** Already addressed and overstated as a contradiction. The Discussion explicitly admits CIoU yields lower small-object metrics for Faster R-CNN/YOLACT/BlendMask-RT, gives a reason, states that all-object AP/AR validated superiority, and leaves remedying small/median objects to future work. The abstract claim concerns overall AP and AR against rival losses; in the SSD and Faster R-CNN tables CIoU overall AP/AP75 is highest (SSD +0.2/+0.7 over DIoU; Faster R-CNN +0.6/+0.9) even though Faster R-CNN small-object AP is 21.3, 0.4 below DIoU. No replicates/seeds are reported, which limits precision of tiny per-cell gaps, but a disclosed subgroup exception does not contradict the scoped overall-AP/AR consistency claim repeated across benchmarks.
  - **Anchor (Abstract (consistent-improvement claim), `text`, `parsed/paper.md`):**
    > The training of deep models using CIoU loss results in consistent AP and AR improvements in comparison to widely adopted $\ell_n$-norm loss and IoU-based loss.
  - **Anchor (Discussion (lower small-object metrics acknowledged), `text`, `parsed/paper.md`):**
    > One may notice that CIoU loss yields lower metrics for small objects by Faster-RCNN (Table \ref{table:faster-rcnn-cocoval}), small&median objects by YOLACT (Table \ref{tab:clusternms1}) and small objects by BlendMask-RT (Table \ref{tab:blendsegmentation}).
  - **Anchor (SSD results table, DIoU-loss row, `table`, `parsed/paper.md`):**
    > | $\calL_{DIoU}$ | 51.3 | 55.7 |
  - **Anchor (SSD results table, CIoU-loss row, `table`, `parsed/paper.md`):**
    > | $\calL_{CIoU}$ | 51.5 | 56.4 |
  - **Anchor (Faster R-CNN results table, DIoU-loss row, `table`, `parsed/paper.md`):**
    > | $\calL_{DIoU}$ | 38.1 | 41.1 | 21.7 | 41.2 | 50.3 |
  - **Anchor (Faster R-CNN results table, CIoU-loss row (small-object AP 21.3), `table`, `parsed/paper.md`):**
    > | $\calL_{CIoU}$ | 38.7 | 42.0 | 21.3 | 41.9 | 51.5 |
  - **Anchor (Faster R-CNN results table, IoU-loss row (small-object AP 21.6), `table`, `parsed/paper.md`):**
    > | $\calL_{IoU}$ | 37.9 | 40.8 | 21.6 | 40.8 | 50.1 |
  - **Anchor (Discussion (all-object superiority scope and future work), `text`, `parsed/paper.md`):**
    > For these models, the average precision and recall on all the objects have validated the superiority of our CIoU loss, although there is some leeway for studying aspect ratio to remedy possible adverse effects for small or median objects, which can be left in future work.
  - **Verification Command (`analysis`):** `python3 -c "print('SSD overall CIoU-DIoU AP', round(51.5-51.3,1), 'AP75', round(56.4-55.7,1)); print('Faster overall CIoU-DIoU AP', round(38.7-38.1,1), 'AP75', round(42.0-41.1,1), 'APsmall', round(21.3-21.7,1)); print('Faster overall CIoU is highest AP among 37.9,38.0,38.1,38.7:', 38.7==max([37.9,38.0,38.1,38.7])); print('SSD overall CIoU is highest AP among 51.0,51.1,51.3,51.5:', 51.5==max([51.0,51.1,51.3,51.5]))"` (exit `0` — SSD overall CIoU-DIoU AP 0.2 AP75 0.7; Faster overall CIoU-DIoU AP 0.6 AP75 0.9 APsmall -0.4; Faster overall CIoU is highest AP among 37.9,38.0,38.1,38.7: True; SSD overall CIoU is highest AP among 51.0,51.1,51.3,51.5: True)

### [MEDIUM] YOLO v3 speed table gives inconsistent FPS and time values for the weighted variants (`tkt_06bcff1dffca`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Frames per second should be 1000 divided by the time in milliseconds, and every other row of the YOLO v3 comparison table satisfies that relationship. The weighted cluster row instead lists 57.1 FPS together with 15.8 ms (15.8 ms implies 63.3 FPS), and the weighted-plus-distance row lists 53.5 FPS together with 17.1 ms (which implies 58.5 FPS). The text also claims the weighted version is 6.1 times faster than Weighted-NMS, while the table's own columns give ratios of 9.21 by FPS and 10.27 by time. At least one number in each weighted row is wrong, although either correction still leaves these methods much faster than Weighted-NMS.

**Evidence Anchors:**
- **Location:** Incorporating Geometric Factors into Cluster-NMS: claim of same result and 6.1 times faster efficiency (`text`, file `parsed/paper.md`)
> Cluster-NMS$_W$ has the same result with Weighted-NMS as well as 6.1 times faster efficiency, and Cluster-NMS$_{W+D}$ contributes to consistent improvements in both AP and AR (see Table \ref{tab:yolonms}).
- **Location:** YOLO v3 NMS comparison table: Weighted-NMS row (reference speed) (`table`, file `parsed/paper.md`)
> |  |  | Weighted-NMS |  | 6.2 | 162.3 |  | 43.6 | \bf{63.4} | 47.4 |  | \bf{29.0} | 48.9 | 53.7 |  | \bf{34.9} | 58.1 | 63.0 |  | 47.6 | 68.3 | 75.5 |
- **Location:** YOLO v3 NMS comparison table: Cluster-NMS_W row (FPS and time) (`table`, file `parsed/paper.md`)
> |  |  | Cluster-NMS$_W$ |  | 57.1 | 15.8 |  | 43.6 | 63.3 | 47.5 |  | \bf{29.0} | 48.9 | 53.7 |  | \bf{34.9} | 58.4 | 63.8 |  | 48.0 | 69.1 | 76.0 |
- **Location:** YOLO v3 NMS comparison table: Cluster-NMS_W+D row (FPS and time) (`table`, file `parsed/paper.md`)
> |  |  | Cluster-NMS$_{W+D}$ |  | 53.5 | 17.1 |  | \bf{43.8} | 63.0 | \bf{47.9} |  | \bf{29.0} | \bf{49.0} | \bf{54.0} |  | \bf{34.9} | \bf{58.8} | \bf{64.6} |  | \bf{48.7} | \bf{69.8} | \bf{77.1} |

**Math / Logic Trace:**

For every row, FPS must equal 1000/time_ms up to rounding to one decimal. Recomputing: Fast 71.9 vs 71.94 implied, Original 9.6 vs 9.62, TorchVision 69.0 vs 68.97, Weighted 6.2 vs 6.16, plain Cluster 65.4 vs 65.36 and Cluster_D 60.6 vs 60.61 all agree within 0.04. The last two rows do not: Cluster-NMS_W lists 57.1 FPS but 15.8 ms implies 63.29 FPS (difference -6.19); allowing +-0.05 ms rounding in the time still restricts FPS to [63.09, 63.49], which cannot round to 57.1. Cluster-NMS_W+D lists 53.5 FPS but 17.1 ms implies 58.48 FPS (difference -4.98); the rounding interval is [58.31, 58.65], again excluding 53.5. Separately, the claimed 6.1x speedup over Weighted-NMS matches neither column: 57.1/6.2 = 9.21 by FPS and 162.3/15.8 = 10.27 by time, and either corrected value for the weighted row (63.3 FPS or 17.5 ms) still gives a ratio near 9-10, not 6.1.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Frames per second should be 1000 divided by the time in milliseconds, and every other row of the YOLO v3 comparison table satisfies that relationship. The weighted cluster row instead lists 57.1 FPS together with 15.8 ms (15.8 ms implies 63.3 FPS), and the weighted-plus-distance row lists 53.5 FPS together with 17.1 ms (which implies 58.5 FPS). The text also claims the weighted version is 6.1 times faster than Weighted-NMS, while the table's own columns give ratios of 9.21 by FPS and 10.27 by time. At least one number in each weighted row is wrong, although either correction still leaves these methods much faster than Weighted-NMS.
  - **Anchor (Incorporating Geometric Factors into Cluster-NMS: claim of same result and 6.1 times faster efficiency, `text`, `parsed/paper.md`):**
    > Cluster-NMS$_W$ has the same result with Weighted-NMS as well as 6.1 times faster efficiency, and Cluster-NMS$_{W+D}$ contributes to consistent improvements in both AP and AR (see Table \ref{tab:yolonms}).
  - **Anchor (YOLO v3 NMS comparison table: Weighted-NMS row (reference speed), `table`, `parsed/paper.md`):**
    > |  |  | Weighted-NMS |  | 6.2 | 162.3 |  | 43.6 | \bf{63.4} | 47.4 |  | \bf{29.0} | 48.9 | 53.7 |  | \bf{34.9} | 58.1 | 63.0 |  | 47.6 | 68.3 | 75.5 |
  - **Anchor (YOLO v3 NMS comparison table: Cluster-NMS_W row (FPS and time), `table`, `parsed/paper.md`):**
    > |  |  | Cluster-NMS$_W$ |  | 57.1 | 15.8 |  | 43.6 | 63.3 | 47.5 |  | \bf{29.0} | 48.9 | 53.7 |  | \bf{34.9} | 58.4 | 63.8 |  | 48.0 | 69.1 | 76.0 |
  - **Anchor (YOLO v3 NMS comparison table: Cluster-NMS_W+D row (FPS and time), `table`, `parsed/paper.md`):**
    > |  |  | Cluster-NMS$_{W+D}$ |  | 53.5 | 17.1 |  | \bf{43.8} | 63.0 | \bf{47.9} |  | \bf{29.0} | \bf{49.0} | \bf{54.0} |  | \bf{34.9} | \bf{58.8} | \bf{64.6} |  | \bf{48.7} | \bf{69.8} | \bf{77.1} |

### [LOW] Text says TorchVision NMS beats Fast NMS, but the table shows Fast NMS is faster (`tkt_37bf97838e90`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** One sentence says TorchVision NMS is faster than Fast NMS and the cluster method, pointing to the YOLO v3 comparison table. That table lists Fast NMS at 71.9 FPS (13.9 ms) and TorchVision NMS at 69.0 FPS (14.5 ms), so Fast NMS is the faster of the two. TorchVision NMS is indeed faster than the cluster method (65.4 FPS, 15.3 ms), but it is not faster than Fast NMS and is not the fastest row in the table. This misstates the ranking without changing the conclusion that the cluster method's speed is comparable to Fast NMS.

**Evidence Anchors:**
- **Location:** Cluster-NMS section: statement that TorchVision NMS is faster than Fast NMS and Cluster-NMS (`text`, file `parsed/paper.md`)
> TorchVision NMS is faster than Fast NMS and our Cluster-NMS (see Table \ref{tab:yolonms}), due to engineering accelerations.
- **Location:** YOLO v3 NMS comparison table: Fast NMS row (`table`, file `parsed/paper.md`)
> | \multirow{8}{*}{YOLO v3} |  | Fast NMS |  | \bf{71.9} | \bf{13.9} |  | 42.7 | 63.0 | 45.8 |  | 27.9 | 47.8 | 53.2 |  | 34.7 | 56.4 | 60.1 |  | 44.7 | 64.8 | 73.4 |
- **Location:** YOLO v3 NMS comparison table: Original NMS (TorchVision) row (`table`, file `parsed/paper.md`)
> |  |  | Original NMS (TorchVision) |  | 69.0 | 14.5 |  | 43.2 | 63.2 | 46.5 |  | 28.3 | 48.4 | 53.7 |  | 34.7 | 57.7 | 62.7 |  | 46.9 | 67.8 | 75.8 |

**Math / Logic Trace:**

From the cited table: Fast NMS = 71.9 FPS / 13.9 ms; TorchVision NMS = 69.0 FPS / 14.5 ms; Cluster-NMS = 65.4 FPS / 15.3 ms. Fast minus TorchVision = +2.9 FPS and -0.6 ms, so Fast NMS is faster on both speed measures. TorchVision minus Cluster-NMS = +3.6 FPS and -0.8 ms, so only the second half of the sentence (faster than Cluster-NMS) is supported. The claim 'faster than Fast NMS' is therefore contradicted by the very table it cites.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** One sentence says TorchVision NMS is faster than Fast NMS and the cluster method, pointing to the YOLO v3 comparison table. That table lists Fast NMS at 71.9 FPS (13.9 ms) and TorchVision NMS at 69.0 FPS (14.5 ms), so Fast NMS is the faster of the two. TorchVision NMS is indeed faster than the cluster method (65.4 FPS, 15.3 ms), but it is not faster than Fast NMS and is not the fastest row in the table. This misstates the ranking without changing the conclusion that the cluster method's speed is comparable to Fast NMS.
  - **Anchor (Cluster-NMS section: statement that TorchVision NMS is faster than Fast NMS and Cluster-NMS, `text`, `parsed/paper.md`):**
    > TorchVision NMS is faster than Fast NMS and our Cluster-NMS (see Table \ref{tab:yolonms}), due to engineering accelerations.
  - **Anchor (YOLO v3 NMS comparison table: Fast NMS row, `table`, `parsed/paper.md`):**
    > | \multirow{8}{*}{YOLO v3} |  | Fast NMS |  | \bf{71.9} | \bf{13.9} |  | 42.7 | 63.0 | 45.8 |  | 27.9 | 47.8 | 53.2 |  | 34.7 | 56.4 | 60.1 |  | 44.7 | 64.8 | 73.4 |
  - **Anchor (YOLO v3 NMS comparison table: Original NMS (TorchVision) row, `table`, `parsed/paper.md`):**
    > |  |  | Original NMS (TorchVision) |  | 69.0 | 14.5 |  | 43.2 | 63.2 | 46.5 |  | 28.3 | 48.4 | 53.7 |  | 34.7 | 57.7 | 62.7 |  | 46.9 | 67.8 | 75.8 |

### [LOW] Retrained YOLACT table contradicts the exact-equality claim in two cells (`tkt_08f1e23eec9a`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The text says the cluster method guarantees exactly the same results as original NMS. In the retrained YOLACT table the headline scores do match, but two sub-scores do not: large-object AP is 49.8 for original NMS versus 49.7 for the cluster method, and small-object recall is 18.7 versus 18.8. If the kept boxes were exactly the same, a deterministic evaluation would produce identical sub-scores, so at least one of these cells is erroneous or the outputs were not identical there. The main AP and recall conclusions are unaffected.

**Evidence Anchors:**
- **Location:** Experimental Results, YOLACT: statement that Cluster-NMS guarantees exactly the same results as original NMS (`text`, file `parsed/paper.md`)
> (i) In comparison to original NMS, Fast NMS is efficient but yields notable drops in AP and AR, while our Cluster-NMS can guarantee exactly the same results with original NMS and its efficiency is comparable with Fast NMS.
- **Location:** Retrained YOLACT table: Original NMS row (`table`, file `parsed/paper.md`)
> | \multirow{2}{*}{YOLACT-550 \cite{yolact}} |  |  |  | Original NMS |  | 11.5 | 86.6 |  | 29.7 | 48.3 | 31.0 |  | 9.4 | 32.2 | 49.8 |  | 27.5 | 40.1 | 41.7 |  | 18.7 | 45.8 | 62.8 |
- **Location:** Retrained YOLACT table: Cluster-NMS row (`table`, file `parsed/paper.md`)
> \multirow{2}{*}{R-101-FPN} |  |  |  | Cluster-NMS |  | 28.8 | 34.7 |  | 29.7 | 48.3 | 31.0 |  | 9.4 | 32.2 | 49.7 |  | 27.5 | 40.1 | 41.7 |  | 18.8 | 45.8 | 62.8 |

**Math / Logic Trace:**

Cell-by-cell comparison of the two rows (original minus cluster): AP, AP50, AP75, AP_S, AP_M, AR1, AR10, AR100, AR_M and AR_L are identical, but AP_L differs (49.8 vs 49.7, difference 0.1) and AR_S differs (18.7 vs 18.8, difference 0.1). Identical detections evaluated deterministically must give identical values before rounding, and hence identical rounded values; a 0.1 gap in both directions cannot arise from rounding the same underlying numbers. Either a cell was transcribed incorrectly or the cluster output was not exactly the original output for this retrained model.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The text says the cluster method guarantees exactly the same results as original NMS. In the retrained YOLACT table the headline scores do match, but two sub-scores do not: large-object AP is 49.8 for original NMS versus 49.7 for the cluster method, and small-object recall is 18.7 versus 18.8. If the kept boxes were exactly the same, a deterministic evaluation would produce identical sub-scores, so at least one of these cells is erroneous or the outputs were not identical there. The main AP and recall conclusions are unaffected.
  - **Anchor (Experimental Results, YOLACT: statement that Cluster-NMS guarantees exactly the same results as original NMS, `text`, `parsed/paper.md`):**
    > (i) In comparison to original NMS, Fast NMS is efficient but yields notable drops in AP and AR, while our Cluster-NMS can guarantee exactly the same results with original NMS and its efficiency is comparable with Fast NMS.
  - **Anchor (Retrained YOLACT table: Original NMS row, `table`, `parsed/paper.md`):**
    > | \multirow{2}{*}{YOLACT-550 \cite{yolact}} |  |  |  | Original NMS |  | 11.5 | 86.6 |  | 29.7 | 48.3 | 31.0 |  | 9.4 | 32.2 | 49.8 |  | 27.5 | 40.1 | 41.7 |  | 18.7 | 45.8 | 62.8 |
  - **Anchor (Retrained YOLACT table: Cluster-NMS row, `table`, `parsed/paper.md`):**
    > \multirow{2}{*}{R-101-FPN} |  |  |  | Cluster-NMS |  | 28.8 | 34.7 |  | 29.7 | 48.3 | 31.0 |  | 9.4 | 32.2 | 49.7 |  | 27.5 | 40.1 | 41.7 |  | 18.8 | 45.8 | 62.8 |


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
