# Audit Report: Large Scale Incremental Learning

## Executive Summary

- **Paper ID:** `arxiv_1905_13260_83c4ef61bf`
- **Status:** `in_review`
- **Authors:** Yue Wu, Yinpeng Chen, Lijuan Wang, Yuancheng Ye, Zicheng Liu, Yandong Guo, Yun Fu
- **Year:** 2019
- **Venue:** IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings - IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/cvpr.2019.00046`
- **arXiv ID:** `1905.13260`
- **Paper Type:** `methodological`
- **Identification Strategy:** Controlled benchmark comparison of incremental-learning methods under matched exemplar budgets and class orders, with ablation studies; no causal identification strategy (not RCT, DiD, IV, or RDD)
- **Generated At:** 2026-12-18 02:30:55 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 5 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 1 |
| In Progress | 1 |
| Total Tickets | 7 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Comparison on Large Datasets; Table 1 (table_1)] (Tables: table_1): On ImageNet-1000 (10 increments of 100 classes), BiC outperforms EEIL and iCaRL by 18.5% and 26.5% respectively at the final 1000-class step, and by 11.1% and 19.7% respectively on average over 10 incremental batches.
  > On average over 10 incremental batches, BiC outperforms EEIL \cite{Castro_2018_ECCV} and iCaRL \cite{rebuffi2016icarl} by 11.1% and 19.7% respectively.
- **`C2`** [Abstract; Comparison on Large Datasets; Table 2 (table_2)] (Tables: table_2): On Celeb-10000 (10 increments of 1000 classes, subset of MS-Celeb-1M), BiC outperforms iCaRL by 22.4% at the final step, with an average gain of 13.2% over 10 incremental batches.
  > At the last incremental step, BiC outperforms iCaRL by 22.4%. The average gain over 10 incremental batches is 13.2%.
- **`C3`** [Diagnosis: FC Layer is Biased; CIFAR-100 with 5 batches of 20 classes, Figure bias_FC] (Tables: table_3): Diagnosis on CIFAR-100: the last fully connected layer is heavily biased toward new classes; retraining only that layer on all old and new training data after baseline incremental training improves final 100-class accuracy by 20%.
  > The accuracy on the final classifier on 100 classes improves by 20%.
- **`C4`** [Ablation Study - Impact of Bias Correction; Table 3 (table_3)] (Tables: table_3): Ablation on CIFAR-100 (20-class increments): adding the two-parameter bias correction to the distillation baseline raises final 100-class accuracy from 40.34% to 56.69%, within 4.24 points of the all-data FC-retrain upper bound of 60.93%.
  > The classification accuracy on the final step (100 classes) is boosted from 40.34% to 56.69%.
- **`C5`** [Comparison between Different Scales; ImageNet-100 vs ImageNet-1000, Figure imagenet; Table 1 for the 1000-class scale] (Tables: table_1): BiC scales more consistently than EEIL and iCaRL from ImageNet-100 to ImageNet-1000: its degradation versus a non-incremental upper bound is 10.5% on ImageNet-100 and 16.0% on ImageNet-1000, versus 15.1% and 37.2% for EEIL and 31.1% and 45.2% for iCaRL.
  > Compared to the upper bound, our BiC method degrades 10.5% and 16.0% on ImageNet-100 and ImageNet-1000 respectively.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 5)

### [HIGH] Headline ImageNet and Celeb gains do not match the tables (`tkt_a1084e30aedc`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The text says that at the final 1000-class step the new method beats EEIL and iCaRL by 18.5 and 26.5 points, and on average over the ten steps by 11.1 and 19.7 points. Table 1 itself gives final scores of 73.2, 52.0 and 44.0, which are gaps of 21.2 and 29.2, not 18.5 and 26.5. The ten-step averages from Table 1 are 84.01 for the new method, 72.18 for EEIL and 63.70 for iCaRL, so the average gaps are 11.83 and 20.31 points, not 11.1 and 19.7. The abstract repeats the 11.1 figure without saying it is an average over steps. On Celeb-10000 the final gap of 22.42 points does match the quoted 22.4, but the average gap is 13.27 points, which rounds to 13.3 rather than the quoted 13.2. Table entries rounded to one decimal cannot explain a 2.7-point final-step mismatch, so the central quantified claims cannot be reproduced from the paper's own tables.

**Evidence Anchors:**
- **Location:** Comparison on Large Datasets (`text`, file `parsed/paper.md`)
> Regarding the final incremental classifier on all classes, our BiC method outperforms EEIL \cite{Castro_2018_ECCV} and iCaRL \cite{rebuffi2016icarl} by 18.5% and 26.5% respectively.
- **Location:** Comparison on Large Datasets (`text`, file `parsed/paper.md`)
> On average over 10 incremental batches, BiC outperforms EEIL \cite{Castro_2018_ECCV} and iCaRL \cite{rebuffi2016icarl} by 11.1% and 19.7% respectively.
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> outperforming the state-of-the-art algorithms by 11.1% and 13.2% respectively.
- **Location:** Table 1, EEIL row (`table`, file `parsed/paper.md`)
> | EEIL \cite{Castro_2018_ECCV} | 95.0 | 95.5 | 86.0 | 77.5 | 71.0 | 68.0 | 62.0 | 59.8 | 55.0 | 52.0 |
- **Location:** Table 1, iCaRL row (`table`, file `parsed/paper.md`)
> | iCaRL \cite{rebuffi2016icarl} | 90.0 | 83.0 | 77.5 | 70.5 | 63.0 | 57.5 | 53.5 | 50.0 | 48.0 | 44.0 |
- **Location:** Table 1, BiC row (`table`, file `parsed/paper.md`)
> | BiC(Ours) | {94.1} | {92.5} | 89.6 | 89.1 | 85.7 | 83.2 | 80.2 | 77.5 | 75.0 | 73.2 |
- **Location:** Comparison on Large Datasets, Celeb-10000 paragraph (`text`, file `parsed/paper.md`)
> At the last incremental step, BiC outperforms iCaRL by 22.4%. The average gain over 10 incremental batches is 13.2%.
- **Location:** Table 2, BiC row (`table`, file `parsed/paper.md`)
> | BiC(Ours) | 95.90 | 96.65 | 96.68 | 96.16 | 95.43 | 94.45 | 93.35 | 91.90 | 90.18 | 87.98 |
- **Location:** Table 2, iCaRL row (`table`, file `parsed/paper.md`)
> | iCaRL \cite{rebuffi2016icarl} | 94.31 | 94.26 | 91.09 | 86.88 | 81.06 | 77.45 | 75.29 | 71.34 | 68.78 | 65.56 |

**Math / Logic Trace:**

Final ImageNet gaps from Table 1: 73.2-52.0=21.2 (claimed 18.5, difference 2.7) and 73.2-44.0=29.2 (claimed 26.5, difference 2.7). Ten-step means from Table 1: BiC 840.1/10=84.01, EEIL 721.8/10=72.18, iCaRL 637.0/10=63.70, giving average gaps 11.83 (claimed 11.1) and 20.31 (claimed 19.7). Celeb: final 87.98-65.56=22.42 (matches 22.4); average gap 93.868-80.602=13.266, i.e. 13.3 to one decimal, not 13.2.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The text says that at the final 1000-class step the new method beats EEIL and iCaRL by 18.5 and 26.5 points, and on average over the ten steps by 11.1 and 19.7 points. Table 1 itself gives final scores of 73.2, 52.0 and 44.0, which are gaps of 21.2 and 29.2, not 18.5 and 26.5. The ten-step averages from Table 1 are 84.01 for the new method, 72.18 for EEIL and 63.70 for iCaRL, so the average gaps are 11.83 and 20.31 points, not 11.1 and 19.7. The abstract repeats the 11.1 figure without saying it is an average over steps. On Celeb-10000 the final gap of 22.42 points does match the quoted 22.4, but the average gap is 13.27 points, which rounds to 13.3 rather than the quoted 13.2. Table entries rounded to one decimal cannot explain a 2.7-point final-step mismatch, so the central quantified claims cannot be reproduced from the paper's own tables.
  - **Anchor (Comparison on Large Datasets, `text`, `parsed/paper.md`):**
    > Regarding the final incremental classifier on all classes, our BiC method outperforms EEIL \cite{Castro_2018_ECCV} and iCaRL \cite{rebuffi2016icarl} by 18.5% and 26.5% respectively.
  - **Anchor (Comparison on Large Datasets, `text`, `parsed/paper.md`):**
    > On average over 10 incremental batches, BiC outperforms EEIL \cite{Castro_2018_ECCV} and iCaRL \cite{rebuffi2016icarl} by 11.1% and 19.7% respectively.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > outperforming the state-of-the-art algorithms by 11.1% and 13.2% respectively.
  - **Anchor (Table 1, EEIL row, `table`, `parsed/paper.md`):**
    > | EEIL \cite{Castro_2018_ECCV} | 95.0 | 95.5 | 86.0 | 77.5 | 71.0 | 68.0 | 62.0 | 59.8 | 55.0 | 52.0 |
  - **Anchor (Table 1, iCaRL row, `table`, `parsed/paper.md`):**
    > | iCaRL \cite{rebuffi2016icarl} | 90.0 | 83.0 | 77.5 | 70.5 | 63.0 | 57.5 | 53.5 | 50.0 | 48.0 | 44.0 |
  - **Anchor (Table 1, BiC row, `table`, `parsed/paper.md`):**
    > | BiC(Ours) | {94.1} | {92.5} | 89.6 | 89.1 | 85.7 | 83.2 | 80.2 | 77.5 | 75.0 | 73.2 |
  - **Anchor (Comparison on Large Datasets, Celeb-10000 paragraph, `text`, `parsed/paper.md`):**
    > At the last incremental step, BiC outperforms iCaRL by 22.4%. The average gain over 10 incremental batches is 13.2%.
  - **Anchor (Table 2, BiC row, `table`, `parsed/paper.md`):**
    > | BiC(Ours) | 95.90 | 96.65 | 96.68 | 96.16 | 95.43 | 94.45 | 93.35 | 91.90 | 90.18 | 87.98 |
  - **Anchor (Table 2, iCaRL row, `table`, `parsed/paper.md`):**
    > | iCaRL \cite{rebuffi2016icarl} | 94.31 | 94.26 | 91.09 | 86.88 | 81.06 | 77.45 | 75.29 | 71.34 | 68.78 | 65.56 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed from Table 1: final gaps are 73.2-52.0=21.2 and 73.2-44.0=29.2 points, not the quoted 18.5 and 26.5 (both off by 2.7 points, far beyond one-decimal rounding). Ten-step means from Table 1 are BiC 84.01, EEIL 72.18 and iCaRL 63.70, giving average gaps of 11.83 and 20.31, not 11.1 and 19.7; excluding early batches makes the gaps larger, not smaller, so no alternative averaging definition rescues the text. The Celeb-10000 final gap 87.98-65.56=22.42 does match 22.4 and its average gap is 13.27 (13.3 to one decimal, a trivial 0.07 discrepancy), but the central ImageNet headline numbers in the text and abstract cannot be reproduced from the paper's own tables. No footnote, caption or appendix gives a different definition. Note the text understates the table gaps, so the flaw is internal irreproducibility of the quantified claims rather than inflation of the win.
  - **Anchor (Comparison on Large Datasets, `text`, `parsed/paper.md`):**
    > Regarding the final incremental classifier on all classes, our BiC method outperforms EEIL \cite{Castro_2018_ECCV} and iCaRL \cite{rebuffi2016icarl} by 18.5% and 26.5% respectively.
  - **Anchor (Comparison on Large Datasets, `text`, `parsed/paper.md`):**
    > On average over 10 incremental batches, BiC outperforms EEIL \cite{Castro_2018_ECCV} and iCaRL \cite{rebuffi2016icarl} by 11.1% and 19.7% respectively.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > outperforming the state-of-the-art algorithms by 11.1% and 13.2% respectively.
  - **Anchor (Table 1, EEIL row, `table`, `parsed/paper.md`):**
    > | EEIL \cite{Castro_2018_ECCV} | 95.0 | 95.5 | 86.0 | 77.5 | 71.0 | 68.0 | 62.0 | 59.8 | 55.0 | 52.0 |
  - **Anchor (Table 1, iCaRL row, `table`, `parsed/paper.md`):**
    > | iCaRL \cite{rebuffi2016icarl} | 90.0 | 83.0 | 77.5 | 70.5 | 63.0 | 57.5 | 53.5 | 50.0 | 48.0 | 44.0 |
  - **Anchor (Table 1, BiC row, `table`, `parsed/paper.md`):**
    > | BiC(Ours) | {94.1} | {92.5} | 89.6 | 89.1 | 85.7 | 83.2 | 80.2 | 77.5 | 75.0 | 73.2 |
  - **Anchor (Comparison on Large Datasets, Celeb-10000 paragraph, `text`, `parsed/paper.md`):**
    > At the last incremental step, BiC outperforms iCaRL by 22.4%. The average gain over 10 incremental batches is 13.2%.
  - **Anchor (Table 2, iCaRL row, `table`, `parsed/paper.md`):**
    > | iCaRL \cite{rebuffi2016icarl} | 94.31 | 94.26 | 91.09 | 86.88 | 81.06 | 77.45 | 75.29 | 71.34 | 68.78 | 65.56 |
  - **Anchor (Table 2, BiC row, `table`, `parsed/paper.md`):**
    > | BiC(Ours) | 95.90 | 96.65 | 96.68 | 96.16 | 95.43 | 94.45 | 93.35 | 91.90 | 90.18 | 87.98 |

### [HIGH] Rival ImageNet scores read from old charts are treated as exact matched results (`tkt_ccda96ef9d59`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 1 admits that the LwF, iCaRL and EEIL scores on ImageNet-1000 were estimated from figures in the original papers, rather than measured in reruns under the authors' setup. Nevertheless the text presents gains over EEIL and iCaRL to one decimal place, and the Implementation Details section says the comparison used the same networks, the same number of exemplars and the same class-splitting protocol, without explaining how chart-read values were checked against those conditions, what measurement was read from each chart, what the quoted score (the authors' own runs are described as top-5) means for the rivals, or how large the reading error is. The paper also notes that EEIL used extra picture adjustments that the new method did not, so the procedures were not identical. Consistent with coarse chart reading, 29 of the 30 rival values in Table 1 are exact multiples of 0.5 points, while the new method's own values mostly are not. The size of the ImageNet win therefore cannot be verified to the precision stated, even though the gap is large.

**Evidence Anchors:**
- **Location:** Table 1 caption (`table`, file `parsed/paper.md`)
> Note that the numbers for LwF, iCaRL and EEIL on ImageNet-1000 are estimated from the figures in the original papers.
- **Location:** Implementation Details (`text`, file `parsed/paper.md`)
> For a fair comparison with iCaRL \cite{rebuffi2016icarl} and EEIL \cite{Castro_2018_ECCV}, we use the same networks, keep the same number of exemplars and follow the same protocols of splitting classes into incremental batches.
- **Location:** Comparison on Large Datasets, paragraph on EEIL data augmentation (`text`, file `parsed/paper.md`)
> In contrast, BiC only applies random cropping and horizontal flipping.
- **Location:** Implementation Details, ImageNet-1000 and Celeb-10000 settings (`text`, file `parsed/paper.md`)
> \%The Top-5 accuracy is reported.
- **Location:** Table 1, EEIL row (`table`, file `parsed/paper.md`)
> | EEIL \cite{Castro_2018_ECCV} | 95.0 | 95.5 | 86.0 | 77.5 | 71.0 | 68.0 | 62.0 | 59.8 | 55.0 | 52.0 |
- **Location:** Table 1, iCaRL row (`table`, file `parsed/paper.md`)
> | iCaRL \cite{rebuffi2016icarl} | 90.0 | 83.0 | 77.5 | 70.5 | 63.0 | 57.5 | 53.5 | 50.0 | 48.0 | 44.0 |

**Math / Logic Trace:**

Counting Table 1 rows: LwF 10/10, iCaRL 10/10 and EEIL 9/10 rival values are exact multiples of 0.5 points (29/30 combined), versus 3/10 for the authors' own BiC row. Rounding a chart reading to the nearest 0.5 point leaves up to 0.25 points of uncertainty per value before any axis-reading error, yet final and average gains are quoted to 0.1 points (18.5, 26.5, 11.1, 19.7) with no digitisation method or error bound. The caption source (figures in original papers) contradicts treating these as exact reruns under the stated same-network, same-exemplar, same-protocol conditions, especially since EEIL's extra augmentation is acknowledged to differ.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 1 admits that the LwF, iCaRL and EEIL scores on ImageNet-1000 were estimated from figures in the original papers, rather than measured in reruns under the authors' setup. Nevertheless the text presents gains over EEIL and iCaRL to one decimal place, and the Implementation Details section says the comparison used the same networks, the same number of exemplars and the same class-splitting protocol, without explaining how chart-read values were checked against those conditions, what measurement was read from each chart, what the quoted score (the authors' own runs are described as top-5) means for the rivals, or how large the reading error is. The paper also notes that EEIL used extra picture adjustments that the new method did not, so the procedures were not identical. Consistent with coarse chart reading, 29 of the 30 rival values in Table 1 are exact multiples of 0.5 points, while the new method's own values mostly are not. The size of the ImageNet win therefore cannot be verified to the precision stated, even though the gap is large.
  - **Anchor (Table 1 caption, `table`, `parsed/paper.md`):**
    > Note that the numbers for LwF, iCaRL and EEIL on ImageNet-1000 are estimated from the figures in the original papers.
  - **Anchor (Implementation Details, `text`, `parsed/paper.md`):**
    > For a fair comparison with iCaRL \cite{rebuffi2016icarl} and EEIL \cite{Castro_2018_ECCV}, we use the same networks, keep the same number of exemplars and follow the same protocols of splitting classes into incremental batches.
  - **Anchor (Comparison on Large Datasets, paragraph on EEIL data augmentation, `text`, `parsed/paper.md`):**
    > In contrast, BiC only applies random cropping and horizontal flipping.
  - **Anchor (Implementation Details, ImageNet-1000 and Celeb-10000 settings, `text`, `parsed/paper.md`):**
    > \%The Top-5 accuracy is reported.
  - **Anchor (Table 1, EEIL row, `table`, `parsed/paper.md`):**
    > | EEIL \cite{Castro_2018_ECCV} | 95.0 | 95.5 | 86.0 | 77.5 | 71.0 | 68.0 | 62.0 | 59.8 | 55.0 | 52.0 |
  - **Anchor (Table 1, iCaRL row, `table`, `parsed/paper.md`):**
    > | iCaRL \cite{rebuffi2016icarl} | 90.0 | 83.0 | 77.5 | 70.5 | 63.0 | 57.5 | 53.5 | 50.0 | 48.0 | 44.0 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified: Table 1 caption admits the LwF, iCaRL and EEIL ImageNet-1000 numbers are estimated from figures in the original papers, yet gains over EEIL and iCaRL are quoted to 0.1 point and Implementation Details asserts the same networks, same exemplar numbers and same class-splitting protocols without reconciling how chart-read values satisfy those conditions. The paper gives no digitisation method, axis-reading error, or confirmation that the rivals' figures are the same Top-5 score reported for the authors' runs, and it acknowledges EEIL used extra data augmentation BiC did not use, so procedures were not identical. Counting Table 1 confirms the coarse-reading signature: 29 of 30 rival values are exact multiples of 0.5 points versus 3 of 10 for BiC; even nearest-0.5 rounding leaves per-value uncertainty exceeding the quoted 0.1-point precision before any axis error. Caption disclosure is transparent but does not validate the precise subtraction or matched conditions. The large gap direction is likely robust, as the ticket itself notes; the verified flaw is that the size of the win cannot be established to the precision stated.
  - **Anchor (Table 1 caption, `table`, `parsed/paper.md`):**
    > Note that the numbers for LwF, iCaRL and EEIL on ImageNet-1000 are estimated from the figures in the original papers.
  - **Anchor (Implementation Details, `text`, `parsed/paper.md`):**
    > For a fair comparison with iCaRL \cite{rebuffi2016icarl} and EEIL \cite{Castro_2018_ECCV}, we use the same networks, keep the same number of exemplars and follow the same protocols of splitting classes into incremental batches.
  - **Anchor (Comparison on Large Datasets, paragraph on EEIL data augmentation, `text`, `parsed/paper.md`):**
    > In contrast, BiC only applies random cropping and horizontal flipping.
  - **Anchor (Implementation Details, ImageNet-1000 and Celeb-10000 settings, `text`, `parsed/paper.md`):**
    > \%The Top-5 accuracy is reported.
  - **Anchor (Comparison on Large Datasets, `text`, `parsed/paper.md`):**
    > Regarding the final incremental classifier on all classes, our BiC method outperforms EEIL \cite{Castro_2018_ECCV} and iCaRL \cite{rebuffi2016icarl} by 18.5% and 26.5% respectively.
  - **Anchor (Table 1, LwF row, `table`, `parsed/paper.md`):**
    > | LwF \cite{li2016learning} | 90.0 | 77.0 | 68.0 | 59.5 | 52.5 | 49.5 | 46.5 | 43.0 | 40.5 | 39.0 |
  - **Anchor (Table 1, EEIL row, `table`, `parsed/paper.md`):**
    > | EEIL \cite{Castro_2018_ECCV} | 95.0 | 95.5 | 86.0 | 77.5 | 71.0 | 68.0 | 62.0 | 59.8 | 55.0 | 52.0 |
  - **Anchor (Table 1, iCaRL row, `table`, `parsed/paper.md`):**
    > | iCaRL \cite{rebuffi2016icarl} | 90.0 | 83.0 | 77.5 | 70.5 | 63.0 | 57.5 | 53.5 | 50.0 | 48.0 | 44.0 |

### [MEDIUM] FC-retrain diagnosis confounds class balance with a 20-fold increase in old-class data (`tkt_a02d7adbdec5`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The diagnosis experiment retrains only the last layer on all training samples after baseline training, and the text says this validates that the last layer is heavily biased. At the final step the baseline final layer is trained with about 25 stored examples per old class against 500 per new class. The retrain instead uses all 500 training images per old class. So the retrain changes two things at once: it makes the classes balanced (500 versus 500 instead of 25 versus 500) and it multiplies the old-class images available to the final layer twenty-fold (2,000 to 40,000). A gain after that retrain therefore cannot by itself separate a bias problem from the ordinary benefit of having far more old-class examples to fit the final layer. A cleaner test would retrain on a balanced subset using the same number per class as the stored exemplars. The confusion matrix and the small-validation bias correction still support a bias, so this does not overturn the main method claim, but this particular experiment does not isolate the cause as strongly as the text states.

**Evidence Anchors:**
- **Location:** Diagnosis: FC Layer is Biased section, description of the two-step experiment (`text`, file `parsed/paper.md`)
> (b) freezing the feature layers and retrain the fully connected layer alone using all training samples from both old and new classes
- **Location:** Diagnosis: FC Layer is Biased section, closing sentence of the experiment description (`text`, file `parsed/paper.md`)
> These results validate our hypothesis that the fully connected layer is heavily biased.
- **Location:** Datasets section, CIFAR-100 description (`text`, file `parsed/paper.md`)
> Each class has 500 training images and 100 testing images.
- **Location:** Ablation Study section, opening paragraph (`text`, file `parsed/paper.md`)
> The size of the stored exemplars from old classes is 2,000.
- **Location:** Diagnosis: FC Layer is Biased section, experiment setup (`text`, file `parsed/paper.md`)
> we design an experiment on CIFAR-100 dataset with five incremental batches (each has 20 classes)

**Math / Logic Trace:**

At the final 100-class step there are 80 old classes and 20 new classes (five batches of 20). Stored old exemplars total 2,000, so the baseline stage has 2000/80 = 25 images per old class, while each new class has 500 training images: a 25:500 imbalance. The FC retrain uses all training samples, i.e. 500 per old class, so old-class images available to the final layer rise from 2,000 to 80*500 = 40,000, a 20-fold increase, and the per-class ratio becomes 500:500. Balance and amount of old data are therefore perfectly confounded in this experiment: both change together, so the accuracy jump alone cannot identify bias as the specific cause. The tabulated counterpart in Table 3 is 60.93 - 40.34 = 20.59 points, which the verification script contextualises but the logical confound does not depend on that exact value.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The diagnosis experiment retrains only the last layer on all training samples after baseline training, and the text says this validates that the last layer is heavily biased. At the final step the baseline final layer is trained with about 25 stored examples per old class against 500 per new class. The retrain instead uses all 500 training images per old class. So the retrain changes two things at once: it makes the classes balanced (500 versus 500 instead of 25 versus 500) and it multiplies the old-class images available to the final layer twenty-fold (2,000 to 40,000). A gain after that retrain therefore cannot by itself separate a bias problem from the ordinary benefit of having far more old-class examples to fit the final layer. A cleaner test would retrain on a balanced subset using the same number per class as the stored exemplars. The confusion matrix and the small-validation bias correction still support a bias, so this does not overturn the main method claim, but this particular experiment does not isolate the cause as strongly as the text states.
  - **Anchor (Diagnosis: FC Layer is Biased section, description of the two-step experiment, `text`, `parsed/paper.md`):**
    > (b) freezing the feature layers and retrain the fully connected layer alone using all training samples from both old and new classes
  - **Anchor (Diagnosis: FC Layer is Biased section, closing sentence of the experiment description, `text`, `parsed/paper.md`):**
    > These results validate our hypothesis that the fully connected layer is heavily biased.
  - **Anchor (Datasets section, CIFAR-100 description, `text`, `parsed/paper.md`):**
    > Each class has 500 training images and 100 testing images.
  - **Anchor (Ablation Study section, opening paragraph, `text`, `parsed/paper.md`):**
    > The size of the stored exemplars from old classes is 2,000.
  - **Anchor (Diagnosis: FC Layer is Biased section, experiment setup, `text`, `parsed/paper.md`):**
    > we design an experiment on CIFAR-100 dataset with five incremental batches (each has 20 classes)
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified and scoped as the reviewer stated it. At the final 100-class step there are 80 old classes; the 2,000 stored exemplars give 25 old-class images per class against 500 per new class, while the diagnosis retrain uses all 500 training images per old class (40,000 old-class images, a 20-fold increase) and makes the per-class ratio 500:500. The paper presents that retrain as validating heavy fully-connected-layer bias, but no balanced-subsample control (for example 25 images per class for every class) is reported in the diagnosis, ablation, tables, or conclusions, so balance and amount of old-class data change together and the accuracy gain alone does not isolate bias as the specific cause. The Table 3 upper-bound framing acknowledges using all old training data, but that does not remove the confound in the diagnostic claim. This does not overturn the bias hypothesis itself, since the confusion matrix and the BiC comparison using the same stored-exemplar budget still support a bias; the flaw is that this particular retrain experiment is weaker evidence than the validating language claims.
  - **Anchor (Diagnosis: FC Layer is Biased section, description of the two-step experiment, `text`, `parsed/paper.md`):**
    > (b) freezing the feature layers and retrain the fully connected layer alone using all training samples from both old and new classes
  - **Anchor (Diagnosis: FC Layer is Biased section, closing sentence of the experiment description, `text`, `parsed/paper.md`):**
    > These results validate our hypothesis that the fully connected layer is heavily biased.
  - **Anchor (Datasets section, CIFAR-100 description, `text`, `parsed/paper.md`):**
    > Each class has 500 training images and 100 testing images.
  - **Anchor (Ablation Study section, opening paragraph, `text`, `parsed/paper.md`):**
    > The size of the stored exemplars from old classes is 2,000.
  - **Anchor (Diagnosis: FC Layer is Biased section, experiment setup, `text`, `parsed/paper.md`):**
    > we design an experiment on CIFAR-100 dataset with five incremental batches (each has 20 classes)

### [MEDIUM] Small ablation advantages are within first-step run variation where the compared factor cannot matter (`tkt_924a006b11b5`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The CIFAR-100 ablation reports one set of numbers per method, with no repeated runs, spread, or random seeds described. At the first 20-class step the paper states that the distillation weight is 0 because all classes are new, so the classification-only baseline and the distillation baseline have the same training objective at that step, yet their accuracies differ by 0.65 points (84.40% versus 85.05% in Table 3). At that same first step, random exemplar selection and the iCaRL exemplar method differ by 1.20 points (85.20% versus 84.00% in Table 5), even though no old classes exist yet for exemplar selection to influence the classifier being evaluated. The later small effects the text relies on - a 0.51-point final advantage for distillation and a 1.14-point final gap between exemplar methods, used to argue the method is not sensitive to exemplar selection - are the same size as this unavoidable run-to-run variation in unpaired single runs. Those two small conclusions are therefore not established. The much larger bias-correction gain at the final step (56.69% versus 40.34%, a 16.35-point gap) is far above this variation and is not undermined.

**Evidence Anchors:**
- **Location:** Baseline section, paragraph defining the combined loss weight (`text`, file `parsed/paper.md`)
> $\lambda$ is $0$ for the first batch since all classes are new.
- **Location:** Ablation Study, Impact of Bias Correction paragraph (`text`, file `parsed/paper.md`)
> With the help of the knowledge distillation, baseline-2 is slightly better than baseline-1 since it retains the classification capability on the old classes.
- **Location:** Ablation Study, Sensitivity of Exemplar Selection paragraph (`text`, file `parsed/paper.md`)
> iCaRL exemplar management strategy performs slightly better than the random selection. The gap is about 1%. This demonstrates that our method is not sensitive to the exemplar selection.
- **Location:** Table 3, baseline-1 row (`table`, file `parsed/paper.md`)
> | baseline-1 | \checkmark |  |  |  | 84.40 | 68.30 | 55.10 | 48.52 | 39.83 |
- **Location:** Table 3, baseline-2 row (`table`, file `parsed/paper.md`)
> | baseline-2 | \checkmark | \checkmark |  |  | 85.05 | 72.22 | 59.41 | 50.43 | 40.34 |
- **Location:** Table 5, random row (`table`, file `parsed/paper.md`)
> | random | 85.20 | 74.59 | 66.76 | 60.14 | 55.55 |
- **Location:** Table 5, iCaRL row (`table`, file `parsed/paper.md`)
> | iCaRL \cite{rebuffi2016icarl} | 84.00 | 74.69 | 67.93 | 61.25 | 56.69 |

**Math / Logic Trace:**

First step (20 classes), Table 3: baseline-2 minus baseline-1 = 85.05 - 84.40 = 0.65 points, despite the stated distillation weight of 0 for the first batch making the two objectives identical there (combined loss = classification loss only). Final step (100 classes), Table 3: baseline-2 minus baseline-1 = 40.34 - 39.83 = 0.51 points, smaller than the 0.65-point identical-objective gap. First step, Table 5: iCaRL exemplar method minus random = 84.00 - 85.20 = -1.20 points, an absolute gap of 1.20 where exemplar choice for old classes cannot yet affect the evaluated classifier. Final step, Table 5: 56.69 - 55.55 = 1.14 points, again smaller than the 1.20-point irrelevant-factor gap. By contrast the headline correction effect is 56.69 - 40.34 = 16.35 points, an order of magnitude larger, so only the small-effect claims fail this internal noise check.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The CIFAR-100 ablation reports one set of numbers per method, with no repeated runs, spread, or random seeds described. At the first 20-class step the paper states that the distillation weight is 0 because all classes are new, so the classification-only baseline and the distillation baseline have the same training objective at that step, yet their accuracies differ by 0.65 points (84.40% versus 85.05% in Table 3). At that same first step, random exemplar selection and the iCaRL exemplar method differ by 1.20 points (85.20% versus 84.00% in Table 5), even though no old classes exist yet for exemplar selection to influence the classifier being evaluated. The later small effects the text relies on - a 0.51-point final advantage for distillation and a 1.14-point final gap between exemplar methods, used to argue the method is not sensitive to exemplar selection - are the same size as this unavoidable run-to-run variation in unpaired single runs. Those two small conclusions are therefore not established. The much larger bias-correction gain at the final step (56.69% versus 40.34%, a 16.35-point gap) is far above this variation and is not undermined.
  - **Anchor (Baseline section, paragraph defining the combined loss weight, `text`, `parsed/paper.md`):**
    > $\lambda$ is $0$ for the first batch since all classes are new.
  - **Anchor (Ablation Study, Impact of Bias Correction paragraph, `text`, `parsed/paper.md`):**
    > With the help of the knowledge distillation, baseline-2 is slightly better than baseline-1 since it retains the classification capability on the old classes.
  - **Anchor (Ablation Study, Sensitivity of Exemplar Selection paragraph, `text`, `parsed/paper.md`):**
    > iCaRL exemplar management strategy performs slightly better than the random selection. The gap is about 1%. This demonstrates that our method is not sensitive to the exemplar selection.
  - **Anchor (Table 3, baseline-1 row, `table`, `parsed/paper.md`):**
    > | baseline-1 | \checkmark |  |  |  | 84.40 | 68.30 | 55.10 | 48.52 | 39.83 |
  - **Anchor (Table 3, baseline-2 row, `table`, `parsed/paper.md`):**
    > | baseline-2 | \checkmark | \checkmark |  |  | 85.05 | 72.22 | 59.41 | 50.43 | 40.34 |
  - **Anchor (Table 5, random row, `table`, `parsed/paper.md`):**
    > | random | 85.20 | 74.59 | 66.76 | 60.14 | 55.55 |
  - **Anchor (Table 5, iCaRL row, `table`, `parsed/paper.md`):**
    > | iCaRL \cite{rebuffi2016icarl} | 84.00 | 74.69 | 67.93 | 61.25 | 56.69 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed from Tables 3 and 5. The paper states the distillation weight is 0 for the first batch, so baseline-1 and baseline-2 have the same objective at the 20-class step, yet they differ by 85.05 - 84.40 = 0.65 points; at that same first step random and iCaRL exemplar selection differ by 85.20 - 84.00 = 1.20 points in absolute value even though no old classes exist yet to be affected by exemplar selection. A full-text check found no repeated runs, spread, or seeds, so these are unpaired single runs. The final-step effects relied on in the text, 40.34 - 39.83 = 0.51 points for distillation and 56.69 - 55.55 = 1.14 points for exemplar selection (the latter used to claim insensitivity), are smaller than the corresponding first-step irrelevant-factor gaps and are therefore not established by these single runs; consistency across steps within one cumulative trajectory does not substitute for replication. The main bias-correction gain, 56.69 - 40.34 = 16.35 points, is far above this variation and is not undermined.
  - **Anchor (Baseline section, paragraph defining the combined loss weight, `text`, `parsed/paper.md`):**
    > $\lambda$ is $0$ for the first batch since all classes are new.
  - **Anchor (Ablation Study, Impact of Bias Correction paragraph, `text`, `parsed/paper.md`):**
    > With the help of the knowledge distillation, baseline-2 is slightly better than baseline-1 since it retains the classification capability on the old classes.
  - **Anchor (Ablation Study, Sensitivity of Exemplar Selection paragraph, `text`, `parsed/paper.md`):**
    > iCaRL exemplar management strategy performs slightly better than the random selection. The gap is about 1%. This demonstrates that our method is not sensitive to the exemplar selection.
  - **Anchor (Table 3, baseline-1 row, `table`, `parsed/paper.md`):**
    > | baseline-1 | \checkmark |  |  |  | 84.40 | 68.30 | 55.10 | 48.52 | 39.83 |
  - **Anchor (Table 3, baseline-2 row, `table`, `parsed/paper.md`):**
    > | baseline-2 | \checkmark | \checkmark |  |  | 85.05 | 72.22 | 59.41 | 50.43 | 40.34 |
  - **Anchor (Table 5, random row, `table`, `parsed/paper.md`):**
    > | random | 85.20 | 74.59 | 66.76 | 60.14 | 55.55 |
  - **Anchor (Table 5, iCaRL row, `table`, `parsed/paper.md`):**
    > | iCaRL \cite{rebuffi2016icarl} | 84.00 | 74.69 | 67.93 | 61.25 | 56.69 |

### [LOW] Validation-split construction is underspecified for new classes and cannot be exact as stated at later steps (`tkt_8e6b844ddb85`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The method splits both stored old-class examples and new-class samples into training and validation parts, with the validation part used to fit the two correction parameters. The only split ratio stated for CIFAR-100 is 9:1 for the stored old exemplars; the ratio used for new-class samples - and therefore how much new-class data was withheld from the first training stage - is never stated. Separately, an exact 9:1 split of the 2,000 stored exemplars gives 200 validation exemplars. Divided equally across old classes this is 3.33 per class at the 80-class step (60 old classes) and 2.5 per class at the 100-class step (80 old classes), which are not whole numbers of images. So the exact 9:1 ratio, the 2,000 total, and 'balanced, having the same number of samples per class' cannot all hold exactly at those steps; some rounding must have been used but is not described. Rounding two versus three validation images per class is unlikely to change accuracy materially, so this is a minor reporting and reproducibility flaw rather than a threat to the direction of the results.

**Evidence Anchors:**
- **Location:** Bias Correction Method, Validation Set subsection (`text`, file `parsed/paper.md`)
> The samples for the new classes are also split into a training subset (referred to $train_{new}$) and a validation subset (referred to $val_{new}$).
- **Location:** Ablation Study, Split of Validation Set paragraph (`text`, file `parsed/paper.md`)
> Note that $val_{old}$ and $val_{new}$ are balanced, having the same number of samples per class.
- **Location:** Datasets section, paragraph after the dataset descriptions (`text`, file `parsed/paper.md`)
> For our BiC method, the ratio of train/validation split on the exemplars is 9:1 for CIFAR-100 and ImageNet-1000.
- **Location:** Ablation Study section, opening paragraph (`text`, file `parsed/paper.md`)
> The size of the stored exemplars from old classes is 2,000.

**Math / Logic Trace:**

Exact 9:1 split of 2,000 stored exemplars gives 2,000 * (1/10) = 200 validation exemplars at every step. With batches of 20 classes, the old-class counts at cumulative steps 40, 60, 80, 100 are 20, 40, 60, 80. Equal validation images per old class would be 200/20 = 10, 200/40 = 5, 200/60 = 3.33..., and 200/80 = 2.5. The last two are non-integers, so equal whole images per class, an exact 9:1 ratio, and a 2,000 total cannot simultaneously hold at the 80- and 100-class steps. Additionally, no ratio for the new-class split is given anywhere in the audited sections: the stated 9:1 sentence refers only to exemplars, leaving the first-stage training fraction for new classes unknown.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The method splits both stored old-class examples and new-class samples into training and validation parts, with the validation part used to fit the two correction parameters. The only split ratio stated for CIFAR-100 is 9:1 for the stored old exemplars; the ratio used for new-class samples - and therefore how much new-class data was withheld from the first training stage - is never stated. Separately, an exact 9:1 split of the 2,000 stored exemplars gives 200 validation exemplars. Divided equally across old classes this is 3.33 per class at the 80-class step (60 old classes) and 2.5 per class at the 100-class step (80 old classes), which are not whole numbers of images. So the exact 9:1 ratio, the 2,000 total, and 'balanced, having the same number of samples per class' cannot all hold exactly at those steps; some rounding must have been used but is not described. Rounding two versus three validation images per class is unlikely to change accuracy materially, so this is a minor reporting and reproducibility flaw rather than a threat to the direction of the results.
  - **Anchor (Bias Correction Method, Validation Set subsection, `text`, `parsed/paper.md`):**
    > The samples for the new classes are also split into a training subset (referred to $train_{new}$) and a validation subset (referred to $val_{new}$).
  - **Anchor (Ablation Study, Split of Validation Set paragraph, `text`, `parsed/paper.md`):**
    > Note that $val_{old}$ and $val_{new}$ are balanced, having the same number of samples per class.
  - **Anchor (Datasets section, paragraph after the dataset descriptions, `text`, `parsed/paper.md`):**
    > For our BiC method, the ratio of train/validation split on the exemplars is 9:1 for CIFAR-100 and ImageNet-1000.
  - **Anchor (Ablation Study section, opening paragraph, `text`, `parsed/paper.md`):**
    > The size of the stored exemplars from old classes is 2,000.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified as a minor reporting flaw, as scoped. An exact 9:1 split of 2,000 stored exemplars gives 200 validation exemplars; spread equally over the 60 old classes at the 80-class step that is 3.33 per class and over the 80 old classes at the 100-class step it is 2.5 per class, so an exact 9:1 ratio, a 2,000 total, and equal whole images per class cannot all hold at those steps and no rounding rule is described. A full-text check also found no numeric ratio for the new-class train/validation split: the only stated 9:1 ratio refers to exemplars, Table 4 varies only the old-exemplar split, and the balanced note states no numeric new-class count or ratio. This is underspecification of the validation construction, not evidence that the direction of the results is wrong.
  - **Anchor (Bias Correction Method, Validation Set subsection, `text`, `parsed/paper.md`):**
    > The samples for the new classes are also split into a training subset (referred to $train_{new}$) and a validation subset (referred to $val_{new}$).
  - **Anchor (Ablation Study, Split of Validation Set paragraph, `text`, `parsed/paper.md`):**
    > Note that $val_{old}$ and $val_{new}$ are balanced, having the same number of samples per class.
  - **Anchor (Datasets section, paragraph after the dataset descriptions, `text`, `parsed/paper.md`):**
    > For our BiC method, the ratio of train/validation split on the exemplars is 9:1 for CIFAR-100 and ImageNet-1000.
  - **Anchor (Ablation Study section, opening paragraph, `text`, `parsed/paper.md`):**
    > The size of the stored exemplars from old classes is 2,000.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (1)

### [MEDIUM] Scaling claim depends on an undefined yardstick and untabulated small-scale scores (`tkt_afbb20b787f9`)

- **Verdict:** `DEFENDED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper says the new method falls only 10.5 and 16.0 points behind a model trained on all data on ImageNet-100 and ImageNet-1000, while EEIL falls 15.1 and 37.2 points and iCaRL falls 31.1 and 45.2 points, and concludes the new method is much more consistent as scale grows. In absolute points that is true: the shortfall grows by 5.5 points for the new method versus 22.1 for EEIL and 14.1 for iCaRL. In relative terms, however, iCaRL's shortfall grows by 45.3 percent, less than the new method's 52.4 percent, and the introduction's own figure caption describes iCaRL as having a similar relative increase of 50 percent. The paper never defines which yardstick its consistency claim uses. In addition, the ImageNet-100 final scores and all-data upper-bound score behind the 10.5, 15.1 and 31.1 figures appear only in a figure, not in Table 1 or Table 2, so the small-scale half of the scaling claim cannot be recomputed from the tabulated data. The 1000-class half is at least internally consistent, because all three quoted shortfalls imply the same 89.2 upper bound when added to the Table 1 final scores.

**Evidence Anchors:**
- **Location:** Comparison between Different Scales (`text`, file `parsed/paper.md`)
> Compared to the upper bound, our BiC method degrades 10.5% and 16.0% on ImageNet-100 and ImageNet-1000 respectively.
- **Location:** Comparison between Different Scales (`text`, file `parsed/paper.md`)
> However, EEIL \cite{Castro_2018_ECCV} degrades 15.1% and 37.2% and iCaRL \cite{rebuffi2016icarl} degrades 31.1% and 45.2%.
- **Location:** Comparison between Different Scales (`text`, file `parsed/paper.md`)
> Compared with EEIL \cite{Castro_2018_ECCV} and iCaRL \cite{rebuffi2016icarl}, which have more performance degradation from the small scale to large scale, our BiC method is much more consistent.
- **Location:** Introduction, degradation figure caption (`footnote`, file `parsed/paper.md`)
> Although iCaRL has similar relative degratation with our method (increase by 50% from ImageNet-100 to ImageNet-1000), it performs poorly across the scales.
- **Location:** Comparison between Different Scales (`text`, file `parsed/paper.md`)
> The incremental learning results on Imagenet-100 and ImageNet-1000 are shown in Fig. \ref{figimagenet}.

**Math / Logic Trace:**

Absolute growth of shortfall from 100 to 1000 classes: BiC 16.0-10.5=5.5 points (+52.4% relative), EEIL 37.2-15.1=22.1 (+146.4%), iCaRL 45.2-31.1=14.1 (+45.3%). So the new method is most consistent in absolute points but not in relative growth versus iCaRL. Implied 1000-class upper bound: 73.2+16.0=52.0+37.2=44.0+45.2=89.2 for all three, which checks out; no corresponding ImageNet-100 finals or upper bound are tabulated in Tables 1-2 to check the 100-class values.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper says the new method falls only 10.5 and 16.0 points behind a model trained on all data on ImageNet-100 and ImageNet-1000, while EEIL falls 15.1 and 37.2 points and iCaRL falls 31.1 and 45.2 points, and concludes the new method is much more consistent as scale grows. In absolute points that is true: the shortfall grows by 5.5 points for the new method versus 22.1 for EEIL and 14.1 for iCaRL. In relative terms, however, iCaRL's shortfall grows by 45.3 percent, less than the new method's 52.4 percent, and the introduction's own figure caption describes iCaRL as having a similar relative increase of 50 percent. The paper never defines which yardstick its consistency claim uses. In addition, the ImageNet-100 final scores and all-data upper-bound score behind the 10.5, 15.1 and 31.1 figures appear only in a figure, not in Table 1 or Table 2, so the small-scale half of the scaling claim cannot be recomputed from the tabulated data. The 1000-class half is at least internally consistent, because all three quoted shortfalls imply the same 89.2 upper bound when added to the Table 1 final scores.
  - **Anchor (Comparison between Different Scales, `text`, `parsed/paper.md`):**
    > Compared to the upper bound, our BiC method degrades 10.5% and 16.0% on ImageNet-100 and ImageNet-1000 respectively.
  - **Anchor (Comparison between Different Scales, `text`, `parsed/paper.md`):**
    > However, EEIL \cite{Castro_2018_ECCV} degrades 15.1% and 37.2% and iCaRL \cite{rebuffi2016icarl} degrades 31.1% and 45.2%.
  - **Anchor (Comparison between Different Scales, `text`, `parsed/paper.md`):**
    > Compared with EEIL \cite{Castro_2018_ECCV} and iCaRL \cite{rebuffi2016icarl}, which have more performance degradation from the small scale to large scale, our BiC method is much more consistent.
  - **Anchor (Introduction, degradation figure caption, `footnote`, `parsed/paper.md`):**
    > Although iCaRL has similar relative degratation with our method (increase by 50% from ImageNet-100 to ImageNet-1000), it performs poorly across the scales.
  - **Anchor (Comparison between Different Scales, `text`, `parsed/paper.md`):**
    > The incremental learning results on Imagenet-100 and ImageNet-1000 are shown in Fig. \ref{figimagenet}.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** Overstated and already addressed in the text. The paper defines degradation as the gap in accuracy points to a non-incremental classifier, so growth of that gap is the absolute yardstick used in the quoted degradations: BiC grows by 16.0-10.5=5.5 points versus EEIL 22.1 and iCaRL 14.1, making the 'more performance degradation / much more consistent' sentence true on the defined metric. The introduction caption separately and explicitly discloses the relative yardstick for iCaRL (similar relative increase of about 50%) while noting iCaRL performs poorly in absolute terms across scales, so the relative nuance the ticket raises is not hidden. ImageNet-100 results are presented in the referenced figure and the degradations themselves are quoted numerically in the text; absence from Tables 1-2 is a presentation choice, not an undefined or unverifiable claim. The ticket's relative reversal applies only to iCaRL's second-order relative growth and does not contradict the paper's defined absolute-gap claim.
  - **Anchor (Introduction, degradation figure caption, `footnote`, `parsed/paper.md`):**
    > The degradation is the gap between the accuracy of the final incremental step and the accuracy of a non-incremental classifier, which is trained using all data.
  - **Anchor (Introduction, degradation figure caption, `footnote`, `parsed/paper.md`):**
    > Although iCaRL has similar relative degratation with our method (increase by 50% from ImageNet-100 to ImageNet-1000), it performs poorly across the scales.
  - **Anchor (Comparison between Different Scales, `text`, `parsed/paper.md`):**
    > Compared to the upper bound, our BiC method degrades 10.5% and 16.0% on ImageNet-100 and ImageNet-1000 respectively.
  - **Anchor (Comparison between Different Scales, `text`, `parsed/paper.md`):**
    > However, EEIL \cite{Castro_2018_ECCV} degrades 15.1% and 37.2% and iCaRL \cite{rebuffi2016icarl} degrades 31.1% and 45.2%.
  - **Anchor (Comparison between Different Scales, `text`, `parsed/paper.md`):**
    > Compared with EEIL \cite{Castro_2018_ECCV} and iCaRL \cite{rebuffi2016icarl}, which have more performance degradation from the small scale to large scale, our BiC method is much more consistent.
  - **Anchor (Comparison between Different Scales, `text`, `parsed/paper.md`):**
    > The incremental learning results on Imagenet-100 and ImageNet-1000 are shown in Fig. \ref{figimagenet}.
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `DEFENDED`
  - **Rationale:** Concede the Meta-Reviewer's level definition and absolute-points ordering: shortfalls widen by 5.5 points for BiC versus 14.1 for iCaRL and 22.1 for EEIL, and the caption discloses iCaRL's relative widening. That concession does not settle the narrower headline. Defining a shortfall level as a gap fixes neither the growth functional form nor the ordering rule; the manuscript itself quantifies growth relatively in the caption (increase by 50%), and on that author-invoked relative rule the ordering flips against iCaRL: multiplicative ratios are 1.52 for BiC (16.0/10.5, +52.4%) versus 1.45 for iCaRL (45.2/31.1, +45.3%). The caption rescues consistency only by substituting a level criterion (performs poorly across the scales) for a growth criterion, while the Introduction body asserts rivals have more degradation without qualifying the functional form. Separately, the upper-bound marker and ImageNet-100 finals remain figure-only: the new script confirms the tabulated 1000-class shortfalls jointly imply a shared 89.2 bound (73.2+16.0 = 52.0+37.2 = 44.0+45.2), yet no tabulated 100-class finals or bound exist to audit 10.5, 15.1 and 31.1. Minor yardstick-dependent wording and reporting gap; the absolute-points advantage stands.
  - **Anchor (Introduction, `text`, `parsed/paper.md`):**
    > When the number of classes increases from 100 to 1000, both iCaRL \cite{rebuffi2016icarl} and EEIL\cite{Castro_2018_ECCV} have more degradation.
  - **Anchor (Introduction, degradation figure caption, `footnote`, `parsed/paper.md`):**
    > The degradation is the gap between the accuracy of the final incremental step and the accuracy of a non-incremental classifier, which is trained using all data.
  - **Anchor (Introduction, degradation figure caption, `footnote`, `parsed/paper.md`):**
    > Although iCaRL has similar relative degratation with our method (increase by 50% from ImageNet-100 to ImageNet-1000), it performs poorly across the scales.
  - **Anchor (Comparison between Different Scales, `text`, `parsed/paper.md`):**
    > Compared with EEIL \cite{Castro_2018_ECCV} and iCaRL \cite{rebuffi2016icarl}, which have more performance degradation from the small scale to large scale, our BiC method is much more consistent.
  - **Anchor (Comparison between Different Scales, ImageNet figure caption, `text`, `parsed/paper.md`):**
    > The Upper Bound result, shown in the last step, is obtained by training a non-incremental model using all training samples from all classes.
  - **Anchor (Table 1, BiC row, `table`, `parsed/paper.md`):**
    > | BiC(Ours) | {94.1} | {92.5} | 89.6 | 89.1 | 85.7 | 83.2 | 80.2 | 77.5 | 75.0 | 73.2 |
  - **Verification Command (`analysis`):** `/home/epsilon/Desktop/auto-peer-review/.venv/bin/python verify_r3_scaling.py` (exit `0` — BiC: absolute growth = 5.5 points; relative growth = 52.4%; ratio = 1.52. EEIL: absolute growth = 22.1 points; relative growth = 146.4%; ratio = 2.46. iCaRL: absolute growth = 14.1 points; relative growth = 45.3%; ratio = 1.45. Implied ImageNet-1000 upper bound = 89.2 from all three methods. Absolute ordering BiC < iCaRL < EEIL, but relative ordering iCaRL (+45.3%) < BiC (+52.4%) reverses BiC vs iCaRL. No ImageNet-100 finals or upper bound are tabulated.)


## Withdrawn Appendix (`WITHDRAWN` — 1)

Preserved for precision auditing, false-positive analysis, and prompt tuning.

<details>
<summary>Expand 1 withdrawn ticket(s)</summary>

### [MEDIUM] Balanced validation set and matched exemplar budget cannot be reproduced as described (`tkt_c1b67396452b`)

- **Verdict:** `WITHDRAWN`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper states that the small held-out sets used to fit the two correction numbers are balanced between old and new classes, with the same number of examples per class. Under the only split ratios stated, that cannot happen by a simple proportional split: at the final ImageNet-1000 step there are 900 old classes sharing 20,000 stored examples, so a 9-to-1 split gives about 2.22 held-out examples per old class, whereas holding out 10 percent of the roughly 1,281 training pictures per new class gives about 128.12 per new class, about 58 times as many. On Celeb-10000 the same calculation gives 1.11 held-out examples per old class at the final step versus 5.86 per new class. Balance could instead be achieved by discarding most new-class held-out examples to match the old-class count, but no such rule or resulting count is stated. Separately, the new method reserves 10 percent of stored old examples on ImageNet-1000 and 20 percent on Celeb-10000 for fitting the correction, so it trains its main network on 18,000 and 40,000 stored examples respectively, even though the table captions describe the exemplar amounts as the same. That reserve disadvantages the new method rather than inflating its scores, so this is a minor reproducibility problem, not an explanation of the large gaps.

**Evidence Anchors:**
- **Location:** Validation Set (`text`, file `parsed/paper.md`)
> Note that $val_{old}$ and $val_{new}$ are balanced.
- **Location:** Datasets (`text`, file `parsed/paper.md`)
> For our BiC method, the ratio of train/validation split on the exemplars is 9:1 for CIFAR-100 and ImageNet-1000.
- **Location:** Datasets (`text`, file `parsed/paper.md`)
> We change the split ratio to 4:1 on Celeb-10000, allowing at least one validation image kept per person.
- **Location:** Datasets, ImageNet-1000 paragraph (`text`, file `parsed/paper.md`)
> 1000 classes are split into 10 incremental batches. 20,000 samples are stored as exemplars.
- **Location:** Datasets, ImageNet-1000 paragraph (`text`, file `parsed/paper.md`)
> includes 1,281,167 images for training and 50,000 images for validation.
- **Location:** Datasets, Celeb-10000 paragraph (`text`, file `parsed/paper.md`)
> there are 293,052 images for training and 141,984 images for validation.
- **Location:** Datasets, Celeb-10000 paragraph (`text`, file `parsed/paper.md`)
> 50,000 samples are stored as exemplars.
- **Location:** Table 1 caption (`table`, file `parsed/paper.md`)
> iCaRL \cite{rebuffi2016icarl}, EEIL \cite{Castro_2018_ECCV} and our BiC method use the same amount of exemplars from the old classes.

**Math / Logic Trace:**

ImageNet final step (900 old classes): held-out per old class = 20000/900*0.10 = 2.22; held-out per new class under a 10% split of new training images = (1281167/1000)*0.10 = 128.12; ratio 57.7, not 1. Stage-1 old exemplars used = 0.9*20000 = 18000. Celeb final step (9000 old classes): held-out per old class = 50000/9000*0.20 = 1.11; per new class = (293052/10000)*0.20 = 5.86; ratio 5.27. Stage-1 old exemplars used = 0.8*50000 = 40000. Balanced per-class held-out sets would require an unstated down-sampling of new-class held-out data to about 2.22 (ImageNet) or 1.11 (Celeb) examples per class.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper states that the small held-out sets used to fit the two correction numbers are balanced between old and new classes, with the same number of examples per class. Under the only split ratios stated, that cannot happen by a simple proportional split: at the final ImageNet-1000 step there are 900 old classes sharing 20,000 stored examples, so a 9-to-1 split gives about 2.22 held-out examples per old class, whereas holding out 10 percent of the roughly 1,281 training pictures per new class gives about 128.12 per new class, about 58 times as many. On Celeb-10000 the same calculation gives 1.11 held-out examples per old class at the final step versus 5.86 per new class. Balance could instead be achieved by discarding most new-class held-out examples to match the old-class count, but no such rule or resulting count is stated. Separately, the new method reserves 10 percent of stored old examples on ImageNet-1000 and 20 percent on Celeb-10000 for fitting the correction, so it trains its main network on 18,000 and 40,000 stored examples respectively, even though the table captions describe the exemplar amounts as the same. That reserve disadvantages the new method rather than inflating its scores, so this is a minor reproducibility problem, not an explanation of the large gaps.
  - **Anchor (Validation Set, `text`, `parsed/paper.md`):**
    > Note that $val_{old}$ and $val_{new}$ are balanced.
  - **Anchor (Datasets, `text`, `parsed/paper.md`):**
    > For our BiC method, the ratio of train/validation split on the exemplars is 9:1 for CIFAR-100 and ImageNet-1000.
  - **Anchor (Datasets, `text`, `parsed/paper.md`):**
    > We change the split ratio to 4:1 on Celeb-10000, allowing at least one validation image kept per person.
  - **Anchor (Datasets, ImageNet-1000 paragraph, `text`, `parsed/paper.md`):**
    > 1000 classes are split into 10 incremental batches. 20,000 samples are stored as exemplars.
  - **Anchor (Datasets, ImageNet-1000 paragraph, `text`, `parsed/paper.md`):**
    > includes 1,281,167 images for training and 50,000 images for validation.
  - **Anchor (Datasets, Celeb-10000 paragraph, `text`, `parsed/paper.md`):**
    > there are 293,052 images for training and 141,984 images for validation.
  - **Anchor (Datasets, Celeb-10000 paragraph, `text`, `parsed/paper.md`):**
    > 50,000 samples are stored as exemplars.
  - **Anchor (Table 1 caption, `table`, `parsed/paper.md`):**
    > iCaRL \cite{rebuffi2016icarl}, EEIL \cite{Castro_2018_ECCV} and our BiC method use the same amount of exemplars from the old classes.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** Overstated: the impossibility calculation assumes new-class samples are also split proportionally (10% on ImageNet-1000, 20% on Celeb-10000), but the paper scopes the 9:1 ratio explicitly to the exemplars ('split on the exemplars') and separately mandates that val_old and val_new are balanced with the same number of samples per class. Balanced sets are therefore implementable as described by taking the val_old per-class count from each new class, for which training data are plentiful; no statement requires val_new to be 10% of all new-class images. The Celeb text shows the intended integer per-class logic (5 exemplars per old class at the last step, at least one validation image per person). Reserving 10%/20% of the stored pool for validation, leaving 18,000/40,000 for stage-1 training, follows directly from the disclosed split, is analysed openly in the ablation as a training-data tradeoff, leaves the total stored exemplar pool matched as captioned, and disadvantages BiC rather than inflating its scores. Unspecified rounding of per-class counts is ordinary underspecification and does not establish that balanced validation cannot be reproduced as described.
  - **Anchor (Validation Set, `text`, `parsed/paper.md`):**
    > The stored exemplars from the old classes are split into a training subset (referred to $train_{old}$) and a validation subset (referred to $val_{old}$). The samples for the new classes are also split into a training subset (referred to $train_{new}$) and a validation subset (referred to $val_{new}$).
  - **Anchor (Ablation Study, The Split of Validation Set, `text`, `parsed/paper.md`):**
    > Note that $val_{old}$ and $val_{new}$ are balanced, having the same number of samples per class.
  - **Anchor (Datasets, `text`, `parsed/paper.md`):**
    > For our BiC method, the ratio of train/validation split on the exemplars is 9:1 for CIFAR-100 and ImageNet-1000.
  - **Anchor (Datasets, `text`, `parsed/paper.md`):**
    > We change the split ratio to 4:1 on Celeb-10000, allowing at least one validation image kept per person.
  - **Anchor (Ablation Study, The Split of Validation Set, `text`, `parsed/paper.md`):**
    > The split 4:1 is adopted in Celeb-10000, as each old class only has 5 exemplars for the last incremental step.
  - **Anchor (Ablation Study, The Split of Validation Set, `text`, `parsed/paper.md`):**
    > As the portion for the validation set increases, the performance drops consistently due to the lack of exemplars (from the old classes) to train the feature layers.
  - **Anchor (Table 1 caption, `table`, `parsed/paper.md`):**
    > iCaRL \cite{rebuffi2016icarl}, EEIL \cite{Castro_2018_ECCV} and our BiC method use the same amount of exemplars from the old classes.
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `WITHDRAWN`
  - **Rationale:** Withdrawn because the Meta-Reviewer's anchors genuinely invalidate the impossibility framing. The 9:1 ratio is explicitly scoped to the exemplars (split on the exemplars), while balanced validation is stated as a matching rule (same number of samples per class); nothing requires val_new to be a proportional 10% or 20% slice of all new-class images, an assumption imported in R1. Matching is feasible: final-step targets are about 2.22 held-out images per ImageNet-1000 class and 1.11 per Celeb-10000 class, against roughly 1,281 training images per new ImageNet class and 29.3 per Celeb class, so val_new can be down-sampled to the val_old count (see verification script); the Celeb text even states the at-least-one-validation-image-per-person integer intention. The stage-1 reserve (18,000 of 20,000 and 40,000 of 50,000 stored exemplars used) follows from that disclosed split, is analysed openly as a training-data tradeoff in the ablation, leaves the total stored pool matched as captioned, and disadvantages BiC rather than inflating its scores. Unstated rounding or down-sampling detail is ordinary underspecification, not the claimed inability to reproduce balanced validation.
  - **Anchor (Datasets, `text`, `parsed/paper.md`):**
    > For our BiC method, the ratio of train/validation split on the exemplars is 9:1 for CIFAR-100 and ImageNet-1000.
  - **Anchor (Ablation Study, The Split of Validation Set, `text`, `parsed/paper.md`):**
    > Note that $val_{old}$ and $val_{new}$ are balanced, having the same number of samples per class.
  - **Anchor (Datasets, `text`, `parsed/paper.md`):**
    > We change the split ratio to 4:1 on Celeb-10000, allowing at least one validation image kept per person.
  - **Anchor (Validation Set, `text`, `parsed/paper.md`):**
    > The stored exemplars from the old classes are split into a training subset (referred to $train_{old}$) and a validation subset (referred to $val_{old}$). The samples for the new classes are also split into a training subset (referred to $train_{new}$) and a validation subset (referred to $val_{new}$).
  - **Anchor (Ablation Study, The Split of Validation Set, `text`, `parsed/paper.md`):**
    > As the portion for the validation set increases, the performance drops consistently due to the lack of exemplars (from the old classes) to train the feature layers.
  - **Anchor (Table 1 caption, `table`, `parsed/paper.md`):**
    > iCaRL \cite{rebuffi2016icarl}, EEIL \cite{Castro_2018_ECCV} and our BiC method use the same amount of exemplars from the old classes.
  - **Verification Command (`analysis`):** `/home/epsilon/Desktop/auto-peer-review/.venv/bin/python verify_r3_balance.py` (exit `0` — ImageNet-1000 final step: val_old target per class = 2.22; training images per new class = 1281.17 (576.5x target); stage-1 exemplars used = 18000 of 20000. Celeb-10000 final step: val_old target per class = 1.11; training images per new class (average) = 29.31 (26.4x target); stage-1 exemplars used = 40000 of 50000. Balanced val_new is implementable by matching the val_old per-class count.)

</details>
