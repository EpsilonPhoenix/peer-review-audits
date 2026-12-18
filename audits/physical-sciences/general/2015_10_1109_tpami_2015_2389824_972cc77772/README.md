# Audit Report: Spatial Pyramid Pooling in Deep Convolutional Networks for Visual Recognition

## Executive Summary

- **Paper ID:** `10_1109_tpami_2015_2389824_972cc77772`
- **Status:** `in_review`
- **Authors:** Kaiming He, Xiangyu Zhang, Shaoqing Ren, Jian Zhong Sun
- **Year:** 2015
- **Venue:** IEEE Transactions on Pattern Analysis and Machine Intelligence
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/tpami.2015.2389824`
- **arXiv ID:** `1406.4729v4`
- **Paper Type:** `methodological`
- **Identification Strategy:** Controlled ablation and benchmark comparison (not a causal econometric design): identical CNN architectures are trained with and without spatial pyramid pooling (SPP) and with single-size vs multi-size training, then evaluated on ImageNet 2012 validation, Pascal VOC 2007 and Caltech101; for detection the SPP-net pipeline is compared head-to-head with R-CNN using the same pre-trained ZF-5 model as well as AlexNet. No RCT, DiD, IV, RDD or OLS identification strategy is used.
- **Generated At:** 2026-12-18 01:22:48 UTC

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

- **`C1`** [Section 3.1.2, Table 2 (parsed/tables/table_3.json)] (Tables: Table 2): Multi-level spatial pyramid pooling (50 bins, {6x6,3x3,2x2,1x1}, single-size training, standard 10-view testing) improves ImageNet 2012 validation error for all four baseline architectures over their no-SPP counterparts: top-1 error falls by 1.01 points for ZF-5 (35.99% to 34.98%), 0.55 for Convnet*-5 (34.93% to 34.38%), 1.26 for Overfeat-5 (34.13% to 32.87%) and 1.65 for Overfeat-7 (32.01% to 30.36%), with corresponding top-5 reductions.
  > the largest gain of top-1 error (1.65%) is given by the
- **`C2`** [Section 3.1.3, Table 2 (parsed/tables/table_3.json); multi-view extension in Section 3.1.5-3.1.6, Table 4] (Tables: Table 2, Table 4): Multi-size training (alternating 224x224 and 180x180 epochs with shared parameters, tested at 224 with 10 views) further improves ImageNet 2012 validation accuracy over single-size SPP training for all four architectures; for the best architecture (Overfeat-7) top-1 error drops to 29.68%, i.e. 2.33 points better than its no-SPP counterpart and 0.68 points better than single-size SPP training, with top-5 error 10.95%.
  > drops to 29.68%, which is 2.33% better than its no-
- **`C3`** [Section 3.1.4, Table 3 (parsed/tables/table_2.json)] (Tables: Table 3): A single full-image SPP representation (image resized so min(w,h)=256, aspect ratio preserved) beats a single center-crop view on ImageNet 2012 validation for both single-size and multi-size trained ZF-5 and Overfeat-7, showing that arbitrary-size/full-content testing helps even though training used square crops only.
  > error rates are all reduced by the full-view representation. This shows the importance of maintaining the
- **`C4`** [Sections 3.2-3.3, Tables 6, 7, 8 (parsed/tables/table_6.json, table_7.json, table_8.json)] (Tables: Table 6, Table 7, Table 8): Using ImageNet pre-trained SPP-net features as a single full-image representation with retrained SVMs and no fine-tuning or multi-view augmentation (l2-normalized features) achieves state-of-the-art transfer classification on Pascal VOC 2007 (82.44% mAP with SPP Overfeat-7 at scale 364) and Caltech101 (93.42% accuracy, exceeding the previous 88.54% record by 4.88 points); on both datasets SPP and full-view features beat crop/no-SPP ZF-5 baselines.
  > (93.42%) exceeds the previous record (88.54%) by a
- **`C5`** [Sections 4.1-4.3, Tables 9 and 10 (parsed/tables/table_9.json, table_10.json); per-category Table 11 and model combination Table 12] (Tables: Table 9, Table 10, Table 11, Table 12): SPP-net object detection on Pascal VOC 2007, which computes convolutional feature maps once for the whole image and pools SPP features in ~2,000 selective-search windows, achieves detection accuracy comparable to or better than R-CNN while being 24-102x faster in test feature computation (GPU): e.g. with the same ZF-5 pre-training, 5-scale SPP reaches 59.2% mAP (ftfc7+bounding-box regression) vs 59.2% for R-CNN at 38x total speedup (0.382s vs 14.46s per image), and 1-scale reaches 58.0% at 102x speedup.
  > 24-102× faster than the R-CNN method, while achieving better or comparable accuracy on Pascal VOC 2007.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 4)

### [HIGH] VOC gain credited to the architecture change also changes image size, with the training mode of the comparator unstated (`tkt_f5397046a21c`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Table 6 on VOC 2007, moving from (d) SPP ZF-5 full image at size 392 (fc7/9 mAP 80.10) to (e) SPP Overfeat-7 full image at size 364 (82.44) is presented as replacing the architecture with the best model, after which 'the mAP increases to 82.44%'. But the image size changes at the same time (392 to 364, a choice whose origin is never explained in the text), and (e) is explicitly multi-size trained while Sections 3.2-3.3 never state the training mode of the ZF-5 models in (a)-(d). The +2.34-point difference is therefore a combined architecture-plus-size (and possibly training-mode) change, not an isolated architecture effect. By contrast, on Caltech101 Table 7 (c) to (d) both use size 224, so that architecture comparison is like-for-like on scale. The combined (e) configuration's 82.44 score itself is not contradicted; only its attribution to the architecture is unsupported.

**Evidence Anchors:**
- **Location:** Section 3.2, final paragraph on Table 6 (e) (`text`, file `parsed/paper.md`)
> In Table 6 (e) the network architecture is replaced
- **Location:** Section 3.2, final paragraph on Table 6 (e) (`text`, file `parsed/paper.md`)
> with our best model (Overfeat-7, multi-size trained),
- **Location:** Section 3.2, final paragraph on Table 6 (e) (`text`, file `parsed/paper.md`)
> and the mAP increases to 82.44%. Table 8 summarizes
- **Location:** Table 6, size row: (d) 392, (e) 364 (`table`, file `parsed/tables/table_6.json`)
> 224×224 224×224 224×- 392×- 364×-
- **Location:** Table 6, fc7/9 row: (d) 80.10, (e) 82.44 (`table`, file `parsed/tables/table_6.json`)
> 75.90 76.45 78.39 80.10 82.44
- **Location:** Section 3.2, scale discussion for Table 6 (d) (`text`, file `parsed/paper.md`)
> features. We find that s = 392 gives the best results

**Math / Logic Trace:**

Table 6 fc7/9: (e)-(d) = 82.44-80.10 = +2.34 points. The (d)-to-(e) step changes at least two factors simultaneously: network (ZF-5 in (d) vs. Overfeat-7 in (e), per the Table 6 header) and input size (392 in (d) vs. 364 in (e), per the Table 6 size row). The text flags (e) as 'multi-size trained' but Sections 3.2-3.3 give no training mode for (d), so a third difference cannot be ruled out from the paper. With no same-size ZF-5-vs-Overfeat-7 cell reported for VOC 2007, the +2.34 cannot be decomposed into architecture, size and training-mode contributions. The standalone script prints both configurations and the +2.34 combined difference.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 6 on VOC 2007, moving from (d) SPP ZF-5 full image at size 392 (fc7/9 mAP 80.10) to (e) SPP Overfeat-7 full image at size 364 (82.44) is presented as replacing the architecture with the best model, after which 'the mAP increases to 82.44%'. But the image size changes at the same time (392 to 364, a choice whose origin is never explained in the text), and (e) is explicitly multi-size trained while Sections 3.2-3.3 never state the training mode of the ZF-5 models in (a)-(d). The +2.34-point difference is therefore a combined architecture-plus-size (and possibly training-mode) change, not an isolated architecture effect. By contrast, on Caltech101 Table 7 (c) to (d) both use size 224, so that architecture comparison is like-for-like on scale. The combined (e) configuration's 82.44 score itself is not contradicted; only its attribution to the architecture is unsupported.
  - **Anchor (Section 3.2, final paragraph on Table 6 (e), `text`, `parsed/paper.md`):**
    > In Table 6 (e) the network architecture is replaced
  - **Anchor (Section 3.2, final paragraph on Table 6 (e), `text`, `parsed/paper.md`):**
    > with our best model (Overfeat-7, multi-size trained),
  - **Anchor (Section 3.2, final paragraph on Table 6 (e), `text`, `parsed/paper.md`):**
    > and the mAP increases to 82.44%. Table 8 summarizes
  - **Anchor (Table 6, size row: (d) 392, (e) 364, `table`, `parsed/tables/table_6.json`):**
    > 224×224 224×224 224×- 392×- 364×-
  - **Anchor (Table 6, fc7/9 row: (d) 80.10, (e) 82.44, `table`, `parsed/tables/table_6.json`):**
    > 75.90 76.45 78.39 80.10 82.44
  - **Anchor (Section 3.2, scale discussion for Table 6 (d), `text`, `parsed/paper.md`):**
    > features. We find that s = 392 gives the best results
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently checked Tables 6 and Sections 3.2-3.3: fc7/9 rises from 80.10 in (d) to 82.44 in (e), a combined +2.34 points, while the size row changes from 392 to 364 at the same time as the network changes from ZF-5 to Overfeat-7. The text labels (e) multi-size trained but Sections 3.2-3.3 state no training mode for the ZF-5 models in (a)-(d); the single-size ZF-5 mention in the detection section does not define the Table 6 transfer models, and no text anywhere explains the choice of 364. No same-size VOC cell for ZF-5 versus Overfeat-7 is reported, so the +2.34 cannot be attributed to architecture alone. The Caltech101 contrast (both full models at 224) confirms this confound is specific to the VOC step. The combined 82.44 score is not contradicted; only the architecture attribution is unsupported, as the reviewer states.
  - **Anchor (Section 3.2, final paragraph on Table 6 (e), `text`, `parsed/paper.md`):**
    > In Table 6 (e) the network architecture is replaced
  - **Anchor (Section 3.2, final paragraph on Table 6 (e), `text`, `parsed/paper.md`):**
    > with our best model (Overfeat-7, multi-size trained),
  - **Anchor (Section 3.2, final paragraph on Table 6 (e), `text`, `parsed/paper.md`):**
    > and the mAP increases to 82.44%. Table 8 summarizes
  - **Anchor (Table 6, size row: (d) 392, (e) 364, `table`, `parsed/tables/table_6.json`):**
    > 224×224 224×224 224×- 392×- 364×-
  - **Anchor (Table 6, fc7/9 row: (d) 80.10, (e) 82.44, `table`, `parsed/tables/table_6.json`):**
    > 75.90 76.45 78.39 80.10 82.44
  - **Anchor (Section 3.2, scale discussion for Table 6 (d), `text`, `parsed/paper.md`):**
    > features. We find that s = 392 gives the best results

### [MEDIUM] Blanket claim that SPP-net beats the no-SPP network is contradicted for several layers (`tkt_a80d1386cac5`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.3 presents it as a common finding on both datasets that SPP-net is better than the no-SPP net (Table 7 (b) vs. (a)). The tables support that only for the fully-connected features (and, on Caltech101, for the new SPP-pool feature, which has no no-SPP counterpart). In Table 6 on VOC 2007 the SPP crop model is worse than the no-SPP crop model at conv4 (57.28 vs. 59.96), conv5 (65.43 vs. 66.34) and pool5/7 (68.76 vs. 69.14). In Table 7 on Caltech101 it is worse at conv5 (83.76 vs. 84.40) and pool5/7 (87.60 vs. 87.98). The VOC text itself correctly limits the gain to the fully-connected layers, so the later blanket wording overstates the layer-by-layer evidence. The best fully-connected/SPP-pool feature still beats the best no-SPP feature, so the main transfer conclusion survives; only the unqualified layer-general claim fails.

**Evidence Anchors:**
- **Location:** Section 3.3, paragraph beginning 'There are some common observations' (`text`, file `parsed/paper.md`)
> VOC 2007 and Caltech101 results: SPP-net is better
- **Location:** Section 3.3, common-observations paragraph (`text`, file `parsed/paper.md`)
> than the no-SPP net (Table 7 (b) vs. (a)), and the fullview representation is better than the crop ((c) vs. (b)).
- **Location:** Section 3.2, discussion of Table 6 (b) (`text`, file `parsed/paper.md`)
> 224×224 crop. The results of the fc layers improve.
- **Location:** Table 6, conv4 row: (a) no-SPP crop 59.96, (b) SPP crop 57.28 (`table`, file `parsed/tables/table_6.json`)
> 59.96 57.28 - - -
- **Location:** Table 6, conv5 row: (a) 66.34, (b) 65.43 (`table`, file `parsed/tables/table_6.json`)
> 66.34 65.43 - - -
- **Location:** Table 6, pool5/7 (6x6) row: (a) 69.14, (b) 68.76 (`table`, file `parsed/tables/table_6.json`)
> 69.14 68.76 70.82 71.67 76.09
- **Location:** Table 7, conv5 row: (a) 84.40, (b) 83.76 (`table`, file `parsed/tables/table_7.json`)
> 84.40 83.76 - -
- **Location:** Table 7, pool5/7 (6x6) row: (a) 87.98, (b) 87.60 (`table`, file `parsed/tables/table_7.json`)
> 87.98 87.60 89.46 91.46

**Math / Logic Trace:**

Table 6 (b)-(a): conv4 57.28-59.96=-2.68, conv5 65.43-66.34=-0.91, pool5/7 68.76-69.14=-0.38, fc6/8 75.55-74.86=+0.69, fc7/9 76.45-75.90=+0.55. Table 7 (b)-(a) for comparable layers: conv4 +0.91, conv5 83.76-84.40=-0.64, pool5/7 87.60-87.98=-0.38, fc6/8 +0.68, fc7/9 +0.80; the SPP-pool row (89.47 in (b)) has no (a) counterpart. Hence 'SPP-net is better than the no-SPP net' without a layer qualifier is false for 3 of 5 VOC layers and 2 of 5 comparable Caltech101 layers. Verified by the standalone script, which recomputes every (b)-(a) difference from the hard-coded Table 6 and Table 7 values.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.3 presents it as a common finding on both datasets that SPP-net is better than the no-SPP net (Table 7 (b) vs. (a)). The tables support that only for the fully-connected features (and, on Caltech101, for the new SPP-pool feature, which has no no-SPP counterpart). In Table 6 on VOC 2007 the SPP crop model is worse than the no-SPP crop model at conv4 (57.28 vs. 59.96), conv5 (65.43 vs. 66.34) and pool5/7 (68.76 vs. 69.14). In Table 7 on Caltech101 it is worse at conv5 (83.76 vs. 84.40) and pool5/7 (87.60 vs. 87.98). The VOC text itself correctly limits the gain to the fully-connected layers, so the later blanket wording overstates the layer-by-layer evidence. The best fully-connected/SPP-pool feature still beats the best no-SPP feature, so the main transfer conclusion survives; only the unqualified layer-general claim fails.
  - **Anchor (Section 3.3, paragraph beginning 'There are some common observations', `text`, `parsed/paper.md`):**
    > VOC 2007 and Caltech101 results: SPP-net is better
  - **Anchor (Section 3.3, common-observations paragraph, `text`, `parsed/paper.md`):**
    > than the no-SPP net (Table 7 (b) vs. (a)), and the fullview representation is better than the crop ((c) vs. (b)).
  - **Anchor (Section 3.2, discussion of Table 6 (b), `text`, `parsed/paper.md`):**
    > 224×224 crop. The results of the fc layers improve.
  - **Anchor (Table 6, conv4 row: (a) no-SPP crop 59.96, (b) SPP crop 57.28, `table`, `parsed/tables/table_6.json`):**
    > 59.96 57.28 - - -
  - **Anchor (Table 6, conv5 row: (a) 66.34, (b) 65.43, `table`, `parsed/tables/table_6.json`):**
    > 66.34 65.43 - - -
  - **Anchor (Table 6, pool5/7 (6x6) row: (a) 69.14, (b) 68.76, `table`, `parsed/tables/table_6.json`):**
    > 69.14 68.76 70.82 71.67 76.09
  - **Anchor (Table 7, conv5 row: (a) 84.40, (b) 83.76, `table`, `parsed/tables/table_7.json`):**
    > 84.40 83.76 - -
  - **Anchor (Table 7, pool5/7 (6x6) row: (a) 87.98, (b) 87.60, `table`, `parsed/tables/table_7.json`):**
    > 87.98 87.60 89.46 91.46
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed (b) minus (a) from Tables 6 and 7. VOC 2007: conv4 -2.68, conv5 -0.91, pool5/7 (6x6) -0.38, fc6/8 +0.69, fc7/9 +0.55. Caltech101 comparable layers: conv5 -0.64, pool5/7 (6x6) -0.38, while fc layers improve and the SPP-pool row has no no-SPP counterpart. The Section 3.3 sentence presents SPP-net as better than the no-SPP net without a layer qualifier, whereas Section 3.2 itself limits the VOC gain to the fc layers. No footnote, appendix, table note, or conclusion text rescues the unqualified wording. As the reviewer notes, the best-layer conclusion still survives, so this is correctly a minor flaw in the blanket layer-general claim.
  - **Anchor (Section 3.3, paragraph beginning 'There are some common observations', `text`, `parsed/paper.md`):**
    > VOC 2007 and Caltech101 results: SPP-net is better
  - **Anchor (Section 3.3, common-observations paragraph, `text`, `parsed/paper.md`):**
    > than the no-SPP net (Table 7 (b) vs. (a)), and the fullview representation is better than the crop ((c) vs. (b)).
  - **Anchor (Section 3.2, discussion of Table 6 (b), `text`, `parsed/paper.md`):**
    > 224×224 crop. The results of the fc layers improve.
  - **Anchor (Table 6, conv4 row: (a) no-SPP crop 59.96, (b) SPP crop 57.28, `table`, `parsed/tables/table_6.json`):**
    > 59.96 57.28 - - -
  - **Anchor (Table 6, conv5 row: (a) 66.34, (b) 65.43, `table`, `parsed/tables/table_6.json`):**
    > 66.34 65.43 - - -
  - **Anchor (Table 6, pool5/7 (6x6) row: (a) 69.14, (b) 68.76, `table`, `parsed/tables/table_6.json`):**
    > 69.14 68.76 70.82 71.67 76.09
  - **Anchor (Table 7, conv5 row: (a) 84.40, (b) 83.76, `table`, `parsed/tables/table_7.json`):**
    > 84.40 83.76 - -
  - **Anchor (Table 7, pool5/7 (6x6) row: (a) 87.98, (b) 87.60, `table`, `parsed/tables/table_7.json`):**
    > 87.98 87.60 89.46 91.46

### [MEDIUM] The data used to choose the best image size are undefined, and other sizes tried are not reported (`tkt_b656d02e630e`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `multiple_comparisons`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** For VOC 2007 the protocol defines only a training set (5,011 images) and a test set (the rest), yet the choice of size 392 is said to be made 'based on the validation set', whose size and relation to the training/test split are never defined. For Caltech101 the paper says size 224 has the best performance among the scales tested, but Table 7 reports full-image scores only at 224; the other tested scales and their scores are not given, and the data used for that choice are not identified (the protocol describes only repeated random training/testing splits). Readers therefore cannot tell whether the best-size picks were made on held-out data or on the same test splits behind the headline scores, and cannot reproduce the scale search. This does not prove the picks used test data - the VOC text says 'validation set' - it is an undefined selection protocol affecting the best-size claims (392 for ZF-5, 224 for Caltech101).

**Evidence Anchors:**
- **Location:** Section 3.2, VOC 2007 protocol paragraph (5,011 training images, rest for testing) (`text`, file `parsed/paper.md`)
> are for training, and the rest are for testing.
- **Location:** Section 3.2, scale-selection sentence for Table 6 (d) (`text`, file `parsed/paper.md`)
> (Table 6 (d)) based on the validation set. This is mainly
- **Location:** Section 3.3, Caltech101 scale sentence (`text`, file `parsed/paper.md`)
> the scale 224 has the best performance among the
- **Location:** Section 3.3, Caltech101 scale sentence (`text`, file `parsed/paper.md`)
> scales we tested on this dataset. This is mainly because
- **Location:** Section 3.3, Caltech101 sampling protocol (`text`, file `parsed/paper.md`)
> 102 categories (one background). We randomly sample 30 images per category for training and up to 50
- **Location:** Table 7, size row: full-image models (c) and (d) both at 224, no other full-image size reported (`table`, file `parsed/tables/table_7.json`)
> 224×224 224×224 224×- 224×-

**Math / Logic Trace:**

VOC 2007: 9,963 total - 5,011 training = 4,952 test images as defined; no validation-set size is defined anywhere in Sections 3.2-3.3, yet s=392 is chosen 'based on the validation set'. Caltech101: Table 7 reports full-image scores only at size 224, while the text compares 224 against plural 'scales we tested' that are neither listed nor scored, and the only splits the protocol defines are the repeated random training/testing splits used for the reported accuracy. The selection data and the size of the search are therefore unverifiable from the paper. The standalone script recomputes the VOC test count (4,952) and lists the single reported Caltech101 full-image scale.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** For VOC 2007 the protocol defines only a training set (5,011 images) and a test set (the rest), yet the choice of size 392 is said to be made 'based on the validation set', whose size and relation to the training/test split are never defined. For Caltech101 the paper says size 224 has the best performance among the scales tested, but Table 7 reports full-image scores only at 224; the other tested scales and their scores are not given, and the data used for that choice are not identified (the protocol describes only repeated random training/testing splits). Readers therefore cannot tell whether the best-size picks were made on held-out data or on the same test splits behind the headline scores, and cannot reproduce the scale search. This does not prove the picks used test data - the VOC text says 'validation set' - it is an undefined selection protocol affecting the best-size claims (392 for ZF-5, 224 for Caltech101).
  - **Anchor (Section 3.2, VOC 2007 protocol paragraph (5,011 training images, rest for testing), `text`, `parsed/paper.md`):**
    > are for training, and the rest are for testing.
  - **Anchor (Section 3.2, scale-selection sentence for Table 6 (d), `text`, `parsed/paper.md`):**
    > (Table 6 (d)) based on the validation set. This is mainly
  - **Anchor (Section 3.3, Caltech101 scale sentence, `text`, `parsed/paper.md`):**
    > the scale 224 has the best performance among the
  - **Anchor (Section 3.3, Caltech101 scale sentence, `text`, `parsed/paper.md`):**
    > scales we tested on this dataset. This is mainly because
  - **Anchor (Section 3.3, Caltech101 sampling protocol, `text`, `parsed/paper.md`):**
    > 102 categories (one background). We randomly sample 30 images per category for training and up to 50
  - **Anchor (Table 7, size row: full-image models (c) and (d) both at 224, no other full-image size reported, `table`, `parsed/tables/table_7.json`):**
    > 224×224 224×224 224×- 224×-
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified in Sections 3.2-3.3, the tables, conclusion, and footnotes: VOC 2007 defines only 5,011 training images (9,963 total, hence 4,952 rest-for-testing) yet chooses s=392 based on a validation set whose size and relation to that split are never defined. Caltech101 defines only repeated random training/testing splits, says 224 was best among the scales tested, but Table 7 reports full-image scores only at 224 and never lists the other tested scales, their scores, or the selection data. No appendix or table footnote supplies the missing protocol. The reviewer correctly does not claim proven test-set leakage; the flaw is the undefined, unverifiable size-selection protocol, correctly rated minor.
  - **Anchor (Section 3.2, VOC 2007 protocol paragraph (5,011 training images, rest for testing), `text`, `parsed/paper.md`):**
    > are for training, and the rest are for testing.
  - **Anchor (Section 3.2, scale-selection sentence for Table 6 (d), `text`, `parsed/paper.md`):**
    > (Table 6 (d)) based on the validation set. This is mainly
  - **Anchor (Section 3.3, Caltech101 scale sentence, `text`, `parsed/paper.md`):**
    > the scale 224 has the best performance among the
  - **Anchor (Section 3.3, Caltech101 scale sentence, `text`, `parsed/paper.md`):**
    > scales we tested on this dataset. This is mainly because
  - **Anchor (Section 3.3, Caltech101 sampling protocol, `text`, `parsed/paper.md`):**
    > 102 categories (one background). We randomly sample 30 images per category for training and up to 50
  - **Anchor (Table 7, size row: full-image models (c) and (d) both at 224, no other full-image size reported, `table`, `parsed/tables/table_7.json`):**
    > 224×224 224×224 224×- 224×-

### [LOW] Total time for 40,000 test images does not follow from the stated per-image time (`tkt_7d7a64140c7d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Section 4.5 the authors state that the single model takes 0.5 seconds per image to compute convolutional features and that there are about 40,000 testing images, but then state that computing those features for all testing images requires 8 GPU-hours. Multiplying 0.5 seconds by 40,000 images gives 5.56 hours, not 8 hours; even using the full 0.6 seconds per image gives 6.67 hours. By contrast the competing-method side of the same sentence checks out: 32 seconds per image for 40,000 images is 14.81 days, matching the stated 15 GPU-days. The inconsistency is localized to this total and does not affect the reported detection scores or the second-place ranking in Table 13; correcting it would make the authors' own time smaller, not larger.

**Evidence Anchors:**
- **Location:** Section 4.5 ILSVRC 2014 Detection, first paragraph (`text`, file `parsed/paper.md`)
> There are ∼450k/20k/40k images in the
- **Location:** Section 4.5 ILSVRC 2014 Detection, closing paragraph on speed (`text`, file `parsed/paper.md`)
> It takes our single model 0.6 seconds
- **Location:** Section 4.5 ILSVRC 2014 Detection, closing paragraph on speed (`text`, file `parsed/paper.md`)
> (0.5 for conv, 0.1 for fc, excluding proposals) per testing image on a GPU extracting convolutional features
- **Location:** Section 4.5 ILSVRC 2014 Detection, closing paragraph on speed (`text`, file `parsed/paper.md`)
> seconds per image in the way of RCNN. For the 40k
- **Location:** Section 4.5 ILSVRC 2014 Detection, closing paragraph on speed (`text`, file `parsed/paper.md`)
> testing images, our method requires 8 GPU·hours to
- **Location:** Section 4.5 ILSVRC 2014 Detection, closing paragraph on speed (`text`, file `parsed/paper.md`)
> compute convolutional features, while RCNN would
- **Location:** Section 4.5 ILSVRC 2014 Detection, closing paragraph on speed (`text`, file `parsed/paper.md`)
> require 15 GPU·days.

**Math / Logic Trace:**

Section 4.5 gives about 40,000 testing images and 0.5 seconds per image for convolutional features. Convolutional-feature time for all images should therefore be 40000 * 0.5 / 3600 = 5.5556 hours, not the stated 8 GPU-hours (ratio 1.44). Using the full stated 0.6 seconds per image instead gives 40000 * 0.6 / 3600 = 6.6667 hours, still not 8 hours. Reaching 8 hours at 0.5 seconds per image would require 57600 images, and reaching it for 40000 images would require 0.72 seconds per image, neither of which matches the stated figures. The parallel R-CNN calculation in the same passage is consistent: 40000 * 32 / 86400 = 14.8148 days, which rounds to the stated 15 GPU-days. Hence only the authors' own total is arithmetically inconsistent with its own inputs.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 4.5 the authors state that the single model takes 0.5 seconds per image to compute convolutional features and that there are about 40,000 testing images, but then state that computing those features for all testing images requires 8 GPU-hours. Multiplying 0.5 seconds by 40,000 images gives 5.56 hours, not 8 hours; even using the full 0.6 seconds per image gives 6.67 hours. By contrast the competing-method side of the same sentence checks out: 32 seconds per image for 40,000 images is 14.81 days, matching the stated 15 GPU-days. The inconsistency is localized to this total and does not affect the reported detection scores or the second-place ranking in Table 13; correcting it would make the authors' own time smaller, not larger.
  - **Anchor (Section 4.5 ILSVRC 2014 Detection, first paragraph, `text`, `parsed/paper.md`):**
    > There are ∼450k/20k/40k images in the
  - **Anchor (Section 4.5 ILSVRC 2014 Detection, closing paragraph on speed, `text`, `parsed/paper.md`):**
    > It takes our single model 0.6 seconds
  - **Anchor (Section 4.5 ILSVRC 2014 Detection, closing paragraph on speed, `text`, `parsed/paper.md`):**
    > (0.5 for conv, 0.1 for fc, excluding proposals) per testing image on a GPU extracting convolutional features
  - **Anchor (Section 4.5 ILSVRC 2014 Detection, closing paragraph on speed, `text`, `parsed/paper.md`):**
    > seconds per image in the way of RCNN. For the 40k
  - **Anchor (Section 4.5 ILSVRC 2014 Detection, closing paragraph on speed, `text`, `parsed/paper.md`):**
    > testing images, our method requires 8 GPU·hours to
  - **Anchor (Section 4.5 ILSVRC 2014 Detection, closing paragraph on speed, `text`, `parsed/paper.md`):**
    > compute convolutional features, while RCNN would
  - **Anchor (Section 4.5 ILSVRC 2014 Detection, closing paragraph on speed, `text`, `parsed/paper.md`):**
    > require 15 GPU·days.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in Section 4.5 and Table 13 with no valid defense in the surrounding text, footnote, conclusion, or tables. The paper states about 40k testing images and 0.5 seconds per image for convolutional features (0.6 seconds total including fully connected layers), but then states that computing convolutional features for the 40k testing images requires 8 GPU-hours. The arithmetic gives 40000*0.5/3600=5.56 hours for convolutional features and 40000*0.6/3600=6.67 hours even using the full per-image time, neither of which rounds to 8 hours. The parallel R-CNN figure in the same sentence is consistent (40000*32/86400=14.81 days, stated as 15 GPU-days), so the approximate '~40k' cannot reconcile both sides at once: reaching 8 hours at 0.5s would need 57600 images (21.33 R-CNN days) and at 0.6s would need 48000 images (17.78 R-CNN days). No overhead, proposal cost, or different image count is stated to explain the gap; proposals are explicitly excluded from the per-image timing. The error is localized to this total time and does not affect the reported 31.84% single-model and 35.11% combined mAP or the second-place ranking in Table 13.
  - **Anchor (Section 4.5 ILSVRC 2014 Detection, first paragraph, `text`, `parsed/paper.md`):**
    > There are ∼450k/20k/40k images in the
  - **Anchor (Section 4.5 ILSVRC 2014 Detection, closing paragraph on speed, `text`, `parsed/paper.md`):**
    > It takes our single model 0.6 seconds
  - **Anchor (Section 4.5 ILSVRC 2014 Detection, closing paragraph on speed, `text`, `parsed/paper.md`):**
    > (0.5 for conv, 0.1 for fc, excluding proposals) per testing image on a GPU extracting convolutional features
  - **Anchor (Section 4.5 ILSVRC 2014 Detection, closing paragraph on speed, `text`, `parsed/paper.md`):**
    > seconds per image in the way of RCNN. For the 40k
  - **Anchor (Section 4.5 ILSVRC 2014 Detection, closing paragraph on speed, `text`, `parsed/paper.md`):**
    > testing images, our method requires 8 GPU·hours to
  - **Anchor (Section 4.5 ILSVRC 2014 Detection, closing paragraph on speed, `text`, `parsed/paper.md`):**
    > compute convolutional features, while RCNN would
  - **Anchor (Section 4.5 ILSVRC 2014 Detection, closing paragraph on speed, `text`, `parsed/paper.md`):**
    > require 15 GPU·days.
  - **Verification Command (`analysis`):** `python3 -c "n=40000; print(n*0.5/3600, n*0.6/3600, n*32/86400, 8*3600/0.5, 8*3600/0.5*32/86400)"` (exit `0` — Prints 5.5556 hours (0.5s conv), 6.6667 hours (0.6s total), 14.8148 R-CNN days, 57600 images needed for 8 hours at 0.5s, and 21.3333 R-CNN days at that image count; confirming the stated 8 GPU-hours does not follow from the stated inputs while the 15 GPU-days side does.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (1)

### [MEDIUM] Multi-size pooling formula contradicts the claimed shared weights at 180x180 (`tkt_c06368e99b50`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 2.3 says the 180x180 network has a 10x10 final feature map and uses the same window and stride formula for every pyramid level, yet claims the result has the same fixed length and exactly the same parameters as the 224x224 network. For the finest 6x6 level the formula gives a 2x2 window with stride 1 on a 10x10 map, which produces 9x9 = 81 bins instead of 36. Adding the other levels gives 95 bins instead of the 50 bins used at 224x224, so the next layer would need a different size and the two networks could not share all weights as described. The reported multi-size gains in Table 2 may still come from a corrected implementation, but a reader following the written recipe cannot reproduce them.

**Evidence Anchors:**
- **Location:** Section 2.3, Multi-size training (`text`)
> size after conv5 is a×a = 10×10 in this case.
- **Location:** Section 2.3, Multi-size training (`text`)
> still use win = ⌈a/n⌉and str = ⌊a/n⌋to implement
- **Location:** Section 2.3, Multi-size training (`text`)
> same fixed length as the 224-network.
- **Location:** Section 2.3, Multi-size training (`text`)
> 180-network has exactly the same parameters as the
- **Location:** Section 3.1.2, Multi-level Pooling Improves Accuracy (`text`)
> pyramid is {6×6, 3×3, 2×2, 1×1} (totally 50 bins).
- **Location:** Section 3.1.3, Multi-size Training Improves Accuracy (`text`)
> The training sizes are 224 and 180, while the testing

**Math / Logic Trace:**

For a sliding pooling window with no padding (as in the Figure 4 example, where a=13, win=5, str=4 gives 3 outputs), the number of outputs along one side is (a-win)//str+1. At 224x224 the stated a=13 gives levels 6,3,2,1 and 36+9+4+1=50 bins, matching the experiments. At 180x180 the paper states a=10 and says to still use win=ceil(a/n), str=floor(a/n): for n=6, win=2, str=1, outputs=(10-2)//1+1=9, i.e. 81 bins not 36; levels 3,2,1 give 9,4,1 bins, totalling 95 bins. With 256 final filters the following layer would need 95*256=24320 inputs instead of 50*256=12800, contradicting the claimed identical length and exactly shared parameters. The standalone script reproduces both totals from the stated numbers.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 2.3 says the 180x180 network has a 10x10 final feature map and uses the same window and stride formula for every pyramid level, yet claims the result has the same fixed length and exactly the same parameters as the 224x224 network. For the finest 6x6 level the formula gives a 2x2 window with stride 1 on a 10x10 map, which produces 9x9 = 81 bins instead of 36. Adding the other levels gives 95 bins instead of the 50 bins used at 224x224, so the next layer would need a different size and the two networks could not share all weights as described. The reported multi-size gains in Table 2 may still come from a corrected implementation, but a reader following the written recipe cannot reproduce them.
  - **Anchor (Section 2.3, Multi-size training, `text`):**
    > size after conv5 is a×a = 10×10 in this case.
  - **Anchor (Section 2.3, Multi-size training, `text`):**
    > still use win = ⌈a/n⌉and str = ⌊a/n⌋to implement
  - **Anchor (Section 2.3, Multi-size training, `text`):**
    > same fixed length as the 224-network.
  - **Anchor (Section 2.3, Multi-size training, `text`):**
    > 180-network has exactly the same parameters as the
  - **Anchor (Section 3.1.2, Multi-level Pooling Improves Accuracy, `text`):**
    > pyramid is {6×6, 3×3, 2×2, 1×1} (totally 50 bins).
  - **Anchor (Section 3.1.3, Multi-size Training Improves Accuracy, `text`):**
    > The training sizes are 224 and 180, while the testing


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
