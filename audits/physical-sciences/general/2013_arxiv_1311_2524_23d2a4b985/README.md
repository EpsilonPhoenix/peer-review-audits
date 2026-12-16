# Audit Report: Rich feature hierarchies for accurate object detection and semantic segmentation

## Executive Summary

- **Paper ID:** `arxiv_1311_2524_23d2a4b985`
- **Status:** `in_review`
- **Authors:** Ross Girshick, Jeff Donahue, Trevor Darrell, Jitendra Malik
- **Year:** 2013
- **Venue:** IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings - IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/cvpr.2014.81`
- **arXiv ID:** `1311.2524`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** No causal identification strategy; computational benchmark experiments with controlled ablation comparisons on PASCAL VOC 2007/2010/2011/2012 and ILSVRC2013 detection and segmentation test sets, using mean average precision (mAP) and mean segmentation accuracy as outcome metrics. Core contrasts are pre-training vs domain-specific fine-tuning, CNN feature layer, bounding-box regression on vs off, training-set size/source for ILSVRC2013, and T-Net vs O-Net architecture.
- **Generated At:** 2026-12-16 05:40:19 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 1 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 1 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract (sec:abstract); Results on PASCAL VOC 2010-12 (sec:results)] (Tables: table_1): R-CNN improves mean average precision by more than 30% relative to the previous best result on VOC 2012, achieving 53.3% mAP; on VOC 2010 test, R-CNN with bounding-box regression reaches 53.7% mAP versus 40.4% for SegDPM and 35.1% for UVA.
  > In this paper, we propose a simple and scalable detection algorithm that improves mean average precision (mAP) by more than 30% relative to the previous best result on VOC 2012---achieving a mAP of 53.3%.
- **`C2`** [Ablation studies (sec:ablation_studies), Table 2 (table_2); also sec:introduction] (Tables: table_2): Supervised pre-training on ILSVRC 2012 followed by domain-specific fine-tuning on VOC 2007 trainval increases detection mAP by 8.0 percentage points to 54.2% on VOC 2007 test, and fine-tuned R-CNN strongly outperforms DPM baselines (54.2% vs 33.7% for HOG DPM).
  > fine-tuning increases mAP by 8.0 percentage points to 54.2%.
- **`C3`** [Introduction (sec:introduction); Results on ILSVRC2013 detection (sec:results_2); Ablation study (sec:ablation_study)] (Tables: table_4, table_8): On the 200-class ILSVRC2013 detection test set, R-CNN achieves 31.4% mAP, significantly ahead of OverFeat at 24.3%, the previous best result.
  > We show that R-CNN significantly outperforms OverFeat, with a mAP of 31.4% versus 24.3%.
- **`C4`** [Bounding-box regression (sec:bounding_box_regression); Results (sec:results); Ablation studies (sec:ablation_studies)] (Tables: table_1, table_2, table_3, table_4): A simple bounding-box regression stage fixes many mislocalized detections and boosts mAP by 3 to 4 points on PASCAL VOC.
  > Results in \tableref{voc2010}, \tableref{voc2007}, and \figref{fp-type-dist} show that this simple approach fixes a large number of mislocalized detections, boosting mAP by 3 to 4 points.
- **`C5`** [Introduction (sec:introduction); Semantic segmentation (sec:semantic_segmentation)] (Tables: table_5, table_6, table_7): With minor modifications, R-CNN CNN features achieve 47.9% average segmentation accuracy on the VOC 2011 test set, the highest overall result and modestly outperforming the prior O2P system under the authors' reporting.
  > With minor modifications, we also achieve competitive results on the PASCAL VOC segmentation task, with an average segmentation accuracy of 47.9% on the VOC 2011 test set.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_8d1f8d0f70c8` | `sample_drift` | `HIGH` | sec:training | max_N=1000 | min_analysis_N=20 (-980, -98.0%) | Unexplained sample size drop from 1000 (sec:ablation_study) to 20 (sec:training): drop of 980 observations (98.0%) with no nearby exclusion/attrition explanation. (`N = 1000 (sec:ablation_study) -> N = 20 (sec:training)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] ILSVRC2013 ablation step changes both fine-tuning and feature layer (`tkt_f208e34e8337`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Table 4 (the ILSVRC2013 ablation study), the valb result rises from 24.1% mAP to 26.5% mAP between two adjacent columns. The text credits this modest improvement to fine-tuning the CNN on vala alone. However, those two columns also switch the CNN feature layer from fc6 to fc7 at the same step, while the SVM training set stays the same. Because no column holds the feature layer fixed while changing only fine-tuning (or vice versa), the 2.4-point gain cannot be attributed to fine-tuning on vala alone; it may reflect the layer switch, fine-tuning, or their interaction. This does not overturn the headline test result (31.4% on the ILSVRC2013 test set versus 24.3% for OverFeat), because the later columns hold the layer at fc7, but it means that one step of the ablation narrative is not isolated as presented.

**Evidence Anchors:**
- **Location:** Ablation study (sec:ablation_study) (`text`, file `parsed/paper.md`)
> Fine-tuning the CNN using examples from just \vala gives a modest improvement to 26.5%, however there is likely significant overfitting due to the small number of positive training examples.
- **Location:** Table 4 (ILSVRC2013 ablation study) (`table`, file `parsed/paper.md`)
> | CNN fine-tuning set | n/a | n/a | n/a | \vala | \trainvalb | \trainvalb | \trainvalb | \trainvalb |
- **Location:** Table 4 (ILSVRC2013 ablation study) (`table`, file `parsed/paper.md`)
> | CNN feature layer | \fc{6} | \fc{6} | \fc{6} | \fc{7} | \fc{7} | \fc{7} | \fc{7} | \fc{7} |
- **Location:** Table 4 (ILSVRC2013 ablation study) (`table`, file `parsed/paper.md`)
> | mAP | 20.9 | 24.1 | 24.1 | 26.5 | 29.7 | 31.0 | 30.2 | 31.4 |

**Math / Logic Trace:**

The valb columns 3 and 4 in Table 4 have the same SVM training set and no bounding-box regression, but they differ in two respects at once: fine-tuning set n/a -> vala and feature layer fc6 -> fc7. The observed change is 26.5 - 24.1 = 2.4 mAP points. Formally, 2.4 = effect of fine-tuning on vala + effect of switching fc6 to fc7 + any interaction between them. Table 4 contains no fc7-without-fine-tuning column and no fc6-with-fine-tuning-on-vala column, so these components are not separately identified from the reported ablation. The surrounding steps do hold the layer fixed (fc6 in columns 1-3, fc7 in columns 4-8), which makes this single transition the confounded one.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 4 (the ILSVRC2013 ablation study), the valb result rises from 24.1% mAP to 26.5% mAP between two adjacent columns. The text credits this modest improvement to fine-tuning the CNN on vala alone. However, those two columns also switch the CNN feature layer from fc6 to fc7 at the same step, while the SVM training set stays the same. Because no column holds the feature layer fixed while changing only fine-tuning (or vice versa), the 2.4-point gain cannot be attributed to fine-tuning on vala alone; it may reflect the layer switch, fine-tuning, or their interaction. This does not overturn the headline test result (31.4% on the ILSVRC2013 test set versus 24.3% for OverFeat), because the later columns hold the layer at fc7, but it means that one step of the ablation narrative is not isolated as presented.
  - **Anchor (Ablation study (sec:ablation_study), `text`, `parsed/paper.md`):**
    > Fine-tuning the CNN using examples from just \vala gives a modest improvement to 26.5%, however there is likely significant overfitting due to the small number of positive training examples.
  - **Anchor (Table 4 (ILSVRC2013 ablation study), `table`, `parsed/paper.md`):**
    > | CNN fine-tuning set | n/a | n/a | n/a | \vala | \trainvalb | \trainvalb | \trainvalb | \trainvalb |
  - **Anchor (Table 4 (ILSVRC2013 ablation study), `table`, `parsed/paper.md`):**
    > | CNN feature layer | \fc{6} | \fc{6} | \fc{6} | \fc{7} | \fc{7} | \fc{7} | \fc{7} | \fc{7} |
  - **Anchor (Table 4 (ILSVRC2013 ablation study), `table`, `parsed/paper.md`):**
    > | mAP | 20.9 | 24.1 | 24.1 | 26.5 | 29.7 | 31.0 | 30.2 | 31.4 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in Table 4 and the ablation text. The valb columns moving from 24.1% to 26.5% mAP have the same SVM training set and no bounding-box regression, but they change two things at once: CNN fine-tuning goes from n/a to vala and the feature layer goes from fc6 to fc7. The prose credits the rise to fine-tuning on vala alone, yet Table 4 contains no column that holds the layer fixed while changing only fine-tuning, and no fc7-without-fine-tuning column, so the 2.4-point gain (26.5-24.1) cannot be separated into fine-tuning, layer, and interaction effects for ILSVRC2013. No footnote, appendix, or other ILSVRC discussion explains or removes this switch. The separate VOC layer ablation is a different dataset and shows an interaction (fc7 is worse than fc6 without fine-tuning on VOC 2007 but better with it), so it cannot identify the ILSVRC2013 step. This is a minor flaw in one ablation step: later columns hold fc7 fixed and the headline 31.4% test result is not overturned by it.
  - **Anchor (Ablation study (sec:ablation_study), `text`, `parsed/paper.md`):**
    > Fine-tuning the CNN using examples from just \vala gives a modest improvement to 26.5%, however there is likely significant overfitting due to the small number of positive training examples.
  - **Anchor (Table 4 (ILSVRC2013 ablation study), `table`, `parsed/paper.md`):**
    > | SVM training set | \vala | \trainvala | \trainvalb | \trainvalb | \trainvalb | \trainvalb | \trainvalab | \trainvalab |
  - **Anchor (Table 4 (ILSVRC2013 ablation study), `table`, `parsed/paper.md`):**
    > | CNN fine-tuning set | n/a | n/a | n/a | \vala | \trainvalb | \trainvalb | \trainvalb | \trainvalb |
  - **Anchor (Table 4 (ILSVRC2013 ablation study), `table`, `parsed/paper.md`):**
    > | CNN feature layer | \fc{6} | \fc{6} | \fc{6} | \fc{7} | \fc{7} | \fc{7} | \fc{7} | \fc{7} |
  - **Anchor (Table 4 (ILSVRC2013 ablation study), `table`, `parsed/paper.md`):**
    > | mAP | 20.9 | 24.1 | 24.1 | 26.5 | 29.7 | 31.0 | 30.2 | 31.4 |


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
