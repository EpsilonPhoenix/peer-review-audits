# Audit Report: Distilling the Knowledge in a Neural Network

## Executive Summary

- **Paper ID:** `arxiv_1503_02531_3b2608d5aa`
- **Status:** `in_review`
- **Authors:** Geoffrey Hinton, Oriol Vinyals, Jeff Dean
- **Year:** 2015
- **Venue:** arXiv
- **Discipline:** Physical Sciences
- **DOI:** `10.48550/arxiv.1503.02531`
- **arXiv ID:** `1503.02531`
- **Paper Type:** `methodological`
- **Identification Strategy:** Controlled benchmark model-training experiments (no causal identification strategy): train cumbersome teacher/ensemble models and compare smaller distilled or specialist-augmented models against same-size baselines trained directly on hard labels, evaluated on held-out test/development sets (MNIST test errors, speech frame accuracy and word error rate, JFT top-1 accuracy).
- **Generated At:** 2026-12-16 05:42:00 UTC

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
| In Progress | 2 |
| Total Tickets | 6 |
| Deterministic Forensics Flags | 7 |
| Flags by Severity | medium: 7 |

### Extracted Load-Bearing Claims

- **`C1`** [Experiments on speech recognition / Results; Table 1 (table_1)] (Tables: table_1): On speech recognition, distilling an ensemble of 10 DNN acoustic models (used at temperature 2, hard-target weight 0.5) into a single model transfers more than 80% of the ensemble's frame-accuracy improvement over a single baseline, and matches the ensemble word error rate.
  > from the training set than simply using the hard labels to train a single model. More than 80% of the improvement in
- **`C2`** [Preliminary experiments on MNIST]: On MNIST, regularization by matching a large model's soft targets (temperature 20) improves a smaller unregularized net from 146 test errors to 74 test errors, close to the large net's 67 test errors, including transferring jitter-generalization learned from translated training data absent from the transfer set.
  > temperature of 20, it achieved 74 test errors. This shows that soft
- **`C3`** [Training ensembles of specialists on very big datasets / Results; Tables 3 and 4 (table_3, table_4)] (Tables: table_3, table_4, table_2): On the internal JFT image dataset, adding 61 specialist models (each 300 classes plus a dustbin class, trained independently from the generalist) to the baseline full network improves overall top-1 test accuracy by 4.4% relative; conditional accuracy on specialist classes rises from 43.1% to 45.9%.
  > 4.4% relative improvement in test accuracy overall. We also report conditional test accuracy, which is the accuracy by only considering examples belonging to the specialist classes, and restricting our predictions to that subset of classes.
- **`C4`** [Soft Targets as Regularizers; Table 5 (table_5)] (Tables: table_5, table_1): Soft targets act as a powerful regularizer for the 85M-parameter speech model: trained on only 3% of the data (about 20M examples), a hard-target baseline overfits to 44.5% test frame accuracy whereas training with soft targets from a model trained on all data reaches 57.0%, about 2 points shy of the full-data baseline's 58.9%, without early stopping.
  > whereas the same model trained with soft targets is able to recover almost all the information in the full training set
- **`C5`** [Distillation / Matching logits is a special case of distillation]: In the high-temperature limit with per-case zero-meaned logits, distillation is equivalent to minimizing squared differences between student and teacher logits, so Caruana-style logit matching is a special case of distillation; at lower/intermediate temperatures distillation down-weights very negative logits, which the authors argue helps when the student is much too small.
  > So in the high temperature limit, distillation is equivalent to

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_135fac422c67` | `table_math` | `MEDIUM` | table:table_1 | expected 100% | 32.30% | Percentage column 'WER' in table_1 sums to 32.30% instead of 100% (tolerance ±0.15%). (`Column 'WER' percentages (3 rows)`) |
| `flg_4a955e67ecf3` | `table_math` | `MEDIUM` | table:table_4 | expected 100% | 109.60% | Percentage column 'relative accuracy change' in table_4 sums to 109.60% instead of 100% (tolerance ±0.55%). (`Column 'relative accuracy change' percentages (11 rows)`) |
| `flg_5803b9f68bbf` | `table_math` | `MEDIUM` | table:table_5 | expected 100% | 160.40% | Percentage column 'Test Frame Accuracy' in table_5 sums to 160.40% instead of 100% (tolerance ±0.15%). (`Column 'Test Frame Accuracy' percentages (3 rows)`) |
| `flg_8383dfdc5b10` | `table_math` | `MEDIUM` | table:table_3 | expected 100% | 89.00% | Percentage column 'Conditional Test Accuracy' in table_3 sums to 89.00% instead of 100% (tolerance ±0.10%). (`Column 'Conditional Test Accuracy' percentages (2 rows)`) |
| `flg_c43f9266988d` | `table_math` | `MEDIUM` | table:table_1 | expected 100% | 180.80% | Percentage column 'Test Frame Accuracy' in table_1 sums to 180.80% instead of 100% (tolerance ±0.15%). (`Column 'Test Frame Accuracy' percentages (3 rows)`) |
| `flg_c84cac168c73` | `table_math` | `MEDIUM` | table:table_5 | expected 100% | 196.10% | Percentage column 'Train Frame Accuracy' in table_5 sums to 196.10% instead of 100% (tolerance ±0.15%). (`Column 'Train Frame Accuracy' percentages (3 rows)`) |
| `flg_ee3a62af8cd6` | `table_math` | `MEDIUM` | table:table_3 | expected 100% | 51.10% | Percentage column 'Test Accuracy' in table_3 sums to 51.10% instead of 100% (tolerance ±0.10%). (`Column 'Test Accuracy' percentages (2 rows)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 4)

### [HIGH] Missing-digit scores were tuned on the test set and then reported on the same test set (`tkt_dadddb46c4ee`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the Preliminary experiments on MNIST section, the authors omit all 3s from the transfer set and then raise the 3-class bias by 3.5, explicitly to optimize overall performance on the test set, before reporting 109 total errors and 98.6% of test 3s correct. In the related experiment using only 7s and 8s as the transfer set, reducing the 7 and 8 biases by 7.6 to optimize test performance is reported as cutting test errors from 47.3% to 13.2%. Because the same test cases were used both to choose these biases and to score the models, 109 errors, 98.6%, and 13.2% are test-tuned figures rather than unbiased held-out results. The authors state the test-set optimization openly, so this is a validity problem with the reported numbers, not concealment. A bias chosen on separate validation data (or fixed in advance) and then applied once to the test set would be needed for a fair test estimate. This weakens the missing-digit evidence specifically; it does not by itself overturn the separate 146-to-74 result.

**Evidence Anchors:**
- **Location:** Preliminary experiments on MNIST (`text`)
> If this bias is increased by 3.5 (which optimizes overall performance on the test set), the
- **Location:** Preliminary experiments on MNIST (`text`)
> distilled model makes 109 errors of which 14 are on 3s. So with the right bias, the distilled model gets 98.6% of
- **Location:** Preliminary experiments on MNIST (`text`)
> the training set, the distilled model makes 47.3% test errors, but when the biases for 7 and 8 are reduced by 7.6 to
- **Location:** Preliminary experiments on MNIST (`text`)
> optimize test performance, this falls to 13.2% test errors.

**Math / Logic Trace:**

Arithmetic in the paper is internally correct but the evaluation logic is not: 1010 test 3s minus 14 errors = 996 correct, and 996/1010 = 98.6139%, matching 98.6%. Total errors fall 206 -> 109 (a drop of 97) while errors on non-3 digits rise from 206-133 = 73 to 109-14 = 95, showing the bias was traded off against the full test set. For the 7s-and-8s-only transfer set, the reported fall is 47.3% -> 13.2%, i.e. 34.1 percentage points or 72.1% relatively, and the text attributes that fall to biases reduced to optimize test performance. Selecting a parameter to minimize error on the evaluation set and then reporting that minimized error as test performance gives an optimistic estimate whose unbiased value cannot be recovered from the reported numbers.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the Preliminary experiments on MNIST section, the authors omit all 3s from the transfer set and then raise the 3-class bias by 3.5, explicitly to optimize overall performance on the test set, before reporting 109 total errors and 98.6% of test 3s correct. In the related experiment using only 7s and 8s as the transfer set, reducing the 7 and 8 biases by 7.6 to optimize test performance is reported as cutting test errors from 47.3% to 13.2%. Because the same test cases were used both to choose these biases and to score the models, 109 errors, 98.6%, and 13.2% are test-tuned figures rather than unbiased held-out results. The authors state the test-set optimization openly, so this is a validity problem with the reported numbers, not concealment. A bias chosen on separate validation data (or fixed in advance) and then applied once to the test set would be needed for a fair test estimate. This weakens the missing-digit evidence specifically; it does not by itself overturn the separate 146-to-74 result.
  - **Anchor (Preliminary experiments on MNIST, `text`):**
    > If this bias is increased by 3.5 (which optimizes overall performance on the test set), the
  - **Anchor (Preliminary experiments on MNIST, `text`):**
    > distilled model makes 109 errors of which 14 are on 3s. So with the right bias, the distilled model gets 98.6% of
  - **Anchor (Preliminary experiments on MNIST, `text`):**
    > the training set, the distilled model makes 47.3% test errors, but when the biases for 7 and 8 are reduced by 7.6 to
  - **Anchor (Preliminary experiments on MNIST, `text`):**
    > optimize test performance, this falls to 13.2% test errors.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in Preliminary experiments on MNIST and found no valid defence anywhere in the paper. The text states the 3-class bias was increased by 3.5 in a way that 'optimizes overall performance on the test set', then reports 109 total errors, 14 of them on 3s, and 98.6% of test 3s correct; the same pattern is repeated when 7 and 8 biases are reduced by 7.6 'to optimize test performance' and errors fall from 47.3% to 13.2%. The arithmetic checks out (1010-14=996, and 996/1010=98.6139%), and the trade-off also checks out (total errors 206 to 109, a drop of 97, while non-3 errors rise from 206-133=73 to 109-14=95), so the issue is exactly as the ticket frames it: the same test cases were used to pick the bias and to score the result, making 109, 98.6% and 13.2% optimistic test-tuned figures rather than unbiased held-out estimates. I checked the full context before confirming: the Discussion repeats that distillation works 'even when the transfer set ... lacks any examples of one or more of the classes' with no mention of the test-set tuning, there is no Limitations, footnote or appendix discussion of it, Tables 1-5 contain no MNIST bias-validation results, and there are no replication files. The authors disclose the tuning openly, so this is a validity problem with the reported numbers, not concealment, and it weakens the missing-digit evidence specifically without by itself overturning the separate 146-to-74 result.
  - **Anchor (Preliminary experiments on MNIST, `text`):**
    > If this bias is increased by 3.5 (which optimizes overall performance on the test set), the
  - **Anchor (Preliminary experiments on MNIST, `text`):**
    > distilled model makes 109 errors of which 14 are on 3s. So with the right bias, the distilled model gets 98.6% of
  - **Anchor (Preliminary experiments on MNIST, `text`):**
    > the training set, the distilled model makes 47.3% test errors, but when the biases for 7 and 8 are reduced by 7.6 to
  - **Anchor (Preliminary experiments on MNIST, `text`):**
    > optimize test performance, this falls to 13.2% test errors.

### [MEDIUM] MNIST closeness and temperature claims rest on single error counts with no variability evidence (`tkt_61c37432599f`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The MNIST section reports single test-error counts (67 for the large net, 146 for the smaller unregularized net, and 74 after distillation at temperature 20) with no repeated runs, seeds, spread, interval, or statistical test. It further states that for a 30-unit-per-layer student, temperatures 2.5 to 4 worked significantly better than higher or lower temperatures, and that for at least 300 units all temperatures above 8 gave fairly similar results, but gives no error count for any temperature condition and no table or figure for these MNIST runs. On a 10,000-case test set, the 7-error gap between the distilled student (74) and the large net (67) is smaller than the roughly 11.8-error scale obtained by combining the separate count uncertainties (about 8.2 and 8.6 errors), and a proper paired comparison cannot be reconstructed from the two totals alone; training-run variation is also unreported. The large 72-error drop from 146 to 74 exceeds that test-sampling scale, so this ticket does not claim the main drop is noise. The flaw is narrower: the precision implied by 'close to' the large net and the word 'significantly' for the temperature range, which the logit-matching section then uses as empirical support for intermediate temperatures helping very small students, cannot be verified from what is reported.

**Evidence Anchors:**
- **Location:** Preliminary experiments on MNIST (`text`)
> by up to two pixels in any direction. This net achieved 67 test
- **Location:** Preliminary experiments on MNIST (`text`)
> linear hidden units and no regularization achieved 146 errors. But if
- **Location:** Preliminary experiments on MNIST (`text`)
> temperature of 20, it achieved 74 test errors. This shows that soft
- **Location:** Preliminary experiments on MNIST (`text`)
> 2.5 to 4 worked significantly better than higher or lower
- **Location:** Matching logits is a special case of distillation (`text`)
> the knowledege in the cumbersome model, intermediate temperatures work

**Math / Logic Trace:**

Hardcoded counts: large = 67, small unregularized = 146, distilled = 74 errors. The drop 146-74 = 72 errors (49.3151%) is large, while the gap 74-67 = 7 errors is small. With n_test = 10000, the binomial standard error in count units, sqrt(n p (1-p)) with p = errors/n, is about 8.2 for 67 errors, 12.0 for 146, and 8.6 for 74; combining the 67 and 74 scales independently gives sqrt(8.2^2 + 8.6^2) = 11.8 errors, larger than the 7-error gap. This independent calculation is only a scale check: the models share the same test cases, so a paired test would need the discordant-case counts, which are not reported, and repeated training runs would be needed to gauge run-to-run variation. For the 2.5-4 temperature claim no error counts at any temperature are reported at all, so neither the size of the advantage nor any significance statement can be recomputed. The 146-to-74 comparison (independent scale about 14.7 errors) is well beyond test-sampling noise, which is why the impact is weakening rather than overturning the main drop.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The MNIST section reports single test-error counts (67 for the large net, 146 for the smaller unregularized net, and 74 after distillation at temperature 20) with no repeated runs, seeds, spread, interval, or statistical test. It further states that for a 30-unit-per-layer student, temperatures 2.5 to 4 worked significantly better than higher or lower temperatures, and that for at least 300 units all temperatures above 8 gave fairly similar results, but gives no error count for any temperature condition and no table or figure for these MNIST runs. On a 10,000-case test set, the 7-error gap between the distilled student (74) and the large net (67) is smaller than the roughly 11.8-error scale obtained by combining the separate count uncertainties (about 8.2 and 8.6 errors), and a proper paired comparison cannot be reconstructed from the two totals alone; training-run variation is also unreported. The large 72-error drop from 146 to 74 exceeds that test-sampling scale, so this ticket does not claim the main drop is noise. The flaw is narrower: the precision implied by 'close to' the large net and the word 'significantly' for the temperature range, which the logit-matching section then uses as empirical support for intermediate temperatures helping very small students, cannot be verified from what is reported.
  - **Anchor (Preliminary experiments on MNIST, `text`):**
    > by up to two pixels in any direction. This net achieved 67 test
  - **Anchor (Preliminary experiments on MNIST, `text`):**
    > linear hidden units and no regularization achieved 146 errors. But if
  - **Anchor (Preliminary experiments on MNIST, `text`):**
    > temperature of 20, it achieved 74 test errors. This shows that soft
  - **Anchor (Preliminary experiments on MNIST, `text`):**
    > 2.5 to 4 worked significantly better than higher or lower
  - **Anchor (Matching logits is a special case of distillation, `text`):**
    > the knowledege in the cumbersome model, intermediate temperatures work
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified as narrowly stated, and no defence was found in the Discussion, footnotes, appendices, tables or replication files (there are no MNIST tables and no replication files, and the paper reports no seeds, repeated runs, spread, intervals or statistical tests for these experiments). The MNIST section gives only single test-error counts - 67 for the large net, 146 for the smaller unregularized net, and 74 after distillation at temperature 20 - and then states temperatures 2.5 to 4 'worked significantly better than higher or lower temperatures' for a 30-unit student, and that temperatures above 8 gave 'fairly similar results' for 300+ units, without giving an error count for any temperature condition. My recomputation matches the ticket: the 146-to-74 drop is 72 errors (49.3151%) and is large, while the 74-to-67 gap is only 7 errors; on a 10,000-case test set the separate count scales are about 8.16 (67), 11.99 (146) and 8.57 (74), combining to about 11.83 for the 67-versus-74 comparison. I do not treat that independent scale as a proper paired test - the ticket correctly does not either, since the models share the same test cases and the discordant-case counts needed for a paired comparison are not reported, and run-to-run training variation is likewise unreported. The confirmed flaw is therefore the absence of verifiable variability evidence behind the implied closeness of 74 to 67 and behind the word 'significantly' for the temperature range, which the Matching logits section then relies on when it says intermediate temperatures work best for a much too small student; the ticket correctly does not claim the main 146-to-74 drop is noise.
  - **Anchor (Preliminary experiments on MNIST, `text`):**
    > by up to two pixels in any direction. This net achieved 67 test
  - **Anchor (Preliminary experiments on MNIST, `text`):**
    > linear hidden units and no regularization achieved 146 errors. But if
  - **Anchor (Preliminary experiments on MNIST, `text`):**
    > temperature of 20, it achieved 74 test errors. This shows that soft
  - **Anchor (Preliminary experiments on MNIST, `text`):**
    > 2.5 to 4 worked significantly better than higher or lower
  - **Anchor (Matching logits is a special case of distillation, `text`):**
    > the knowledege in the cumbersome model, intermediate temperatures work

### [MEDIUM] Speech scores are labelled as both development and test scores, with the chosen temperature reported without saying which set chose it (`tkt_efa3c4b2e2c0`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `multiple_comparisons`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The baseline speech system is reported at 58.9% frame accuracy and 10.9% word error rate on the development set. The same baseline numbers then appear in Table 1 under a column headed Test Frame Accuracy, the word error rate is described as being on a 23K-word test set, and the same 58.9% appears in Table 5 as a test score. It is therefore impossible to tell from the paper whether these figures are development-set figures (suitable for choosing settings) or test-set figures (which should be reserved for final reporting). This matters because the authors tried four distillation temperatures (1, 2, 5 and 10), used the best one for Table 1, and do not report the scores at the other temperatures or say which held-out set was used to judge which was best. If the best temperature was chosen on the same test data shown in Table 1, the distilled model's reported score is the best of four tries on that test data and is optimistic; if it was chosen on separate development data, the table's Test heading is wrong. The relative arithmetic inside the table is unchanged either way, so this ticket is about what kind of evidence the numbers are, not about the table's internal comparisons.

**Evidence Anchors:**
- **Location:** Experiments on speech recognition (`text`)
> training examples. This system achieves a frame accuracy of 58.9%, and a Word Error Rate (WER) of 10.9% on our development set.
- **Location:** Table 1 (`table`)
> | System | Test Frame Accuracy | WER |
- **Location:** Table 1 (`table`)
> | Baseline | 58.9% | 10.9% |
- **Location:** Experiments on speech recognition / Results (`text`)
> on the ultimate objective of WER (on a 23K-word test set) due to the mismatch in the objective function, but again, the
- **Location:** Experiments on speech recognition / Results (`text`)
> approach. For the distillation we tried temperatures of $[1, {\bf 2}, 5, 10]$ and used a relative weight of 0.5 on the
- **Location:** Experiments on speech recognition / Results (`text`)
> cross-entropy for the hard targets, where bold font indicates the best value that was used for
- **Location:** Table 5 (`table`)
> | System & training set | Train Frame Accuracy | Test Frame Accuracy |

**Math / Logic Trace:**

The baseline numbers are identical in the two labellings: prose development-set frame accuracy 58.9 equals Table 1 Test Frame Accuracy 58.9 and Table 5 Test Frame Accuracy 58.9 for the full-data baseline; prose development-set word error rate 10.9 equals the Table 1 baseline word error rate 10.9, while the Results text calls the word error rate a 23K-word test-set result. The paper states that temperatures [1, 2, 5, 10] were tried and that the best value was used for Table 1, but it reports no score for temperatures 1, 5 or 10 and never states which held-out set was used to decide that 2 was best. A reader therefore cannot distinguish selection on development data followed by test reporting from selection on the reported test data itself. The internal frame-accuracy arithmetic is not in dispute: (60.8 - 58.9) / (61.1 - 58.9) = 86.36% of the ensemble gain is transferred on the printed numbers, as the verification script shows.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The baseline speech system is reported at 58.9% frame accuracy and 10.9% word error rate on the development set. The same baseline numbers then appear in Table 1 under a column headed Test Frame Accuracy, the word error rate is described as being on a 23K-word test set, and the same 58.9% appears in Table 5 as a test score. It is therefore impossible to tell from the paper whether these figures are development-set figures (suitable for choosing settings) or test-set figures (which should be reserved for final reporting). This matters because the authors tried four distillation temperatures (1, 2, 5 and 10), used the best one for Table 1, and do not report the scores at the other temperatures or say which held-out set was used to judge which was best. If the best temperature was chosen on the same test data shown in Table 1, the distilled model's reported score is the best of four tries on that test data and is optimistic; if it was chosen on separate development data, the table's Test heading is wrong. The relative arithmetic inside the table is unchanged either way, so this ticket is about what kind of evidence the numbers are, not about the table's internal comparisons.
  - **Anchor (Experiments on speech recognition, `text`):**
    > training examples. This system achieves a frame accuracy of 58.9%, and a Word Error Rate (WER) of 10.9% on our development set.
  - **Anchor (Table 1, `table`):**
    > | System | Test Frame Accuracy | WER |
  - **Anchor (Table 1, `table`):**
    > | Baseline | 58.9% | 10.9% |
  - **Anchor (Experiments on speech recognition / Results, `text`):**
    > on the ultimate objective of WER (on a 23K-word test set) due to the mismatch in the objective function, but again, the
  - **Anchor (Experiments on speech recognition / Results, `text`):**
    > approach. For the distillation we tried temperatures of $[1, {\bf 2}, 5, 10]$ and used a relative weight of 0.5 on the
  - **Anchor (Experiments on speech recognition / Results, `text`):**
    > cross-entropy for the hard targets, where bold font indicates the best value that was used for
  - **Anchor (Table 5, `table`):**
    > | System & training set | Train Frame Accuracy | Test Frame Accuracy |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the full text, tables, Discussion and table footnotes (all empty): the baseline is described as 58.9% frame accuracy and 10.9% WER on the development set, yet the identical 58.9 and 10.9 appear in Table 1 under Test Frame Accuracy and in Table 5 under Test Frame Accuracy, and the Results text calls WER a 23K-word test-set result. No passage, footnote or appendix resolves which held-out set these are. The paper also states temperatures [1, 2, 5, 10] were tried with the bold best value used for Table 1, but reports no scores for the other temperatures and never states which set judged best, so selection on development data cannot be distinguished from selection on the reported test data. The reviewer correctly limits the claim: the internal arithmetic is unchanged, (60.8-58.9)/(61.1-58.9)=86.36% on printed values. This is a genuine minor reporting flaw.
  - **Anchor (Experiments on speech recognition, `text`):**
    > training examples. This system achieves a frame accuracy of 58.9%, and a Word Error Rate (WER) of 10.9% on our development set.
  - **Anchor (Table 1, `table`):**
    > | System | Test Frame Accuracy | WER |
  - **Anchor (Table 1, `table`):**
    > | Baseline | 58.9% | 10.9% |
  - **Anchor (Experiments on speech recognition / Results, `text`):**
    > on the ultimate objective of WER (on a 23K-word test set) due to the mismatch in the objective function, but again, the
  - **Anchor (Experiments on speech recognition / Results, `text`):**
    > approach. For the distillation we tried temperatures of $[1, {\bf 2}, 5, 10]$ and used a relative weight of 0.5 on the
  - **Anchor (Experiments on speech recognition / Results, `text`):**
    > cross-entropy for the hard targets, where bold font indicates the best value that was used for
  - **Anchor (Table 5, `table`):**
    > | System & training set | Train Frame Accuracy | Test Frame Accuracy |

### [MEDIUM] Word-error match rests on single rounded numbers with no variability information (`tkt_13cf4a4e033b`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 1 reports word error rates of 10.9% for the single baseline, 10.7% for the ensemble of ten models, and 10.7% for the distilled single model, and the text says the ensemble's word-error improvement is transferred to the distilled model and calls the word error rate the ultimate objective. On the stated 23K-word test set, the ensemble improvement over the baseline is 0.2 percentage points, about 46 words, and both the ensemble and distilled model are shown only as the rounded figure 10.7%. The paper gives no individual scores for the ten ensemble members, even though it says the averaged ensemble significantly outperforms the individual models, and it gives no repeated runs, spread, or paired word-by-word comparison counts from which run-to-run or test-set variation in these differences could be judged. This ticket is narrow: it does not dispute the frame-accuracy transfer, which is 86.4% on the printed numbers and stays above 80% even at the rounding extremes. It concerns only the precision of the word-error wording, which is presented as an exact match and a transferred improvement on evidence too coarsely reported to check.

**Evidence Anchors:**
- **Location:** Experiments on speech recognition / Results (`text`)
> We trained 10 separate models to predict $P(h_t | \bs_t;\btheta)$, using exactly the same architecture and training
- **Location:** Experiments on speech recognition / Results (`text`)
> significantly outperform the individual models. We have explored adding diversity to the models by varying the sets of
- **Location:** Table 1 (`table`)
> | Baseline | 58.9% | 10.9% |
- **Location:** Table 1 (`table`)
> | 10xEnsemble | 61.1% | 10.7% |
- **Location:** Table 1 (`table`)
> | Distilled Single model | 60.8% | 10.7% |
- **Location:** Experiments on speech recognition / Results (`text`)
> on the ultimate objective of WER (on a 23K-word test set) due to the mismatch in the objective function, but again, the
- **Location:** Experiments on speech recognition / Results (`text`)
> improvement in WER achieved by the ensemble is transferred to the distilled model.

**Math / Logic Trace:**

Printed word error rates: baseline 10.9%, ensemble 10.7%, distilled 10.7%. The ensemble improvement is 10.9 - 10.7 = 0.2 percentage points, which is 0.002 x 23000 = 46 words on the stated 23K-word test set. As a scale check only, the simple binomial standard error for a single rate near 10.8% on 23000 words is about 0.20-0.21 percentage points, and combining the baseline and ensemble scales independently gives about 0.29 percentage points, larger than the 0.2-point difference. A proper paired comparison on the same test set could be more precise, but it would need the discordant word counts, which are not reported, so no significance conclusion can be reconstructed either way. Rounding adds a further limit: two systems both printed as 10.7% can have true rates differing by up to just under 0.10 percentage points (about 23 words), and across the rounding corners the fraction of the ensemble word-error improvement apparently transferred ranges from 50% to 200%, even though it is 100% on the printed point values. By contrast, the frame-accuracy transfer is 86.36% on the printed values and its rounding-corner range is about 81.8% to 90.9%, so the more-than-80% frame-accuracy claim survives rounding; the flaw is confined to the word-error precision and to the word significantly, for which no individual-model scores or variability measures are given.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 1 reports word error rates of 10.9% for the single baseline, 10.7% for the ensemble of ten models, and 10.7% for the distilled single model, and the text says the ensemble's word-error improvement is transferred to the distilled model and calls the word error rate the ultimate objective. On the stated 23K-word test set, the ensemble improvement over the baseline is 0.2 percentage points, about 46 words, and both the ensemble and distilled model are shown only as the rounded figure 10.7%. The paper gives no individual scores for the ten ensemble members, even though it says the averaged ensemble significantly outperforms the individual models, and it gives no repeated runs, spread, or paired word-by-word comparison counts from which run-to-run or test-set variation in these differences could be judged. This ticket is narrow: it does not dispute the frame-accuracy transfer, which is 86.4% on the printed numbers and stays above 80% even at the rounding extremes. It concerns only the precision of the word-error wording, which is presented as an exact match and a transferred improvement on evidence too coarsely reported to check.
  - **Anchor (Experiments on speech recognition / Results, `text`):**
    > We trained 10 separate models to predict $P(h_t | \bs_t;\btheta)$, using exactly the same architecture and training
  - **Anchor (Experiments on speech recognition / Results, `text`):**
    > significantly outperform the individual models. We have explored adding diversity to the models by varying the sets of
  - **Anchor (Table 1, `table`):**
    > | Baseline | 58.9% | 10.9% |
  - **Anchor (Table 1, `table`):**
    > | 10xEnsemble | 61.1% | 10.7% |
  - **Anchor (Table 1, `table`):**
    > | Distilled Single model | 60.8% | 10.7% |
  - **Anchor (Experiments on speech recognition / Results, `text`):**
    > on the ultimate objective of WER (on a 23K-word test set) due to the mismatch in the objective function, but again, the
  - **Anchor (Experiments on speech recognition / Results, `text`):**
    > improvement in WER achieved by the ensemble is transferred to the distilled model.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified and searched the full text including Discussion and table footnotes: Table 1 prints WER 10.9% baseline, 10.7% ensemble and 10.7% distilled, the text calls WER the ultimate objective on a 23K-word test set and says the ensemble WER improvement is transferred, and the ensemble is said to significantly outperform individual models. The paper gives no individual-model scores, repeated runs, spread, or paired discordant-word counts anywhere, so the 0.2 percentage-point improvement (0.002 x 23000 = 46 words) and the exact 10.7=10.7 match cannot be assessed for variability; independently recomputed rounding corners give a transferred WER fraction of 50% to 200% versus 100% on printed values, while frame-accuracy transfer is 86.36% with rounding corners 81.8% to 90.9%, confirming the reviewer's narrow scoping to WER precision and the unsupported word significantly. The reviewer explicitly notes a paired test could be more precise but cannot be reconstructed, so this is not refuted by the paired-design point.
  - **Anchor (Experiments on speech recognition / Results, `text`):**
    > We trained 10 separate models to predict $P(h_t | \bs_t;\btheta)$, using exactly the same architecture and training
  - **Anchor (Experiments on speech recognition / Results, `text`):**
    > significantly outperform the individual models. We have explored adding diversity to the models by varying the sets of
  - **Anchor (Table 1, `table`):**
    > | Baseline | 58.9% | 10.9% |
  - **Anchor (Table 1, `table`):**
    > | 10xEnsemble | 61.1% | 10.7% |
  - **Anchor (Table 1, `table`):**
    > | Distilled Single model | 60.8% | 10.7% |
  - **Anchor (Experiments on speech recognition / Results, `text`):**
    > on the ultimate objective of WER (on a 23K-word test set) due to the mismatch in the objective function, but again, the
  - **Anchor (Experiments on speech recognition / Results, `text`):**
    > improvement in WER achieved by the ensemble is transferred to the distilled model.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (2)

### [MEDIUM] Table 4 coverage count is not the number of specialists active at inference, and its top-end trend reverses (`tkt_e3aeefa527f6`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Table 4 the authors count, for each test image, how many specialist models include the correct class, and they note larger gains where that count is higher. But at prediction time a specialist is only switched on if it includes the generalist model's single top guess (they use only the top guess), not because it includes the correct class. A specialist counted for an image may therefore never have been used for that image, and a specialist used for an image may not include the correct class. The groups also start from very different baseline accuracies (about 24.6% to 32.9% implied by Table 4), and the gain falls from 16.6% for 9 covering specialists to 14.1% for 10 or more. So Table 4 shows an association with a grouping based on the correct answer; it does not by itself show that adding more covering specialists for a class causes larger gains. The overall Table 3 gain from 25.0% to 26.1% is not challenged by this ticket.

**Evidence Anchors:**
- **Location:** Performing inference with ensembles of specialists, Step 1 (`text`)
> experiments, we used $n=1$.
- **Location:** Performing inference with ensembles of specialists, Step 2 (`text`)
> $S^m$, has a non-empty intersection with $k$ and call this the active
- **Location:** Performing inference with ensembles of specialists, Step 2 (`text`)
> set of specialists $A_k$ (note that this set may be empty). We then
- **Location:** Results, specialist experiments (`text`)
> top1 accuracy for the JFT dataset broken down by the number of specialists covering the class. We are encouraged by the
- **Location:** Results, specialist experiments (`text`)
> general trend that accuracy improvements are larger when we have more specialists covering a particular class, since
- **Location:** Table 4, row for 9 specialists covering (`table`)
> | 9 | 4706 | +208 | +16.6% |
- **Location:** Table 4, row for 10 or more specialists covering (`table`)
> | 10 or more | 9082 | +324 | +14.1% |

**Math / Logic Trace:**

Step 1 uses only the generalist top-1 class (n=1), and Step 2 activates a specialist only when its class set intersects that top-1 set. Table 4 instead groups by the number of specialists whose sets contain the correct (true) class, which requires the true label and need not equal the number active: a specialist containing the correct class is inactive if the generalist top-1 class is outside its set, while a specialist containing the top-1 class is active even if it does not contain the correct class. Numeric check from Table 4 (script): implied baseline correct = delta / (relative change/100), and implied baseline accuracy = baseline correct / test examples. This ranges from 24.57% (7 covering) to 32.92% (3 covering), a spread of 8.35 percentage points, so the coverage groups are not comparable doses. The relative gain also reverses at the top, from +16.6% at 9 covering specialists to +14.1% at 10 or more (-2.5 percentage points), so the stated general trend is not a demonstrated dose-response and does not by itself support expecting still larger gains from covering a class with yet more specialists.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 4 the authors count, for each test image, how many specialist models include the correct class, and they note larger gains where that count is higher. But at prediction time a specialist is only switched on if it includes the generalist model's single top guess (they use only the top guess), not because it includes the correct class. A specialist counted for an image may therefore never have been used for that image, and a specialist used for an image may not include the correct class. The groups also start from very different baseline accuracies (about 24.6% to 32.9% implied by Table 4), and the gain falls from 16.6% for 9 covering specialists to 14.1% for 10 or more. So Table 4 shows an association with a grouping based on the correct answer; it does not by itself show that adding more covering specialists for a class causes larger gains. The overall Table 3 gain from 25.0% to 26.1% is not challenged by this ticket.
  - **Anchor (Performing inference with ensembles of specialists, Step 1, `text`):**
    > experiments, we used $n=1$.
  - **Anchor (Performing inference with ensembles of specialists, Step 2, `text`):**
    > $S^m$, has a non-empty intersection with $k$ and call this the active
  - **Anchor (Performing inference with ensembles of specialists, Step 2, `text`):**
    > set of specialists $A_k$ (note that this set may be empty). We then
  - **Anchor (Results, specialist experiments, `text`):**
    > top1 accuracy for the JFT dataset broken down by the number of specialists covering the class. We are encouraged by the
  - **Anchor (Results, specialist experiments, `text`):**
    > general trend that accuracy improvements are larger when we have more specialists covering a particular class, since
  - **Anchor (Table 4, row for 9 specialists covering, `table`):**
    > | 9 | 4706 | +208 | +16.6% |
  - **Anchor (Table 4, row for 10 or more specialists covering, `table`):**
    > | 10 or more | 9082 | +324 | +14.1% |

### [MEDIUM] K-means partition as described cannot yield 61 overlapping specialist sets of 300 classes each (`tkt_91ef1ecb37ba`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Specialist class groups are said to come from applying K-means clustering to columns of the covariance matrix, with example clusters shown in Table 2. Ordinary K-means assigns each class to exactly one cluster, so 61 clusters would partition the 15,000 labels into disjoint groups averaging about 246 classes each. The experiment instead uses 61 specialists with exactly 300 classes each, and the paper states that the specialist class sets overlap. An extra selection step (for example, taking the 300 classes closest to each centre, which allows overlap) must have been used, but it is not described. As written, a reader cannot reconstruct the specialist class sets from the stated clustering method. This does not by itself show that the reported accuracy numbers are wrong.

**Evidence Anchors:**
- **Location:** The JFT dataset (`text`)
> with 15,000 labels.
- **Location:** Assigning classes to specialists (`text`)
> version of the K-means algorithm to the columns of the covariance matrix, and obtained reasonable clusters (shown in
- **Location:** Results, specialist experiments (`text`)
> For our JFT specialist experiments, we trained 61 specialist models, each with 300 classes (plus the dustbin class).
- **Location:** Results, specialist experiments (`text`)
> Because the sets of classes for the specialists are not disjoint, we often had multiple specialists covering a

**Math / Logic Trace:**

61 specialists x 300 classes each = 18,300 specialist-class slots, which exceeds the stated 15,000 labels by 3,300, so overlap is arithmetically necessary for the specialist sets as used. A standard K-means clustering is a partition: each of the 15,000 classes belongs to exactly one of the clusters, the cluster sizes sum to 15,000, and 61 disjoint clusters would average 15,000/61 = 245.90 classes. Such a partition cannot be 61 disjoint sets of 300 classes (that would require 18,300 distinct labels) and by definition cannot overlap. Therefore the stated K-means clusters cannot literally be the 61 overlapping 300-class specialist sets; an undisclosed rule for selecting 300 classes per specialist is missing.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Specialist class groups are said to come from applying K-means clustering to columns of the covariance matrix, with example clusters shown in Table 2. Ordinary K-means assigns each class to exactly one cluster, so 61 clusters would partition the 15,000 labels into disjoint groups averaging about 246 classes each. The experiment instead uses 61 specialists with exactly 300 classes each, and the paper states that the specialist class sets overlap. An extra selection step (for example, taking the 300 classes closest to each centre, which allows overlap) must have been used, but it is not described. As written, a reader cannot reconstruct the specialist class sets from the stated clustering method. This does not by itself show that the reported accuracy numbers are wrong.
  - **Anchor (The JFT dataset, `text`):**
    > with 15,000 labels.
  - **Anchor (Assigning classes to specialists, `text`):**
    > version of the K-means algorithm to the columns of the covariance matrix, and obtained reasonable clusters (shown in
  - **Anchor (Results, specialist experiments, `text`):**
    > For our JFT specialist experiments, we trained 61 specialist models, each with 300 classes (plus the dustbin class).
  - **Anchor (Results, specialist experiments, `text`):**
    > Because the sets of classes for the specialists are not disjoint, we often had multiple specialists covering a


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
