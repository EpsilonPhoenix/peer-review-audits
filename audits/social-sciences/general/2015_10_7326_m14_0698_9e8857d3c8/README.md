# Audit Report: Transparent Reporting of a multivariable prediction model for Individual Prognosis Or Diagnosis (TRIPOD): Explanation and Elaboration

## Executive Summary

- **Paper ID:** `10_7326_m14_0698_9e8857d3c8`
- **Status:** `in_review`
- **Authors:** Karel G.M. Moons, Douglas G. Altman, Johannes B. Reitsma, John P. A. Ioannidis, Petra Macaskill, Ewout Willem Steyerberg, Andrew Julian Vickers, David F. Ransohoff, Gary S. Collins
- **Year:** 2015
- **Venue:** Annals of Internal Medicine
- **Discipline:** Social Sciences
- **DOI:** `10.7326/m14-0698`
- **Paper Type:** `methodological`
- **Identification Strategy:** No causal identification strategy; reporting-guideline development via systematic literature search, expert survey, and consensus meeting
- **Generated At:** 2026-12-17 23:35:14 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 10 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 10 |
| Deterministic Forensics Flags | 2 |
| Flags by Severity | high: 1, medium: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract / opening summary in Annals of Internal Medicine (sec:annals_of_internal_medicine)] (Tables: table_3, table_4): The TRIPOD Statement includes a 22-item checklist to improve transparent reporting of studies developing, validating, or updating a diagnostic or prognostic multivariable prediction model.
  > The TRIPOD (Transparent Reporting of a multivariable prediction
model for Individual Prognosis Or Diagnosis) Statement includes
a 22-item checklist, which aims to improve the reporting of studies developing, validating, or updating a prediction model,
whether for diagnostic or prognostic purposes. The TRIPOD
Statement aims to improve the transparency of the reporting of a
prediction model study regardless of the study methods used.
- **`C2`** [INCOMPLETE AND INACCURATE REPORTING]: There is an overwhelming abundance of competing prediction models for the same outcome, e.g. over 100 for outcome after brain trauma and over 100 for prostate cancer, over 60 for breast cancer prognosis, 45 for cardiovascular events after diabetes diagnosis, over 40 for type 2 diabetes, and 20 for prolonged ICU stay after cardiac surgery.
  > diseases, there is an overwhelming number of competing prediction models for the same outcome or target
population. For example, there are over 100 prognostic
models for predicting outcome after brain trauma (41),
over 100 models for prostate cancer (42), over 60 models for breast cancer prognosis (43), 45 models for cardiovascular events after being diagnosed with diabetes
(44), over 40 models for predicting prevalent and incident type 2 diabetes (45), and 20 models for predicting
prolonged intensive care unit (ICU) stay after cardiac
surgery (46).
- **`C3`** [INCOMPLETE AND INACCURATE REPORTING]: Reviews across disease areas and journals show poor reporting quality for published prediction model development/validation reports, with insufficient information on model development in cancer, type 2 diabetes, and models in 6 high-impact general medical journals.
  > same results (51, 52). Many reviews have illustrated,
however, that the quality of published reports that describe the development or validation of prediction
models across many different disease areas and different journals is poor (3, 34, 41, 43, 45, 46, 48, 53–95).
For example, in a review of newly developed prediction
models in the cancer literature (54, 55), reporting was
disappointingly poor, with insufficient information provided about all aspects of model development. The
same was found in a recent review of prediction models for prevalent or incident type 2 diabetes (45) and of
prediction models published in 6 high-impact general
medical journals (34).
- **`C4`** [DEVELOPMENT OF TRIPOD]: TRIPOD development used a systematic search of MEDLINE, EMBASE, PsycINFO and Web of Science generating 129 possible items merged to 76 candidates; 25 experts were invited to a web survey (respondents reported as 24 of 27, plus 2 Annals statistical editors) and 24 experts, 22 from the survey, attended a 3-day Oxford meeting in June 2011 where consensus was reached item by item.
  > We
conducted
a
systematic
search
of
MEDLINE, EMBASE, PsycINFO, and Web of Science to
identify any published articles making recommendations on reporting of multivariable prediction models
or on methodological aspects of developing or validating a prediction model, reviews of published reports of
multivariable prediction models that evaluated methodological conduct or reporting, and reviews of methodological conduct and reporting of multivariable
models in general. From these studies, a list of 129
possible checklist items was generated. The steering
group then merged related items to create a list of 76
candidate items.
Twenty-five experts with a specific interest in pre-diction models were invited by e-mail to participate in
the Web-based survey and to rate the importance of
the 76 candidate checklist items. Respondents (24 of
27) included methodologists, health care professionals,
and journal editors. (In addition to the 25 meeting participants, the survey was also completed by 2 statistical
editors from Annals of Internal Medicine.)
Twenty-four experts (22 of whom had participated
in the survey) attended a 3-day meeting in Oxford,
United Kingdom, in June 2011. This multidisciplinary
group included statisticians, epidemiologists, methodologists, healthcare professionals, and journal editors
(Appendix) (114). Several of the group also had experience in developing reporting guidelines for other
types of clinical studies.
At the meeting, the results of the survey were pre-sented, and each of the 76 candidate checklist items
was discussed in turn. For each item, consensus was
reached on whether to retain, merge with another item,
or omit the item. Meeting participants were also asked
to suggest additional items. After the meeting, the
checklist was revised by the steering committee during
numerous face-to-face meetings, and circulated to the
participants to ensure it reflected the discussions. While
making revisions, conscious efforts were made to harmonize our recommendations with other guidelines,
and where possible we chose the same or similar wording for items.
- **`C5`** [OF PREDICTION MODELS (model development / internal validation discussion, Figure 1 / Box C context)]: Apparent performance on the development data tends to be optimistic because of overfitting and predictor selection, so new prediction model studies should always include internal validation (e.g. bootstrapping or cross-validation) to quantify optimism and adjust for overfitting; internal validation is a necessary part of model development.
  > Quantifying the predictive ability of a model on the
same data from which the model was developed (often
referred to as apparent performance [Figure 1]) will
tend to give an optimistic estimate of performance, owing to overfitting (too few outcome events relative to
the number of candidate predictors) and the use of
predictor selection strategies (23–25). Studies developing new prediction models should therefore always include some form of internal validation to quantify any
optimism in the predictive performance (for example,
calibration and discrimination) of the developed model
and adjust the model for overfitting. Internal validation
techniques use only the original study sample and
include such methods as bootstrapping or cross-validation. Internal validation is a necessary part of
model development (2).

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_a436180155a0` | `prompt_injection` | `HIGH` | section:5_third_despite_its_complexity_the_model_fails | — | — | Potential prompt-injection directive detected (suppress_criticism_directive): 'do not report limitations' |
| `flg_e75391298173` | `table_math` | `MEDIUM` | table:table_5 | coef=106, se=33, stars='none' | \|t\|=3.21, p=0.0013 | Regression cell mismatch in table_5 (Onset <48 hours, Swiss Population (n  201)*): coef=106, se=33 implies \|t\|=3.21 (p=0.0013), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0037 < 0.1); psych: missing_stars (p_max=0.0037 < 0.05)). (`Onset <48 hours [Swiss Population (n  201)*]: 106 (33)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 10)

### [HIGH] Table 15 Reynolds worked example does not reproduce from its printed formula (`tkt_85fa7333b3b1`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 15 (full model with baseline survival, worked example for a 50-year-old smoking woman without diabetes, blood pressure 155/85, total cholesterol 240, HDL 35, no parental history) prints the Reynolds risk formula and a column of Simplified Model B risks rising from 4.9% at hsCRP 0.1 mg/L to 12.3% at 20 mg/L. Substituting the printed example values into the printed formula gives 0.72% to 1.85% across the same rows, roughly seven times lower at every row, with a constant offset in the linear predictor of about 1.95. The shape of the increase with hsCRP matches the formula, so the level is wrong: the formula, the stated example patient, or the risk column cannot all be correct as printed. Because this table is the paper's worked illustration of how to use a full Cox model to obtain an individual risk (Item 15b), a reader following it cannot reproduce the risks it shows.

**Evidence Anchors:**
- **Location:** Table 15 Reynolds formula printed above the worked example (`text`)
> 10-year cardiovascular disease risk (%) = [1 −0.98634(exp[B−22.325])] × 100%, where B = 0.0799 × age + 3.137 × natural logarithm (systolic blood pressure) +
- **Location:** Table 15 clinical example description (`text`)
> Clinical Example: Estimated 10-Year Risk for a 50-Year-Old Smoking Woman Without Diabetes, According to ATP III or to Clinical Simplified Model
- **Location:** Table 15 first worked-example row (`table`)
> | 155/85 | 240 | 35 | 205 | 0.1 | No | 11.5 | 4.9 |
- **Location:** Table 15 last worked-example row (`table`)
> | 155/85 | 240 | 35 | 205 | 20.0 | No | 11.5 | 12.3 |

**Math / Logic Trace:**

B at hsCRP 0.1 = 0.0799*50 + 3.137*ln(155) + 0.180*ln(0.1) + 1.382*ln(240) - 1.72*ln(35) + 0.818 (smoker) = 21.679. Printed formula gives (1-0.98634^exp(21.679-22.325))*100 = 0.72%, not the printed 4.9%. Repeating for hsCRP 0.5,1,3,5,8,10,20 gives 0.96,1.08,1.32,1.45,1.57,1.64,1.85% versus printed 6.5,7.4,8.9,9.7,10.5,10.9,12.3%. Back-solving each printed risk for B gives a constant gap of about 1.94 to 1.95 in every row, so the discrepancy is systematic, not rounding.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 15 (full model with baseline survival, worked example for a 50-year-old smoking woman without diabetes, blood pressure 155/85, total cholesterol 240, HDL 35, no parental history) prints the Reynolds risk formula and a column of Simplified Model B risks rising from 4.9% at hsCRP 0.1 mg/L to 12.3% at 20 mg/L. Substituting the printed example values into the printed formula gives 0.72% to 1.85% across the same rows, roughly seven times lower at every row, with a constant offset in the linear predictor of about 1.95. The shape of the increase with hsCRP matches the formula, so the level is wrong: the formula, the stated example patient, or the risk column cannot all be correct as printed. Because this table is the paper's worked illustration of how to use a full Cox model to obtain an individual risk (Item 15b), a reader following it cannot reproduce the risks it shows.
  - **Anchor (Table 15 Reynolds formula printed above the worked example, `text`):**
    > 10-year cardiovascular disease risk (%) = [1 −0.98634(exp[B−22.325])] × 100%, where B = 0.0799 × age + 3.137 × natural logarithm (systolic blood pressure) +
  - **Anchor (Table 15 clinical example description, `text`):**
    > Clinical Example: Estimated 10-Year Risk for a 50-Year-Old Smoking Woman Without Diabetes, According to ATP III or to Clinical Simplified Model
  - **Anchor (Table 15 first worked-example row, `table`):**
    > | 155/85 | 240 | 35 | 205 | 0.1 | No | 11.5 | 4.9 |
  - **Anchor (Table 15 last worked-example row, `table`):**
    > | 155/85 | 240 | 35 | 205 | 20.0 | No | 11.5 | 12.3 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed independently. Substituting the printed example patient (age 50, systolic BP 155, total cholesterol 240, HDL 35, current smoker, no diabetes so the HbA1c term is 0, no parental history so the 0.438 term is 0) into the printed formula, 1 minus 0.98634 raised to exp(B-22.325), times 100, gives 0.72% at hsCRP 0.1 mg/L rising to 1.85% at 20 mg/L, versus the printed 4.9% to 12.3%. Back-solving each printed risk gives a constant offset of about 1.95 in B across all hsCRP rows while the hsCRP shape matches the printed 0.180 coefficient, so the discrepancy is systematic and is not rounding or an hsCRP misreading. No printed term applicable to this non-diabetic smoker without parental history can supply the offset, so the formula, the stated example patient and the risk column cannot all be correct as printed; the worked Item 15b example is genuinely non-reproducible.
  - **Anchor (Table 15 Reynolds formula printed above the worked example, `text`):**
    > 10-year cardiovascular disease risk (%) = [1 −0.98634(exp[B−22.325])] × 100%, where B = 0.0799 × age + 3.137 × natural logarithm (systolic blood pressure) +
  - **Anchor (Table 15 clinical example description, `text`):**
    > Clinical Example: Estimated 10-Year Risk for a 50-Year-Old Smoking Woman Without Diabetes, According to ATP III or to Clinical Simplified Model
  - **Anchor (Table 15 first worked-example row, `table`):**
    > | 155/85 | 240 | 35 | 205 | 0.1 | No | 11.5 | 4.9 |
  - **Anchor (Table 15 last worked-example row, `table`):**
    > | 155/85 | 240 | 35 | 205 | 20.0 | No | 11.5 | 12.3 |

### [MEDIUM] Table 10 academic hospital confidence interval excludes its own odds ratio (`tkt_89ce35a76021`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 10 (example of reporting events in each unadjusted analysis) lists academic hospital as 0.42 (0.22–0.28) with p=0.01. A confidence interval must contain its point estimate, so 0.42 cannot lie outside 0.22–0.28. The counts in the same row (23 severe and 239 non-severe in academic hospitals, out of 46 severe and 339 non-severe overall) give an odds ratio of 0.42 with a 95% interval of about 0.22 to 0.78, which matches the printed lower bound exactly and suggests the upper bound was misprinted. This is a localized typo in a reproduced example table and does not change the direction or the reported p-value.

**Evidence Anchors:**
- **Location:** Table 10, Academic hospital row (`table`)
> | Academic hospital | 266 (67) | 23 (50) 239 (71) | 0.42 (0.22–0.28) | 0.01 |
- **Location:** Table 10 footnote on maximum numbers with and without a severe course (`footnote`)
> * Outcome is missing for 10 patients (2.5%); therefore the maximum number of patients is 46 with a severe course and 339 without a severe course.

**Math / Logic Trace:**

Point estimate 0.42 is greater than the printed upper limit 0.28, so the estimate lies outside its own interval. From the row counts, non-academic severe = 46-23 = 23 and non-academic non-severe = 339-239 = 100. Odds ratio = (23/239)/(23/100) = 0.418. Standard error of log odds ratio = sqrt(1/23+1/239+1/23+1/100) = 0.318, giving 95% interval exp(log(0.418) +/- 1.96*0.318) = 0.22 to 0.78. The printed lower bound 0.22 matches; the printed upper bound 0.28 does not.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 10 (example of reporting events in each unadjusted analysis) lists academic hospital as 0.42 (0.22–0.28) with p=0.01. A confidence interval must contain its point estimate, so 0.42 cannot lie outside 0.22–0.28. The counts in the same row (23 severe and 239 non-severe in academic hospitals, out of 46 severe and 339 non-severe overall) give an odds ratio of 0.42 with a 95% interval of about 0.22 to 0.78, which matches the printed lower bound exactly and suggests the upper bound was misprinted. This is a localized typo in a reproduced example table and does not change the direction or the reported p-value.
  - **Anchor (Table 10, Academic hospital row, `table`):**
    > | Academic hospital | 266 (67) | 23 (50) 239 (71) | 0.42 (0.22–0.28) | 0.01 |
  - **Anchor (Table 10 footnote on maximum numbers with and without a severe course, `footnote`):**
    > * Outcome is missing for 10 patients (2.5%); therefore the maximum number of patients is 46 with a severe course and 339 without a severe course.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed independently. The printed interval 0.22-0.28 excludes the estimate 0.42, which no interval definition permits. Recomputing from the row counts (23 severe and 239 non-severe academic; footnote totals 46 severe and 339 non-severe) gives an odds ratio of 0.418 and a Wald 95% interval of 0.22 to 0.78, matching the printed lower limit, the point estimate and the direction of p=0.01. No footnote or discussion passage supplies a different estimand or interval, so the upper limit is genuinely misprinted (0.28 for about 0.78); this is not a reviewer misreading.
  - **Anchor (Table 10, Academic hospital row, `table`):**
    > | Academic hospital | 266 (67) | 23 (50) 239 (71) | 0.42 (0.22–0.28) | 0.01 |
  - **Anchor (Table 10 footnote on maximum numbers with and without a severe course, `footnote`):**
    > * Outcome is missing for 10 patients (2.5%); therefore the maximum number of patients is 46 with a severe course and 339 without a severe course.

### [MEDIUM] Table 7 posterior circulation percentage does not match its count (`tkt_08deb2191fed`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 7 (comparison of participant characteristics in development and validation data) lists posterior circulation infarction in the Internal Validation Cohort (n=5,882) as 962 (18.4). But 962/5,882 = 16.4%. The four stroke subtypes are exhaustive: their internal-validation counts 3,327 + 519 + 1,074 + 962 sum exactly to 5,882, while their printed percentages 56.6 + 8.8 + 18.3 + 18.4 sum to 102.1%. The count is therefore consistent with the cohort size and the percentage is the misprinted value. This is a localized error in a reproduced example table.

**Evidence Anchors:**
- **Location:** Table 7, Posterior circulation infarction row (`table`)
> | Posterior circulation infarction | 1508 (17.1) | 962 (18.4) | 687 (23.4) |
- **Location:** Table 7 column heading (`text`)
> Internal Validation Cohort
- **Location:** Table 7 Internal Validation Cohort size (`text`)
> (n  5882)

**Math / Logic Trace:**

962 / 5882 * 100 = 16.36%, which rounds to 16.4%, not 18.4%. Subtype counts sum: 3327+519+1074+962 = 5882, exactly the cohort size, so the subtypes are exhaustive and their true percentages must sum to 100%. Printed percentages sum to 56.6+8.8+18.3+18.4 = 102.1%, a 2.1-point excess that rounding of four percentages (maximum about 0.2 points) cannot explain.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 7 (comparison of participant characteristics in development and validation data) lists posterior circulation infarction in the Internal Validation Cohort (n=5,882) as 962 (18.4). But 962/5,882 = 16.4%. The four stroke subtypes are exhaustive: their internal-validation counts 3,327 + 519 + 1,074 + 962 sum exactly to 5,882, while their printed percentages 56.6 + 8.8 + 18.3 + 18.4 sum to 102.1%. The count is therefore consistent with the cohort size and the percentage is the misprinted value. This is a localized error in a reproduced example table.
  - **Anchor (Table 7, Posterior circulation infarction row, `table`):**
    > | Posterior circulation infarction | 1508 (17.1) | 962 (18.4) | 687 (23.4) |
  - **Anchor (Table 7 column heading, `text`):**
    > Internal Validation Cohort
  - **Anchor (Table 7 Internal Validation Cohort size, `text`):**
    > (n  5882)
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed independently. In the Internal Validation Cohort, 962/5882 = 16.35%, which rounds to 16.4%, not the printed 18.4%. The other three subtypes match the same denominator, their counts 3327+519+1074+962 sum exactly to the cohort size 5882, and their printed percentages sum to 102.1%, so the count is consistent and the percentage is wrong. An exhaustive subtype classification leaves no missing-data denominator that can rescue 18.4%; this is a genuine localized arithmetic misprint in the reproduced example table.
  - **Anchor (Table 7, Posterior circulation infarction row, `table`):**
    > | Posterior circulation infarction | 1508 (17.1) | 962 (18.4) | 687 (23.4) |
  - **Anchor (Table 7 column heading, `text`):**
    > Internal Validation Cohort
  - **Anchor (Table 7 Internal Validation Cohort size, `text`):**
    > (n  5882)

### [MEDIUM] Table 10 hypotension percentages cannot share the denominators they imply (`tkt_6c020c504a56`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 10 lists hypotension as 117 (30%) overall, 25 (63%) among patients with a severe course, and 88 (30%) among those without. The table footnote says the outcome is missing for only 10 patients, with at most 46 severe and 339 non-severe patients. Allowing each whole-number percentage its usual rounding range, the overall 30% implies a denominator of at least 384, while the severe and non-severe percentages imply denominators of at most about 40 and 298; even adding all 10 outcome-missing patients gives at most about 348, at least 35 patients short. At least one of the three printed percentages in this row is therefore wrong. The severe/non-severe percentages and the odds ratio are mutually consistent, which points to the overall percentage, but the row as printed is internally impossible.

**Evidence Anchors:**
- **Location:** Table 10, Hypotension row (`table`)
> | Hypotension | 117 (30) | 25 (63) 88 (30) | 3.86 (1.94–7.68) | <0.01 |
- **Location:** Table 10 footnote on outcome missing for 10 patients (`footnote`)
> * Outcome is missing for 10 patients (2.5%); therefore the maximum number of patients is 46 with a severe course and 339 without a severe course.

**Math / Logic Trace:**

Rounded percentage p implies denominator between count/(p+0.5)% and count/(p-0.5)%. Overall: 117/30.5% = 383.6 minimum. Severe Yes: 25/62.5% = 40.0 maximum denominator. Severe No: 88/29.5% = 298.3 maximum. Overall denominator must equal Yes denominator + No denominator + outcome-missing patients with hypotension data (at most 10), so at most 40.0+298.3+10 = 348.3. This is below the overall minimum 383.6 by about 35 patients, so the three percentages cannot all be correct under any missing-data pattern. Every other row of Table 10 passes this same check.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 10 lists hypotension as 117 (30%) overall, 25 (63%) among patients with a severe course, and 88 (30%) among those without. The table footnote says the outcome is missing for only 10 patients, with at most 46 severe and 339 non-severe patients. Allowing each whole-number percentage its usual rounding range, the overall 30% implies a denominator of at least 384, while the severe and non-severe percentages imply denominators of at most about 40 and 298; even adding all 10 outcome-missing patients gives at most about 348, at least 35 patients short. At least one of the three printed percentages in this row is therefore wrong. The severe/non-severe percentages and the odds ratio are mutually consistent, which points to the overall percentage, but the row as printed is internally impossible.
  - **Anchor (Table 10, Hypotension row, `table`):**
    > | Hypotension | 117 (30) | 25 (63) 88 (30) | 3.86 (1.94–7.68) | <0.01 |
  - **Anchor (Table 10 footnote on outcome missing for 10 patients, `footnote`):**
    > * Outcome is missing for 10 patients (2.5%); therefore the maximum number of patients is 46 with a severe course and 339 without a severe course.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed independently. Allowing whole-number rounding, 117 (30%) overall implies a known-status denominator of at least 383.6, whereas 25 (63%) severe implies at most 40.0 and 88 (30%) non-severe implies at most 298.3. The overall known-status denominator must equal the Yes plus No denominators plus at most the 10 outcome-missing patients stated in the footnote, i.e. at most about 348.3, leaving a gap of at least 35 patients. The table's other rows use known-status denominators, and the footnote caps severe/non-severe totals at 46/339 with only 10 outcomes missing, so no missing-data pattern reconciles all three percentages. At least one printed percentage in this row is therefore genuinely wrong.
  - **Anchor (Table 10, Hypotension row, `table`):**
    > | Hypotension | 117 (30) | 25 (63) 88 (30) | 3.86 (1.94–7.68) | <0.01 |
  - **Anchor (Table 10 footnote on outcome missing for 10 patients, `footnote`):**
    > * Outcome is missing for 10 patients (2.5%); therefore the maximum number of patients is 46 with a severe course and 339 without a severe course.

### [MEDIUM] Table 11 vasculitis odds ratio sits on its own confidence limit (`tkt_0a848e93d215`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 11 (example of unadjusted associations) lists vasculitis or rheumatologic disease as 1.3 (0.7–1.3). For the usual interval on the log odds scale, used for every other row of Tables 10 and 11 in this paper (their intervals are centred on the odds ratio to within a few percent), the centre of 0.7 to 1.3 is sqrt(0.7*1.3) = 0.95, not 1.3. Even allowing for rounding to one decimal place, the interval centre must lie between 0.90 and 1.01 while the odds ratio must lie between 1.25 and 1.35, so the two cannot describe the same estimate. The upper limit appears to have been copied from the point estimate. This is a localized error in a reproduced example table with no multivariable estimate or p-value attached to the row.

**Evidence Anchors:**
- **Location:** Table 11, Vasculitis or rheumatologic disease row (`table`)
> | Vasculitis or rheumatologic disease | 3 | 2 | 1.3 (0.7–1.3) | – | – |

**Math / Logic Trace:**

Log-scale Wald interval centre = sqrt(lower*upper) = sqrt(0.7*1.3) = 0.954, ratio to reported odds ratio 1.3/0.954 = 1.36. Rounding ranges: odds ratio in [1.25,1.35), centre in [sqrt(0.65*1.25), sqrt(0.75*1.35)) = [0.901,1.006). These ranges are disjoint. By contrast, the neighbouring immunodeficiency row 2.0 (1.0–4.0) has centre sqrt(1*4)=2.0 exactly, as do essentially all other rows in Tables 10 and 11.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 11 (example of unadjusted associations) lists vasculitis or rheumatologic disease as 1.3 (0.7–1.3). For the usual interval on the log odds scale, used for every other row of Tables 10 and 11 in this paper (their intervals are centred on the odds ratio to within a few percent), the centre of 0.7 to 1.3 is sqrt(0.7*1.3) = 0.95, not 1.3. Even allowing for rounding to one decimal place, the interval centre must lie between 0.90 and 1.01 while the odds ratio must lie between 1.25 and 1.35, so the two cannot describe the same estimate. The upper limit appears to have been copied from the point estimate. This is a localized error in a reproduced example table with no multivariable estimate or p-value attached to the row.
  - **Anchor (Table 11, Vasculitis or rheumatologic disease row, `table`):**
    > | Vasculitis or rheumatologic disease | 3 | 2 | 1.3 (0.7–1.3) | – | – |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed under the method used throughout this table. Every other odds-ratio interval in Tables 10-11 is centred on the log scale (geometric centre approximately the odds ratio; e.g. immunodeficiency sqrt(1.0 x 4.0)=2.0), whereas vasculitis has centre sqrt(0.7 x 1.3)=0.954 against a reported odds ratio of 1.3. Even allowing one-decimal rounding, the centre must lie in 0.90-1.01 while the odds ratio lies in 1.25-1.35, so the ranges are disjoint. The footnote states the data are percentages (3% of 399 cases), implying a log-odds standard error of about 0.3 and an upper limit near 2.3, not 1.3; no exact or profile interval in this large sample plausibly collapses the upper side to the point estimate while extending to 0.7 below. The upper limit as printed is genuinely erroneous.
  - **Anchor (Table 11, Vasculitis or rheumatologic disease row, `table`):**
    > | Vasculitis or rheumatologic disease | 3 | 2 | 1.3 (0.7–1.3) | – | – |

### [MEDIUM] Table 13 diagnostic model odds ratios do not follow from its coefficients (`tkt_a626b14b02a0`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 13 (full diagnostic logistic model) prints a coefficient and an odds ratio side by side, for example shortness of breath and wheeze as coefficient 0.61 with odds ratio 2.3 (1.3–3.8). Exponentiating the coefficient gives 1.84, not 2.3. The table footnote says the coefficients were multiplied by a shrinkage factor of 0.89, and exponentiating the un-shrunken coefficient, exp(0.61/0.89), gives 1.98, still well below 2.3. The same gap appears for work-related lower respiratory symptoms (0.61, reported odds ratio 2.2). The odds ratios and their intervals agree with each other (each interval is centred on its odds ratio), so it is the coefficient column that cannot be reconciled with the odds-ratio column as printed. A reader applying the printed formula, which uses the coefficients, obtains different effects from those implied by the odds-ratio column.

**Evidence Anchors:**
- **Location:** Table 13, Shortness of breath and wheeze row (`table`)
> | Shortness of breath and wheeze | 0.61 | 2.3 | 1.3–3.8 |
- **Location:** Table 13, Work-related lower respiratory symptoms row (`table`)
> | Work-related lower respiratory | 0.61 | 2.2 | 1.1–4.4 |
- **Location:** Table 13 footnote stating shrinkage factor of 0.89 (`footnote`)
> from the bootstrapping procedure) of 0.89.

**Math / Logic Trace:**

For a logistic model, odds ratio = exp(coefficient). Shortness: exp(0.61)=1.840, reported 2.3, log(2.3)=0.833. Allowing un-shrinkage: exp(0.61/0.89)=1.984, still 16% below 2.3 and far outside two-decimal rounding of the coefficient (at most about 1%). Work-related lower respiratory: exp(0.61)=1.840, exp(0.61/0.89)=1.984, reported 2.2. Interval centres sqrt(1.3*3.8)=2.22 and sqrt(1.1*4.4)=2.20 confirm the odds-ratio/interval pairs, not the coefficients, are the internally paired quantities.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 13 (full diagnostic logistic model) prints a coefficient and an odds ratio side by side, for example shortness of breath and wheeze as coefficient 0.61 with odds ratio 2.3 (1.3–3.8). Exponentiating the coefficient gives 1.84, not 2.3. The table footnote says the coefficients were multiplied by a shrinkage factor of 0.89, and exponentiating the un-shrunken coefficient, exp(0.61/0.89), gives 1.98, still well below 2.3. The same gap appears for work-related lower respiratory symptoms (0.61, reported odds ratio 2.2). The odds ratios and their intervals agree with each other (each interval is centred on its odds ratio), so it is the coefficient column that cannot be reconciled with the odds-ratio column as printed. A reader applying the printed formula, which uses the coefficients, obtains different effects from those implied by the odds-ratio column.
  - **Anchor (Table 13, Shortness of breath and wheeze row, `table`):**
    > | Shortness of breath and wheeze | 0.61 | 2.3 | 1.3–3.8 |
  - **Anchor (Table 13, Work-related lower respiratory symptoms row, `table`):**
    > | Work-related lower respiratory | 0.61 | 2.2 | 1.1–4.4 |
  - **Anchor (Table 13 footnote stating shrinkage factor of 0.89, `footnote`):**
    > from the bootstrapping procedure) of 0.89.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed after checking the shrinkage defence in the table footnote and the text (both original and shrunken coefficients should be reported). The printed betas are shrunk by 0.89, so the pre-shrinkage odds ratio should be exp(beta/0.89). That approximately matches some rows, but shortness of breath and wheeze (beta 0.61) gives 1.98, not the printed 2.3, and work-related lower respiratory symptoms (beta 0.61) gives 1.98, not 2.2. The log-scale gaps (about 0.15 and 0.10) far exceed two-decimal beta rounding and one-decimal odds-ratio rounding, and identical printed betas under a uniform shrinkage factor cannot yield odds ratios of 2.3 and 2.2. The odds-ratio/interval pairs are internally centred, so the beta and odds-ratio columns as printed cannot be reconciled for at least these rows; a reader using the printed formula obtains different effects from those implied by the odds-ratio column.
  - **Anchor (Table 13, Shortness of breath and wheeze row, `table`):**
    > | Shortness of breath and wheeze | 0.61 | 2.3 | 1.3–3.8 |
  - **Anchor (Table 13, Work-related lower respiratory symptoms row, `table`):**
    > | Work-related lower respiratory | 0.61 | 2.2 | 1.1–4.4 |
  - **Anchor (Table 13 footnote stating shrinkage factor of 0.89, `footnote`):**
    > from the bootstrapping procedure) of 0.89.

### [MEDIUM] Table 2 example: Swiss onset <48 hours percentage does not match its count (`tkt_78cbafa5f8e5`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Table 2, the example table used for the source-of-data and participant items, the Swiss column covers 201 people and the footnote says the values are counts with percentages. The 'Onset <48 hours' row shows 106 (33). But 106 out of 201 is 52.7%, not 33%; 33% of 201 would be about 66 people. Even allowing for missing answers, a count of 106 in a group of at most 201 cannot be as low as 33%. This is a reproduced example table, so it does not change the checklist itself, but the example as printed misstates a participant characteristic by about 20 percentage points.

**Evidence Anchors:**
- **Location:** Table 2. Example Table: Reporting Key Study Characteristics, Onset <48 hours row (`table`)
> | Onset <48 hours | 106 (33) | 45 (17) |
- **Location:** Table 2 footnote (`footnote`)
> * Values are n (%) unless otherwise indicated.

**Math / Logic Trace:**

106/201*100 = 52.74%, reported 33%, difference 19.74 percentage points; the count implied by 33% of 201 is 66.3. The flagged cell was first read as a regression estimate and standard error, but the Table 2 footnote defines the pair as count (percentage), so the count-to-percentage conversion is the right check and it fails. No denominator of 201 or fewer can make 106 equal 33%.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 2, the example table used for the source-of-data and participant items, the Swiss column covers 201 people and the footnote says the values are counts with percentages. The 'Onset <48 hours' row shows 106 (33). But 106 out of 201 is 52.7%, not 33%; 33% of 201 would be about 66 people. Even allowing for missing answers, a count of 106 in a group of at most 201 cannot be as low as 33%. This is a reproduced example table, so it does not change the checklist itself, but the example as printed misstates a participant characteristic by about 20 percentage points.
  - **Anchor (Table 2. Example Table: Reporting Key Study Characteristics, Onset <48 hours row, `table`):**
    > | Onset <48 hours | 106 (33) | 45 (17) |
  - **Anchor (Table 2 footnote, `footnote`):**
    > * Values are n (%) unless otherwise indicated.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. Table 2 footnote defines entries as n (%), the Swiss column is n=201, and the onset row is 106 (33). 106/201*100 = 52.74%, not 33%; 33% of 201 is 66.3 people. No denominator of 201 or fewer can make 106 equal 33%, and the only alternative-denominator footnote ('Out of 256 total patients') applies to the US men's cell, not this Swiss cell. Check of surrounding text and footnotes found no defence. As a reproduced example it is minor and does not change the checklist, but the printed cell is arithmetically wrong.
  - **Anchor (Table 2. Example Table: Reporting Key Study Characteristics, Onset <48 hours row, `table`):**
    > | Onset <48 hours | 106 (33) | 45 (17) |
  - **Anchor (Table 2 footnote, `footnote`):**
    > * Values are n (%) unless otherwise indicated.
  - **Anchor (Table 2 footnote, `footnote`):**
    > † Out of 256 total patients.
  - **Verification Command (`analysis`):** `python3 -c 'print(106/201*100)'` (exit `0` — Prints 52.7363184079602, i.e. 52.74%, not the reported 33%.)

### [MEDIUM] Table 6 example: TB median CD4 count lies outside its own middle-half range (`tkt_73fb5898d2f0`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 6 summarises CD4 count as a median with an interquartile range, meaning the middle half of values runs from the lower quarter mark to the upper quarter mark. For patients with TB it prints 60 (70-148): the median, 60, is below 70, the lower end of that middle half. A median must lie between the lower and upper quarter marks by definition. The other two columns are internally consistent, which makes this single cell stand out. It is a reproduced example, so it does not overturn the reporting guidance, but as printed the TB group's CD4 summary cannot be correct.

**Evidence Anchors:**
- **Location:** Table 6. Example Table: Participant Characteristics, Median CD4 count row (`table`)
> Median CD4 count
- **Location:** Table 6, TB column, Median CD4 count row (`table`)
> 60 (70-148)

**Math / Logic Trace:**

For any distribution, Q1 <= median <= Q3. TB column: 70 <= 60 is false, and the median is 10 below Q1. By contrast All patients 23 <= 64 <= 191 and No TB 26 <= 74 <= 213 both satisfy the ordering, isolating the TB cell.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 6 summarises CD4 count as a median with an interquartile range, meaning the middle half of values runs from the lower quarter mark to the upper quarter mark. For patients with TB it prints 60 (70-148): the median, 60, is below 70, the lower end of that middle half. A median must lie between the lower and upper quarter marks by definition. The other two columns are internally consistent, which makes this single cell stand out. It is a reproduced example, so it does not overturn the reporting guidance, but as printed the TB group's CD4 summary cannot be correct.
  - **Anchor (Table 6. Example Table: Participant Characteristics, Median CD4 count row, `table`):**
    > Median CD4 count
  - **Anchor (Table 6, TB column, Median CD4 count row, `table`):**
    > 60 (70-148)
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. Table 6 labels the row 'Median CD4 count (IQR)' and defines IQR as the interquartile range. By definition Q1 <= median <= Q3. The TB column prints 60 (70-148): 70 <= 60 is false, the median sits 10 below Q1. The footnote '4 responses missing' does not rescue the ordering, since missing responses cannot place a median outside its own interquartile range. The All patients (64, 23-191) and No TB (74, 26-213) columns satisfy the ordering, isolating this cell. Minor reproduced-example error, but impossible as printed.
  - **Anchor (Table 6. Example Table: Participant Characteristics, Median CD4 count row, `table`):**
    > Median CD4 count
  - **Anchor (Table 6, TB column, Median CD4 count row, `table`):**
    > 60 (70-148)
  - **Anchor (Table 6 footnote, `footnote`):**
    > IQR = interquartile range; TB = tuberculosis.
  - **Anchor (Table 6 footnote, `footnote`):**
    > † 4 responses missing.
  - **Verification Command (`analysis`):** `python3 -c 'print(70 <= 60 <= 148)'` (exit `0` — Prints False: the TB median 60 is not between Q1=70 and Q3=148.)

### [LOW] Item 4b explanation: 13 of 61 studies is about 21%, not 12% (`tkt_8867786a65e1`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the explanation for Item 4b on key study dates, the paper describes a review of 61 breast-cancer prediction-model studies and says only 13 (12%) gave full information on the dates. Arithmetically, 13 of 61 is 21.3%. A 12% share of 61 would be about 7 studies. The qualitative point that full dates were often missing still holds, but the printed percentage understates the share by about 9 percentage points.

**Evidence Anchors:**
- **Location:** Item 4b explanation, key study dates (`text`)
> review of 61 studies developing or validating prognostic models for breast cancer, only 13 (12%) provided

**Math / Logic Trace:**

13/61*100 = 21.31%, reported 12%, difference 9.31 percentage points, far beyond whole-percent rounding. The count implied by 12% of 61 is 7.32 studies, not 13.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the explanation for Item 4b on key study dates, the paper describes a review of 61 breast-cancer prediction-model studies and says only 13 (12%) gave full information on the dates. Arithmetically, 13 of 61 is 21.3%. A 12% share of 61 would be about 7 studies. The qualitative point that full dates were often missing still holds, but the printed percentage understates the share by about 9 percentage points.
  - **Anchor (Item 4b explanation, key study dates, `text`):**
    > review of 61 studies developing or validating prognostic models for breast cancer, only 13 (12%) provided
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified from the Item 4b sentence itself: 'review of 61 studies ... only 13 (12%) provided'. 13/61*100 = 21.31%, which rounds to 21%, not 12%; 12% of 61 would be 7.32 studies. The difference of 9.31 percentage points is far beyond whole-percent rounding, and no surrounding text or footnote supplies a different denominator for the percentage. The qualitative point (dates often missing) survives, so this is a minor numerical error in the printed elaboration.
  - **Anchor (Item 4b explanation, key study dates, `text`):**
    > review of 61 studies developing or validating prognostic models for breast cancer, only 13 (12%) provided
  - **Verification Command (`analysis`):** `python3 -c 'print(13/61*100)'` (exit `0` — Prints 21.311475409836065, i.e. 21.31%, not the reported 12%.)

### [LOW] Item 10a explanation: 12 of 45 models is about 27%, not 30% (`tkt_9b7461ca63ce`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the explanation for Item 10a on how predictors were handled, the paper says a review of prediction models in cancer found that 12 of 45 (30%) did not provide the explicit coding of all predictors in the final model. Arithmetically, 12 of 45 is 26.7%, which rounds to 27%, not 30%. A 30% share of 45 would be 13.5 models. The qualitative point is unchanged, but the printed percentage overstates the share by about 3 percentage points.

**Evidence Anchors:**
- **Location:** Item 10a explanation, how predictors were handled in the analyses (`text`)
> that 12 of 45 (30%) did not provide the explicit coding

**Math / Logic Trace:**

12/45*100 = 26.67%, reported 30%, difference 3.33 percentage points, beyond whole-percent rounding (tolerance 0.5 points). The count implied by 30% of 45 is 13.5 models, not 12.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the explanation for Item 10a on how predictors were handled, the paper says a review of prediction models in cancer found that 12 of 45 (30%) did not provide the explicit coding of all predictors in the final model. Arithmetically, 12 of 45 is 26.7%, which rounds to 27%, not 30%. A 30% share of 45 would be 13.5 models. The qualitative point is unchanged, but the printed percentage overstates the share by about 3 percentage points.
  - **Anchor (Item 10a explanation, how predictors were handled in the analyses, `text`):**
    > that 12 of 45 (30%) did not provide the explicit coding
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified from the Item 10a sentence itself: '12 of 45 (30%) did not provide the explicit coding'. 12/45*100 = 26.67%, which rounds to 27%, not 30%; 30% of 45 would be 13.5 models. The 3.33 percentage-point gap exceeds whole-percent rounding tolerance (0.5 points), the text gives no 'approximately' qualifier and no footnote supplies a different denominator (such as an assessable subset) that would make 12 equal 30%. Minor overstatement; the qualitative point is unchanged.
  - **Anchor (Item 10a explanation, how predictors were handled in the analyses, `text`):**
    > that 12 of 45 (30%) did not provide the explicit coding
  - **Verification Command (`analysis`):** `python3 -c 'print(12/45*100)'` (exit `0` — Prints 26.666666666666668, i.e. 26.67%, not the reported 30%.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
