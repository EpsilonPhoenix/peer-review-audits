# Audit Report: DeCAF: A Deep Convolutional Activation Feature for Generic Visual Recognition

## Executive Summary

- **Paper ID:** `10_48550_arxiv_1310_1531_48941dccd7`
- **Status:** `in_review`
- **Authors:** Jeff Donahue, Yangqing Jia, Oriol Vinyals, Judy Hoffman, Zhang, Ning, Eric Tzeng, Trevor Darrell
- **Year:** 2014
- **Venue:** International Conference on Machine Learning
- **Discipline:** Physical Sciences
- **DOI:** `10.48550/arxiv.1310.1531`
- **arXiv ID:** `1310.1531`
- **Paper Type:** `methodological`
- **Identification Strategy:** No causal identification; supervised transfer-learning benchmark evaluation: freeze the ImageNet/ILSVRC-2012-trained Krizhevsky et al. CNN, extract DeCAF5/6/7 activations (with/without dropout scaling), train only linear Logistic Regression or SVM classifiers on target-task training splits (parameters cross-validated on an inner split where described), and average test accuracy over 5 random splits. No fine-tuning of CNN weights on target tasks.
- **Generated At:** 2026-12-18 00:37:27 UTC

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
| In Progress | 6 |
| Total Tickets | 9 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 4.1 Object recognition; Figure 4 (left)] (Tables: Figure 4): On Caltech-101 (30 training images per class including background, 5 random splits, parameters chosen on a 25 train/5 validation sub-split), the best method by validation accuracy — a linear SVM on frozen DeCAF6 features with dropout — reaches 86.91 ± 0.7% mean per-category test accuracy, outperforming the Yang et al. (2009) multi-feature/multi-kernel state-of-the-art (84.3%) by 2.6 percentage points.
  > Our top-performing method training a linear SVM on a single feature outperforms this method by 2.6%.
- **`C2`** [Section 4.2 Domain adaptation; Table 1] (Tables: Table 1): On Office domain adaptation (Amazon→Webcam and Dslr→Webcam, averaged over 5 train/test splits), frozen DeCAF6/DeCAF7 features with plain Logistic Regression/SVM trained on source-only (S), target-only (T) or source+target (ST), and with Daume III/Hoffman et al./Gong et al. adaptation, dramatically outperform the released SURF features and Chopra et al. (2013); e.g. SVM(ST) on DeCAF6 reaches 80.66 ± 2.3% for Amazon→Webcam and 94.79 ± 1.2% for Dslr→Webcam, where the Dslr→Webcam domain shift is described as largely non-existent with DeCAF.
  > Table 1. DeCAF dramatically outperforms the baseline SURF feature available with the Office dataset as well as the deep adaptive
- **`C3`** [Section 4.3 Subcategory recognition; Table 2] (Tables: Table 2): On the Caltech-UCSD Birds fine-grained dataset, standalone DeCAF6 with logistic regression reaches 58.75%, above DPD (Zhang et al., 2013) at 50.98% and POOF (Berg & Belhumeur, 2013) at 56.78%; pooling DeCAF6 features of predicted part boxes through the pre-trained DPD model reaches 64.96%, presented as the best accuracy reported so far in the literature.
  > performance increase, obtaining an accuracy of 64.96%,
- **`C4`** [Section 4.4 Scene recognition; Table 3] (Tables: Table 3): On SUN-397 scene recognition (50 training and 50 test images per class, averaged over 5 splits), DeCAF features reach 40.94% mean per-class accuracy, a 2.9-percentage-point improvement over Xiao et al. (2010) at 38.0%. Note an attribution inconsistency for downstream audit: the text attributes 40.94% to DeCAF7+SVM selected by cross-validation, whereas Table 3 shows 40.94 ± 0.3% for LogReg+DeCAF6 (LogReg+DeCAF7 = 40.84 ± 0.3%, SVM+DeCAF7 = 40.66 ± 0.3%) and its caption calls LogReg+DeCAF7 the bold best-validation result.
  > Our top-performing method in terms of cross-validation accuracy was to use DeCAF7 with the SVM classifier, resulting in 40.94% test performance. Comparing against the
- **`C5`** [Sections 3-4, especially Section 4 introduction and Section 4.1; Figure 4] (Tables: Figure 4): Late-layer frozen features generalise and earlier features do not: DeCAF5 (the first activations fully propagated through the convolutional layers) performs substantially worse than DeCAF6/DeCAF7 on Caltech-101 and is dropped from further evaluation, supporting the thesis that a CNN trained only on ILSVRC-2012/ImageNet object recognition yields a generic off-the-shelf feature for novel tasks without fine-tuning, with only a linear classifier then trained on target data.
  > accuracy of 86.9%. The DeCAF5 features perform substantially worse than either the DeCAF6 or DeCAF7 features,

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [MEDIUM] Bird results are called significant with no margin of error reported (`tkt_0969c871feea`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 4.3 calls the standalone bird result a significant performance increase and calls the pooled result another significant increase. Table 2, however, gives only single accuracies (58.75% standalone, 64.96% pooled, 50.98% DPD, 56.78% POOF) with no spread, no sample size, and no statistical test. The standalone lead over POOF, the strongest prior method listed and described in the text as the best part-based approach published so far, is only 1.97 percentage points. Without any measure of variation, a reader cannot tell whether that lead, or the 6.21-point gain from pooling, exceeds ordinary variation between test splits. The word significant is therefore unsupported as a statistical claim, even though the pooled method's lead over POOF (8.18 points) is larger.

**Evidence Anchors:**
- **Location:** Section 4.3 Subcategory recognition, text following Table 2 (`text`, file `parsed/paper.md`)
> listed in Table 2. DeCAF together with a simple logistic re-gression already obtains a significant performance increase
- **Location:** Section 4.3 Subcategory recognition, next sentence on part locations (`text`, file `parsed/paper.md`)
> part locations still helps, and provides another significant
- **Location:** Section 4.3 Subcategory recognition, pooled accuracy sentence (`text`, file `parsed/paper.md`)
> performance increase, obtaining an accuracy of 64.96%,
- **Location:** Table 2 caption (`table`, file `parsed/paper.md`)
> Table 2. Accuracy on the Caltech-UCSD bird dataset.
- **Location:** Table 2, DPD row (`table`, file `parsed/paper.md`)
> | DPD (Zhang et al., 2013) | 50.98 |
- **Location:** Table 2, POOF row (`table`, file `parsed/paper.md`)
> | POOF (Berg & Belhumeur, 2013) | 56.78 |
- **Location:** Section 4.3, sentence describing POOF as the best part-based approach published so far (`text`, file `parsed/paper.md`)
> 2013), which is the best part-based approach for finegrained categorization published so far.

**Math / Logic Trace:**

From Table 2: 58.75 - 56.78 = 1.97 points (standalone vs POOF); 58.75 - 50.98 = 7.77 points (standalone vs DPD); 64.96 - 58.75 = 6.21 points (pooled vs standalone); 64.96 - 56.78 = 8.18 points (pooled vs POOF); 64.96 - 50.98 = 13.98 points (pooled vs DPD). Table 2 reports no standard error, spread, split count, or test statistic for any entry, so none of these differences can be assessed for statistical significance from the paper. The smallest headline margin (1.97 points over the best prior method) is the one described as a significant increase for the standalone feature.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 4.3 calls the standalone bird result a significant performance increase and calls the pooled result another significant increase. Table 2, however, gives only single accuracies (58.75% standalone, 64.96% pooled, 50.98% DPD, 56.78% POOF) with no spread, no sample size, and no statistical test. The standalone lead over POOF, the strongest prior method listed and described in the text as the best part-based approach published so far, is only 1.97 percentage points. Without any measure of variation, a reader cannot tell whether that lead, or the 6.21-point gain from pooling, exceeds ordinary variation between test splits. The word significant is therefore unsupported as a statistical claim, even though the pooled method's lead over POOF (8.18 points) is larger.
  - **Anchor (Section 4.3 Subcategory recognition, text following Table 2, `text`, `parsed/paper.md`):**
    > listed in Table 2. DeCAF together with a simple logistic re-gression already obtains a significant performance increase
  - **Anchor (Section 4.3 Subcategory recognition, next sentence on part locations, `text`, `parsed/paper.md`):**
    > part locations still helps, and provides another significant
  - **Anchor (Section 4.3 Subcategory recognition, pooled accuracy sentence, `text`, `parsed/paper.md`):**
    > performance increase, obtaining an accuracy of 64.96%,
  - **Anchor (Table 2 caption, `table`, `parsed/paper.md`):**
    > Table 2. Accuracy on the Caltech-UCSD bird dataset.
  - **Anchor (Table 2, DPD row, `table`, `parsed/paper.md`):**
    > | DPD (Zhang et al., 2013) | 50.98 |
  - **Anchor (Table 2, POOF row, `table`, `parsed/paper.md`):**
    > | POOF (Berg & Belhumeur, 2013) | 56.78 |
  - **Anchor (Section 4.3, sentence describing POOF as the best part-based approach published so far, `text`, `parsed/paper.md`):**
    > 2013), which is the best part-based approach for finegrained categorization published so far.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. Section 4.3 uses 'significant performance increase' for both the standalone DeCAF6 result and the pooled result, while Table 2 reports only four point accuracies (58.75, 64.96, 50.98, 56.78) with no spread, sample size, split count, or test. Recomputed margins: standalone vs POOF = 1.97 points, standalone vs DPD = 7.77, pooled vs standalone = 6.21, pooled vs POOF = 8.18. I checked the Discussion (Section 5), all footnotes, Tables 1-3, and the full text for any bird-specific uncertainty or test and found none (the paper has no Limitations section or appendix, and no replication files are present). Colloquial use elsewhere does not rescue the statistical reading in this results section. The ticket is correctly scoped: it does not claim the effects are unreal, only that significance is unsupported as reported, especially for the 1.97-point lead over POOF, described in the text as the best part-based approach published so far.
  - **Anchor (Section 4.3 Subcategory recognition, text following Table 2, `text`, `parsed/paper.md`):**
    > listed in Table 2. DeCAF together with a simple logistic re-gression already obtains a significant performance increase
  - **Anchor (Section 4.3 Subcategory recognition, next sentence on part locations, `text`, `parsed/paper.md`):**
    > part locations still helps, and provides another significant
  - **Anchor (Section 4.3 Subcategory recognition, pooled accuracy sentence, `text`, `parsed/paper.md`):**
    > performance increase, obtaining an accuracy of 64.96%,
  - **Anchor (Table 2 caption, `table`, `parsed/paper.md`):**
    > Table 2. Accuracy on the Caltech-UCSD bird dataset.
  - **Anchor (Table 2, DPD row, `table`, `parsed/paper.md`):**
    > | DPD (Zhang et al., 2013) | 50.98 |
  - **Anchor (Table 2, POOF row, `table`, `parsed/paper.md`):**
    > | POOF (Berg & Belhumeur, 2013) | 56.78 |
  - **Anchor (Section 4.3, sentence describing POOF as the best part-based approach published so far, `text`, `parsed/paper.md`):**
    > 2013), which is the best part-based approach for finegrained categorization published so far.

### [MEDIUM] Pooled bird result mixes a ready-made part-finding system into the feature comparison (`tkt_a5c9767c0138`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The pooled 64.96% result reuses the DPD authors' pre-trained part-finding model, its predicted part boxes, and pooling weights derived using key-point annotations, while the standalone 58.75% result crops around the provided bounding boxes. The paper attributes the 6.21-point pooled-versus-standalone difference to taking part locations into account. That comparison changes three things at once: where the bird is localized (provided box versus predicted parts), what image content is fed to the network (a whole-bird crop versus part patches enlarged to 256 by 256), and how features are combined (one global feature versus pooled part features). The gain therefore cannot be isolated to part locations alone. The pooled-versus-original-DPD difference (13.98 points) does hold the pooling machinery constant and does support a benefit from swapping in the new features, but the pooled-versus-standalone attribution and the best-accuracy-so-far framing blend a ready-made supervised part system with the frozen-feature claim. The paper also never states that the part model or pooling weights were fitted only on training images, because it never states the bird train/test split at all.

**Evidence Anchors:**
- **Location:** Section 4.3, first approach: cropping around the provided bounding boxes (`text`, file `parsed/paper.md`)
> Our first approach adopts an ImageNet-like pipeline, in which we followed the existing protocol by cropping the images re-gions 1.5× the size of the provided bounding boxes, re-sizing them 256×256 and then feeding them into the CNN
- **Location:** Section 4.3, DPD description: pooling weights calculated using key-point annotations (`text`, file `parsed/paper.md`)
> on bird images, the pool weight for each part of each component is calculated by using the key-point annotations to
- **Location:** Section 4.3, DPD description: pooling features of predicted part boxes (`text`, file `parsed/paper.md`)
> the image features of predicted part boxes using the pooling weights. Based on the DPD implementation provided
- **Location:** Section 4.3, DPD description: same pre-trained model from the DPD authors (`text`, file `parsed/paper.md`)
> by the authors, we applied DeCAF in the same pre-trained
- **Location:** Section 4.3, DPD description: same pre-trained DPM model, part predictions, and pooling weights (`text`, file `parsed/paper.md`)
> DPM model and part predictions and used the same pooling weights. Figure 6 shows the DPM detections and visualization of pooled DPD features on a sample test image.
- **Location:** Section 4.3, replacing the original part features with DeCAF6 (`text`, file `parsed/paper.md`)
> As our first approach, we resized each predicted part box
- **Location:** Section 4.3, attribution of the pooled gain to part locations (`text`, file `parsed/paper.md`)
> part locations still helps, and provides another significant
- **Location:** Section 4.3, best-accuracy-so-far claim (`text`, file `parsed/paper.md`)
> To the best of our knowledge, this is the best accuracy re-ported so far in the literature.

**Math / Logic Trace:**

Table 2 arithmetic: pooled (predicted parts) 64.96 - standalone (provided box) 58.75 = 6.21 points. This single difference simultaneously reflects (a) localization source, provided box in approach one vs predicted part boxes in approach two; (b) input content, whole-bird crop vs each predicted part box resized to 256 by 256; and (c) aggregation, single DeCAF6 feature vs semantic pooling with weights learned using key-point annotations. By contrast, pooled 64.96 - original DPD 50.98 = 13.98 points holds the DPM and pooling weights fixed, so only that second comparison isolates the feature swap. The text's attribution of the first 6.21-point gap specifically to part locations is therefore not identified.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The pooled 64.96% result reuses the DPD authors' pre-trained part-finding model, its predicted part boxes, and pooling weights derived using key-point annotations, while the standalone 58.75% result crops around the provided bounding boxes. The paper attributes the 6.21-point pooled-versus-standalone difference to taking part locations into account. That comparison changes three things at once: where the bird is localized (provided box versus predicted parts), what image content is fed to the network (a whole-bird crop versus part patches enlarged to 256 by 256), and how features are combined (one global feature versus pooled part features). The gain therefore cannot be isolated to part locations alone. The pooled-versus-original-DPD difference (13.98 points) does hold the pooling machinery constant and does support a benefit from swapping in the new features, but the pooled-versus-standalone attribution and the best-accuracy-so-far framing blend a ready-made supervised part system with the frozen-feature claim. The paper also never states that the part model or pooling weights were fitted only on training images, because it never states the bird train/test split at all.
  - **Anchor (Section 4.3, first approach: cropping around the provided bounding boxes, `text`, `parsed/paper.md`):**
    > Our first approach adopts an ImageNet-like pipeline, in which we followed the existing protocol by cropping the images re-gions 1.5× the size of the provided bounding boxes, re-sizing them 256×256 and then feeding them into the CNN
  - **Anchor (Section 4.3, DPD description: pooling weights calculated using key-point annotations, `text`, `parsed/paper.md`):**
    > on bird images, the pool weight for each part of each component is calculated by using the key-point annotations to
  - **Anchor (Section 4.3, DPD description: pooling features of predicted part boxes, `text`, `parsed/paper.md`):**
    > the image features of predicted part boxes using the pooling weights. Based on the DPD implementation provided
  - **Anchor (Section 4.3, DPD description: same pre-trained model from the DPD authors, `text`, `parsed/paper.md`):**
    > by the authors, we applied DeCAF in the same pre-trained
  - **Anchor (Section 4.3, DPD description: same pre-trained DPM model, part predictions, and pooling weights, `text`, `parsed/paper.md`):**
    > DPM model and part predictions and used the same pooling weights. Figure 6 shows the DPM detections and visualization of pooled DPD features on a sample test image.
  - **Anchor (Section 4.3, replacing the original part features with DeCAF6, `text`, `parsed/paper.md`):**
    > As our first approach, we resized each predicted part box
  - **Anchor (Section 4.3, attribution of the pooled gain to part locations, `text`, `parsed/paper.md`):**
    > part locations still helps, and provides another significant
  - **Anchor (Section 4.3, best-accuracy-so-far claim, `text`, `parsed/paper.md`):**
    > To the best of our knowledge, this is the best accuracy re-ported so far in the literature.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in its scoped form. The standalone 58.75% uses a crop around the provided bounding box, while the pooled 64.96% resizes each predicted part box to 256x256, applies DeCAF6, and pools with the DPD authors' same pre-trained DPM model, part predictions, and pooling weights calculated using key-point annotations. The text attributes the further increase to explicitly taking structured information such as part locations. That pooled-vs-standalone difference (64.96 - 58.75 = 6.21 points) simultaneously changes localization source, image content, and aggregation, so it cannot isolate part locations alone. Disclosure of the reuse and the clean pooled-vs-original-DPD comparison (64.96 - 50.98 = 13.98 points, which holds the DPM and pooling fixed and does support the feature swap, as the ticket itself concedes) do not fix the pooled-vs-standalone attribution. No statement in Section 4.3, the Discussion, footnotes, or tables states that the part model or pooling weights were fitted only on training images, and no split is given to check this. Consensus is therefore on the narrow attribution/framing flaw as written, not on the validity of the pooled-vs-DPD feature-swap comparison.
  - **Anchor (Section 4.3, first approach: cropping around the provided bounding boxes, `text`, `parsed/paper.md`):**
    > Our first approach adopts an ImageNet-like pipeline, in which we followed the existing protocol by cropping the images re-gions 1.5× the size of the provided bounding boxes, re-sizing them 256×256 and then feeding them into the CNN
  - **Anchor (Section 4.3, DPD description: pooling weights calculated using key-point annotations, `text`, `parsed/paper.md`):**
    > on bird images, the pool weight for each part of each component is calculated by using the key-point annotations to
  - **Anchor (Section 4.3, DPD description: pooling features of predicted part boxes, `text`, `parsed/paper.md`):**
    > the image features of predicted part boxes using the pooling weights. Based on the DPD implementation provided
  - **Anchor (Section 4.3, DPD description: same pre-trained model from the DPD authors, `text`, `parsed/paper.md`):**
    > by the authors, we applied DeCAF in the same pre-trained
  - **Anchor (Section 4.3, DPD description: same pre-trained DPM model, part predictions, and pooling weights, `text`, `parsed/paper.md`):**
    > DPM model and part predictions and used the same pooling weights. Figure 6 shows the DPM detections and visualization of pooled DPD features on a sample test image.
  - **Anchor (Section 4.3, replacing the original part features with DeCAF6, `text`, `parsed/paper.md`):**
    > As our first approach, we resized each predicted part box
  - **Anchor (Section 4.3, attribution of the pooled gain to part locations, `text`, `parsed/paper.md`):**
    > part locations still helps, and provides another significant
  - **Anchor (Section 4.3, best-accuracy-so-far claim, `text`, `parsed/paper.md`):**
    > To the best of our knowledge, this is the best accuracy re-ported so far in the literature.

### [MEDIUM] Bird test setup is not described enough to check or repeat the comparison (`tkt_dac69b84445f`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 4.3 never states the bird train/test split, the number of training or test images, whether the Table 2 values are a single run or an average over splits, or how the logistic-regression classifier was regularized or validated. This omission stands out against the paper's other experiments, which state their protocols: 30 training samples per class over five splits with cross-validated parameters in Section 4.1, averaging across five train/test splits in Section 4.2, and 50 training and 50 test images per class with cross-validation in Section 4.4. Because the DPD and POOF numbers are taken from the literature, a reader cannot verify from the paper that every Table 2 entry was measured on the same test images with the same metric, cannot check whether the part model and pooling weights were fitted only on training data, and cannot repeat the classifier training. Reporting accuracies to two decimal places with no denominator and no spread compounds the problem.

**Evidence Anchors:**
- **Location:** Section 4.3, first approach: the only input protocol stated is the bounding-box crop (`text`, file `parsed/paper.md`)
> Our first approach adopts an ImageNet-like pipeline, in which we followed the existing protocol by cropping the images re-gions 1.5× the size of the provided bounding boxes, re-sizing them 256×256 and then feeding them into the CNN
- **Location:** Section 4.3, classifier training sentence (no split, sample size, or validation stated) (`text`, file `parsed/paper.md`)
> DeCAF6 and trained a multi-class logistic regression on top
- **Location:** Table 2 caption (`table`, file `parsed/paper.md`)
> Table 2. Accuracy on the Caltech-UCSD bird dataset.
- **Location:** Table 2, DeCAF6 row (single value, no spread) (`table`, file `parsed/paper.md`)
> 6 | 58.75 |
- **Location:** Table 2, pooled row (single value, no spread) (`table`, file `parsed/paper.md`)
> 6 | 64.96 |
- **Location:** Section 4.1, contrasting protocol: cross-validated parameters on a train/validation sub-split (`text`, file `parsed/paper.md`)
> random set of 30 samples per class (including the background class), and tested on the rest of the data, with parameters cross-validated for each split on a 25 train/5 validation subsplit of the training data. The results in Figure 4,
- **Location:** Section 4.1, contrasting protocol: averaged over five data splits (`text`, file `parsed/paper.md`)
> averaged over five data splits.
- **Location:** Section 4.2, contrasting protocol: averaged across 5 train/test splits (`text`, file `parsed/paper.md`)
> on the Office dataset. Table 1 presents multi-class accuracy averaged across 5 train/test splits for the domain shifts

**Math / Logic Trace:**

Table 2 contains four single accuracies (58.75, 64.96, 50.98, 56.78) and no spread, denominator, or split count for any of them; the largest gap anywhere in the table is 64.96 - 50.98 = 13.98 points. Section 4.3's protocol sentences state only the bounding-box crop, the part-box resizing, and that a logistic regression was trained, with no train/test sizes and no validation rule. The contrasting sections state exact protocols (Section 4.1: parameters cross-validated on a 25 train/5 validation sub-split and results averaged over five splits; Section 4.2: averaged across 5 splits), so the bird numbers cannot be placed on an equivalent footing from the paper alone.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 4.3 never states the bird train/test split, the number of training or test images, whether the Table 2 values are a single run or an average over splits, or how the logistic-regression classifier was regularized or validated. This omission stands out against the paper's other experiments, which state their protocols: 30 training samples per class over five splits with cross-validated parameters in Section 4.1, averaging across five train/test splits in Section 4.2, and 50 training and 50 test images per class with cross-validation in Section 4.4. Because the DPD and POOF numbers are taken from the literature, a reader cannot verify from the paper that every Table 2 entry was measured on the same test images with the same metric, cannot check whether the part model and pooling weights were fitted only on training data, and cannot repeat the classifier training. Reporting accuracies to two decimal places with no denominator and no spread compounds the problem.
  - **Anchor (Section 4.3, first approach: the only input protocol stated is the bounding-box crop, `text`, `parsed/paper.md`):**
    > Our first approach adopts an ImageNet-like pipeline, in which we followed the existing protocol by cropping the images re-gions 1.5× the size of the provided bounding boxes, re-sizing them 256×256 and then feeding them into the CNN
  - **Anchor (Section 4.3, classifier training sentence (no split, sample size, or validation stated), `text`, `parsed/paper.md`):**
    > DeCAF6 and trained a multi-class logistic regression on top
  - **Anchor (Table 2 caption, `table`, `parsed/paper.md`):**
    > Table 2. Accuracy on the Caltech-UCSD bird dataset.
  - **Anchor (Table 2, DeCAF6 row (single value, no spread), `table`, `parsed/paper.md`):**
    > 6 | 58.75 |
  - **Anchor (Table 2, pooled row (single value, no spread), `table`, `parsed/paper.md`):**
    > 6 | 64.96 |
  - **Anchor (Section 4.1, contrasting protocol: cross-validated parameters on a train/validation sub-split, `text`, `parsed/paper.md`):**
    > random set of 30 samples per class (including the background class), and tested on the rest of the data, with parameters cross-validated for each split on a 25 train/5 validation subsplit of the training data. The results in Figure 4,
  - **Anchor (Section 4.1, contrasting protocol: averaged over five data splits, `text`, `parsed/paper.md`):**
    > averaged over five data splits.
  - **Anchor (Section 4.2, contrasting protocol: averaged across 5 train/test splits, `text`, `parsed/paper.md`):**
    > on the Office dataset. Table 1 presents multi-class accuracy averaged across 5 train/test splits for the domain shifts
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. Section 4.3 states the bounding-box crop, the part-box resizing, and that a multi-class logistic regression was trained on DeCAF6, but never states the bird train/test split, number of training or test images, whether Table 2 values are a single run or an average over splits, the accuracy denominator/metric definition, or logistic-regression regularization/validation. Table 2 contains only four single values (58.75, 64.96, 50.98, 56.78) with no spread. References to following the existing crop protocol and using the DPD authors' provided implementation describe preprocessing/part pooling only; they do not supply the missing split, sample sizes, averaging, or classifier details, and I found no supplying statement in the Discussion, footnotes, Tables 1-3, or elsewhere in the full text. The contrast in the ticket is accurate: Section 4.1 states parameters cross-validated on a 25 train/5 validation sub-split and results averaged over five splits, and Section 4.2 states averaging across 5 splits; Section 4.4 likewise fixes 50 train/50 test per class with inner cross-validation. The ticket is correctly qualified as what a reader cannot verify or repeat from the paper alone.
  - **Anchor (Section 4.3, first approach: the only input protocol stated is the bounding-box crop, `text`, `parsed/paper.md`):**
    > Our first approach adopts an ImageNet-like pipeline, in which we followed the existing protocol by cropping the images re-gions 1.5× the size of the provided bounding boxes, re-sizing them 256×256 and then feeding them into the CNN
  - **Anchor (Section 4.3, classifier training sentence (no split, sample size, or validation stated), `text`, `parsed/paper.md`):**
    > DeCAF6 and trained a multi-class logistic regression on top
  - **Anchor (Table 2 caption, `table`, `parsed/paper.md`):**
    > Table 2. Accuracy on the Caltech-UCSD bird dataset.
  - **Anchor (Table 2, DeCAF6 row (single value, no spread), `table`, `parsed/paper.md`):**
    > 6 | 58.75 |
  - **Anchor (Table 2, pooled row (single value, no spread), `table`, `parsed/paper.md`):**
    > 6 | 64.96 |
  - **Anchor (Section 4.1, contrasting protocol: cross-validated parameters on a train/validation sub-split, `text`, `parsed/paper.md`):**
    > random set of 30 samples per class (including the background class), and tested on the rest of the data, with parameters cross-validated for each split on a 25 train/5 validation subsplit of the training data. The results in Figure 4,
  - **Anchor (Section 4.1, contrasting protocol: averaged over five data splits, `text`, `parsed/paper.md`):**
    > averaged over five data splits.
  - **Anchor (Section 4.2, contrasting protocol: averaged across 5 train/test splits, `text`, `parsed/paper.md`):**
    > on the Office dataset. Table 1 presents multi-class accuracy averaged across 5 train/test splits for the domain shifts


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (6)

### [HIGH] Wrong method credited with the top SUN-397 score (`tkt_c8231b27d1da`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 4.4 says the method chosen as best on the inner validation data was DeCAF7 with an SVM classifier and that this method scored 40.94% on the test data, beating the earlier 38.0% result by 2.9 points. Table 3 does not support that account: it lists DeCAF7 with an SVM at 40.66%, while 40.94% belongs to logistic regression with DeCAF6. The caption of Table 3 then gives yet another account, saying logistic regression with DeCAF7 was the method with the best validation accuracy; that method is listed at 40.84%. A reader therefore cannot tell which of the four tested combinations was actually selected, or whether its correct test score and gain over the earlier result were 40.66% and 2.66 points, 40.84% and 2.84 points, or the claimed 40.94% and about 2.9 points. All four combinations still score above the 38.0% earlier result, so the general claim of an improvement survives, but the identity of the selected method and the exact headline gain are misstated.

**Evidence Anchors:**
- **Location:** Section 4.4 Scene recognition (`text`, file `parsed/paper.md`)
> Our top-performing method in terms of cross-validation accuracy was to use DeCAF7 with the SVM classifier, resulting in 40.94% test performance. Comparing against the
- **Location:** Section 4.4 Scene recognition (`text`, file `parsed/paper.md`)
> method, we see a performance improvement of 2.9% using only DeCAF. Note that, like the state-of-the-art method
- **Location:** Table 3 (`table`, file `parsed/paper.md`)
> DeCAF6
> DeCAF7
> LogReg
> 40.94 ± 0.3
> 40.84 ± 0.3
> SVM
> 39.36 ± 0.3
> 40.66 ± 0.3
> Xiao et al. (2010)
> 38.0
- **Location:** Table 3 caption (`table`, file `parsed/paper.md`)
> Our result from the training
> protocol/classifier combination with the best validation accuracy
> – Logistic Regression with DeCAF7 – is shown in bold.

**Math / Logic Trace:**

1) Table 3 mapping: LogReg row = DeCAF6 40.94, DeCAF7 40.84; SVM row = DeCAF6 39.36, DeCAF7 40.66; Xiao et al. (2010) baseline = 38.0. 2) The Section 4.4 text names SVM+DeCAF7 as the cross-validation winner and assigns it 40.94%, but the SVM+DeCAF7 cell is 40.66%, a discrepancy of 40.94-40.66=0.28 points; 40.94% is instead the LogReg+DeCAF6 cell, the table maximum. 3) The Table 3 caption names LogReg+DeCAF7 as the best-validation combination, contradicting the text on the winner's identity; LogReg+DeCAF7 is listed at 40.84%, 0.10 points below the claimed 40.94%. 4) Gains over the 38.0 baseline are therefore 2.66 points for the text-named SVM+DeCAF7, 2.84 points for the caption-named LogReg+DeCAF7, and only 2.94 points (rounded to the claimed 2.9) for LogReg+DeCAF6, none of which is the method the text credits. 5) All four Table 3 gains (2.94, 2.84, 1.36, 2.66 points) remain positive, so the broad improvement over the baseline survives; the error distorts which method was selected and its exact headline gain, hence major rather than critical.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 4.4 says the method chosen as best on the inner validation data was DeCAF7 with an SVM classifier and that this method scored 40.94% on the test data, beating the earlier 38.0% result by 2.9 points. Table 3 does not support that account: it lists DeCAF7 with an SVM at 40.66%, while 40.94% belongs to logistic regression with DeCAF6. The caption of Table 3 then gives yet another account, saying logistic regression with DeCAF7 was the method with the best validation accuracy; that method is listed at 40.84%. A reader therefore cannot tell which of the four tested combinations was actually selected, or whether its correct test score and gain over the earlier result were 40.66% and 2.66 points, 40.84% and 2.84 points, or the claimed 40.94% and about 2.9 points. All four combinations still score above the 38.0% earlier result, so the general claim of an improvement survives, but the identity of the selected method and the exact headline gain are misstated.
  - **Anchor (Section 4.4 Scene recognition, `text`, `parsed/paper.md`):**
    > Our top-performing method in terms of cross-validation accuracy was to use DeCAF7 with the SVM classifier, resulting in 40.94% test performance. Comparing against the
  - **Anchor (Section 4.4 Scene recognition, `text`, `parsed/paper.md`):**
    > method, we see a performance improvement of 2.9% using only DeCAF. Note that, like the state-of-the-art method
  - **Anchor (Table 3, `table`, `parsed/paper.md`):**
    > DeCAF6
    > DeCAF7
    > LogReg
    > 40.94 ± 0.3
    > 40.84 ± 0.3
    > SVM
    > 39.36 ± 0.3
    > 40.66 ± 0.3
    > Xiao et al. (2010)
    > 38.0
  - **Anchor (Table 3 caption, `table`, `parsed/paper.md`):**
    > Our result from the training
    > protocol/classifier combination with the best validation accuracy
    > – Logistic Regression with DeCAF7 – is shown in bold.

### [MEDIUM] The Dslr-to-Webcam shift is called largely non-existent, but labelled target data still helps in Table 1 (`tkt_e81a8aa4a714`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Table 1 caption says that for Dslr→Webcam the change between domains is largely non-existent with the new features. Table 1 does show a much smaller remaining gap than for Amazon→Webcam, but it is not zero: adding labelled Webcam examples to the Dslr-trained classifier improves all four combinations of classifier and feature by 3.31 to 4.53 percentage points. Section 4.2 also never states how many labelled examples from each domain were used for source-only, target-only and combined training, so that gain mixes two things — correcting any remaining domain difference, and simply having extra labelled examples to learn from. On the printed evidence alone, the safer reading is that the Dslr–Webcam difference is greatly reduced, not shown to be largely gone. The large lead over the older SURF features is not affected.

**Evidence Anchors:**
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> Table 1. DeCAF dramatically outperforms the baseline SURF feature available with the Office dataset as well as the deep adaptive
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> method of Chopra et al. (2013). We report average multi class accuracy using both non-adaptive and adaptive classifiers, changing only
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> the input feature from SURF to DeCAF. Most surprisingly, in the case of Dslr→Webcam the domain shift is largely non-existent with
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> DeCAF.
- **Location:** Section 4.2 Domain adaptation (`text`, file `parsed/paper.md`)
> on the Office dataset. Table 1 presents multi-class accuracy averaged across 5 train/test splits for the domain shifts
- **Location:** Section 4.2 Domain adaptation (`text`, file `parsed/paper.md`)
> Amazon→Webcam and Dslr →Webcam. We use the
- **Location:** Section 4.2 Domain adaptation (`text`, file `parsed/paper.md`)
> standard experimental setup first presented in Saenko et al.
- **Location:** Section 4.2 Domain adaptation (`text`, file `parsed/paper.md`)
> (2010). To compare SURF with the DeCAF6, and DeCAF7
- **Location:** Section 4.2 Domain adaptation (`text`, file `parsed/paper.md`)
> deep convolutional features, we report the multi-class accuracy for each, using an SVM and Logistic Regression both
- **Location:** Section 4.2 Domain adaptation (`text`, file `parsed/paper.md`)
> trained in 3 ways: with only source data (S), only target
- **Location:** Section 4.2 Domain adaptation (`text`, file `parsed/paper.md`)
> data (T), and source and target data (ST). We also report
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> Logistic Reg. (S)
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> 88.77 ± 1.2
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> 87.38 ± 2.2
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> SVM (S)
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> 91.48 ± 1.5
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> 89.15 ± 1.7
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> Logistic Reg. (ST)
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> 92.88 ± 0.6
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> 91.91 ± 2.0
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> SVM (ST)
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> 79.12 ± 2.1
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> 46.32 ± 1.1 94.79 ± 1.2 92.96 ± 2.0

**Math / Logic Trace:**

ST minus S from Table 1, Dslr→Webcam: Logistic Regression DeCAF6 92.88-88.77=4.11; Logistic Regression DeCAF7 91.91-87.38=4.53; SVM DeCAF6 94.79-91.48=3.31; SVM DeCAF7 92.96-89.15=3.81. Amazon→Webcam equivalents are 26.72, 22.76, 28.44 and 25.22 points, so the Dslr shift is much smaller but the four Dslr gains are all positive and larger than the printed spreads of 0.6-2.2 points. Table 1 reports S=source only, T=target only, ST=source+target (Section 4.2, lines on training in 3 ways), and Section 4.2 gives no labelled-example counts per domain, so ST-S cannot be attributed purely to a domain shift rather than to additional training examples. Hence 'largely non-existent' is not established by the table, though the reduction relative to Amazon→Webcam and to SURF is real (major wording/interpretation issue, main SURF conclusion intact).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Table 1 caption says that for Dslr→Webcam the change between domains is largely non-existent with the new features. Table 1 does show a much smaller remaining gap than for Amazon→Webcam, but it is not zero: adding labelled Webcam examples to the Dslr-trained classifier improves all four combinations of classifier and feature by 3.31 to 4.53 percentage points. Section 4.2 also never states how many labelled examples from each domain were used for source-only, target-only and combined training, so that gain mixes two things — correcting any remaining domain difference, and simply having extra labelled examples to learn from. On the printed evidence alone, the safer reading is that the Dslr–Webcam difference is greatly reduced, not shown to be largely gone. The large lead over the older SURF features is not affected.
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > Table 1. DeCAF dramatically outperforms the baseline SURF feature available with the Office dataset as well as the deep adaptive
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > method of Chopra et al. (2013). We report average multi class accuracy using both non-adaptive and adaptive classifiers, changing only
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > the input feature from SURF to DeCAF. Most surprisingly, in the case of Dslr→Webcam the domain shift is largely non-existent with
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > DeCAF.
  - **Anchor (Section 4.2 Domain adaptation, `text`, `parsed/paper.md`):**
    > on the Office dataset. Table 1 presents multi-class accuracy averaged across 5 train/test splits for the domain shifts
  - **Anchor (Section 4.2 Domain adaptation, `text`, `parsed/paper.md`):**
    > Amazon→Webcam and Dslr →Webcam. We use the
  - **Anchor (Section 4.2 Domain adaptation, `text`, `parsed/paper.md`):**
    > standard experimental setup first presented in Saenko et al.
  - **Anchor (Section 4.2 Domain adaptation, `text`, `parsed/paper.md`):**
    > (2010). To compare SURF with the DeCAF6, and DeCAF7
  - **Anchor (Section 4.2 Domain adaptation, `text`, `parsed/paper.md`):**
    > deep convolutional features, we report the multi-class accuracy for each, using an SVM and Logistic Regression both
  - **Anchor (Section 4.2 Domain adaptation, `text`, `parsed/paper.md`):**
    > trained in 3 ways: with only source data (S), only target
  - **Anchor (Section 4.2 Domain adaptation, `text`, `parsed/paper.md`):**
    > data (T), and source and target data (ST). We also report
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > Logistic Reg. (S)
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > 88.77 ± 1.2
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > 87.38 ± 2.2
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > SVM (S)
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > 91.48 ± 1.5
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > 89.15 ± 1.7
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > Logistic Reg. (ST)
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > 92.88 ± 0.6
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > 91.91 ± 2.0
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > SVM (ST)
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > 79.12 ± 2.1
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > 46.32 ± 1.1 94.79 ± 1.2 92.96 ± 2.0

### [MEDIUM] Chopra comparison is presented as a DeCAF6 result without its setup, and the unqualified win fails for source-only training (`tkt_e00e6d4a7dd1`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 4.2 and the Table 1 caption say the new features dramatically outperform the Chopra et al. (2013) deep method. In Table 1 the single Chopra numbers, 58.85 for Amazon→Webcam and 78.21 for Dslr→Webcam, appear only under the DeCAF6 column with the other columns blank and no margin of error, unlike every other row. The text introduces this value only as a reported competing result for completeness, while the caption describes the table as changing only the input feature; a reader cannot tell from Section 4.2 what training data, splits or classifier produced the Chopra numbers, or whether they used the same small amount of labelled target data as the combined-training rows. The unqualified claim is also setup-dependent: with source-only training on Amazon→Webcam, DeCAF6 scores 48.58 and 52.22, below Chopra's 58.85, and on Dslr→Webcam the target-only SVM essentially ties Chopra (78.26 versus 78.21). The large lead holds only for rows that also use labelled target data or the adaptive methods.

**Evidence Anchors:**
- **Location:** Section 4.2 Domain adaptation (`text`, file `parsed/paper.md`)
> results for three adaptive methods run with each DeCAF
- **Location:** Section 4.2 Domain adaptation (`text`, file `parsed/paper.md`)
> we consider as input. Finally, for completeness we report a
- **Location:** Section 4.2 Domain adaptation (`text`, file `parsed/paper.md`)
> recent and competing deep domain adaptation result from
- **Location:** Section 4.2 Domain adaptation (`text`, file `parsed/paper.md`)
> Chopra et al. (2013). DeCAF dramatically outperforms the
- **Location:** Section 4.2 Domain adaptation (`text`, file `parsed/paper.md`)
> baseline SURF feature available with the Office dataset as
- **Location:** Section 4.2 Domain adaptation (`text`, file `parsed/paper.md`)
> well as the deep adaptive method of Chopra et al. (2013).
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> SURF
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> DeCAF6
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> DeCAF7
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> Chopra et al. (2013)
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> 58.85
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> 78.21
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> Table 1. DeCAF dramatically outperforms the baseline SURF feature available with the Office dataset as well as the deep adaptive
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> method of Chopra et al. (2013). We report average multi class accuracy using both non-adaptive and adaptive classifiers, changing only
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> the input feature from SURF to DeCAF. Most surprisingly, in the case of Dslr→Webcam the domain shift is largely non-existent with
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> Logistic Reg. (S)
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> 48.58 ± 1.3
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> SVM (S)
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> 52.22 ± 1.7
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> SVM (T)
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> 78.26 ± 2.6

**Math / Logic Trace:**

Chopra minus DeCAF6 source-only, Amazon→Webcam: Logistic Regression (S) 58.85-48.58=10.27 points above DeCAF6; SVM (S) 58.85-52.22=6.63 above — i.e. DeCAF6 minus Chopra is -10.27 and -6.63. Dslr→Webcam target-only SVM DeCAF6 minus Chopra = 78.26-78.21=+0.05. By contrast combined-training DeCAF6 rows exceed Chopra by 16.45 to 23.29 points on Amazon→Webcam and 10.19 to 16.58 on Dslr→Webcam (script output). The Chopra row has entries only in the two DeCAF6 columns (58.85, 78.21) with blanks elsewhere and no spread, in a table whose text says the adaptive methods were run with each DeCAF feature considered and Chopra is reported for completeness. Section 4.2 states no protocol for the copied Chopra numbers. The comparison therefore cannot support an unqualified dramatic-win claim as presented.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 4.2 and the Table 1 caption say the new features dramatically outperform the Chopra et al. (2013) deep method. In Table 1 the single Chopra numbers, 58.85 for Amazon→Webcam and 78.21 for Dslr→Webcam, appear only under the DeCAF6 column with the other columns blank and no margin of error, unlike every other row. The text introduces this value only as a reported competing result for completeness, while the caption describes the table as changing only the input feature; a reader cannot tell from Section 4.2 what training data, splits or classifier produced the Chopra numbers, or whether they used the same small amount of labelled target data as the combined-training rows. The unqualified claim is also setup-dependent: with source-only training on Amazon→Webcam, DeCAF6 scores 48.58 and 52.22, below Chopra's 58.85, and on Dslr→Webcam the target-only SVM essentially ties Chopra (78.26 versus 78.21). The large lead holds only for rows that also use labelled target data or the adaptive methods.
  - **Anchor (Section 4.2 Domain adaptation, `text`, `parsed/paper.md`):**
    > results for three adaptive methods run with each DeCAF
  - **Anchor (Section 4.2 Domain adaptation, `text`, `parsed/paper.md`):**
    > we consider as input. Finally, for completeness we report a
  - **Anchor (Section 4.2 Domain adaptation, `text`, `parsed/paper.md`):**
    > recent and competing deep domain adaptation result from
  - **Anchor (Section 4.2 Domain adaptation, `text`, `parsed/paper.md`):**
    > Chopra et al. (2013). DeCAF dramatically outperforms the
  - **Anchor (Section 4.2 Domain adaptation, `text`, `parsed/paper.md`):**
    > baseline SURF feature available with the Office dataset as
  - **Anchor (Section 4.2 Domain adaptation, `text`, `parsed/paper.md`):**
    > well as the deep adaptive method of Chopra et al. (2013).
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > SURF
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > DeCAF6
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > DeCAF7
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > Chopra et al. (2013)
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > 58.85
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > 78.21
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > Table 1. DeCAF dramatically outperforms the baseline SURF feature available with the Office dataset as well as the deep adaptive
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > method of Chopra et al. (2013). We report average multi class accuracy using both non-adaptive and adaptive classifiers, changing only
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > the input feature from SURF to DeCAF. Most surprisingly, in the case of Dslr→Webcam the domain shift is largely non-existent with
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > Logistic Reg. (S)
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > 48.58 ± 1.3
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > SVM (S)
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > 52.22 ± 1.7
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > SVM (T)
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > 78.26 ± 2.6

### [LOW] Section 4.1 comparison ranges disagree with Figure 4 (`tkt_7d2ca1c4d1c4`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 4.1 says DeCAF7 is about 1-2 percentage points below DeCAF6 and that dropout adds 0-2 points for every combination. Figure 4 shows instead that, with logistic regression and no dropout, DeCAF7 is 0.57 points higher than DeCAF6 (84.87 versus 84.30), and with dropout it is only 0.40 points lower (85.68 versus 86.08); only the support-vector-machine rows are 1.53 and 1.40 points lower. The dropout gains for the support vector machine are 2.14 points for DeCAF6 and 2.27 points for DeCAF7, above the stated 0-2 range. The same paragraph also says the two classifier types perform roughly equally well on DeCAF, yet for DeCAF5 without dropout they differ by 13.83 points (77.12 versus 63.29). Dropout does improve every tested combination and 86.91 remains the highest printed score, so this is a localized reporting error rather than a change to the main result.

**Evidence Anchors:**
- **Location:** Section 4.1 Object recognition (`text`, file `parsed/paper.md`)
> The DeCAF7 features generally have accuracy about 1-2%
- **Location:** Section 4.1 Object recognition (`text`, file `parsed/paper.md`)
> lower than the DeCAF6 features on this task. The dropout
- **Location:** Section 4.1 Object recognition (`text`, file `parsed/paper.md`)
> regularization technique uniformly improved results by 0-
- **Location:** Section 4.1 Object recognition (`text`, file `parsed/paper.md`)
> 2% for each classifier/feature combination. When trained
- **Location:** Section 4.1 Object recognition (`text`, file `parsed/paper.md`)
> on DeCAF, the SVM and logistic regression classifiers perform roughly equally well on this task.
- **Location:** Section 4.1 Object recognition; Figure 4 (left) (`table`, file `parsed/paper.md`)
> 63.29 ± 6.6
- **Location:** Section 4.1 Object recognition; Figure 4 (left) (`table`, file `parsed/paper.md`)
> 84.30 ± 1.6
- **Location:** Section 4.1 Object recognition; Figure 4 (left) (`table`, file `parsed/paper.md`)
> 84.87 ± 0.6
- **Location:** Section 4.1 Object recognition; Figure 4 (left) (`table`, file `parsed/paper.md`)
> 86.08 ± 0.8
- **Location:** Section 4.1 Object recognition; Figure 4 (left) (`table`, file `parsed/paper.md`)
> 85.68 ± 0.6
- **Location:** Section 4.1 Object recognition; Figure 4 (left) (`table`, file `parsed/paper.md`)
> 77.12 ± 1.1
- **Location:** Section 4.1 Object recognition; Figure 4 (left) (`table`, file `parsed/paper.md`)
> 84.77 ± 1.2
- **Location:** Section 4.1 Object recognition; Figure 4 (left) (`table`, file `parsed/paper.md`)
> 83.24 ± 1.2
- **Location:** Section 4.1 Object recognition; Figure 4 (left) (`table`, file `parsed/paper.md`)
> 86.91 ± 0.7
- **Location:** Section 4.1 Object recognition; Figure 4 (left) (`table`, file `parsed/paper.md`)
> 85.51 ± 0.9

**Math / Logic Trace:**

Dropout gains (with minus without): LogReg DeCAF6 86.08-84.30=1.78; LogReg DeCAF7 85.68-84.87=0.81; SVM DeCAF6 86.91-84.77=2.14; SVM DeCAF7 85.51-83.24=2.27. The tested range is therefore 0.81 to 2.27 points, not 0-2, and the two DeCAF5 dropout entries in Figure 4 are '-' (not tested), so 'each combination' can at most mean these four tested combinations. DeCAF7 minus DeCAF6: LogReg no dropout 84.87-84.30=+0.57 (DeCAF7 higher); LogReg dropout 85.68-86.08=-0.40; SVM no dropout 83.24-84.77=-1.53; SVM dropout 85.51-86.91=-1.40. Thus DeCAF7 is lower by between -0.57 and 1.53 points, not about 1-2 points generally. SVM minus LogReg for DeCAF5 without dropout is 77.12-63.29=13.83 points, contradicting the unqualified roughly-equal sentence. All four dropout gains are nevertheless positive and 86.91 is still the largest printed value, so the error is localized (minor).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 4.1 says DeCAF7 is about 1-2 percentage points below DeCAF6 and that dropout adds 0-2 points for every combination. Figure 4 shows instead that, with logistic regression and no dropout, DeCAF7 is 0.57 points higher than DeCAF6 (84.87 versus 84.30), and with dropout it is only 0.40 points lower (85.68 versus 86.08); only the support-vector-machine rows are 1.53 and 1.40 points lower. The dropout gains for the support vector machine are 2.14 points for DeCAF6 and 2.27 points for DeCAF7, above the stated 0-2 range. The same paragraph also says the two classifier types perform roughly equally well on DeCAF, yet for DeCAF5 without dropout they differ by 13.83 points (77.12 versus 63.29). Dropout does improve every tested combination and 86.91 remains the highest printed score, so this is a localized reporting error rather than a change to the main result.
  - **Anchor (Section 4.1 Object recognition, `text`, `parsed/paper.md`):**
    > The DeCAF7 features generally have accuracy about 1-2%
  - **Anchor (Section 4.1 Object recognition, `text`, `parsed/paper.md`):**
    > lower than the DeCAF6 features on this task. The dropout
  - **Anchor (Section 4.1 Object recognition, `text`, `parsed/paper.md`):**
    > regularization technique uniformly improved results by 0-
  - **Anchor (Section 4.1 Object recognition, `text`, `parsed/paper.md`):**
    > 2% for each classifier/feature combination. When trained
  - **Anchor (Section 4.1 Object recognition, `text`, `parsed/paper.md`):**
    > on DeCAF, the SVM and logistic regression classifiers perform roughly equally well on this task.
  - **Anchor (Section 4.1 Object recognition; Figure 4 (left), `table`, `parsed/paper.md`):**
    > 63.29 ± 6.6
  - **Anchor (Section 4.1 Object recognition; Figure 4 (left), `table`, `parsed/paper.md`):**
    > 84.30 ± 1.6
  - **Anchor (Section 4.1 Object recognition; Figure 4 (left), `table`, `parsed/paper.md`):**
    > 84.87 ± 0.6
  - **Anchor (Section 4.1 Object recognition; Figure 4 (left), `table`, `parsed/paper.md`):**
    > 86.08 ± 0.8
  - **Anchor (Section 4.1 Object recognition; Figure 4 (left), `table`, `parsed/paper.md`):**
    > 85.68 ± 0.6
  - **Anchor (Section 4.1 Object recognition; Figure 4 (left), `table`, `parsed/paper.md`):**
    > 77.12 ± 1.1
  - **Anchor (Section 4.1 Object recognition; Figure 4 (left), `table`, `parsed/paper.md`):**
    > 84.77 ± 1.2
  - **Anchor (Section 4.1 Object recognition; Figure 4 (left), `table`, `parsed/paper.md`):**
    > 83.24 ± 1.2
  - **Anchor (Section 4.1 Object recognition; Figure 4 (left), `table`, `parsed/paper.md`):**
    > 86.91 ± 0.7
  - **Anchor (Section 4.1 Object recognition; Figure 4 (left), `table`, `parsed/paper.md`):**
    > 85.51 ± 0.9

### [LOW] Winner margin in Figure 4 cannot be judged from printed spreads and validation scores (`tkt_291979d5d84c`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Figure 4 prints 86.91 +/- 0.7 for the named winner and 86.08 +/- 0.8 for the next-best recipe, but the paper never states what the +/- numbers mean. It says the winner was chosen by validation accuracy, yet it never prints those validation scores, and it gives only averages over five splits rather than split-by-split results. The winner's lead over the runner-up is 0.83 percentage points, smaller than either printed spread, so readers cannot tell from the printed results whether that specific recipe is genuinely ahead. The point-value lead over Yang et al. (2009) at 84.3 is arithmetically 2.61 points, and every dropout DeCAF6/DeCAF7 result still exceeds 84.3, so the broader comparison does not depend on this small winner margin.

**Evidence Anchors:**
- **Location:** Figure 4 caption; Section 4.1 Object recognition (`text`, file `parsed/paper.md`)
> and two classifiers. Our result from the training protocol/classifier combination with the best validation accuracy – SVM with Layer 6
- **Location:** Figure 4 caption; Section 4.1 Object recognition (`text`, file `parsed/paper.md`)
> (+ dropout) features – is shown in bold. Right: average accuracy per class on Caltech-101 at varying training set sizes.
- **Location:** Section 4.1 Object recognition (`text`, file `parsed/paper.md`)
> random set of 30 samples per class (including the background class), and tested on the rest of the data, with parameters cross-validated for each split on a 25 train/5 validation subsplit of the training data. The results in Figure 4,
- **Location:** Section 4.1 Object recognition (`text`, file `parsed/paper.md`)
> left, are reported in terms of mean accuracy per category
- **Location:** Section 4.1 Object recognition (`text`, file `parsed/paper.md`)
> averaged over five data splits.
- **Location:** Section 4.1 Object recognition (`text`, file `parsed/paper.md`)
> Our top-performing method (based on validation accuracy)
- **Location:** Section 4.1 Object recognition (`text`, file `parsed/paper.md`)
> trains a linear SVM on DeCAF6 with dropout, with test set
- **Location:** Section 4.1 Object recognition; Figure 4 (left) (`table`, file `parsed/paper.md`)
> 86.08 ± 0.8
- **Location:** Section 4.1 Object recognition; Figure 4 (left) (`table`, file `parsed/paper.md`)
> 86.91 ± 0.7
- **Location:** Section 4.1 Object recognition; Figure 4 (left) (`table`, file `parsed/paper.md`)
> Yang et al. (2009)
- **Location:** Section 4.1 Object recognition; Figure 4 (left) (`table`, file `parsed/paper.md`)
> 84.3
- **Location:** Section 4.1 Object recognition (`text`, file `parsed/paper.md`)
> Our top-performing method training a linear SVM on a single feature outperforms this method by 2.6%. Our method

**Math / Logic Trace:**

Winner margin: 86.91-86.08=0.83 points. If the printed +/- values are standard deviations over the stated five splits, an unpaired standard error of the difference is sqrt(0.7^2/5+0.8^2/5)=0.48 and the margin is 1.75 such units. If they are already standard errors, the standard error of the difference is sqrt(0.7^2+0.8^2)=1.06 and the margin is 0.78 such units. That unpaired calculation is only illustrative: the same five splits were presumably used for both recipes, so a correct paired comparison needs the split-by-split differences, which are not printed. The validation accuracies behind the stated best-validation choice among the ten printed Figure 4 combinations are likewise not printed, so that choice cannot be reconstructed. By contrast 86.91-84.3=2.61 points is correct arithmetic for the Yang comparison, and the smallest dropout DeCAF6/DeCAF7 value, 85.51, still exceeds 84.3 by 1.21 points; hence the missing information affects the named winner's small margin, not the direction of the Yang comparison (minor).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Figure 4 prints 86.91 +/- 0.7 for the named winner and 86.08 +/- 0.8 for the next-best recipe, but the paper never states what the +/- numbers mean. It says the winner was chosen by validation accuracy, yet it never prints those validation scores, and it gives only averages over five splits rather than split-by-split results. The winner's lead over the runner-up is 0.83 percentage points, smaller than either printed spread, so readers cannot tell from the printed results whether that specific recipe is genuinely ahead. The point-value lead over Yang et al. (2009) at 84.3 is arithmetically 2.61 points, and every dropout DeCAF6/DeCAF7 result still exceeds 84.3, so the broader comparison does not depend on this small winner margin.
  - **Anchor (Figure 4 caption; Section 4.1 Object recognition, `text`, `parsed/paper.md`):**
    > and two classifiers. Our result from the training protocol/classifier combination with the best validation accuracy – SVM with Layer 6
  - **Anchor (Figure 4 caption; Section 4.1 Object recognition, `text`, `parsed/paper.md`):**
    > (+ dropout) features – is shown in bold. Right: average accuracy per class on Caltech-101 at varying training set sizes.
  - **Anchor (Section 4.1 Object recognition, `text`, `parsed/paper.md`):**
    > random set of 30 samples per class (including the background class), and tested on the rest of the data, with parameters cross-validated for each split on a 25 train/5 validation subsplit of the training data. The results in Figure 4,
  - **Anchor (Section 4.1 Object recognition, `text`, `parsed/paper.md`):**
    > left, are reported in terms of mean accuracy per category
  - **Anchor (Section 4.1 Object recognition, `text`, `parsed/paper.md`):**
    > averaged over five data splits.
  - **Anchor (Section 4.1 Object recognition, `text`, `parsed/paper.md`):**
    > Our top-performing method (based on validation accuracy)
  - **Anchor (Section 4.1 Object recognition, `text`, `parsed/paper.md`):**
    > trains a linear SVM on DeCAF6 with dropout, with test set
  - **Anchor (Section 4.1 Object recognition; Figure 4 (left), `table`, `parsed/paper.md`):**
    > 86.08 ± 0.8
  - **Anchor (Section 4.1 Object recognition; Figure 4 (left), `table`, `parsed/paper.md`):**
    > 86.91 ± 0.7
  - **Anchor (Section 4.1 Object recognition; Figure 4 (left), `table`, `parsed/paper.md`):**
    > Yang et al. (2009)
  - **Anchor (Section 4.1 Object recognition; Figure 4 (left), `table`, `parsed/paper.md`):**
    > 84.3
  - **Anchor (Section 4.1 Object recognition, `text`, `parsed/paper.md`):**
    > Our top-performing method training a linear SVM on a single feature outperforms this method by 2.6%. Our method

### [LOW] Table 1 spreads are never defined, so close results cannot be judged (`tkt_fd5eb41e607b`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 1 reports averages over five train/test splits with a plus-or-minus number, but Section 4.2 and the caption never say whether that number is a standard deviation, a standard error, or something else, and the Chopra row has no plus-or-minus number at all. Several comparisons that colour the conclusions are close: on Amazon→Webcam a plain combined-training classifier on DeCAF6 reaches 80.66, between the adaptive Daume result of 82.14 and the Hoffman result of 80.06; on Dslr→Webcam a target-only DeCAF6 result of 78.26 essentially ties Chopra's 78.21. Without a definition of the spreads and without the five split-by-split results, readers cannot tell whether these small gaps are larger than ordinary split-to-split variation. The very large gaps over SURF, at least 27.21 points in every row, do not depend on this.

**Evidence Anchors:**
- **Location:** Section 4.2 Domain adaptation (`text`, file `parsed/paper.md`)
> on the Office dataset. Table 1 presents multi-class accuracy averaged across 5 train/test splits for the domain shifts
- **Location:** Section 4.2 Domain adaptation (`text`, file `parsed/paper.md`)
> Amazon→Webcam and Dslr →Webcam. We use the
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> Daume III (2007)
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> 40.26 ± 1.1 82.14 ± 1.9 81.65 ± 2.4
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> Hoffman et al. (2013) 37.66 ± 2.2
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> 80.06 ± 2.7
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> SVM (ST)
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> 80.66 ± 2.3
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> SVM (T)
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> 78.26 ± 2.6
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> Chopra et al. (2013)
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> 58.85
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> 78.21
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> Table 1. DeCAF dramatically outperforms the baseline SURF feature available with the Office dataset as well as the deep adaptive
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> method of Chopra et al. (2013). We report average multi class accuracy using both non-adaptive and adaptive classifiers, changing only
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> the input feature from SURF to DeCAF. Most surprisingly, in the case of Dslr→Webcam the domain shift is largely non-existent with
- **Location:** Section 4.2 Domain adaptation; Table 1 (`table`, file `parsed/paper.md`)
> DeCAF.

**Math / Logic Trace:**

Close margins: Daume DeCAF6 minus plain SVM(ST) DeCAF6 on Amazon→Webcam = 82.14-80.66=+1.48; Hoffman DeCAF6 minus SVM(ST) = 80.06-80.66=-0.60; Dslr→Webcam SVM(T) DeCAF6 minus Chopra = 78.26-78.21=+0.05, and Chopra has no spread. If the printed spreads were standard deviations over 5 splits, an unpaired standard error for the Daume difference would be sqrt(1.9^2/5+2.3^2/5)=1.34 (margin/SE=1.11); if they were already standard errors it would be sqrt(1.9^2+2.3^2)=2.98 (margin/SE=0.50). Either way the printed material does not define the spread and gives no split-by-split paired differences, so no defensible significance judgement for these small gaps can be reconstructed. Large SURF gaps (minimum DeCAF minus SURF = 27.21 points, SVM(T) Amazon→Webcam) are unaffected, hence minor.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 1 reports averages over five train/test splits with a plus-or-minus number, but Section 4.2 and the caption never say whether that number is a standard deviation, a standard error, or something else, and the Chopra row has no plus-or-minus number at all. Several comparisons that colour the conclusions are close: on Amazon→Webcam a plain combined-training classifier on DeCAF6 reaches 80.66, between the adaptive Daume result of 82.14 and the Hoffman result of 80.06; on Dslr→Webcam a target-only DeCAF6 result of 78.26 essentially ties Chopra's 78.21. Without a definition of the spreads and without the five split-by-split results, readers cannot tell whether these small gaps are larger than ordinary split-to-split variation. The very large gaps over SURF, at least 27.21 points in every row, do not depend on this.
  - **Anchor (Section 4.2 Domain adaptation, `text`, `parsed/paper.md`):**
    > on the Office dataset. Table 1 presents multi-class accuracy averaged across 5 train/test splits for the domain shifts
  - **Anchor (Section 4.2 Domain adaptation, `text`, `parsed/paper.md`):**
    > Amazon→Webcam and Dslr →Webcam. We use the
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > Daume III (2007)
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > 40.26 ± 1.1 82.14 ± 1.9 81.65 ± 2.4
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > Hoffman et al. (2013) 37.66 ± 2.2
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > 80.06 ± 2.7
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > SVM (ST)
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > 80.66 ± 2.3
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > SVM (T)
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > 78.26 ± 2.6
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > Chopra et al. (2013)
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > 58.85
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > 78.21
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > Table 1. DeCAF dramatically outperforms the baseline SURF feature available with the Office dataset as well as the deep adaptive
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > method of Chopra et al. (2013). We report average multi class accuracy using both non-adaptive and adaptive classifiers, changing only
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > the input feature from SURF to DeCAF. Most surprisingly, in the case of Dslr→Webcam the domain shift is largely non-existent with
  - **Anchor (Section 4.2 Domain adaptation; Table 1, `table`, `parsed/paper.md`):**
    > DeCAF.


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
