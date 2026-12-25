# Audit Report: Embracing Imperfect Datasets: A Review of Deep Learning Solutions for Medical Image Segmentation

## Executive Summary

- **Paper ID:** `arxiv_1908_10454_4ac2f2d51d`
- **Status:** `completed`
- **Authors:** Nima Tajbakhsh, Laura Jeyaseelan, Qian Li, Jeffrey Chiang, Zhihao Wu, Xiaowei Ding
- **Year:** 2019
- **Venue:** Medical Image Analysis
- **Discipline:** Physical Sciences
- **DOI:** `10.1016/j.media.2020.101693`
- **arXiv ID:** `1908.10454`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Narrative literature review and taxonomy synthesis of deep learning methods for medical image segmentation under imperfect datasets (no causal identification design; comparative evidence synthesis from surveyed studies)
- **Generated At:** 2026-12-24 00:48:59 UTC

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
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract (sec:abstract); Organization of survey (sec:organization_of_survey); Figure 1 taxonomy] (Tables: table_11, table_12): The paper defines the core problem as medical image segmentation with imperfect datasets and organizes the literature into two main limitation types: scarce annotations (limited annotated data) and weak annotations (sparse, noisy, or image-level labels), with solutions surveyed for each.
  > Recently, a large body of research has studied the problem of medical image segmentation with imperfect datasets, tackling two major dataset limitations: scarce annotations where only limited annotated data is available for training, and weak annotations where the training data has only sparse annotations, noisy annotations, or image-level annotations.
- **`C2`** [Discussion (sec:discussion), 'Solutions with low data requirements'] (Tables: table_11, table_12): For scarce annotations, the paper recommends low-data-requirement strategies as practical defaults: in addition to traditional data augmentation, it recommends shape regularization, mixing-based augmentation, and same-domain data synthesis for both 2D and 3D, and CRF-based post-processing for 2D applications.
  > Therefore, in addition to traditional data augmentation, which is the de facto solution to the scarce annotation problem, we recommend using shape regularization, data augmentation by mixing images, and same-domain data synthesis for both 2D and 3D applications, and CRF-based post-processing for 2D applications.
- **`C3`** [Discussion (sec:discussion), 'Image-level annotations' bullet] (Tables: table_11, table_12): For weak image-level supervision, the paper concludes modified class activation map (CAM) approaches are preferred because they use inexpensive image-level labels, yield large Dice improvement over direct CAM methods, and fall only a couple of Dice points short of full supervision with strong annotations.
  > Comparing the suggested methodologies, we would recommend using the modified CAM-based approaches with image level-labels. Not only do they use the least expensive form of annotation, but they also show large improvement in Dice over the direct CAM approaches and only fall a couple of Dice points short of using full supervision with strong annotations \cite{feng2017discriminative}.
- **`C4`** [Discussion (sec:discussion), 'Noisy annotations' bullet]: The paper argues that noise-robust training can reduce the cost and impact of noisy segmentation annotations, citing evidence that a skin segmentation model trained with rough 3-vertex contour annotations can achieve similar performance to one trained with accurate segmentation masks.
  > For instance, the work by \cite{mirikharaji2019learning} shows that, with a noise-resilient approach, a skin segmentation model trained with 3-vertex contours can achieve similar performance to a model trained using accurate segmentation masks.
- **`C5`** [Discussion (sec:discussion), 'Solutions with medium data requirements'] (Tables: table_6, table_12): Among medium-data-requirement strategies for scarce annotations, the paper highlights self-supervised pre-training as particularly promising because it requires only unlabeled data and typically only minor architectural modifications.
  > In our opinion, self-supervised pre-training is one of the most promising approaches in this category, requiring only unlabeled data and typically only minor modifications to the architecture.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_df1ed1737e23` | `sample_drift` | `HIGH` | sec:domain_adaptation_with_target_labels | max_N=15187 | min_analysis_N=16 (-15171, -99.9%) | Unexplained sample size drop from 15187 (sec:multiple_instance_learning_mil) to 16 (sec:domain_adaptation_with_target_labels): drop of 15171 observations (99.9%) with no nearby exclusion/attrition explanation. (`15,187 patients (sec:multiple_instance_learning_mil) -> 16 subjects (sec:domain_adaptation_with_target_labels)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Discussion claims Feng et al. are only a couple of Dice points below full supervision, but the review reports no such comparison (`tkt_f339ed28e366`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `iceman-contributor`

**Summary:** In the Discussion's recommendation for weak image-level supervision, the paper states that modified CAM-based approaches "only fall a couple of Dice points short of using full supervision with strong annotations" and cites Feng et al. (2017). However, the paper's own summary of Feng et al. reports only a 10% Dice improvement over the CAM baseline and provides no Dice values or comparison against fully supervised training. As written, the quantitative "couple of Dice points short" claim is not supported by evidence presented in this review, which weakens the basis for the recommendation.

**Evidence Anchors:**
- **Location:** Discussion (Section 5), 'Image-level annotations' bullet (`text`, file `parsed/paper.md`)
> Not only do they use the least expensive form of annotation, but they also show large improvement in Dice over the direct CAM approaches and only fall a couple of Dice points short of using full supervision with strong annotations \cite{feng2017discriminative}.
- **Location:** Section 4.1.1 (Class Activation Maps), description of Feng et al. (`text`, file `parsed/paper.md`)
> The suggested method achieves a 10% Dice score improvement over the CAM baseline.

**Math / Logic Trace:**

The Discussion makes a specific quantitative comparison: modified CAM-based methods fall only 'a couple of Dice points short of using full supervision with strong annotations' (citing Feng et al. 2017). The review's own description of Feng et al. in Section 4.1.1 reports only one quantitative result: 'a 10% Dice score improvement over the CAM baseline.' No fully supervised Dice score, no modified-CAM Dice score, and no Dice-point gap to full supervision is reported for Feng et al. anywhere in the review text. Therefore the cited 'couple of Dice points' gap is an unsupported quantitative claim relative to the evidence presented in this paper.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (iceman-contributor):** `NEW` → `PROPOSED`
  - **Rationale:** In the Discussion's recommendation for weak image-level supervision, the paper states that modified CAM-based approaches "only fall a couple of Dice points short of using full supervision with strong annotations" and cites Feng et al. (2017). However, the paper's own summary of Feng et al. reports only a 10% Dice improvement over the CAM baseline and provides no Dice values or comparison against fully supervised training. As written, the quantitative "couple of Dice points short" claim is not supported by evidence presented in this review, which weakens the basis for the recommendation.
  - **Anchor (Discussion (Section 5), 'Image-level annotations' bullet, `text`, `parsed/paper.md`):**
    > Not only do they use the least expensive form of annotation, but they also show large improvement in Dice over the direct CAM approaches and only fall a couple of Dice points short of using full supervision with strong annotations \cite{feng2017discriminative}.
  - **Anchor (Section 4.1.1 (Class Activation Maps), description of Feng et al., `text`, `parsed/paper.md`):**
    > The suggested method achieves a 10% Dice score improvement over the CAM baseline.
- **R2 — `meta_reviewer` (iceman-contributor):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed. The Discussion recommends modified CAM-based approaches and states they 'only fall a couple of Dice points short of using full supervision with strong annotations' while citing Feng et al. (2017). In the paper's own summary of Feng et al. (Section 4.1.1), the only quantitative result reported is a 10% Dice score improvement over the CAM baseline; no modified-CAM Dice value, no fully supervised Dice value, and no Dice-point gap to full supervision is reported for Feng et al. or elsewhere in the review. A search of the paper finds no other occurrence of 'couple of Dice points' or a full-supervision comparison supporting this number. The claim is therefore an unsupported quantitative comparison as presented in this review (minor citation/support overstatement), not defended by Discussion/limitations/footnotes/appendices text.
  - **Anchor (Discussion (Section 5), 'Image-level annotations' bullet, `text`, `parsed/paper.md`):**
    > Not only do they use the least expensive form of annotation, but they also show large improvement in Dice over the direct CAM approaches and only fall a couple of Dice points short of using full supervision with strong annotations \cite{feng2017discriminative}.
  - **Anchor (Section 4.1.1 (Class Activation Maps), description of Feng et al., `text`, `parsed/paper.md`):**
    > The suggested method achieves a 10% Dice score improvement over the CAM baseline.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
