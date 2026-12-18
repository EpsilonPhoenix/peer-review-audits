# Audit Report: Evaluation of performance measures in predictive artificial intelligence models to support medical decisions: overview and guidance

## Executive Summary

- **Paper ID:** `10_1016_j_landig_2025_100916_85ed305780`
- **Status:** `completed`
- **Authors:** Ben VAN CALSTER, Gary S. Collins, Andrew Julian Vickers, Laure Wynants, Kathleen F. Kerr, Lasai Barreñada, Gael P. Varoquaux, Karandeep Singh, Karel G.M. Moons, Tina Hernandez‐Boussard, Dirk Timmerman, David J. McLernon, Maarten van Smeden, Ewout Willem Steyerberg
- **Year:** 2025
- **Venue:** The Lancet Digital Health
- **Discipline:** Health Sciences
- **DOI:** `10.1016/j.landig.2025.100916`
- **arXiv ID:** `2412.10288`
- **Paper Type:** `methodological`
- **Identification Strategy:** No causal identification strategy; methodological overview and guidance illustrated by an external-validation case study of ADNEX on TransIOTA data (894 women), with percentile-bootstrap 95% confidence intervals from 1000 samples and logistic recalibration
- **Generated At:** 2026-12-18 01:30:17 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 5 total (5 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 4 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 4 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract/Summary, page 1; Table 1, page 5] (Tables: Table 1): Of 32 performance measures for binary-outcome predictive AI models across five domains, 17 showed both key characteristics (properness and a clear statistical or decision-analytical focus), 14 showed one, and F1 showed neither.
  > 17 measures showed both characteristics, 14 showed one, and one (F1 score) showed neither.
- **`C2`** [Abstract/Summary, page 1; Classification measures section; Table 1 footnotes, page 5] (Tables: Table 1): All classification measures at a given clinically relevant decision threshold are improper, with semi-proper exceptions only when the threshold is 0.5 or equals the true prevalence, which are rarely the clinically relevant thresholds.
  > measures are improper (Appendix pp 3–6). Some classification measures (balanced accuracy, Youden, and F1) are
- **`C3`** [Discrimination section; Figure 1; Table 1, page 5] (Tables: Table 1): In the ADNEX case study, discrimination was high and unchanged by rank-preserving logistic recalibration: AUROC 0.911, AUPRC 0.895, and pAUROC (sensitivity >=0.8) 0.141, identically before and after recalibration.
  > ADNEX model had an AUROC of 0⋅91 (95% CI 0⋅89–0⋅93)
- **`C4`** [Calibration and Overall performance sections; Table 1, page 5; Results after recalibration section] (Tables: Table 1): ADNEX was miscalibrated on average in the external-validation case study (observed:expected ratio 1.228, calibration intercept 0.810, slope 0.934), consistent with underestimation at 49% malignancy prevalence; logistic recalibration moved O:E to 1.000, intercept to 0.000 and slope to 1.000 and improved strictly proper overall measures, while most improper classification summary measures worsened.
  > of 1⋅23 (95% CI 1⋅17–1⋅29), indicating that 23% more
- **`C5`** [Abstract/Summary, page 1; Discussion and Conclusion; Table 2, page 10] (Tables: Table 1, Table 2): The recommended core set to report when validating a predictive AI model for medical practice is AUROC, a (smoothed) calibration plot, a clinical-utility measure such as net benefit with decision-curve analysis, and a plot of risk/probability distributions by outcome category; authors warn against 13 improper measures and advise against F1, AUPRC and pAUROC in favour of dedicated clinical-utility measures.
  > essential to report: area under the receiver operating characteristic curve, calibration plot, a clinical utility measure

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_f4591a3b6f36` | `sample_drift` | `HIGH` | sec:117_although_competing_models_can_be_evaluated | max_N=5909 | min_analysis_N=200 (-5709, -96.6%) | Unexplained sample size drop from 5909 (sec:methods_2) to 200 (sec:117_although_competing_models_can_be_evaluated): drop of 5709 observations (96.6%) with no nearby exclusion/attrition explanation. (`5909 individuals (sec:methods_2) -> 200 individuals (sec:117_although_competing_models_can_be_evaluated)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 4)

### [HIGH] Recalibrated performance is evaluated on the same dataset used to fit recalibration, with bootstrap intervals that do not refit it (`tkt_8a44dd472ef6`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Methods describe fitting logistic recalibration on the TransIOTA dataset and the Results then evaluate the recalibrated probabilities in that same validation dataset, with no split-sample or cross-validation described and no statement that recalibration is refitted inside the bootstrap samples. A logistic recalibration fitted by maximum likelihood on the same outcomes necessarily yields an observed-to-expected ratio of exactly 1.000, a calibration intercept of 0.000 and a calibration slope of 1.000, which are precisely the after-recalibration values in Table 1. It also necessarily improves loglikelihood because the original probabilities are nested inside the recalibration model. The bootstrap intervals for the after-recalibration column therefore treat the fitted recalibration as fixed and omit recalibration-fitting uncertainty; a visible symptom is that the ECE after recalibration is reported as 0.017 while its interval is 0.019 to 0.050, excluding the estimate. The after-recalibration improvements are thus in-sample illustrations, not validated performance on new patients.

**Evidence Anchors:**
- **Location:** Methods section, logistic recalibration description (`text`, file `parsed/paper.md`)
> we fitted a logistic regression model of the outcome on the
- **Location:** Methods section, logistic recalibration description (`text`, file `parsed/paper.md`)
> logit of the estimated event probability
- **Location:** Methods section, confidence interval description (`text`, file `parsed/paper.md`)
> bootstrap method on 1000 bootstrap samples.
- **Location:** Results after recalibration section (`text`, file `parsed/paper.md`)
> calibration plot is closer to the diagonal after recalibration in
- **Location:** Results after recalibration section (`text`, file `parsed/paper.md`)
> the validation dataset. Table 1 provides all performance
- **Location:** Table 1, ECE row, after recalibration (`table`, file `parsed/tables/table_1.json`)
> 0⋅017 (0⋅019 to 0⋅050)
- **Location:** Table 1, O:E ratio row, after recalibration (`table`, file `parsed/tables/table_1.json`)
> 1⋅000 (0⋅955 to 1⋅046)
- **Location:** Table 1, Calibration intercept row, after recalibration (`table`, file `parsed/tables/table_1.json`)
> 0⋅000 (−0⋅180 to 0⋅184)
- **Location:** Table 1, Calibration slope row, after recalibration (`table`, file `parsed/tables/table_1.json`)
> 1⋅000 (0⋅892 to 1⋅126)

**Math / Logic Trace:**

Write the recalibrated logit as a + b*logit(p_old), fitted by maximum likelihood to the same (outcome, p_old) pairs later used for evaluation. The score equations are sum(y - p_new) = 0 and sum((y - p_new)*logit(p_old)) = 0. The first equation gives sum(p_new) = sum(y), hence O:E = sum(y)/sum(p_new) = 1 exactly. The offset calibration-intercept model logit = alpha + logit(p_new) has score sum(y - sigmoid(alpha + logit(p_new))) = 0 at alpha = 0 by the first equation, hence intercept 0. The calibration-slope model alpha + beta*logit(p_new) spans the same affine family in logit(p_old) as the recalibration model itself, whose optimum is p_new, hence alpha = 0 and beta = 1. The original probabilities correspond to the nested special case a = 0, b = 1, so the maximized loglikelihood after recalibration can only improve. Table 1's exact after-recalibration values (O:E 1.000, intercept 0.000, slope 1.000) are therefore algebraic consequences of same-data fitting, not empirical validation. Holding the fitted recalibrated probabilities fixed while bootstrapping, as described, omits the variability of (a, b) and of the in-sample optimism; for the grouped ECE (a mean of absolute group errors, which is positively biased under resampling when the probabilities were tailored to the original sample) the bootstrap distribution shifts upward, producing the printed interval 0.019 to 0.050 that excludes the point estimate 0.017.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Methods describe fitting logistic recalibration on the TransIOTA dataset and the Results then evaluate the recalibrated probabilities in that same validation dataset, with no split-sample or cross-validation described and no statement that recalibration is refitted inside the bootstrap samples. A logistic recalibration fitted by maximum likelihood on the same outcomes necessarily yields an observed-to-expected ratio of exactly 1.000, a calibration intercept of 0.000 and a calibration slope of 1.000, which are precisely the after-recalibration values in Table 1. It also necessarily improves loglikelihood because the original probabilities are nested inside the recalibration model. The bootstrap intervals for the after-recalibration column therefore treat the fitted recalibration as fixed and omit recalibration-fitting uncertainty; a visible symptom is that the ECE after recalibration is reported as 0.017 while its interval is 0.019 to 0.050, excluding the estimate. The after-recalibration improvements are thus in-sample illustrations, not validated performance on new patients.
  - **Anchor (Methods section, logistic recalibration description, `text`, `parsed/paper.md`):**
    > we fitted a logistic regression model of the outcome on the
  - **Anchor (Methods section, logistic recalibration description, `text`, `parsed/paper.md`):**
    > logit of the estimated event probability
  - **Anchor (Methods section, confidence interval description, `text`, `parsed/paper.md`):**
    > bootstrap method on 1000 bootstrap samples.
  - **Anchor (Results after recalibration section, `text`, `parsed/paper.md`):**
    > calibration plot is closer to the diagonal after recalibration in
  - **Anchor (Results after recalibration section, `text`, `parsed/paper.md`):**
    > the validation dataset. Table 1 provides all performance
  - **Anchor (Table 1, ECE row, after recalibration, `table`, `parsed/tables/table_1.json`):**
    > 0⋅017 (0⋅019 to 0⋅050)
  - **Anchor (Table 1, O:E ratio row, after recalibration, `table`, `parsed/tables/table_1.json`):**
    > 1⋅000 (0⋅955 to 1⋅046)
  - **Anchor (Table 1, Calibration intercept row, after recalibration, `table`, `parsed/tables/table_1.json`):**
    > 0⋅000 (−0⋅180 to 0⋅184)
  - **Anchor (Table 1, Calibration slope row, after recalibration, `table`, `parsed/tables/table_1.json`):**
    > 1⋅000 (0⋅892 to 1⋅126)
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. The Methods state logistic recalibration was fitted by regressing the outcome on the logit of the estimated probability in the TransIOTA validation dataset, and Table 1 / the Results after recalibration section then evaluate those recalibrated probabilities in the same validation dataset, with no split-sample, cross-validation, or in-sample caveat described. For a two-parameter logistic recalibration fitted by maximum likelihood, the score equations force sum(y)=sum(p_new), so O:E is exactly 1.000, the offset calibration intercept is exactly 0.000 and the calibration slope is exactly 1.000 - precisely the after-recalibration values in Table 1; likewise the nested original model (a=0,b=1) guarantees loglikelihood cannot worsen. The authors' replication code confirms the bootstrap also never refits recalibration: a single recalibrated probability column is created once from the full data (R: pmalwou from lrm(Outcome1 ~ qlogis(pmalwo)); Python: LogisticRegression fitted once), and each bootstrap resample reuses that fixed column, so the after-recalibration intervals omit recalibration-fitting uncertainty. The ECE after recalibration (0.017 with interval 0.019 to 0.050, excluding its own point estimate) is a visible symptom. The stated didactic purpose explains why illustrative measures are shown, but it does not cure the presentation of tautologically perfect calibration values and non-refitted bootstrap intervals as Table 1 results, nor the unqualified statement that all strictly proper measures improved. Genuine flaw; the two-parameter optimism is small in magnitude, but the exact perfect values and the interval construction are as described.
  - **Anchor (Methods section, logistic recalibration description, `text`, `parsed/paper.md`):**
    > we fitted a logistic regression model of the outcome on the
  - **Anchor (Methods section, logistic recalibration description, `text`, `parsed/paper.md`):**
    > logit of the estimated event probability
  - **Anchor (Methods section, confidence interval description, `text`, `parsed/paper.md`):**
    > bootstrap method on 1000 bootstrap samples.
  - **Anchor (Results after recalibration section, `text`, `parsed/paper.md`):**
    > calibration plot is closer to the diagonal after recalibration in
  - **Anchor (Results after recalibration section, `text`, `parsed/paper.md`):**
    > the validation dataset. Table 1 provides all performance
  - **Anchor (Table 1, ECE row, after recalibration, `table`, `parsed/tables/table_1.json`):**
    > 0⋅017 (0⋅019 to 0⋅050)
  - **Anchor (Table 1, O:E ratio row, after recalibration, `table`, `parsed/tables/table_1.json`):**
    > 1⋅000 (0⋅955 to 1⋅046)
  - **Anchor (Table 1, Calibration intercept row, after recalibration, `table`, `parsed/tables/table_1.json`):**
    > 0⋅000 (−0⋅180 to 0⋅184)
  - **Anchor (Table 1, Calibration slope row, after recalibration, `table`, `parsed/tables/table_1.json`):**
    > 1⋅000 (0⋅892 to 1⋅126)
  - **Anchor (Methods section, case-study purpose, `text`, `parsed/paper.md`):**
    > For didactic purposes, we use this dataset to calculate all

### [HIGH] Expected cost mixes normalised and unnormalised scales, and Figure 4C default-strategy lines are on the wrong scale (`tkt_993cabbee3ae`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The text describes normalised misclassification costs summing to 1 (false-negative cost 0.9, false-positive cost 0.1) and states that for a normalised false-negative cost of 0.9 the expected cost was minimised to 0.35 at a threshold of 0.06. With normalised weights this cannot be a minimum: at the paper's own threshold of 0.1 the confusion counts (20 false negatives and 164 false positives among 894 women) already give a normalised expected cost of (0.9*20 + 0.1*164)/894 = 0.038, and a minimum over thresholds must be no larger. The Table 1 value 0.355 is on the unnormalised 9-to-1 cost scale, ten times the normalised scale used for the model curve in Figure 4C (about 0.035 at the same cost). Figure 4C's reference lines for treating everyone and treating no one are likewise scaled up relative to the model curve on the same axes: at a normalised false-negative cost of 0.9 the correct normalised costs are about 0.051 for treat-all and 0.437 for treat-none, whereas the plotted treat-none line reaches the top of the axis (0.5) already near a cost of 0.47, where the correct value is only about 0.23. The ordering against the default strategies remains favourable to the model, but the cost scale and the margins shown are distorted.

**Evidence Anchors:**
- **Location:** Clinical utility section, normalising misclassification costs (`text`, file `parsed/paper.md`)
> to sum to 1, we can plot expected cost for a range of reasonable
- **Location:** Clinical utility section, ADNEX case-study expected-cost result (`text`, file `parsed/paper.md`)
> of a false negative of 0⋅9, expected cost was minimised to
- **Location:** Clinical utility section, ADNEX case-study expected-cost result (`text`, file `parsed/paper.md`)
> 0⋅35 at t=0⋅06.
- **Location:** Table 1, Expected cost row (`table`, file `parsed/tables/table_1.json`)
> 0⋅355 (0⋅274 to 0⋅376)**
- **Location:** Classification measures section, confusion counts at t=0.1 (`text`, file `parsed/paper.md`)
> 414 had a malignant tumour (true positive) and
- **Location:** Classification measures section, confusion counts at t=0.1 (`text`, file `parsed/paper.md`)
> 164 had a benign tumour (false positive). The remaining
- **Location:** Classification measures section, confusion counts at t=0.1 (`text`, file `parsed/paper.md`)
> benign tumour (true negative) and 20 had a malignant
- **Location:** Figure 4 caption (`text`, file `parsed/paper.md`)
> expected cost for the ADNEX model

**Math / Logic Trace:**

With costs normalised to sum to 1, normalised expected cost at threshold t is EC(t) = (0.9*FN(t) + 0.1*FP(t))/N. The paper reports FN = 20 and FP = 164 at t = 0.1 with N = 894 (434 malignant, 460 benign), giving EC(0.1) = 34.4/894 = 0.03848. Expected cost is defined as the minimum over thresholds, so the minimised normalised value must satisfy min_t EC(t) <= 0.03848 < 0.35, contradicting the text statement that the minimised value at normalised false-negative cost 0.9 is 0.35. On the unnormalised 9-to-1 scale the same counts give (9*20 + 164)/894 = 0.3848 at t = 0.1, consistent with a minimised unnormalised value near the Table 1 entry 0.355; the normalised minimised value is that divided by (9+1) = 10, i.e. about 0.0355, matching the Figure 4C model curve but not the text/Table scale. For the default strategies at normalised false-negative cost 0.9: treat-all has FN = 0, FP = 460, so EC = 0.1*460/894 = 0.0515; treat-none has FN = 434, FP = 0, so EC = 0.9*434/894 = 0.4369. In Figure 4C the treat-none line instead reaches the axis maximum 0.5 near a normalised cost of 0.47 (correct value 0.47*434/894 = 0.228) and the treat-all line near cost 0.9 sits near 0.09 rather than 0.0515, i.e. both reference lines are inflated by roughly a factor of two relative to the normalised model curve drawn on the same axes.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The text describes normalised misclassification costs summing to 1 (false-negative cost 0.9, false-positive cost 0.1) and states that for a normalised false-negative cost of 0.9 the expected cost was minimised to 0.35 at a threshold of 0.06. With normalised weights this cannot be a minimum: at the paper's own threshold of 0.1 the confusion counts (20 false negatives and 164 false positives among 894 women) already give a normalised expected cost of (0.9*20 + 0.1*164)/894 = 0.038, and a minimum over thresholds must be no larger. The Table 1 value 0.355 is on the unnormalised 9-to-1 cost scale, ten times the normalised scale used for the model curve in Figure 4C (about 0.035 at the same cost). Figure 4C's reference lines for treating everyone and treating no one are likewise scaled up relative to the model curve on the same axes: at a normalised false-negative cost of 0.9 the correct normalised costs are about 0.051 for treat-all and 0.437 for treat-none, whereas the plotted treat-none line reaches the top of the axis (0.5) already near a cost of 0.47, where the correct value is only about 0.23. The ordering against the default strategies remains favourable to the model, but the cost scale and the margins shown are distorted.
  - **Anchor (Clinical utility section, normalising misclassification costs, `text`, `parsed/paper.md`):**
    > to sum to 1, we can plot expected cost for a range of reasonable
  - **Anchor (Clinical utility section, ADNEX case-study expected-cost result, `text`, `parsed/paper.md`):**
    > of a false negative of 0⋅9, expected cost was minimised to
  - **Anchor (Clinical utility section, ADNEX case-study expected-cost result, `text`, `parsed/paper.md`):**
    > 0⋅35 at t=0⋅06.
  - **Anchor (Table 1, Expected cost row, `table`, `parsed/tables/table_1.json`):**
    > 0⋅355 (0⋅274 to 0⋅376)**
  - **Anchor (Classification measures section, confusion counts at t=0.1, `text`, `parsed/paper.md`):**
    > 414 had a malignant tumour (true positive) and
  - **Anchor (Classification measures section, confusion counts at t=0.1, `text`, `parsed/paper.md`):**
    > 164 had a benign tumour (false positive). The remaining
  - **Anchor (Classification measures section, confusion counts at t=0.1, `text`, `parsed/paper.md`):**
    > benign tumour (true negative) and 20 had a malignant
  - **Anchor (Figure 4 caption, `text`, `parsed/paper.md`):**
    > expected cost for the ADNEX model
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified from the paper's own confusion counts and from the authors' replication code. At t=0.1 the paper reports 414 true positives, 164 false positives, 296 true negatives and 20 false negatives (N=894, 434 malignant, 460 benign). With costs normalised to sum to 1 (false-negative 0.9, false-positive 0.1) the expected cost at t=0.1 is (0.9*20+0.1*164)/894=0.0385, so a minimised normalised expected cost of 0.35 as stated in the text is impossible - a minimum cannot exceed the value at t=0.1. The Table 1 value 0.355 (header: costs 9:1) is on the unnormalised 9-to-1 scale, ten times the normalised scale: the replication UtilPerfBin uses costratio=9 weights (9 and 1), whereas ecplotv correctly uses normalised weights summing to 1, giving about 0.0355. For Figure 4C the replication code computes the default strategies as ecTA = cost_fp * prev/(1-prev) and ecTN = cost_fn * (1-prev)/prev, instead of the correct cost_fp*(1-prev) and cost_fn*prev. At a normalised false-negative cost of 0.9 the code gives about 0.094 (treat all) and 0.954 (treat none) versus correct values 0.051 and 0.437 (ratios about 1.8 and 2.2); at false-negative cost 0.47 the plotted treat-none line is already above the 0.5 axis top whereas the correct value is 0.228. The model still beats both defaults, so the qualitative ordering survives, but the reported expected-cost scale and the Figure 4C margins are distorted exactly as ticketed.
  - **Anchor (Clinical utility section, normalising misclassification costs, `text`, `parsed/paper.md`):**
    > to sum to 1, we can plot expected cost for a range of reasonable
  - **Anchor (Clinical utility section, ADNEX case-study expected-cost result, `text`, `parsed/paper.md`):**
    > of a false negative of 0⋅9, expected cost was minimised to
  - **Anchor (Clinical utility section, ADNEX case-study expected-cost result, `text`, `parsed/paper.md`):**
    > 0⋅35 at t=0⋅06.
  - **Anchor (Table 1, Expected cost row, `table`, `parsed/tables/table_1.json`):**
    > 0⋅355 (0⋅274 to 0⋅376)**
  - **Anchor (Classification measures section, confusion counts at t=0.1, `text`, `parsed/paper.md`):**
    > 414 had a malignant tumour (true positive) and
  - **Anchor (Classification measures section, confusion counts at t=0.1, `text`, `parsed/paper.md`):**
    > 164 had a benign tumour (false positive). The remaining
  - **Anchor (Classification measures section, confusion counts at t=0.1, `text`, `parsed/paper.md`):**
    > benign tumour (true negative) and 20 had a malignant
  - **Anchor (Figure 4 caption, `text`, `parsed/paper.md`):**
    > expected cost for the ADNEX model

### [MEDIUM] Logloss after recalibration in Table 1 is inconsistent with loglikelihood and its own interval (`tkt_75355be8eb34`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Table 1 the logloss after recalibration is reported as 377 with a 95% interval from 307 to 368, so the estimate lies above its own upper limit. Logloss is the negative loglikelihood, and the same table reports loglikelihood after recalibration as -337 (-368 to -307), which implies a logloss of 337 inside the interval. Before recalibration the two rows obey this identity exactly (370 and -370). As printed, the logloss row even appears to worsen after recalibration (370 to 377), contradicting the text statement that all strictly proper measures improved, although the corrected value 337 would improve.

**Evidence Anchors:**
- **Location:** Table 1, Logloss or cross entropy row, after recalibration (`table`, file `parsed/tables/table_1.json`)
> 377 (307 to 368)
- **Location:** Table 1, Loglikelihood row, after recalibration (`table`, file `parsed/tables/table_1.json`)
> −337 (−368 to −307)
- **Location:** Overall performance section, definition of logloss (`text`, file `parsed/paper.md`)
> negative loglikelihood
- **Location:** Results after recalibration section (`text`, file `parsed/paper.md`)
> All strictly proper measures improved after recalibration.

**Math / Logic Trace:**

Logloss (total) = -loglikelihood by definition, stated in the Overall performance section. Table 1 after recalibration: loglikelihood = -337, so logloss must be 337, and negating the loglikelihood interval (-368 to -307) gives (307 to 368), exactly the interval printed on the logloss row. The printed logloss point estimate 377 therefore (i) lies outside its own interval 307 to 368, (ii) differs from the implied value by 40, and (iii) reverses the direction of change from before recalibration (370 to a corrected 337 is an improvement; 370 to 377 as printed is a worsening). Before recalibration -(-370)=370 matches the reported logloss, confirming the identity and isolating the error to the single after-recalibration cell.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 1 the logloss after recalibration is reported as 377 with a 95% interval from 307 to 368, so the estimate lies above its own upper limit. Logloss is the negative loglikelihood, and the same table reports loglikelihood after recalibration as -337 (-368 to -307), which implies a logloss of 337 inside the interval. Before recalibration the two rows obey this identity exactly (370 and -370). As printed, the logloss row even appears to worsen after recalibration (370 to 377), contradicting the text statement that all strictly proper measures improved, although the corrected value 337 would improve.
  - **Anchor (Table 1, Logloss or cross entropy row, after recalibration, `table`, `parsed/tables/table_1.json`):**
    > 377 (307 to 368)
  - **Anchor (Table 1, Loglikelihood row, after recalibration, `table`, `parsed/tables/table_1.json`):**
    > −337 (−368 to −307)
  - **Anchor (Overall performance section, definition of logloss, `text`, `parsed/paper.md`):**
    > negative loglikelihood
  - **Anchor (Results after recalibration section, `text`, `parsed/paper.md`):**
    > All strictly proper measures improved after recalibration.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in Table 1 and the paper text. Logloss is defined as the negative loglikelihood (and the authors' OvPerfBin code computes logloss as minus the summed loglikelihood). Before recalibration the identity holds exactly (-370 loglikelihood, 370 logloss). After recalibration the table reports loglikelihood -337 with interval -368 to -307, which implies logloss 337 with interval 307 to 368 - exactly the interval printed on the logloss row - yet the printed logloss point estimate is 377, which lies above its own upper limit (368) and differs from the implied value by 40. No footnote or text explains a different definition. As printed it also appears to worsen (370 to 377) despite the text stating all strictly proper measures improved; the corrected 337 would improve. A single-cell typo, minor impact, but a genuine table inconsistency.
  - **Anchor (Table 1, Logloss or cross entropy row, after recalibration, `table`, `parsed/tables/table_1.json`):**
    > 377 (307 to 368)
  - **Anchor (Table 1, Loglikelihood row, after recalibration, `table`, `parsed/tables/table_1.json`):**
    > −337 (−368 to −307)
  - **Anchor (Overall performance section, definition of logloss, `text`, `parsed/paper.md`):**
    > negative loglikelihood
  - **Anchor (Results after recalibration section, `text`, `parsed/paper.md`):**
    > All strictly proper measures improved after recalibration.

### [MEDIUM] F1 score is wrongly described as semi-proper when the threshold equals prevalence (`tkt_f9f4a43dda1a`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 1 marks F1 with the footnote for measures that are semi-proper when the decision threshold t equals the true prevalence, and the Classification measures text repeats that F1 is semi-proper at that special threshold. That exception is false in general. In a simple population with true risks 0.45, 0.90 and 0.10 in proportions 40%, 40% and 20%, prevalence is 0.56, so t = 0.56. The correct model flags only the 0.90 group and has population F1 0.750 (exact expected F1 0.750460 for 100 people), whereas an incorrect model that inflates the 0.45 group above the threshold and flags it too has population F1 0.794 and exact expected F1 0.793311. A wrong model therefore beats the correct model at t = prevalence, so F1 remains improper there. The error is localized to the special-threshold exception: at the case-study threshold t = 0.1 F1 is improper either way, so the 17/14/1 count and the recommendation against F1 are unchanged.

**Evidence Anchors:**
- **Location:** Table 1, Classification summary measures, F1 at t row (page 5) (`table`, file `parsed/paper.md`)
> | F1 at t |  | –¶ |  | − |  | 0⋅818 (0⋅792 to 0⋅843) |  | 0⋅756 (0⋅727 to 0⋅782) |
- **Location:** Table 1 footnotes (page 5) (`footnote`, file `parsed/paper.md`)
> proper. §Semi-proper when t=0⋅5, which is rarely the clinically relevant threshold. ¶Semi-proper when t equals the true prevalence, which is rarely the clinically relevant threshold.
- **Location:** Classification measures section, discussion of semi-proper exceptions (`text`, file `parsed/paper.md`)
> measures are improper (Appendix pp 3–6). Some classification measures (balanced accuracy, Youden, and F1) are
- **Location:** Properness section, definition of semi-proper and improper (`text`, file `parsed/paper.md`)
> the correct model and for some incorrect models, a measure is called semi-proper. When an incorrect model can

**Math / Logic Trace:**

Semi-proper requires the correct model to attain the optimal expected value (the paper: optimal for the correct model and for some incorrect models; improper when an incorrect model can do better). For population F1 = 2a/(s+pi), where a is the true-positive rate, s the flagged rate and pi prevalence, adding a group with true risk q raises F1 iff q > F1/2. Counterexample: masses/risk (0.40, 0.45), (0.40, 0.90), (0.20, 0.10) give pi = 0.56; set t = pi. Correct reporting flags only q=0.90: a=0.36, s=0.40, F1=0.72/0.96=0.750. An incorrect model reporting the q=0.45 group above t flags it too: a=0.54, s=0.80, F1=1.08/1.36=0.794118. The included group has q=0.45 > 0.750/2=0.375 but q < pi=0.56, so the prevalence threshold wrongly excludes a group that improves F1. Exact finite-sample enumeration for 100 people (40/40/20 per group, Bernoulli outcomes) gives expected F1 0.750460 for the correct model versus 0.793311 for the incorrect model, a gap of 0.042851, so the conclusion does not rest on a large-sample limit. Hence F1 is not semi-proper at t=pi in general; equality F1*/2 = pi would be an extra coincidence, not a theorem. By contrast balanced accuracy/Youden (optimal region q>pi) and accuracy (q>0.5) derivations do give their stated exceptions.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 1 marks F1 with the footnote for measures that are semi-proper when the decision threshold t equals the true prevalence, and the Classification measures text repeats that F1 is semi-proper at that special threshold. That exception is false in general. In a simple population with true risks 0.45, 0.90 and 0.10 in proportions 40%, 40% and 20%, prevalence is 0.56, so t = 0.56. The correct model flags only the 0.90 group and has population F1 0.750 (exact expected F1 0.750460 for 100 people), whereas an incorrect model that inflates the 0.45 group above the threshold and flags it too has population F1 0.794 and exact expected F1 0.793311. A wrong model therefore beats the correct model at t = prevalence, so F1 remains improper there. The error is localized to the special-threshold exception: at the case-study threshold t = 0.1 F1 is improper either way, so the 17/14/1 count and the recommendation against F1 are unchanged.
  - **Anchor (Table 1, Classification summary measures, F1 at t row (page 5), `table`, `parsed/paper.md`):**
    > | F1 at t |  | –¶ |  | − |  | 0⋅818 (0⋅792 to 0⋅843) |  | 0⋅756 (0⋅727 to 0⋅782) |
  - **Anchor (Table 1 footnotes (page 5), `footnote`, `parsed/paper.md`):**
    > proper. §Semi-proper when t=0⋅5, which is rarely the clinically relevant threshold. ¶Semi-proper when t equals the true prevalence, which is rarely the clinically relevant threshold.
  - **Anchor (Classification measures section, discussion of semi-proper exceptions, `text`, `parsed/paper.md`):**
    > measures are improper (Appendix pp 3–6). Some classification measures (balanced accuracy, Youden, and F1) are
  - **Anchor (Properness section, definition of semi-proper and improper, `text`, `parsed/paper.md`):**
    > the correct model and for some incorrect models, a measure is called semi-proper. When an incorrect model can
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently confirmed. Table 1 marks F1 with the pilcrow footnote for semi-properness when t equals true prevalence, and the classification-measures text groups F1 with balanced accuracy and Youden in that exception. Under the paper's own definition, semi-proper requires the correct model to attain the optimal expected value, while a measure is improper when an incorrect model can do better. I recomputed the reviewer's counterexample from scratch: groups (mass, true risk) = (0.40, 0.45), (0.40, 0.90), (0.20, 0.10) give prevalence 0.56, so set t = 0.56. The correct model flags only the 0.90 group and has population F1 = 2*0.36/(0.40+0.56) = 0.750000; an incorrect model that also flags the 0.45 group has population F1 = 2*0.54/(0.80+0.56) = 0.794118. Exact finite-sample enumeration for 100 people (40/40/20) gives expected F1 0.750460 for the correct model versus 0.793311 for the incorrect model, a gap of 0.042851, matching the ticket script exactly. The reason is clear: adding a group with true risk q raises population F1 iff q > F1/2 (here 0.45 > 0.375), whereas the prevalence rule excludes it because 0.45 < 0.56, so t = prevalence is not in general the F1-optimal flagging rule. The incorrect model can even be a monotone miscalibration of the correct risks, so no plausible restriction to monotone transformations rescues the claim. I checked the Properness definition, Table 1 footnotes, classification-measures text, abstract, Discussion and Limitations in the workspace and found no qualifying defense or footnote limiting the statement (the separate Appendix pp. 3-6 supplement is referenced in the main text but is not included in the parsed files or PDF in this workspace; the unconditional main-text definition and footnote nevertheless control). By contrast the accuracy exception at t = 0.5 and the balanced-accuracy/Youden exception at t = prevalence do follow from their optimal flagging rules (q > 0.5 and q > prevalence respectively), so the error is localized to F1. At the case-study threshold t = 0.1 F1 is improper either way, so the 17/14/1 count and the recommendation against F1 are unchanged, consistent with the ticket's minor impact tier.
  - **Anchor (Table 1, Classification summary measures, F1 at t row (page 5), `table`, `parsed/paper.md`):**
    > | F1 at t |  | –¶ |  | − |  | 0⋅818 (0⋅792 to 0⋅843) |  | 0⋅756 (0⋅727 to 0⋅782) |
  - **Anchor (Table 1 footnotes (page 5), `footnote`, `parsed/paper.md`):**
    > proper. §Semi-proper when t=0⋅5, which is rarely the clinically relevant threshold. ¶Semi-proper when t equals the true prevalence, which is rarely the clinically relevant threshold.
  - **Anchor (Classification measures section, discussion of semi-proper exceptions, `text`, `parsed/paper.md`):**
    > measures are improper (Appendix pp 3–6). Some classification measures (balanced accuracy, Youden, and F1) are
  - **Anchor (Classification measures section, continuation of semi-proper exceptions sentence, `text`, `parsed/paper.md`):**
    > t equals the true prevalence; however, these values of t are
  - **Anchor (Properness section, definition of semi-proper and improper, `text`, `parsed/paper.md`):**
    > the correct model and for some incorrect models, a measure is called semi-proper. When an incorrect model can


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
