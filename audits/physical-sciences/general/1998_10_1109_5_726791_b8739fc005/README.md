# Audit Report: Gradient-based learning applied to document recognition

## Executive Summary

- **Paper ID:** `10_1109_5_726791_b8739fc005`
- **Status:** `in_review`
- **Authors:** Yann LeCun, Léon Bottou, Yoshua Bengio, Patrick Haffner
- **Year:** 1998
- **Venue:** Proceedings of the IEEE
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/5.726791`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Supervised machine-learning benchmark evaluation with train/test splits (MNIST 60,000 train / 10,000 test used in Section III; writer-independent splits in Section IX), comparing classifier test error rates; no causal identification strategy such as DiD, IV, RCT, RDD or OLS
- **Generated At:** 2026-12-16 05:41:42 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 6 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 1 |
| Total Tickets | 7 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Section III.B-D, Figs. 5 and 9-12] (Tables: Fig. 9, Fig. 10, Fig. 11, Fig. 12): On the MNIST handwritten-digit benchmark, convolutional neural networks outperform the other methods tested: Boosted LeNet-4 reaches 0.7% test error and LeNet-5 0.8% (with distorted training data), ahead of linear (12%), K-NN (5.0%), PCA-polynomial (3.3%), RBF (3.6%), fully-connected MLPs (about 2.5-3.05%) and SVM/V-SVM (1.4%/1.0%, 0.8% for a modified V-SVM reported by personal communication).
  > performed best, achieving a score of 0.7%, closely followed
- **`C2`** [Section III.A, Database: The Modified NIST Set; Fig. 4] (Tables: Fig. 4): The MNIST database was constructed by mixing NIST SD-1 and SD-3 to avoid the train/test difficulty mismatch (SD-3 from Census employees, SD-1 from high-school students), splitting SD-1 by writer (first 250 writers to training, remaining 250 to test), and completing each side with SD-3 to 60,000 training and 60,000 test patterns, of which 10,000 test images (5,000 from SD-1 and 5,000 from SD-3) were used in the experiments.
  > SD-1 contains 58 527 digit images written by 500 different writers. In contrast to SD-3, where blocks of data
- **`C3`** [Section III.B, Results; Figs. 5-8] (Tables: Fig. 5, Fig. 6, Fig. 7, Fig. 8): For LeNet-5, test error stabilises at 0.95% after about ten passes through the 60,000-pattern training set (training error 0.35% after 19 passes, with no overtraining observed), improves with larger training sets (15,000 vs 30,000 vs 60,000), and drops to 0.8% when training is augmented with 540,000 artificially distorted patterns derived from the 60,000 originals.
  > the test error rate dropped to 0.8% (from 0.95% without
- **`C4`** [Section IX.C-D, online handwriting GTN systems; Fig. 32] (Tables: Fig. 32): Global word-level discriminative training of graph-transformer-network handwriting systems substantially reduces error versus character-level training alone in writer-independent tests: SDNN/HMM without dictionary 38% word / 12.4% character error falls to 26% / 8.2%; HOS without dictionary 22.5% / 8.5% falls to 17% / 6.3%; HOS with a 25,461-word dictionary 4.6% / 2.0% falls to 3.2% / 1.4% (1.6% / 0.94% with a 350-word dictionary).
  > These results clearly demonstrate the usefulness of globally trained NN/HMM hybrids for handwriting recognition.
- **`C5`** [Section X, A Check Reading System (X.B-D); Fig. 33; Abstract; Section I introduction] (Tables: Fig. 33): The graph-transformer-network bank-check amount reader, built around a LeNet-5 recognizer and globally trained at field level, achieves 82% correct / 1% error / 17% reject on 646 machine-printed business checks, versus 68% / 1% / 31% for the previous system on the same test set, and is commercially deployed reading millions of checks per day.
  > correctly recognized checks, 1% errors, and 17% rejects.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 6)

### [HIGH] Accuracy is reported only for a filtered subset of business checks, with no personal-check numbers (`tkt_473b36cdc34f`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `undisclosed_exclusion`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The 82% correct figure is computed only on 646 business checks that the system itself automatically categorized as machine-printed. One branch of that categorization rule requires that at least one courtesy-amount candidate be found, so checks the sorter failed to categorize never enter the denominator, and the paper never states how many business checks were screened out. The paper also gives no accuracy numbers at all for personal or handwritten checks, even though the abstract claims record accuracy on business and personal checks. The 82% figure is therefore performance on a pre-filtered subset, not accuracy on the full stream of checks a bank would feed the system; the head-to-head gain over the previous system on that same subset remains informative.

**Evidence Anchors:**
- **Location:** Abstract (`text`)
> record accuracy on business and personal checks. It is deployed
- **Location:** Section X.D, Results (`text`)
> and tested on machine-print business checks. This system is
- **Location:** Section X.D, Results (`text`)
> On 646 business checks that were automatically categorized as machine printed, the performance was 82%
- **Location:** Section X.D, Results (`text`)
> correctly recognized checks, 1% errors, and 17% rejects.
- **Location:** Section X.D, Results (`text`)
> sign are detected as machine printed, or when, if nothing is
- **Location:** Section X.D, Results (`text`)
> candidate is found somewhere else. The improvement is
- **Location:** Section X.D, Results (`text`)
> personal checks was based on earlier implementations that

**Math / Logic Trace:**

The denominator is defined after automatic categorization: 82% = correct / 646 categorized checks. Checks failing categorization are excluded before scoring, and the fallback categorization branch itself requires a candidate to have been found. Because the total number of business checks screened is never reported, the population correct rate (correct / all checks presented) cannot be recovered from the 646-check subset. A search of Section X finds no test size or correct/error/reject rates for personal or handwritten checks to support the abstract's business-and-personal accuracy claim.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The 82% correct figure is computed only on 646 business checks that the system itself automatically categorized as machine-printed. One branch of that categorization rule requires that at least one courtesy-amount candidate be found, so checks the sorter failed to categorize never enter the denominator, and the paper never states how many business checks were screened out. The paper also gives no accuracy numbers at all for personal or handwritten checks, even though the abstract claims record accuracy on business and personal checks. The 82% figure is therefore performance on a pre-filtered subset, not accuracy on the full stream of checks a bank would feed the system; the head-to-head gain over the previous system on that same subset remains informative.
  - **Anchor (Abstract, `text`):**
    > record accuracy on business and personal checks. It is deployed
  - **Anchor (Section X.D, Results, `text`):**
    > and tested on machine-print business checks. This system is
  - **Anchor (Section X.D, Results, `text`):**
    > On 646 business checks that were automatically categorized as machine printed, the performance was 82%
  - **Anchor (Section X.D, Results, `text`):**
    > correctly recognized checks, 1% errors, and 17% rejects.
  - **Anchor (Section X.D, Results, `text`):**
    > sign are detected as machine printed, or when, if nothing is
  - **Anchor (Section X.D, Results, `text`):**
    > candidate is found somewhere else. The improvement is
  - **Anchor (Section X.D, Results, `text`):**
    > personal checks was based on earlier implementations that
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified: the 82% figure is explicitly only for 646 business checks automatically categorized as machine printed, and one categorization branch requires at least one courtesy-amount candidate to have been found. The paper never reports how many business checks were screened to obtain those 646, so a population correct-read rate over all checks presented cannot be recovered. A full search of Section X and the Conclusions also finds no test size or correct/error/reject rates for personal or handwritten checks, despite the Abstract claim of record accuracy on business and personal checks and the Section X statement about representative business-and-personal mixtures. The explicit subset wording does not cure the missing screened-out denominator or the unsupported personal-check claim; the same-subset comparison with the previous system remains informative.
  - **Anchor (Abstract, `text`):**
    > record accuracy on business and personal checks. It is deployed
  - **Anchor (Section X.D, Results, `text`):**
    > and tested on machine-print business checks. This system is
  - **Anchor (Section X.D, Results, `text`):**
    > On 646 business checks that were automatically categorized as machine printed, the performance was 82%
  - **Anchor (Section X.D, Results, `text`):**
    > correctly recognized checks, 1% errors, and 17% rejects.
  - **Anchor (Section X.D, Results, `text`):**
    > sign are detected as machine printed, or when, if nothing is
  - **Anchor (Section X.D, Results, `text`):**
    > candidate is found somewhere else. The improvement is
  - **Anchor (Section X.D, Results, `text`):**
    > personal checks was based on earlier implementations that

### [MEDIUM] Deployed volume is stated per day in one place and per month in another (`tkt_559be848a636`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The abstract says the deployed check reader reads several million checks per day, and Section X.D repeats a per-day figure, but Section I describes the same NCR deployment as reading millions of checks per month. Those cannot both describe the same deployment: a month has about 30 days, so the two statements differ by a factor of roughly 30 or more. One of the figures must be misstated, so the claimed commercial scale is unreliable as written, although this does not change the 646-check accuracy numbers.

**Evidence Anchors:**
- **Location:** Abstract (`text`)
> commercially and reads several million checks per day.
- **Location:** Section I (`text`)
> banking industry. It is reading millions of checks per month
- **Location:** Section X.D, Results (`text`)
> since June 1996, and it has been reading millions of checks
- **Location:** Section X.D, Results (`text`)
> per day since then.

**Math / Logic Trace:**

Both statements describe the same commercially deployed NCR check-reading system. Taking conservative floors (2,000,000 checks for a plural 'millions'/'several million'), a per-day volume of 2,000,000 implies at least 2,000,000 x 30.44 = 60,875,000 checks per month, about 30.4 times the 2,000,000-per-month floor. The embedded script reproduces this arithmetic.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The abstract says the deployed check reader reads several million checks per day, and Section X.D repeats a per-day figure, but Section I describes the same NCR deployment as reading millions of checks per month. Those cannot both describe the same deployment: a month has about 30 days, so the two statements differ by a factor of roughly 30 or more. One of the figures must be misstated, so the claimed commercial scale is unreliable as written, although this does not change the 646-check accuracy numbers.
  - **Anchor (Abstract, `text`):**
    > commercially and reads several million checks per day.
  - **Anchor (Section I, `text`):**
    > banking industry. It is reading millions of checks per month
  - **Anchor (Section X.D, Results, `text`):**
    > since June 1996, and it has been reading millions of checks
  - **Anchor (Section X.D, Results, `text`):**
    > per day since then.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified in the full text: the Abstract says the deployed check reader reads several million checks per day, Section I says the same NCR system reads millions of checks per month, and Section X.D again says millions per day since June 1996. No date, scope change, or footnote in the paper reconciles these present-tense descriptions of the same deployment. Even using a conservative 2,000,000 floor for both plural figures, 2,000,000 per day implies about 60,900,000 per month (365.25/12 x 2,000,000), roughly 30 times the per-month floor. One statement must be misstated; the flaw affects the claimed commercial scale only, not the 646-check accuracy comparison.
  - **Anchor (Abstract, `text`):**
    > commercially and reads several million checks per day.
  - **Anchor (Section I, `text`):**
    > banking industry. It is reading millions of checks per month
  - **Anchor (Section X.D, Results, `text`):**
    > since June 1996, and it has been reading millions of checks
  - **Anchor (Section X.D, Results, `text`):**
    > per day since then.

### [MEDIUM] Gain over the previous system is credited to several upgrades made at once, with no isolation test (`tkt_95eb63151828`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The new system beats the previous system on the same 646 checks (82% vs 68% correct at the same reported 1% error), but the paper itself lists multiple simultaneous causes: a bigger recognizer trained on more data, more efficient use of grammatical constraints in the new graph-transformer architecture, and easier tuning within that framework. No ablation or controlled comparison isolates any one cause, and the paper concedes that global training itself mattered only minorly here because only a small subset of parameters was trained globally. The measured improvement of the whole package is credible; crediting it to the graph-transformer/global-training approach specifically is not identified by the reported evidence.

**Evidence Anchors:**
- **Location:** Section X.D, Results (`text`)
> attributed to three main causes. First the NN recognizer
- **Location:** Section X.D, Results (`text`)
> was bigger and trained on more data. Second, because of
- **Location:** Section X.D, Results (`text`)
> the GTN architecture, the new system could take advantage
- **Location:** Section X.D, Results (`text`)
> latter. The importance of global training was only minor
- **Location:** Section X.D, Results (`text`)
> in this task because the global training only concerned a
- **Location:** Section X.D, Results (`text`)
> small subset of the parameters.

**Math / Logic Trace:**

The comparison changes at least three factors at once (recognizer size/training data, grammar handling, framework/tuning flexibility) between the previous system and the new system, with no factorial or ablation results reported. With all factors moving together, the 82%-vs-68% gap cannot be decomposed into individual contributions. The paper's own statement that global training was only minor in this task further limits how much of the gain can be attributed to global training.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The new system beats the previous system on the same 646 checks (82% vs 68% correct at the same reported 1% error), but the paper itself lists multiple simultaneous causes: a bigger recognizer trained on more data, more efficient use of grammatical constraints in the new graph-transformer architecture, and easier tuning within that framework. No ablation or controlled comparison isolates any one cause, and the paper concedes that global training itself mattered only minorly here because only a small subset of parameters was trained globally. The measured improvement of the whole package is credible; crediting it to the graph-transformer/global-training approach specifically is not identified by the reported evidence.
  - **Anchor (Section X.D, Results, `text`):**
    > attributed to three main causes. First the NN recognizer
  - **Anchor (Section X.D, Results, `text`):**
    > was bigger and trained on more data. Second, because of
  - **Anchor (Section X.D, Results, `text`):**
    > the GTN architecture, the new system could take advantage
  - **Anchor (Section X.D, Results, `text`):**
    > latter. The importance of global training was only minor
  - **Anchor (Section X.D, Results, `text`):**
    > in this task because the global training only concerned a
  - **Anchor (Section X.D, Results, `text`):**
    > small subset of the parameters.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified: the paper attributes the 82% versus 68% improvement to three simultaneous causes (a bigger recognizer trained on more data, more efficient use of grammatical constraints through the GTN architecture, and easier tuning in that framework), and adds that global training itself was only minor here because only a small subset of parameters was trained globally. No ablation, factorial, or other controlled comparison in Section X isolates these factors, and the global-training experiments in the handwriting section concern a different task. Listing several causes and conceding global training was minor does not identify how much of this check-reader gain came from the GTN or global-training approach specifically. The whole-package improvement on the same test set remains credible, as the ticket states.
  - **Anchor (Section X.D, Results, `text`):**
    > attributed to three main causes. First the NN recognizer
  - **Anchor (Section X.D, Results, `text`):**
    > was bigger and trained on more data. Second, because of
  - **Anchor (Section X.D, Results, `text`):**
    > the GTN architecture, the new system could take advantage
  - **Anchor (Section X.D, Results, `text`):**
    > latter. The importance of global training was only minor
  - **Anchor (Section X.D, Results, `text`):**
    > in this task because the global training only concerned a
  - **Anchor (Section X.D, Results, `text`):**
    > small subset of the parameters.

### [LOW] Rounded 1% error cannot show the bank's under-1% error requirement was met (`tkt_1bdf37aa49fb`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section X sets the bank's economic-viability bar as reading checks with less than 1% error, then describes that bar with a worked example of 50% correct / 49% reject / 1% error. On a test of only 646 checks, a reported integer '1% error' could correspond to anywhere from 4 to 9 actual errors, i.e. 0.62% to 1.39%, straddling the under-1% requirement. Because the exact error count is never given, compliance with the stated threshold cannot be verified from the printed numbers. This affects the threshold claim only; the correct-rate comparison is far above rounding granularity.

**Evidence Anchors:**
- **Location:** Section X, introduction (`text`)
> is when 50% of the checks are read with less than 1%
- **Location:** Section X, introduction (`text`)
> performance of the system as 50% correct/49% reject/1%
- **Location:** Section X.D, Results (`text`)
> On 646 business checks that were automatically categorized as machine printed, the performance was 82%
- **Location:** Section X.D, Results (`text`)
> correctly recognized checks, 1% errors, and 17% rejects.

**Math / Logic Trace:**

With n=646, integer counts k satisfying 0.5% <= 100k/646 < 1.5% are k=4..9, giving error rates 0.62%-1.39%. Counts 4-6 are below 1% and counts 7-9 are at or above 1%, all of which round to the reported '1%'. The embedded script enumerates these counts directly from the hardcoded n=646 and the reported 1%.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section X sets the bank's economic-viability bar as reading checks with less than 1% error, then describes that bar with a worked example of 50% correct / 49% reject / 1% error. On a test of only 646 checks, a reported integer '1% error' could correspond to anywhere from 4 to 9 actual errors, i.e. 0.62% to 1.39%, straddling the under-1% requirement. Because the exact error count is never given, compliance with the stated threshold cannot be verified from the printed numbers. This affects the threshold claim only; the correct-rate comparison is far above rounding granularity.
  - **Anchor (Section X, introduction, `text`):**
    > is when 50% of the checks are read with less than 1%
  - **Anchor (Section X, introduction, `text`):**
    > performance of the system as 50% correct/49% reject/1%
  - **Anchor (Section X.D, Results, `text`):**
    > On 646 business checks that were automatically categorized as machine printed, the performance was 82%
  - **Anchor (Section X.D, Results, `text`):**
    > correctly recognized checks, 1% errors, and 17% rejects.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified arithmetically from the printed numbers: Section X sets viability at 50% read with less than 1% error, while the 646-check result is reported only as integer percentages (82% correct, 1% error, 17% rejects) with no exact error count anywhere in the text. With n=646, integer error counts from 4 through 9 all round to 1% (0.62% to 1.39%); counts 4-6 are below 1% and counts 7-9 are at or above 1%. The printed 1% therefore cannot by itself verify compliance with the under-1% bar. This is a minor threshold-verification flaw only and does not undermine the much larger correct-rate comparison.
  - **Anchor (Section X, introduction, `text`):**
    > is when 50% of the checks are read with less than 1%
  - **Anchor (Section X, introduction, `text`):**
    > performance of the system as 50% correct/49% reject/1%
  - **Anchor (Section X.D, Results, `text`):**
    > On 646 business checks that were automatically categorized as machine printed, the performance was 82%
  - **Anchor (Section X.D, Results, `text`):**
    > correctly recognized checks, 1% errors, and 17% rejects.

### [LOW] The reported 4.6% word-error rate cannot be obtained from the stated 881-word test (`tkt_44f5a69a4dea`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `grim_failure`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section IX.D says the lower-case word tests used 881 words, then reports a word error rate of 4.6% twice: after word normalisation in the HOS system, and again as the starting point for global training with the 25,461-word dictionary. With 881 words, 40 wrong words give 4.54% (which rounds to 4.5%) and 41 give 4.65% (which rounds to 4.7%); no whole number of wrong words rounds to 4.6%. At least one of the printed test size, percentage, or rounding is therefore misstated. The discrepancy is about one word in 881, so it does not overturn the reported fall to 3.2% after global training, but the exact baseline rate, and any relative drop computed from it, cannot be reproduced as printed.

**Evidence Anchors:**
- **Location:** Section IX.D, Experimental Results (`text`)
> tests were performed on a database of 881 words. First we
- **Location:** Section IX.D, Experimental Results (`text`)
> 4.6% and 2.0% for word and character errors respectively,
- **Location:** Section IX.D, Experimental Results (`text`)
> With a 25 461-word dictionary, errors dropped from 4.6%

**Math / Logic Trace:**

Word error rate = 100 x (wrong words) / 881. Rounded to one decimal place, 4.6% requires 4.55 <= 100k/881 < 4.65, i.e. 40.10 <= k < 40.98, which contains no integer k. The nearest counts are k=40 (4.5403%, rounds to 4.5%) and k=41 (4.6538%, rounds to 4.7%). The embedded script enumerates every k from 0 to 881 and finds no count that rounds to the reported 4.6%.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section IX.D says the lower-case word tests used 881 words, then reports a word error rate of 4.6% twice: after word normalisation in the HOS system, and again as the starting point for global training with the 25,461-word dictionary. With 881 words, 40 wrong words give 4.54% (which rounds to 4.5%) and 41 give 4.65% (which rounds to 4.7%); no whole number of wrong words rounds to 4.6%. At least one of the printed test size, percentage, or rounding is therefore misstated. The discrepancy is about one word in 881, so it does not overturn the reported fall to 3.2% after global training, but the exact baseline rate, and any relative drop computed from it, cannot be reproduced as printed.
  - **Anchor (Section IX.D, Experimental Results, `text`):**
    > tests were performed on a database of 881 words. First we
  - **Anchor (Section IX.D, Experimental Results, `text`):**
    > 4.6% and 2.0% for word and character errors respectively,
  - **Anchor (Section IX.D, Experimental Results, `text`):**
    > With a 25 461-word dictionary, errors dropped from 4.6%
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in Section IX.D. The 881-word database is introduced for both the second and third word-recognition experiments, and the 4.6% word-error rate is reported in both. With a 25,461-word dictionary the search returns one dictionary word per test word, so the wrong-word count is an integer. No whole count out of 881 rounds to 4.6%: 40/881 = 4.5403% rounds to 4.5% and 41/881 = 4.6538% rounds to 4.7%. I checked the surrounding text, footnotes and appendices for a defense and found no exclusion, rejection, per-writer averaging, or different test size for these results. A truncation rescue also fails as a consistent convention: every other one-decimal word rate on 881 (7.3%, 22.5%, 3.2%, 1.6%) has an integer count under ordinary rounding, while 1.6% has no integer count under truncation (14 gives 1.589% and 15 gives 1.703%). The inconsistency is about one word in 881 and does not overturn the fall to 3.2%, so the minor impact tier and the ticket's scoped wording are correct.
  - **Anchor (Section IX.D, Experimental Results, `text`):**
    > tests were performed on a database of 881 words. First we
  - **Anchor (Section IX.D, Experimental Results, `text`):**
    > the search was constrained within a 25 461-word dictionary.
  - **Anchor (Section IX.D, Experimental Results, `text`):**
    > 4.6% and 2.0% for word and character errors respectively,
  - **Anchor (Section IX.D, Experimental Results, `text`):**
    > With a 25 461-word dictionary, errors dropped from 4.6%

### [LOW] A sentence in Section VI.D reverses how the combined training penalty changes when paths are added (`tkt_f56e8773f9cd`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section VI.D correctly states that the constrained graph, which contains only the correct-label paths, has a forward penalty at least as large as the complete graph, which contains all paths. Its justification for the training difference then says the opposite: that a graph's forward penalty is always larger than that of its subgraph. Under the paper's own definition, the combined penalty is minus the logarithm of the sum of the exponentiated path scores, so adding paths can only increase that sum and lower the combined penalty. For two paths costing 1.0 each, one path alone gives a combined penalty of 1.0 while both together give 0.307. The correct ordering is stated just above, and the ideal case described next (the difference is zero when incorrect paths have infinite penalty) is unaffected, so this is a localized reversal in the explanation rather than an error in the reported handwriting experiments.

**Evidence Anchors:**
- **Location:** Section VI.C, Forward Scoring and Forward Training (`text`)
> the negative exponentials of the penalties of the individual
- **Location:** Section VI.D, Discriminative Forward Training (`text`)
> Note that the forward penalty of the constrained graph
- **Location:** Section VI.D, Discriminative Forward Training (`text`)
> is always larger or equal to the forward penalty of the
- **Location:** Section VI.D, Discriminative Forward Training (`text`)
> forward penalty of a graph is always larger than the forward
- **Location:** Section VI.D, Discriminative Forward Training (`text`)
> penalty of a subgraph of this graph. In the ideal case, the

**Math / Logic Trace:**

Forward penalty F(S) = -ln(sum over paths i in S of exp(-p_i)). If S is a subset of T then the sum over T is at least the sum over S, so F(T) <= F(S): a larger graph cannot have a larger forward penalty than its subgraph. Example with path penalties [1.0, 1.0]: F(one path) = 1.0 and F(both paths) = -ln(2 x exp(-1)) = 0.306853. The paper states the constrained (subgraph) penalty is always larger or equal to the unconstrained penalty, which is correct, and then justifies the training difference with the reverse claim that a graph's penalty is always larger than its subgraph's. The embedded script reproduces the numeric example.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section VI.D correctly states that the constrained graph, which contains only the correct-label paths, has a forward penalty at least as large as the complete graph, which contains all paths. Its justification for the training difference then says the opposite: that a graph's forward penalty is always larger than that of its subgraph. Under the paper's own definition, the combined penalty is minus the logarithm of the sum of the exponentiated path scores, so adding paths can only increase that sum and lower the combined penalty. For two paths costing 1.0 each, one path alone gives a combined penalty of 1.0 while both together give 0.307. The correct ordering is stated just above, and the ideal case described next (the difference is zero when incorrect paths have infinite penalty) is unaffected, so this is a localized reversal in the explanation rather than an error in the reported handwriting experiments.
  - **Anchor (Section VI.C, Forward Scoring and Forward Training, `text`):**
    > the negative exponentials of the penalties of the individual
  - **Anchor (Section VI.D, Discriminative Forward Training, `text`):**
    > Note that the forward penalty of the constrained graph
  - **Anchor (Section VI.D, Discriminative Forward Training, `text`):**
    > is always larger or equal to the forward penalty of the
  - **Anchor (Section VI.D, Discriminative Forward Training, `text`):**
    > forward penalty of a graph is always larger than the forward
  - **Anchor (Section VI.D, Discriminative Forward Training, `text`):**
    > penalty of a subgraph of this graph. In the ideal case, the
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in Sections VI.C-VI.D. Section VI.C defines the combined penalty as the negative logarithm of the sum of the negative exponentials of the individual path penalties, and states that this overall penalty will be smaller than all the individual path penalties. Adding paths therefore increases the sum inside the logarithm and cannot increase the combined penalty; for two paths costing 1.0 each, one path alone gives 1.0 while both together give -ln(2*exp(-1)) = 0.3069. Section VI.D first states the correct ordering (constrained graph at least the unconstrained graph) and then justifies the positive difference with the reverse claim that a graph's forward penalty is always larger than its subgraph's. No later remark in Section VI.E or elsewhere corrects that sentence. The correct ordering and the ideal-case conclusion (zero difference when incorrect paths have infinite penalty) are unaffected, so this is a localized reversal in the explanation, correctly rated minor.
  - **Anchor (Section VI.C, Forward Scoring and Forward Training, `text`):**
    > the negative exponentials of the penalties of the individual
  - **Anchor (Section VI.C, Forward Scoring and Forward Training, `text`):**
    > The overall penalty will be smaller than all the
  - **Anchor (Section VI.D, Discriminative Forward Training, `text`):**
    > Note that the forward penalty of the constrained graph
  - **Anchor (Section VI.D, Discriminative Forward Training, `text`):**
    > is always larger or equal to the forward penalty of the
  - **Anchor (Section VI.D, Discriminative Forward Training, `text`):**
    > forward penalty of a graph is always larger than the forward
  - **Anchor (Section VI.D, Discriminative Forward Training, `text`):**
    > penalty of a subgraph of this graph. In the ideal case, the


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 1)

Preserved for precision auditing, false-positive analysis, and prompt tuning.

<details>
<summary>Expand 1 withdrawn ticket(s)</summary>

### [MEDIUM] Paper does not state that the 646 test checks were separate from its training checks (`tkt_29ad11f922ba`)

- **Verdict:** `WITHDRAWN`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Before reporting results, Section X.D says the recognizer was further trained on characters automatically segmented from check images and manually labeled, and that a small subset of parameters was then trained globally on whole check images. It then reports performance on 646 checks without stating how many checks were used for that training or that the 646 were disjoint from them. This does not prove any overlap occurred, but without a separation statement the reader cannot verify that 82% is performance on unseen checks rather than partly on training material. The paper is careful to describe writer-independent training/test splits elsewhere, so the omission here is conspicuous.

**Evidence Anchors:**
- **Location:** Section X.D, Results (`text`)
> was then further trained on character images that had been
- **Location:** Section X.D, Results (`text`)
> automatically segmented from check images and manually
- **Location:** Section X.D, Results (`text`)
> and a small subset of the parameters were trained globally
- **Location:** Section X.D, Results (`text`)
> (at the field level) on whole check images.
- **Location:** Section X.B, Gradient-Based Learning (`text`)
> globally from whole check images labeled with the correct
- **Location:** Section X.D, Results (`text`)
> On 646 business checks that were automatically categorized as machine printed, the performance was 82%

**Math / Logic Trace:**

Training inputs in Section X.D are drawn from check images (segmented, manually labeled characters) and whole check images (global field-level training). The reported evaluation is 646 categorized business checks. No count of training checks and no disjointness statement linking the two sets appears in Section X, so test independence — the assumption that makes the 82% an out-of-sample estimate — is unverifiable from the text.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Before reporting results, Section X.D says the recognizer was further trained on characters automatically segmented from check images and manually labeled, and that a small subset of parameters was then trained globally on whole check images. It then reports performance on 646 checks without stating how many checks were used for that training or that the 646 were disjoint from them. This does not prove any overlap occurred, but without a separation statement the reader cannot verify that 82% is performance on unseen checks rather than partly on training material. The paper is careful to describe writer-independent training/test splits elsewhere, so the omission here is conspicuous.
  - **Anchor (Section X.D, Results, `text`):**
    > was then further trained on character images that had been
  - **Anchor (Section X.D, Results, `text`):**
    > automatically segmented from check images and manually
  - **Anchor (Section X.D, Results, `text`):**
    > and a small subset of the parameters were trained globally
  - **Anchor (Section X.D, Results, `text`):**
    > (at the field level) on whole check images.
  - **Anchor (Section X.B, Gradient-Based Learning, `text`):**
    > globally from whole check images labeled with the correct
  - **Anchor (Section X.D, Results, `text`):**
    > On 646 business checks that were automatically categorized as machine printed, the performance was 82%
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** The ticket overstates a Section X-local absence as an absence in the paper as a whole. Section I.A defines the relevant measure as accuracy on a set of samples disjoint from the training set, called the test set. Section X.D then explicitly describes the 646-check comparison as performance on the same test set. In the paper's own defined terminology, that is a statement that the evaluation set is the held-out test set, disjoint from training. The reviewer appears to have searched Section X only and missed this paper-wide definition and terminology. The paper still does not list how many check images were used at each training stage, but that narrower reporting detail does not sustain the ticket as framed: that there is no separation statement and readers cannot tell whether the 646 checks were held out.
  - **Anchor (Section I.A, Learning from Data, `text`):**
    > on a set of samples disjoint from the training set, which is
  - **Anchor (Section I.A, Learning from Data, `text`):**
    > called the test set.
  - **Anchor (Section X.D, Results, `text`):**
    > system on the same test set: 68% correct, 1% errors, and
  - **Anchor (Section X.D, Results, `text`):**
    > On 646 business checks that were automatically categorized as machine printed, the performance was 82%
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `WITHDRAWN`
  - **Rationale:** WITHDRAWN because the Meta-Reviewer's cited EvidenceAnchors genuinely invalidate the ticket as framed. Section I.A defines the test set as a set of samples disjoint from the training set ('on a set of samples disjoint from the training set, which is' / 'called the test set.'), and Section X.D reports the 82% result 'On 646 business checks that were automatically categorized as machine printed, the performance was 82%' and then compares it to the previous 'system on the same test set: 68% correct, 1% errors, and'. In the paper's own defined terminology, that labels the 646-check evaluation set as the (disjoint) test set, so a separation statement is present paper-wide even though Section X does not repeat the word 'disjoint' locally. My R1 claim searched Section X only and missed this definition plus terminology chain. The narrower residual point that Section X does not list how many check images were used at each training stage (initial character training, further training on segmented check characters, and global field-level training) does not sustain the ticket as framed ('does not state that the 646 test checks were separate' / 'readers cannot tell whether held out'), so I withdraw rather than defend on that narrower basis.
  - **Anchor (Section I.A, Learning from Data, `text`):**
    > on a set of samples disjoint from the training set, which is
  - **Anchor (Section I.A, Learning from Data, `text`):**
    > called the test set.
  - **Anchor (Section X.D, Results, `text`):**
    > On 646 business checks that were automatically categorized as machine printed, the performance was 82%
  - **Anchor (Section X.D, Results, `text`):**
    > system on the same test set: 68% correct, 1% errors, and

</details>
