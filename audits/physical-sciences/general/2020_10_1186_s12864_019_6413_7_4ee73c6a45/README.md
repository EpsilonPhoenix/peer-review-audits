# Audit Report: The advantages of the Matthews correlation coefficient (MCC) over F1 score and accuracy in binary classification evaluation

## Executive Summary

- **Paper ID:** `10_1186_s12864_019_6413_7_4ee73c6a45`
- **Status:** `in_review`
- **Authors:** Davide Chicco, Giuseppe Jurman
- **Year:** 2020
- **Venue:** BMC Genomics
- **Discipline:** Physical Sciences
- **DOI:** `10.1186/s12864-019-6413-7`
- **PMCID:** `PMC6941312`
- **Paper Type:** `methodological`
- **Identification Strategy:** No causal identification strategy; methodological comparison of binary-classification metrics (Matthews correlation coefficient vs F1 score and accuracy) via mathematical derivation of their properties, exhaustive enumeration of all confusion matrices for given N with Pearson correlations between metrics, six constructed synthetic confusion-matrix examples, and an empirical train/validation/test classifier benchmark on colon-cancer gene-expression data with hyper-parameter selection by MCC
- **Generated At:** 2026-12-17 22:29:45 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 8 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 5 |
| Total Tickets | 13 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract (Results and Conclusions); Conclusions section] (Tables: Table 3, Table 4, Table 5): MCC is a more informative and truthful binary-classification score than accuracy and F1 score and should be preferred to them for evaluating binary classification tasks, because it produces a high score only when predictions are good in all four confusion-matrix categories, proportionally to both positive and negative class sizes.
  > We believe that the Matthews correlation coefficient should be preferred to accuracy and F1 score in evaluating binary classification tasks by all scientific communities.
- **`C2`** [Notation and mathematical foundations (Accuracy, Matthews correlation coefficient, and F1 score subsections); Tables 1-2] (Tables: Table 1, Table 2): Mathematically, MCC generates a high score only if the predictor correctly predicts the majority of both positive and negative instances; it is invariant to swapping the positive/negative labels, whereas F1 is asymmetric under class swapping and independent of true negatives, and a trivial majority classifier obtains accuracy equal to the no-information rate ni = max(n+, n-) / (n+ + n-) on imbalanced data (with MCC defined as 0 for that classifier by the authors' epsilon-limit extension).
  > MCC is the only binary classification rate that generates a high score only if the binary predictor was able to correctly predict the majority of positive data instances and the majority of negative data instances [80, 97].
- **`C3`** [Relationship between measures section; Table 3; Figure 1] (Tables: Table 3): Across all possible confusion matrices, MCC and accuracy are strongly Pearson-correlated while correlations involving F1 are below 0.8, with all correlations rising slightly with sample size N; e.g. at N=500, PCC(MCC,F1)=0.775509, PCC(MCC,accuracy)=0.920388, PCC(accuracy,F1)=0.778201, and at N=1000 the values are 0.775982, 0.921030 and 0.778652 respectively.
  > MCC and accuracy resulted strongly correlated, while the Pearson coefficient is less than 0.8 for the correlation of F1 with the other two measures (Table 3).
- **`C4`** [Results and discussion: Use cases section; Table 4; Figure 2 and Supplementary Additional Files 1-5] (Tables: Table 4): In six synthetic examples (A1, A2, B1, B2, C1, C2), MCC was the only metric that correctly indicated a prediction problem in all six cases, while accuracy and/or F1 gave overoptimistic high scores in some cases despite failure on one class; e.g. A1: accuracy=0.90, F1=0.95 but MCC=-0.03 with TN=0/9; B1: F1=0.66 but MCC=+0.07; C2: accuracy=0.90 but MCC=+0.31 with TP rate 2/11.
  > In summary, even if F1 and accuracy results were able to reflect the prediction issue in some of the six analyzed use cases, the Matthews correlation coefficient was the only score which correctly indicated the prediction problem in all six examples (Table 4).
- **`C5`** [Genomics scenario: colon cancer gene expression section; Table 5] (Tables: Table 5): On the real colon-cancer gene-expression data, the best classifier depends on the ranking metric: gradient boosting tops the MCC ranking (MCC=+0.55, TP rate=0.85, TN rate=0.69), while k-nearest neighbors tops both the F1 and accuracy rankings (F1=0.87; accuracy reported as 0.81 in text and 0.80 in Table 5; TP rate=0.92, TN rate=0.52); the radial SVM is presented as misleadingly good on F1 (0.75) and accuracy (0.67) despite MCC=+0.29 and TN rate=0.40.
  > In the MCC ranking, in fact, the top performing method is gradient boosting (MCC = +0.55), while in the F1 score ranking and in the accuracy ranking the best classifier resulted being k-NN (F1 score = 0.87 and accuracy = 0.81).

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 8)

### [HIGH] Unequal training amounts make the Table 5 ranking unfair to some methods (`tkt_110275659cad`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the colon-cancer test, gradient boosting and the decision tree learned from 80% of the 62 patients, while k-nearest neighbors and both support vector machines learned from only 60% and used another 20% to choose settings by Matthews correlation coefficient. The paper does not state that the chosen settings were then retrained on the combined 80%. Table 5 ranks all five methods together, and the two 80% methods sit at the top of the Matthews ranking (0.55 and 0.53). The ranking therefore mixes a larger training share for two methods with tuning by the same score used for ranking for the other three, so it cannot show that the ranking score alone explains who comes first.

**Evidence Anchors:**
- **Location:** Genomics scenario: colon cancer gene expression section, Experiment design paragraph (`text`)
> For gradient boosting and decision tree, we trained the classifiers on a training set containing 80% of randomly selected data instances, and test them on the test set containing the remaining 20% data instances.
- **Location:** Genomics scenario: colon cancer gene expression section, Experiment design paragraph (`text`)
> For k-NN and SVMs, we split the dataset into training set (60% data instances, randomly selected), validation set (20% data instances, randomly selected), and the test set (remaining 20% data instances).
- **Location:** Genomics scenario: colon cancer gene expression section, Experiment design paragraph (`text`)
> We trained each model having a different hyper-parameter on the training set, applied it to the validation set, and then picked the one obtaining the highest MCC as final model to be applied to the test set.
- **Location:** Genomics scenario: colon cancer gene expression section, paragraph after Experiment design (`text`)
> We then ranked the results obtained on the test sets or the validation sets first based on the MCC, then based on the F1 score, and finally based on the accuracy

**Math / Logic Trace:**

80% of 62 = 49.6 patients versus 60% of 62 = 37.2 patients: a difference of 12.4 patients, i.e. 33.3% more training patients for the gradient boosting / decision tree group. In Table 5 the Matthews ranking is gradient boosting 0.55 and decision tree 0.53 (the 80% group), followed by k-nearest neighbors 0.48, linear SVM 0.41 and radial SVM 0.29 (the 60% group). Training share and Matthews-based tuning both differ by method family at the same time as the ranking score, so the effect of the ranking score is not separated from the effect of the unequal protocol. The ranking sentence also refers to results 'on the test sets or the validation sets' without clearly stating that every Table 5 entry is a held-out test result, and no retraining of the tuned models on training-plus-validation data is stated.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the colon-cancer test, gradient boosting and the decision tree learned from 80% of the 62 patients, while k-nearest neighbors and both support vector machines learned from only 60% and used another 20% to choose settings by Matthews correlation coefficient. The paper does not state that the chosen settings were then retrained on the combined 80%. Table 5 ranks all five methods together, and the two 80% methods sit at the top of the Matthews ranking (0.55 and 0.53). The ranking therefore mixes a larger training share for two methods with tuning by the same score used for ranking for the other three, so it cannot show that the ranking score alone explains who comes first.
  - **Anchor (Genomics scenario: colon cancer gene expression section, Experiment design paragraph, `text`):**
    > For gradient boosting and decision tree, we trained the classifiers on a training set containing 80% of randomly selected data instances, and test them on the test set containing the remaining 20% data instances.
  - **Anchor (Genomics scenario: colon cancer gene expression section, Experiment design paragraph, `text`):**
    > For k-NN and SVMs, we split the dataset into training set (60% data instances, randomly selected), validation set (20% data instances, randomly selected), and the test set (remaining 20% data instances).
  - **Anchor (Genomics scenario: colon cancer gene expression section, Experiment design paragraph, `text`):**
    > We trained each model having a different hyper-parameter on the training set, applied it to the validation set, and then picked the one obtaining the highest MCC as final model to be applied to the test set.
  - **Anchor (Genomics scenario: colon cancer gene expression section, paragraph after Experiment design, `text`):**
    > We then ranked the results obtained on the test sets or the validation sets first based on the MCC, then based on the F1 score, and finally based on the accuracy
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the genomics Experiment design paragraph: gradient boosting and decision tree are trained on 80% and tested on the remaining 20%, while k-NN and both SVMs are trained on 60%, tuned on a separate 20% validation set by highest MCC, and the picked model is applied to the test set with no statement of retraining on training-plus-validation data. Table 5 then ranks all five together and the two 80%-trained methods occupy the top two MCC places (0.55 and 0.53). I checked the Conclusions limitations paragraph, Table 5 footnote, and supplementary captions (which cover only the synthetic use cases); none acknowledges or cures this unequal protocol, and there are no replication files. Training share (49.6 vs 37.2 of 62 patients, 33.3% more) is therefore confounded with the ranking score, as claimed.
  - **Anchor (Genomics scenario: colon cancer gene expression section, Experiment design paragraph, `text`):**
    > For gradient boosting and decision tree, we trained the classifiers on a training set containing 80% of randomly selected data instances, and test them on the test set containing the remaining 20% data instances.
  - **Anchor (Genomics scenario: colon cancer gene expression section, Experiment design paragraph, `text`):**
    > For k-NN and SVMs, we split the dataset into training set (60% data instances, randomly selected), validation set (20% data instances, randomly selected), and the test set (remaining 20% data instances).
  - **Anchor (Genomics scenario: colon cancer gene expression section, Experiment design paragraph, `text`):**
    > We trained each model having a different hyper-parameter on the training set, applied it to the validation set, and then picked the one obtaining the highest MCC as final model to be applied to the test set.

### [HIGH] Table 5 gives no run-to-run spread for rankings based on about 12 test patients (`tkt_fb55c5a97213`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Each method was run ten times and only the averages are shown; the Table 5 footnote says standard deviations were left out. Each run's test set is 20% of 62 patients, about 12 patients (roughly 8 with cancer and 4 to 5 healthy). The top accuracy values are separated by only 0.01 to 0.02 and the top Matthews values by 0.02, yet no spread or interval is given to judge whether the order would stay the same on another set of splits. Reusing the same 62 patients in ten overlapping splits also means ten runs are not ten independent datasets.

**Evidence Anchors:**
- **Location:** Genomics scenario: colon cancer gene expression section, Dataset paragraph (`text`)
> The dataset contains 2,000 gene probsets for 62 patients, of which 22 are healthy controls and 40 have colon cancer (35.48% negatives and 64.52% positives) [106].
- **Location:** Genomics scenario: colon cancer gene expression section, Experiment design paragraph (`text`)
> For all the classifiers, we repeated the experiment execution ten times and recorded the average results for MCC, F1 score, accuracy, true positive (TP) rate, and true negative (TN) rate.
- **Location:** Table 5 footnote (`footnote`)
> To avoid additional complexity and keep this table simple to read, we prefered to exclude the standard deviation of each result metric.

**Math / Logic Trace:**

Test size per repetition = 20% of 62 = 12.4 patients (about 8.0 positive and 4.4 negative on average). Adjacent gaps in the Table 5 rankings are only 0.02, 0.05, 0.07 and 0.12 for Matthews correlation, and 0.02, 0.01, 0.01 and 0.09 for accuracy. Even an optimistic scale based on all 62 unique patients, sqrt(0.8*0.2/62) = 0.0508, is larger than the 0.01-0.02 top gaps; a single negative patient changes one split's healthy-correct (TN) rate by about 1/4.4 = 0.2273, or 0.0227 in a ten-run average. This is a scale illustration, not a formal test, which is exactly the problem: with per-run results and standard deviations omitted, readers cannot tell whether the reported order is stable or within run-to-run noise, while the text treats the order changes as substantive evidence.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Each method was run ten times and only the averages are shown; the Table 5 footnote says standard deviations were left out. Each run's test set is 20% of 62 patients, about 12 patients (roughly 8 with cancer and 4 to 5 healthy). The top accuracy values are separated by only 0.01 to 0.02 and the top Matthews values by 0.02, yet no spread or interval is given to judge whether the order would stay the same on another set of splits. Reusing the same 62 patients in ten overlapping splits also means ten runs are not ten independent datasets.
  - **Anchor (Genomics scenario: colon cancer gene expression section, Dataset paragraph, `text`):**
    > The dataset contains 2,000 gene probsets for 62 patients, of which 22 are healthy controls and 40 have colon cancer (35.48% negatives and 64.52% positives) [106].
  - **Anchor (Genomics scenario: colon cancer gene expression section, Experiment design paragraph, `text`):**
    > For all the classifiers, we repeated the experiment execution ten times and recorded the average results for MCC, F1 score, accuracy, true positive (TP) rate, and true negative (TN) rate.
  - **Anchor (Table 5 footnote, `footnote`):**
    > To avoid additional complexity and keep this table simple to read, we prefered to exclude the standard deviation of each result metric.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified: the paper states each classifier was repeated ten times and only averages were recorded, and the Table 5 footnote explicitly says standard deviations were excluded for simplicity. With 62 patients (40 positive, 22 negative) each test set is about 12.4 patients (about 8.0 positive and 4.4 negative), while adjacent Table 5 gaps at the top are only 0.02 for MCC (0.55 vs 0.53) and 0.02 for accuracy (0.80 vs 0.78), and 0.01 in the middle of the accuracy ranking. The footnote discloses the omission but does not supply the spread, and no per-run results, intervals, or discussion of overlap between ten random splits of the same 62 patients appear elsewhere in the text, Conclusions, or supplements. The reviewer's scale arithmetic (sqrt(0.8*0.2/62)=0.0508; one negative patient is about 0.2273 of a single-split TN rate) is correct. Ranking stability therefore cannot be judged from what is reported, yet the text treats the changing top classifier as substantive evidence for C5/C1.
  - **Anchor (Genomics scenario: colon cancer gene expression section, Dataset paragraph, `text`):**
    > The dataset contains 2,000 gene probsets for 62 patients, of which 22 are healthy controls and 40 have colon cancer (35.48% negatives and 64.52% positives) [106].
  - **Anchor (Genomics scenario: colon cancer gene expression section, Experiment design paragraph, `text`):**
    > For all the classifiers, we repeated the experiment execution ten times and recorded the average results for MCC, F1 score, accuracy, true positive (TP) rate, and true negative (TN) rate.
  - **Anchor (Table 5 footnote, `footnote`):**
    > To avoid additional complexity and keep this table simple to read, we prefered to exclude the standard deviation of each result metric.

### [MEDIUM] Settings for three methods were chosen by best score on about 12 validation patients, with key details missing (`tkt_661effcddced`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** For k-nearest neighbors and both support vector machines, settings were chosen by trying values on the training data, scoring them by Matthews correlation coefficient on a 20% validation set (about 12.4 of 62 patients, roughly 4 to 5 healthy controls), and picking the highest. One healthy validation patient changes that split's healthy-correct rate by about 0.23, so the chosen setting can chase noise in a very small validation set. The description does not give the tried values, random seeds, whether splits kept the class balance fixed, or how a non-integer size such as 12.4 patients was rounded, so the tuned results cannot be recreated exactly from the paper alone.

**Evidence Anchors:**
- **Location:** Genomics scenario: colon cancer gene expression section, Experiment design paragraph (`text`)
> For k-NN and SVMs, we split the dataset into training set (60% data instances, randomly selected), validation set (20% data instances, randomly selected), and the test set (remaining 20% data instances).
- **Location:** Genomics scenario: colon cancer gene expression section, Experiment design paragraph (`text`)
> We used the validation set for the hyper-parameter optimization grid search [97]: number k of neighbors for k-NN, and cost C hyper-parameter for the SVMs.
- **Location:** Genomics scenario: colon cancer gene expression section, Experiment design paragraph (`text`)
> We trained each model having a different hyper-parameter on the training set, applied it to the validation set, and then picked the one obtaining the highest MCC as final model to be applied to the test set.

**Math / Logic Trace:**

Validation size = 20% of 62 = 12.4 patients, expected positives 20% of 40 = 8.0 and expected negatives 20% of 22 = 4.4. One negative validation patient is 1/4.4 = 0.2273 of the healthy-correct rate in a typical split, so Matthews scores used to pick k or C move in large steps and the best-scoring setting is selected on very little data. The stated percentages also give non-integer counts (60% of 62 = 37.2, 80% = 49.6), and the paper states no rounding rule, tried grid values, seeds, or class-balance handling for the splits; those omissions were checked against the full text, which contains no seed or stratification statement. This is scored as a localized reproducibility and stability problem for the three tuned methods rather than a proof that their Table 5 values are wrong.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** For k-nearest neighbors and both support vector machines, settings were chosen by trying values on the training data, scoring them by Matthews correlation coefficient on a 20% validation set (about 12.4 of 62 patients, roughly 4 to 5 healthy controls), and picking the highest. One healthy validation patient changes that split's healthy-correct rate by about 0.23, so the chosen setting can chase noise in a very small validation set. The description does not give the tried values, random seeds, whether splits kept the class balance fixed, or how a non-integer size such as 12.4 patients was rounded, so the tuned results cannot be recreated exactly from the paper alone.
  - **Anchor (Genomics scenario: colon cancer gene expression section, Experiment design paragraph, `text`):**
    > For k-NN and SVMs, we split the dataset into training set (60% data instances, randomly selected), validation set (20% data instances, randomly selected), and the test set (remaining 20% data instances).
  - **Anchor (Genomics scenario: colon cancer gene expression section, Experiment design paragraph, `text`):**
    > We used the validation set for the hyper-parameter optimization grid search [97]: number k of neighbors for k-NN, and cost C hyper-parameter for the SVMs.
  - **Anchor (Genomics scenario: colon cancer gene expression section, Experiment design paragraph, `text`):**
    > We trained each model having a different hyper-parameter on the training set, applied it to the validation set, and then picked the one obtaining the highest MCC as final model to be applied to the test set.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified as a minor, localized flaw: k, C and the SVM settings were picked by highest MCC on a 20% validation set, i.e. about 12.4 of 62 patients with about 4.4 expected negatives, so one healthy validation patient is about 1/4.4 = 0.2273 of that split's TN rate and the selected setting can chase small-sample noise. I searched the full text, Conclusions limitations, footnotes and supplementary captions for the tried grid values, random seeds, stratification/class-balance handling, and a rounding rule for non-integer counts such as 37.2 (60%) and 49.6 (80%); none is given, and no replication code is present. This does not prove the Table 5 values are wrong, which matches the reviewer's minor impact tier, but the tuned results cannot be recreated exactly from the paper alone.
  - **Anchor (Genomics scenario: colon cancer gene expression section, Experiment design paragraph, `text`):**
    > For k-NN and SVMs, we split the dataset into training set (60% data instances, randomly selected), validation set (20% data instances, randomly selected), and the test set (remaining 20% data instances).
  - **Anchor (Genomics scenario: colon cancer gene expression section, Experiment design paragraph, `text`):**
    > We used the validation set for the hyper-parameter optimization grid search [97]: number k of neighbors for k-NN, and cost C hyper-parameter for the SVMs.
  - **Anchor (Genomics scenario: colon cancer gene expression section, Experiment design paragraph, `text`):**
    > We trained each model having a different hyper-parameter on the training set, applied it to the validation set, and then picked the one obtaining the highest MCC as final model to be applied to the test set.

### [MEDIUM] Recap swaps the majority-class labels for three use cases (`tkt_e22e5eb9cddb`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the Recap paragraphs after the six examples, Use case A1 is called negatively imbalanced and Use cases C1 and C2 are called positively imbalanced. That reverses the labels used in the individual example headings and in Table 4: A1 has 91 positives and 9 negatives, while C1 has 10 positives and 90 negatives and C2 has 11 positives and 89 negatives. The scores themselves are unaffected, but a reader following the Recap is told the wrong group is in the majority in half the examples.

**Evidence Anchors:**
- **Location:** Table 4, Use case A1 row (`table`, file `parsed/tables/tab4.json`)
> Use case A1 Positively imbalanced dataset | 91 | 9 | 90 | 1 | 0 | 9 | 0.90 | 0.95
- **Location:** Use cases section, Recap paragraph for Use case A1 (`text`, file `parsed/paper.md`)
> For the Use case A1 (negatively imbalanced dataset)
- **Location:** Table 4, Use case C1 row (`table`, file `parsed/tables/tab4.json`)
> Use case C1 Negatively imbalanced dataset | 10 | 90 | 9 | 1 | 1 | 89 | 0.10 | 0.17
- **Location:** Use cases section, Recap paragraph for Use case C1 (`text`, file `parsed/paper.md`)
> in the Use case C1 (positively imbalanced dataset)
- **Location:** Table 4, Use case C2 row (`table`, file `parsed/tables/tab4.json`)
> Use case C2 Negatively imbalanced dataset | 11 | 89 | 2 | 9 | 88 | 1 | 0.90 | 0.29
- **Location:** Use cases section, Recap paragraph for Use case C2 (`text`, file `parsed/paper.md`)
> in the last Use case C2 (positively imbalanced dataset)

**Math / Logic Trace:**

A dataset is called positively imbalanced in the example headings when positives are the larger group and negatively imbalanced when negatives are larger. Table 4 counts give A1: 91 positives vs 9 negatives (positively imbalanced, not negatively); C1: 10 vs 90 (negatively, not positively); C2: 11 vs 89 (negatively, not positively). The verification script applies exactly that majority rule to the Table 4 counts and prints match=False for all three Recap labels.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the Recap paragraphs after the six examples, Use case A1 is called negatively imbalanced and Use cases C1 and C2 are called positively imbalanced. That reverses the labels used in the individual example headings and in Table 4: A1 has 91 positives and 9 negatives, while C1 has 10 positives and 90 negatives and C2 has 11 positives and 89 negatives. The scores themselves are unaffected, but a reader following the Recap is told the wrong group is in the majority in half the examples.
  - **Anchor (Table 4, Use case A1 row, `table`, `parsed/tables/tab4.json`):**
    > Use case A1 Positively imbalanced dataset | 91 | 9 | 90 | 1 | 0 | 9 | 0.90 | 0.95
  - **Anchor (Use cases section, Recap paragraph for Use case A1, `text`, `parsed/paper.md`):**
    > For the Use case A1 (negatively imbalanced dataset)
  - **Anchor (Table 4, Use case C1 row, `table`, `parsed/tables/tab4.json`):**
    > Use case C1 Negatively imbalanced dataset | 10 | 90 | 9 | 1 | 1 | 89 | 0.10 | 0.17
  - **Anchor (Use cases section, Recap paragraph for Use case C1, `text`, `parsed/paper.md`):**
    > in the Use case C1 (positively imbalanced dataset)
  - **Anchor (Table 4, Use case C2 row, `table`, `parsed/tables/tab4.json`):**
    > Use case C2 Negatively imbalanced dataset | 11 | 89 | 2 | 9 | 88 | 1 | 0.90 | 0.29
  - **Anchor (Use cases section, Recap paragraph for Use case C2, `text`, `parsed/paper.md`):**
    > in the last Use case C2 (positively imbalanced dataset)
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** I independently verified the label swap in the paper itself. The example headings and Table 4 call A1 positively imbalanced (91 positives, 9 negatives), C1 negatively imbalanced (10 positives, 90 negatives), and C2 negatively imbalanced (11 positives, 89 negatives). The Recap paragraphs call A1 negatively imbalanced and C1 and C2 positively imbalanced, the exact reverse. No footnote, appendix, or later definition explains a different labelling rule, and a later summary sentence again calls A1 positively imbalanced. This is a genuine flaw, although it does not change any score.
  - **Anchor (Table 4, Use case A1 row, `table`, `parsed/tables/tab4.json`):**
    > Use case A1 Positively imbalanced dataset | 91 | 9 | 90 | 1 | 0 | 9 | 0.90 | 0.95
  - **Anchor (Use cases section, Recap paragraph for Use case A1, `text`, `parsed/paper.md`):**
    > For the Use case A1 (negatively imbalanced dataset)
  - **Anchor (Table 4, Use case C1 row, `table`, `parsed/tables/tab4.json`):**
    > Use case C1 Negatively imbalanced dataset | 10 | 90 | 9 | 1 | 1 | 89 | 0.10 | 0.17
  - **Anchor (Use cases section, Recap paragraph for Use case C1, `text`, `parsed/paper.md`):**
    > in the Use case C1 (positively imbalanced dataset)
  - **Anchor (Table 4, Use case C2 row, `table`, `parsed/tables/tab4.json`):**
    > Use case C2 Negatively imbalanced dataset | 11 | 89 | 2 | 9 | 88 | 1 | 0.90 | 0.29
  - **Anchor (Use cases section, Recap paragraph for Use case C2, `text`, `parsed/paper.md`):**
    > in the last Use case C2 (positively imbalanced dataset)

### [MEDIUM] Recap reverses whether accuracy flagged the problem in A2 and C1 (`tkt_27e8bf50f7e4`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** For Use case A2 the Recap says accuracy showed an excessively high result and credits only F1 and the Matthews score with reflecting the poor prediction. For Use case C1 the Recap again calls accuracy overoptimistic and inflated. Both statements contradict the example sections and Table 4: in A2 accuracy is 0.24 and in C1 it is 0.10, the individual sections describe all three scores as low, and Table 4 lists accuracy among the informative responses for both cases. The Recap therefore misstates which scores warned about the poor predictions in these two examples.

**Evidence Anchors:**
- **Location:** Use cases section, Recap paragraph for Use case A2 (`text`, file `parsed/paper.md`)
> Even if accuracy showed an excessively high result score, the values of F1 and MCC correctly reflected the low quality of the prediction.
- **Location:** Use cases section, Use case A2 description (`text`, file `parsed/paper.md`)
> all three statistical rates showed a low score which emphasized the deficiency in the prediction process (accuracy = 0.24, F1
- **Location:** Use cases section, Recap paragraph for Use case C1 (`text`, file `parsed/paper.md`)
> Here, accuracy again generated an overoptimistic inflated score, while F1 and the MCC correctly produced low results that indicated a problem in the prediction process.
- **Location:** Use cases section, Use case C1 description (`text`, file `parsed/paper.md`)
> all three statistical scores generated low results that reflect the mediocre quality of the prediction: F1
- **Location:** Table 4 footnote (`footnote`, file `parsed/paper.md`)
> for the Use case A2, B2, C1, all the three rates (accuracy, F1, and MCC) are able to show this information.

**Math / Logic Trace:**

Accuracy is (correctly classified cases) / (all cases) = (TP+TN)/100. For A2, TP=5 and TN=19, so accuracy = 24/100 = 0.24, a low score, not excessively high. For C1, TP=9 and TN=1, so accuracy = 10/100 = 0.10, also low, not overoptimistically inflated. The verification script recomputes both accuracies from the Table 4 confusion matrices and prints 0.24 and 0.10.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** For Use case A2 the Recap says accuracy showed an excessively high result and credits only F1 and the Matthews score with reflecting the poor prediction. For Use case C1 the Recap again calls accuracy overoptimistic and inflated. Both statements contradict the example sections and Table 4: in A2 accuracy is 0.24 and in C1 it is 0.10, the individual sections describe all three scores as low, and Table 4 lists accuracy among the informative responses for both cases. The Recap therefore misstates which scores warned about the poor predictions in these two examples.
  - **Anchor (Use cases section, Recap paragraph for Use case A2, `text`, `parsed/paper.md`):**
    > Even if accuracy showed an excessively high result score, the values of F1 and MCC correctly reflected the low quality of the prediction.
  - **Anchor (Use cases section, Use case A2 description, `text`, `parsed/paper.md`):**
    > all three statistical rates showed a low score which emphasized the deficiency in the prediction process (accuracy = 0.24, F1
  - **Anchor (Use cases section, Recap paragraph for Use case C1, `text`, `parsed/paper.md`):**
    > Here, accuracy again generated an overoptimistic inflated score, while F1 and the MCC correctly produced low results that indicated a problem in the prediction process.
  - **Anchor (Use cases section, Use case C1 description, `text`, `parsed/paper.md`):**
    > all three statistical scores generated low results that reflect the mediocre quality of the prediction: F1
  - **Anchor (Table 4 footnote, `footnote`, `parsed/paper.md`):**
    > for the Use case A2, B2, C1, all the three rates (accuracy, F1, and MCC) are able to show this information.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** I recomputed both accuracies from the stated counts and checked the surrounding text. For A2, (5 true positives + 19 true negatives) / 100 = 0.24. For C1, (9 + 1) / 100 = 0.10. Both are low scores, and the individual example sections say all three scores were low, while the Table 4 footnote says all three rates were able to show the problem for A2, B2 and C1. The Recap instead calls accuracy excessively high in A2 and overoptimistically inflated in C1. That directly contradicts the numbers and the rest of the paper, so the ticket stands.
  - **Anchor (Use cases section, Recap paragraph for Use case A2, `text`, `parsed/paper.md`):**
    > Even if accuracy showed an excessively high result score, the values of F1 and MCC correctly reflected the low quality of the prediction.
  - **Anchor (Use cases section, Use case A2 description, `text`, `parsed/paper.md`):**
    > all three statistical rates showed a low score which emphasized the deficiency in the prediction process (accuracy = 0.24, F1
  - **Anchor (Use cases section, Recap paragraph for Use case C1, `text`, `parsed/paper.md`):**
    > Here, accuracy again generated an overoptimistic inflated score, while F1 and the MCC correctly produced low results that indicated a problem in the prediction process.
  - **Anchor (Use cases section, Use case C1 description, `text`, `parsed/paper.md`):**
    > all three statistical scores generated low results that reflect the mediocre quality of the prediction: F1
  - **Anchor (Table 4 footnote, `footnote`, `parsed/paper.md`):**
    > for the Use case A2, B2, C1, all the three rates (accuracy, F1, and MCC) are able to show this information.

### [MEDIUM] Recap reverses which class failed in Use case C2 (`tkt_49d434fcf7ed`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Recap for Use case C2 says the classifier failed on negative cases and had few correctly identified negatives. The example itself shows the opposite: 88 of 89 healthy (negative) cases were correctly identified, while only 2 of 11 sick (positive) cases were correctly found. Accuracy is high precisely because the large negative group was handled well; the poor sick-case detection is what F1 and the Matthews score expose.

**Evidence Anchors:**
- **Location:** Use cases section, Recap paragraph for Use case C2 (`text`, file `parsed/paper.md`)
> the prediction technique failed in predicting negative elements, and therefore its confusion matrix showed a low percentage of true negatives.
- **Location:** Use cases section, Use case C2 description (`text`, file `parsed/paper.md`)
> correctly identify multiple negative data instances (88 healthy patients out of 89)
- **Location:** Use cases section, Use case C2 description (`text`, file `parsed/paper.md`)
> but unable to correctly predict most of sick patients (only 2 true positives out of 11 possible elements)
- **Location:** Use cases section, Use case C2 description (`text`, file `parsed/paper.md`)
> TP = 2, FN = 9, TN = 88, FP = 1

**Math / Logic Trace:**

For C2 the confusion matrix is TP=2, FN=9, TN=88, FP=1. The correctly identified fraction for sick patients is TP/(TP+FN) = 2/11 = 0.1818, while for healthy controls it is TN/(TN+FP) = 88/89 = 0.9888. So the classifier succeeded on negatives and failed on positives, the reverse of the Recap sentence. The verification script computes both fractions from the stated counts.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Recap for Use case C2 says the classifier failed on negative cases and had few correctly identified negatives. The example itself shows the opposite: 88 of 89 healthy (negative) cases were correctly identified, while only 2 of 11 sick (positive) cases were correctly found. Accuracy is high precisely because the large negative group was handled well; the poor sick-case detection is what F1 and the Matthews score expose.
  - **Anchor (Use cases section, Recap paragraph for Use case C2, `text`, `parsed/paper.md`):**
    > the prediction technique failed in predicting negative elements, and therefore its confusion matrix showed a low percentage of true negatives.
  - **Anchor (Use cases section, Use case C2 description, `text`, `parsed/paper.md`):**
    > correctly identify multiple negative data instances (88 healthy patients out of 89)
  - **Anchor (Use cases section, Use case C2 description, `text`, `parsed/paper.md`):**
    > but unable to correctly predict most of sick patients (only 2 true positives out of 11 possible elements)
  - **Anchor (Use cases section, Use case C2 description, `text`, `parsed/paper.md`):**
    > TP = 2, FN = 9, TN = 88, FP = 1
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** I verified the C2 counts directly. The stated matrix is 2 true positives, 9 false negatives, 88 true negatives and 1 false positive. So 88 of 89 healthy (negative) cases were correctly identified, about 98.9%, while only 2 of 11 sick (positive) cases were found, about 18.2%. The example text says exactly that. The Recap reverses it, claiming failure on negative cases and few true negatives. The ticket is correct and no other part of the paper defends the Recap sentence.
  - **Anchor (Use cases section, Recap paragraph for Use case C2, `text`, `parsed/paper.md`):**
    > the prediction technique failed in predicting negative elements, and therefore its confusion matrix showed a low percentage of true negatives.
  - **Anchor (Use cases section, Use case C2 description, `text`, `parsed/paper.md`):**
    > correctly identify multiple negative data instances (88 healthy patients out of 89)
  - **Anchor (Use cases section, Use case C2 description, `text`, `parsed/paper.md`):**
    > but unable to correctly predict most of sick patients (only 2 true positives out of 11 possible elements)
  - **Anchor (Use cases section, Use case C2 description, `text`, `parsed/paper.md`):**
    > TP = 2, FN = 9, TN = 88, FP = 1

### [LOW] k-nearest neighbors is given two different accuracy values for the same result (`tkt_2fa6e820e286`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The text says k-nearest neighbors had accuracy 0.81, while Table 5 gives 0.80 for the same averaged result in each ranking block. A reader cannot tell which rounded average the authors intended. The difference does not change any conclusion, because both 0.81 and 0.80 remain above the next-highest accuracy, gradient boosting at 0.78, so this is a small internal inconsistency only.

**Evidence Anchors:**
- **Location:** Genomics scenario: colon cancer gene expression section, Results paragraph (`text`)
> while in the F1 score ranking and in the accuracy ranking the best classifier resulted being k-NN (F1 score = 0.87 and accuracy = 0.81)
- **Location:** Table 5, colon cancer prediction rankings (`table`)
> k-nearest neighbors | +0.48 | 0.87 | 0.80 | 0.92 | 0.52

**Math / Logic Trace:**

Text accuracy 0.81 minus Table 5 accuracy 0.80 = 0.01 for the same k-nearest neighbors averaged result. Both values exceed the next-highest Table 5 accuracy (gradient boosting, 0.78), so the top accuracy ranking is unchanged; the flaw is the inconsistent reporting of one rounded value, not a change in the findings.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The text says k-nearest neighbors had accuracy 0.81, while Table 5 gives 0.80 for the same averaged result in each ranking block. A reader cannot tell which rounded average the authors intended. The difference does not change any conclusion, because both 0.81 and 0.80 remain above the next-highest accuracy, gradient boosting at 0.78, so this is a small internal inconsistency only.
  - **Anchor (Genomics scenario: colon cancer gene expression section, Results paragraph, `text`):**
    > while in the F1 score ranking and in the accuracy ranking the best classifier resulted being k-NN (F1 score = 0.87 and accuracy = 0.81)
  - **Anchor (Table 5, colon cancer prediction rankings, `table`):**
    > k-nearest neighbors | +0.48 | 0.87 | 0.80 | 0.92 | 0.52
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified verbatim: the Results text gives k-NN accuracy as 0.81 while every Table 5 ranking block gives the same averaged k-NN result as 0.80 (MCC +0.48, F1 0.87, TP rate 0.92, TN rate 0.52). The difference is 0.01 and, as the reviewer states, does not change any conclusion because both values exceed the next-highest accuracy (gradient boosting, 0.78). No footnote or other passage reconciles the two rounded values. This is correctly scoped as a minor internal inconsistency only.
  - **Anchor (Genomics scenario: colon cancer gene expression section, Results paragraph, `text`):**
    > while in the F1 score ranking and in the accuracy ranking the best classifier resulted being k-NN (F1 score = 0.87 and accuracy = 0.81)
  - **Anchor (Table 5, colon cancer prediction rankings, `table`):**
    > k-nearest neighbors | +0.48 | 0.87 | 0.80 | 0.92 | 0.52

### [LOW] Two example descriptions state the wrong counts of correctly classified cases (`tkt_a8683a1acbde`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Use case A1 the text says 1 of 9 healthy individuals was correctly recognised, but the stated confusion matrix has 0 true negatives, so none of the 9 healthy individuals was correctly recognised. In Use case A2 the text says 5 of 70 sick patients were correctly identified, but the matrix (5 true positives and 70 false negatives) means there were 75 sick patients in total, so the correct fraction is 5 of 75. These slips do not change the reported scores for accuracy, F1 or the Matthews coefficient.

**Evidence Anchors:**
- **Location:** Use cases section, Use case A1 description (`text`, file `parsed/paper.md`)
> (only 1 healthy individual out of 9 was correctly recognized)
- **Location:** Use cases section, Use case A1 description (`text`, file `parsed/paper.md`)
> TP=90, FN=1, TN=0, FP=9
- **Location:** Use cases section, Use case A2 description (`text`, file `parsed/paper.md`)
> (only 5 sick patients out of 70)
- **Location:** Use cases section, Use case A2 description (`text`, file `parsed/paper.md`)
> TP = 5, FN = 70, TN = 19, FP = 6

**Math / Logic Trace:**

Correctly recognised healthy controls are the true negatives. In A1, TN=0 with 9 negatives in total (TN+FP = 0+9), so the count is 0 out of 9, not 1 out of 9. Sick patients in total are TP+FN. In A2, TP=5 and FN=70, so the total is 75 and the fraction is 5 out of 75, not 5 out of 70 (70 is the number missed, FN). The verification script computes both class totals directly from the stated confusion matrices.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Use case A1 the text says 1 of 9 healthy individuals was correctly recognised, but the stated confusion matrix has 0 true negatives, so none of the 9 healthy individuals was correctly recognised. In Use case A2 the text says 5 of 70 sick patients were correctly identified, but the matrix (5 true positives and 70 false negatives) means there were 75 sick patients in total, so the correct fraction is 5 of 75. These slips do not change the reported scores for accuracy, F1 or the Matthews coefficient.
  - **Anchor (Use cases section, Use case A1 description, `text`, `parsed/paper.md`):**
    > (only 1 healthy individual out of 9 was correctly recognized)
  - **Anchor (Use cases section, Use case A1 description, `text`, `parsed/paper.md`):**
    > TP=90, FN=1, TN=0, FP=9
  - **Anchor (Use cases section, Use case A2 description, `text`, `parsed/paper.md`):**
    > (only 5 sick patients out of 70)
  - **Anchor (Use cases section, Use case A2 description, `text`, `parsed/paper.md`):**
    > TP = 5, FN = 70, TN = 19, FP = 6
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** I checked both counts against the stated matrices. In A1 there are 0 true negatives out of 9 negatives (0 true negatives + 9 false positives), so the text saying 1 healthy individual was correctly recognised is wrong; the correct count is 0 of 9. In A2 there are 5 true positives and 70 false negatives, so 75 sick patients in total, not 70; the correct fraction is 5 of 75, and 70 is the number missed. Both slips are real, although the reported accuracy, F1 and Matthews scores in Table 4 are unaffected.
  - **Anchor (Use cases section, Use case A1 description, `text`, `parsed/paper.md`):**
    > (only 1 healthy individual out of 9 was correctly recognized)
  - **Anchor (Use cases section, Use case A1 description, `text`, `parsed/paper.md`):**
    > TP=90, FN=1, TN=0, FP=9
  - **Anchor (Use cases section, Use case A2 description, `text`, `parsed/paper.md`):**
    > (only 5 sick patients out of 70)
  - **Anchor (Use cases section, Use case A2 description, `text`, `parsed/paper.md`):**
    > TP = 5, FN = 70, TN = 19, FP = 6


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (5)

### [HIGH] Stated MCC-F1 ranges are violated by a valid confusion matrix (`tkt_6e42c9f2f877`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the discussion of Figure 1 the paper says that for a given F1 value phi, MCC lies approximately between phi-1 and phi (width 1), and that for a given positive MCC value mu, F1 lies between mu and 1 (width 1-|mu|). Those bounds are false as general statements. For TP=1, FN=1, FP=0, TN=498 (500 samples in total), F1 is 0.666667 but MCC is 0.706398, which is above the claimed upper bound for MCC and above the claimed lower bound for F1 at that MCC value. The Table 3 Pearson correlations themselves reproduce exactly, so this flaw concerns the stated range interpretation, not the correlation numbers.

**Evidence Anchors:**
- **Location:** Relationship between measures section, discussion following Figure 1 (`text`)
> In fact, for any value F1=ϕ, the MCC varies approximately between [ϕ−1,ϕ], so that the width of the variability range is 1, independent from the value of ϕ. On the other hand, for a given value MCC=μ, the F1 score can range in [0,μ+1] if μ≤0 and in [μ,1] if μ>0, so that the width of the range is 1−|μ|, that is, it depends on the MCC value μ.

**Math / Logic Trace:**

With TP=1, FN=1, FP=0, TN=498: F1 = 2*1/(2*1+0+1) = 0.666667. MCC = (1*498-0*1)/sqrt((1+0)*(1+1)*(498+0)*(498+1)) = 498/sqrt(497004) = 0.706398. The paper's first claim requires MCC <= F1 = 0.666667, violated by 0.039731. Its second claim for mu=MCC>0 requires F1 >= mu = 0.706398, violated by -0.039731. Hence neither the intervals nor the width formulas 1 and 1-|mu| hold in general.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the discussion of Figure 1 the paper says that for a given F1 value phi, MCC lies approximately between phi-1 and phi (width 1), and that for a given positive MCC value mu, F1 lies between mu and 1 (width 1-|mu|). Those bounds are false as general statements. For TP=1, FN=1, FP=0, TN=498 (500 samples in total), F1 is 0.666667 but MCC is 0.706398, which is above the claimed upper bound for MCC and above the claimed lower bound for F1 at that MCC value. The Table 3 Pearson correlations themselves reproduce exactly, so this flaw concerns the stated range interpretation, not the correlation numbers.
  - **Anchor (Relationship between measures section, discussion following Figure 1, `text`):**
    > In fact, for any value F1=ϕ, the MCC varies approximately between [ϕ−1,ϕ], so that the width of the variability range is 1, independent from the value of ϕ. On the other hand, for a given value MCC=μ, the F1 score can range in [0,μ+1] if μ≤0 and in [μ,1] if μ>0, so that the width of the range is 1−|μ|, that is, it depends on the MCC value μ.

### [MEDIUM] Epsilon-limit derivation for undefined MCC contains a wrong algebra step (`tkt_e9b7f591f9e9`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** To define MCC when a whole row or column is zero, the paper substitutes a small epsilon for the zero entries and prints an approximation whose denominator contains sqrt(2ab(a-b)). That step is wrong: the preceding exact expression has denominator factor sqrt(2(a+b)(a+epsilon)(b+epsilon)), which tends to sqrt(2ab(a+b)), not sqrt(2ab(a-b)). For a<b the printed denominator is not real, and for a=b it gives a division by zero, even though the exact epsilon expression itself tends to 0. So the conclusion MCC=0 for the trivial majority classifier survives, but the printed derivation does not establish it for many of the cases it claims to cover.

**Evidence Anchors:**
- **Location:** Notation and mathematical foundations, Matthews correlation coefficient subsection, Equation 3 (`text`)
> MCC=aε−bε(a+b)(a+ε)(b+ε)(ε+ε)=εεa−b2(a+b)(a+ε)(b+ε)≈εa−b2ab(a−b)→0forε→0
- **Location:** Notation and mathematical foundations, Matthews correlation coefficient subsection (`text`)
> With these positions MCC is now defined for all confusion matrices M. As a consequences, MCC=0 for the trivial majority classifier, and 0 is also the expected value for the coin tossing classifier.

**Math / Logic Trace:**

Exact substituted expression: (a*eps-b*eps)/sqrt((a+b)(a+eps)(b+eps)(2*eps)) = sqrt(eps)*(a-b)/sqrt(2(a+b)(a+eps)(b+eps)). As eps->0 the denominator factor tends to sqrt(2ab(a+b)). The paper instead prints sqrt(2ab(a-b)): for a=90,b=10 this is 379.473319 instead of the correct 424.264069; for a=10,b=90 it is the square root of a negative number; for a=b=50 it is zero, making the printed approximation a 0/0 form, while the exact expression is identically 0. Direct evaluation at a=10,b=90 gives -0.059300, -0.018846, -0.005963 at eps=0.1,0.01,0.001 tending to 0, confirming the limit but not the printed approximation.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** To define MCC when a whole row or column is zero, the paper substitutes a small epsilon for the zero entries and prints an approximation whose denominator contains sqrt(2ab(a-b)). That step is wrong: the preceding exact expression has denominator factor sqrt(2(a+b)(a+epsilon)(b+epsilon)), which tends to sqrt(2ab(a+b)), not sqrt(2ab(a-b)). For a<b the printed denominator is not real, and for a=b it gives a division by zero, even though the exact epsilon expression itself tends to 0. So the conclusion MCC=0 for the trivial majority classifier survives, but the printed derivation does not establish it for many of the cases it claims to cover.
  - **Anchor (Notation and mathematical foundations, Matthews correlation coefficient subsection, Equation 3, `text`):**
    > MCC=aε−bε(a+b)(a+ε)(b+ε)(ε+ε)=εεa−b2(a+b)(a+ε)(b+ε)≈εa−b2ab(a−b)→0forε→0
  - **Anchor (Notation and mathematical foundations, Matthews correlation coefficient subsection, `text`):**
    > With these positions MCC is now defined for all confusion matrices M. As a consequences, MCC=0 for the trivial majority classifier, and 0 is also the expected value for the coin tossing classifier.

### [MEDIUM] Perfect MCC values assigned to one-entry matrices where MCC is undefined (`tkt_a85eaaa5ccdd`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper assigns MCC=+1 when a confusion matrix has only TP (or only TN) nonzero and MCC=-1 when it has only FP (or only FN) nonzero, and then says MCC is defined for all confusion matrices. Those one-entry matrices contain samples from only one actual class, so the Pearson correlation behind MCC has zero variance and is undefined. The assigned perfect scores are also not what the paper's own epsilon substitution gives: filling the three zero entries with a small epsilon tends to +0.5 (TP-only) or -0.5 (FN-only), not +1 or -1. These degenerate cases are outside the paper's two-class setup and have negligible effect on Table 3, but presenting MCC=+1 for a single-class dataset predicted trivially is misleading.

**Evidence Anchors:**
- **Location:** Notation and mathematical foundations, Matthews correlation coefficient subsection (`text`)
> If M has only one non-zero entry, this means that all samples in the dataset belong to one class, and they are either all correctly (for TP≠0 or TN≠0) or incorrectly (for FP≠0 or FN≠0) classified. In this situations, MCC=1 for the former case and MCC=−1 for the latter case.
- **Location:** Notation and mathematical foundations, Matthews correlation coefficient subsection (`text`)
> With these positions MCC is now defined for all confusion matrices M. As a consequences, MCC=0 for the trivial majority classifier, and 0 is also the expected value for the coin tossing classifier.

**Math / Logic Trace:**

Take N=500 and a TP-only matrix with the other three entries replaced by eps: MCC(eps) = (500*eps-eps*eps)/sqrt((500+eps)(500+eps)(2*eps)(2*eps)) -> 0.5 as eps->0 (numerically 0.499800 at eps=0.1, 0.499980 at eps=0.01, 0.499998 at eps=0.001). An FN-only matrix similarly tends to -0.5. Neither limit equals the assigned +1/-1. Independently, a one-entry matrix has only one actual class present, so the actual-label variance is 0 and the Pearson correlation defining MCC is a 0/0 form, i.e. undefined rather than perfect.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper assigns MCC=+1 when a confusion matrix has only TP (or only TN) nonzero and MCC=-1 when it has only FP (or only FN) nonzero, and then says MCC is defined for all confusion matrices. Those one-entry matrices contain samples from only one actual class, so the Pearson correlation behind MCC has zero variance and is undefined. The assigned perfect scores are also not what the paper's own epsilon substitution gives: filling the three zero entries with a small epsilon tends to +0.5 (TP-only) or -0.5 (FN-only), not +1 or -1. These degenerate cases are outside the paper's two-class setup and have negligible effect on Table 3, but presenting MCC=+1 for a single-class dataset predicted trivially is misleading.
  - **Anchor (Notation and mathematical foundations, Matthews correlation coefficient subsection, `text`):**
    > If M has only one non-zero entry, this means that all samples in the dataset belong to one class, and they are either all correctly (for TP≠0 or TN≠0) or incorrectly (for FP≠0 or FN≠0) classified. In this situations, MCC=1 for the former case and MCC=−1 for the latter case.
  - **Anchor (Notation and mathematical foundations, Matthews correlation coefficient subsection, `text`):**
    > With these positions MCC is now defined for all confusion matrices M. As a consequences, MCC=0 for the trivial majority classifier, and 0 is also the expected value for the coin tossing classifier.

### [MEDIUM] Claim that MCC is the only rate requiring majority success in both classes is false (`tkt_f49df52baadf`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper states that MCC is the only binary classification rate that generates a high score only if the predictor correctly predicts the majority of both positive and negative instances. As written, without any threshold, that uniqueness and majority wording fails twice over. First, MCC itself can be moderately high while the positive majority is missed: TP=49, FN=51, FP=0, TN=100 gives a true positive rate of 0.49 (minority, not majority) and MCC=0.569652. Second, other standard rates listed in the paper itself, balanced accuracy and the geometric mean, share the stated property at a high threshold: a balanced accuracy above 0.9 forces both class rates above 0.8, since each rate is at most 1. So MCC is not the only rate with this behaviour, even though near-perfect MCC does require success in both classes.

**Evidence Anchors:**
- **Location:** Notation and mathematical foundations, Matthews correlation coefficient subsection (`text`)
> MCC is the only binary classification rate that generates a high score only if the binary predictor was able to correctly predict the majority of positive data instances and the majority of negative data instances [80, 97].
- **Location:** Background section, Alternative metrics paragraph (`text`)
> geometric mean (Gmean or G-mean) [82], and balanced accuracy [83], which all represent classwise weighted accuracy rates.

**Math / Logic Trace:**

Case 1: TP=49,FN=51,FP=0,TN=100 gives TPR=49/100=0.49 (<0.5, so positives are not mostly correct) and TNR=100/100=1, yet MCC=(49*100-0)/sqrt(49*100*100*151)=0.569652, a moderately high value comparable to the top MCC values the paper later treats as good. Hence a positive high-ish MCC does not strictly require a majority in both classes. Case 2 (uniqueness): with TPR=TNR=0.9, balanced accuracy=(0.9+0.9)/2=0.9 and G-mean=sqrt(0.9*0.9)=0.9, and any balanced accuracy >0.9 implies TPR>0.8 and TNR>0.8 because TPR,TNR<=1. Balanced accuracy and G-mean therefore also generate a high score only when both classes are mostly correct, contradicting 'only'.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper states that MCC is the only binary classification rate that generates a high score only if the predictor correctly predicts the majority of both positive and negative instances. As written, without any threshold, that uniqueness and majority wording fails twice over. First, MCC itself can be moderately high while the positive majority is missed: TP=49, FN=51, FP=0, TN=100 gives a true positive rate of 0.49 (minority, not majority) and MCC=0.569652. Second, other standard rates listed in the paper itself, balanced accuracy and the geometric mean, share the stated property at a high threshold: a balanced accuracy above 0.9 forces both class rates above 0.8, since each rate is at most 1. So MCC is not the only rate with this behaviour, even though near-perfect MCC does require success in both classes.
  - **Anchor (Notation and mathematical foundations, Matthews correlation coefficient subsection, `text`):**
    > MCC is the only binary classification rate that generates a high score only if the binary predictor was able to correctly predict the majority of positive data instances and the majority of negative data instances [80, 97].
  - **Anchor (Background section, Alternative metrics paragraph, `text`):**
    > geometric mean (Gmean or G-mean) [82], and balanced accuracy [83], which all represent classwise weighted accuracy rates.

### [LOW] Coin-tossing F1 expectation confuses the ratio of averages with the average ratio (`tkt_741b94cd5057`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper states the expected F1 score of a coin-tossing classifier (each label chosen positive or negative with probability one half) as 2n+/(3n+ + n-). That number is obtained by inserting the expected counts into the F1 formula, but the expectation of a ratio is not the ratio of the expectations because F1 is nonlinear in the counts. Exact enumeration of the binomial distribution of TP and TN gives, for balanced n+=n-=10, an expected F1 of 0.493509 rather than the claimed 0.500000, and for n+=n-=50, 0.498741 rather than 0.500000. The error is small for large samples but the formula is presented as the exact expected value. Accuracy and MCC expectations for coin tossing (0.5 and 0) are not affected.

**Evidence Anchors:**
- **Location:** Notation and mathematical foundations, Accuracy subsection, coin tossing classifier paragraph (`text`)
> the coin tossing classifier: this classifier randomly attributes to each sample, the label positive or negative with probability
- **Location:** Notation and mathematical foundations, F1 score subsection (`text`)
> Further, for the coin tossing algorithm, the expected value is
- **Location:** Notation and mathematical foundations, F1 score subsection, coin tossing formula (`text`)
> F1=2n+3n++n−.

**Math / Logic Trace:**

For a coin toss, TP~Binomial(n+,1/2) and TN~Binomial(n-,1/2) independently, with FN=n+-TP and FP=n--TN. The expected counts are TP=n+/2, FN=n+/2, FP=n-/2, and plugging these into 2TP/(2TP+FP+FN) gives 2n+/(3n+ + n-). But E[2TP/(2TP+FP+FN)] need not equal that plug-in value. Summing F1 weighted by the binomial probabilities (using the paper's own convention F1=1 when TP=FP=FN=0) gives E[F1]=0.493509 for n+=n-=10 (claimed 0.500000, difference -0.006491) and 0.498741 for n+=n-=50 (claimed 0.500000, difference -0.001259).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper states the expected F1 score of a coin-tossing classifier (each label chosen positive or negative with probability one half) as 2n+/(3n+ + n-). That number is obtained by inserting the expected counts into the F1 formula, but the expectation of a ratio is not the ratio of the expectations because F1 is nonlinear in the counts. Exact enumeration of the binomial distribution of TP and TN gives, for balanced n+=n-=10, an expected F1 of 0.493509 rather than the claimed 0.500000, and for n+=n-=50, 0.498741 rather than 0.500000. The error is small for large samples but the formula is presented as the exact expected value. Accuracy and MCC expectations for coin tossing (0.5 and 0) are not affected.
  - **Anchor (Notation and mathematical foundations, Accuracy subsection, coin tossing classifier paragraph, `text`):**
    > the coin tossing classifier: this classifier randomly attributes to each sample, the label positive or negative with probability
  - **Anchor (Notation and mathematical foundations, F1 score subsection, `text`):**
    > Further, for the coin tossing algorithm, the expected value is
  - **Anchor (Notation and mathematical foundations, F1 score subsection, coin tossing formula, `text`):**
    > F1=2n+3n++n−.


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
