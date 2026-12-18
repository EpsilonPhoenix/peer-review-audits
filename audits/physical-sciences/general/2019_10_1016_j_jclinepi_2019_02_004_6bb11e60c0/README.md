# Audit Report: A systematic review shows no performance benefit of machine learning over logistic regression for clinical prediction models

## Executive Summary

- **Paper ID:** `10_1016_j_jclinepi_2019_02_004_6bb11e60c0`
- **Status:** `in_review`
- **Authors:** Evangelia Christodoulou, Jie Ma, Gary S. Collins, Ewout Willem Steyerberg, Jan Yvan Jos Verbakel, Ben VAN CALSTER
- **Year:** 2019
- **Venue:** Journal of Clinical Epidemiology
- **Discipline:** Physical Sciences
- **DOI:** `10.1016/j.jclinepi.2019.02.004`
- **Paper Type:** `meta_analysis`
- **Identification Strategy:** Systematic review with random-effects meta-regression of within-study paired differences in logit(AUC) (ML minus LR), accounting for clustering of comparisons within papers and weighted by the square root of the validation sample size; results stratified by comparison-level risk of bias based on five signaling items (validation, variable selection, continuous predictors, number of predictors, outcome imbalance), with unclear counted as high risk.
- **Generated At:** 2026-12-18 00:29:07 UTC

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
| In Progress | 6 |
| Total Tickets | 10 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Results section 3.5; Figure 4] (Tables: Figure 4): Machine learning shows no average AUC advantage over logistic regression in low-risk-of-bias comparisons (pooled difference in logit(AUC) 0.00, 95% CI -0.18 to 0.18, 145 comparisons), whereas high-risk-of-bias comparisons favour ML by 0.34 (95% CI 0.20 to 0.47, 137 comparisons); the overall pooled difference is 0.25 (95% CI 0.12 to 0.38, 282 comparisons).
  > For 145 comparisons at low risk of bias, the difference in logit(AUC) between LR and ML was 0.00
- **`C2`** [Abstract; Results sections 3.1-3.4; Table A.15] (Tables: Table A.15, Table A.14): Calibration of risk predictions was rarely assessed: not addressed in 56 of 71 studies (79%), while discrimination via AUC was reported in 64 studies (90%).
  > (79%) studies. We identified 282 comparisons between a LR and ML model (AUC range, 0.52-0.99).
- **`C3`** [Results sections 3.4-3.5; Table 2; Tables A.13 and A.17; Figure 2] (Tables: Table 2, Table A.13, Table A.17): Validation procedures were unclear or potentially biased in 48 of 71 studies (68%) at study level, making unclear/biased validation the most problematic risk-of-bias item and the main driver of high-risk classifications.
  > the algorithm. Importantly, in 48 studies (68%) we observed unclear reporting or potential biases in
- **`C4`** [Results section 3.5; Figures 3 and 4] (Tables: Figure 3, Figure 4, Table 1): Single classification trees performed worse than other ML algorithms, while the other ML algorithm groups (random forests, support vector machines, artificial neural networks, other) showed broadly similar pooled AUC differences versus LR.
  > worse performance than other ML algorithms. Otherwise, results for different ML algorithms were
- **`C5`** [Discussion section 4]: Even with more than 100 predictors, where ML is claimed to have its advantage, all 23 identified comparisons (from 7 studies) were at high risk of bias and their median AUC difference was -0.005, providing no support for an ML advantage in many-predictor settings.
  > predictors were at high risk of bias. Nevertheless, their median AUC difference was -0.005.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_18a3cf02a962` | `sample_drift` | `HIGH` | sec:introduction_2 | max_N=282 | min_analysis_N=10 (-272, -96.5%) | Unexplained sample size drop from 282 (sec:methods_8) to 10 (sec:introduction_2): drop of 272 observations (96.5%) with no nearby exclusion/attrition explanation. (`N=282 (sec:methods_8) -> n=10 (sec:introduction_2)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 4)

### [LOW] Table A.17 variable-selection count and percentage disagree (`tkt_b923d30dce69`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Table A.17, the study-level entry for variable selection is reported as 24 studies (32%) out of 71. But 24 out of 71 is 33.8%, which rounds to 34%, not 32%. The printed 32% would match 23 studies, and a recount of the per-study bias listing in Table A.3 also gives 23 studies with this item unclear or present. At least one of the two printed numbers is therefore wrong. This is a small descriptive error: variable selection remains the second most common item either way, and the main validation finding (48 of 71 studies) is unchanged.

**Evidence Anchors:**
- **Location:** Table A.17, bias items at study and comparison level (`table`, file `parsed/paper.md`)
> Variable selection 24 (32) 39 (14)
- **Location:** Table A.17 header (`table`, file `parsed/paper.md`)
> (N=71) (N=282)
- **Location:** Table A.3 caption, per-study bias listing (`table`, file `parsed/paper.md`)
> Table A.3. List of 71 papers

**Math / Logic Trace:**

Table A.17 study-level denominator is N=71. Reported pair is 24 (32%). Arithmetic: 24/71*100 = 33.80%, rounds to 34%, not 32%. Conversely 23/71*100 = 32.39%, rounds to 32%. A recount of bias item 2 (variable selection) in the Table A.3 per-study listing for all 71 papers gives 3 unclear + 20 yes = 23 studies, matching the printed percentage but not the printed count. The other Table A.17 study-level counts do match that recount (validation 48, continuous predictors 16, number of predictors 6, outcome imbalance 3), so this is a localized error in one cell and does not change the ranking of items or the validation claim.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Table A.17, the study-level entry for variable selection is reported as 24 studies (32%) out of 71. But 24 out of 71 is 33.8%, which rounds to 34%, not 32%. The printed 32% would match 23 studies, and a recount of the per-study bias listing in Table A.3 also gives 23 studies with this item unclear or present. At least one of the two printed numbers is therefore wrong. This is a small descriptive error: variable selection remains the second most common item either way, and the main validation finding (48 of 71 studies) is unchanged.
  - **Anchor (Table A.17, bias items at study and comparison level, `table`, `parsed/paper.md`):**
    > Variable selection 24 (32) 39 (14)
  - **Anchor (Table A.17 header, `table`, `parsed/paper.md`):**
    > (N=71) (N=282)
  - **Anchor (Table A.3 caption, per-study bias listing, `table`, `parsed/paper.md`):**
    > Table A.3. List of 71 papers
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed. Table A.17 reports study-level variable selection as 24 (32) with denominator N=71, but 24/71 = 33.80%, which rounds to 34%, not 32% (23/71 = 32.39% would round to 32%). An independent recount of bias item 2 in the Table A.3 per-study listing gives 20 Yes + 3 Unclear = 23 studies, matching the printed percentage but not the printed count; the other Table A.17 study-level counts (validation 48, continuous predictors 16, number of predictors 6, outcome imbalance 3) match the same recount. One of the two printed numbers in this cell is wrong. Impact is minor: variable selection remains the second most common item and the validation headline (48/71) is unchanged.
  - **Anchor (Table A.17, bias items at study and comparison level, `table`, `parsed/paper.md`):**
    > Variable selection 24 (32) 39 (14)
  - **Anchor (Table A.17 header, `table`, `parsed/paper.md`):**
    > (N=71) (N=282)
  - **Anchor (Table A.3 caption, per-study bias listing used for the recount, `table`, `parsed/paper.md`):**
    > Table A.3. List of 71 papers [28–98].

### [LOW] Two different counts of studies with no validation (`tkt_39b0cd1ef6d8`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.4 and Table 2 report 7 studies (10%) with no validation. Table A.13, which lists reasons for unclear or biased validation, reports 10 studies under 'No validation of model performance'. Both cannot be the count of studies with no validation as presented, and the paper does not explain a different counting rule that would reconcile 7 and 10. The overall total of 48 studies with unclear or biased validation in Table 2 is internally consistent (23 with no bias plus 48 equals 71), so this discrepancy affects the breakdown of reasons, not the headline validation total.

**Evidence Anchors:**
- **Location:** Section 3.4, Model validation (`text`, file `parsed/paper.md`)
> studies (10%) did not validate performance, and for three studies (4%) the approach depended on
- **Location:** Table 2, validation methods at study level (`table`, file `parsed/paper.md`)
> None 7 7 (10%)
- **Location:** Table A.13, reasons for labeling validation as unclear or biased (`table`, file `parsed/paper.md`)
> No validation of model performance | 10

**Math / Logic Trace:**

Table 2 validation-type rows sum to the study total: None 7 + single random split 29 + resampling 25 + external 7 + type depends on algorithm 3 = 71, with no-bias 23 and unclear/yes 48. Section 3.4 repeats the None count in words: seven studies (10%) did not validate performance. Table A.13 instead lists 'No validation of model performance' as 10. Difference = 10 - 7 = 3 studies (14.08% vs 9.86% of 71). No footnote in Table 2 or Table A.13 states that the 3 type-depends-on-algorithm studies are also counted in the no-validation reason, so as presented the two counts conflict. The 48-study unclear/biased total itself is unchanged.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.4 and Table 2 report 7 studies (10%) with no validation. Table A.13, which lists reasons for unclear or biased validation, reports 10 studies under 'No validation of model performance'. Both cannot be the count of studies with no validation as presented, and the paper does not explain a different counting rule that would reconcile 7 and 10. The overall total of 48 studies with unclear or biased validation in Table 2 is internally consistent (23 with no bias plus 48 equals 71), so this discrepancy affects the breakdown of reasons, not the headline validation total.
  - **Anchor (Section 3.4, Model validation, `text`, `parsed/paper.md`):**
    > studies (10%) did not validate performance, and for three studies (4%) the approach depended on
  - **Anchor (Table 2, validation methods at study level, `table`, `parsed/paper.md`):**
    > None 7 7 (10%)
  - **Anchor (Table A.13, reasons for labeling validation as unclear or biased, `table`, `parsed/paper.md`):**
    > No validation of model performance | 10
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** Challenged: the ticket treats two different counting units as the same count. Table 2 and Section 3.4 use a mutually exclusive paper-level validation-type classification (None 7 + single split 29 + resampling 25 + external 7 + type depends on algorithm 3 = 71), so 7 is the number of papers whose overall type is None. Table A.13 instead counts reasons for a biased/unclear label, explicitly allowing multiple reasons per study, and the Methods state study-level items summarize the worst case across all comparisons in a study (bias flagged for one or more algorithms). Under that stated any-algorithm reason counting, the 7 None papers plus the 3 type-depends-on-algorithm papers give exactly the Table A.13 count of 10 (7 + 3 = 10). The two numbers are therefore compatible under the paper's own definitions, and the ticket's claim that both cannot be correct is not established.
  - **Anchor (Table 2, validation methods at study level (mutually exclusive type classification), `table`, `parsed/paper.md`):**
    > Type depends on algorithm 3 3 (4%)
  - **Anchor (Table A.13 caption: reasons for labeling validation unclear or biased, multiple reasons per study, `table`, `parsed/paper.md`):**
    > reasons may apply to the same study.
  - **Anchor (Section 2.4, study-level summary of signaling items across comparisons, `text`, `parsed/paper.md`):**
    > whole, by noting the worst case (no, unclear, yes) across all comparisons in the study.
  - **Anchor (Table 2, validation methods at study level, `table`, `parsed/paper.md`):**
    > None 7 7 (10%)
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `DEFENDED`
  - **Rationale:** Defended on new evidence answering the challenge directly: the meta-reply's 7+3=10 step needs the unstated premise that every 'type depends on algorithm' study had at least one algorithm with no validation at all. Section 3.4's full sentence lists seven did-not-validate studies and, separately, three depended-on-algorithm studies, without saying dependence came from an unvalidated algorithm; cross-validation for one algorithm plus a single split for another is equally 'depends' with no unvalidated algorithm. The new Methods anchor shows the worst-case quote concerns the five signaling items scored per comparison (no/unclear/yes), a tally distinct from Table 2 paper-level validation-type rows and from Table A.13 reason rows, and the Section 3.4 sentence linking the 48 studies to Table A.13 never bridges depends-type papers into the no-validation reason. Writing x for depends-type papers that had an unvalidated algorithm, the meta logic gives Table A.13 = 7+x in {7,8,9,10}; picking 10 forces x=3, exactly the missing link. As presented, 7 versus 10 therefore remains unexplained: the challenge supplies an upper-bound coincidence, not a paper-stated counting rule.
  - **Anchor (Section 3.4, Model validation (full sentence), `text`, `parsed/paper.md`):**
    > Seven studies (10%) did not validate performance, and for three studies (4%) the approach depended on the algorithm.
  - **Anchor (Section 2.4, Data extraction and risk of bias, `text`, `parsed/paper.md`):**
    > we evaluated the signaling items per comparison. Each bias item was scored as no (not present), unclear, or yes (present).
  - **Anchor (Section 3.4, Model validation, sentence linking the 48 studies to Table A.13 reasons, `text`, `parsed/paper.md`):**
    > validation procedures for one or more algorithms. Common reasons were that hyperparameters were tuned or variable selection was done on all data (or this was not clearly specified), or that not all modeling steps were repeated when resampling was used for validation (Table A.13).
  - **Anchor (Table A.13 caption, Appendix, `appendix`, `parsed/paper.md`):**
    > Table A.13. Reasons for labeling a validation approach as unclear or biased (n=71 studies). Multiple reasons may apply to the same study.
  - **Verification Command (`analysis`):** `python3 -c 'none_type=7; depends=3; a13=10; possible=[none_type+x for x in range(depends+1)]; print("None-type papers =", none_type); print("depends-type papers =", depends); print("Table A.13 no-validation =", a13); print("Possible A.13 counts = 7+x for x in 0..3 are", possible); print("Observed value selects x=3, i.e. every depends-type paper had an unvalidated algorithm"); print("No paper sentence states that premise; cross-validation for one algorithm plus single split for another is also type-depends with no unvalidated algorithm")'` (exit `0` — Hardcoded None-type=7, depends-type=3, Table A.13 no-validation=10; possible counts under the meta logic are [7, 8, 9, 10] for x=0..3, so 10 selects x=3 (every depends-type study had an unvalidated algorithm), a premise no quoted paper sentence states.)
- **R4 — `meta_reviewer` (muse-ember-1.1-max):** `DEFENDED` → `CONSENSUS_FLAW`
  - **Rationale:** Final decision: CONSENSUS_FLAW as a minor as-presented reporting inconsistency. Table 2 and Section 3.4 give 7 studies with no validation (None type / did not validate performance), while Table A.13 lists 10 studies under 'No validation of model performance'. The round-2 reconciliation 7+3=10 is only possible, not stated in the paper: it requires that all 3 'type depends on algorithm' studies had at least one algorithm with no validation at all (x=3 in 7+x), yet 'depends' could equally mean cross-validation for one algorithm and a single split for another, and no paper sentence gives the composition of the depends category. The multiple-reasons caption for Table A.13 and the per-comparison worst-case summary in the Methods describe other tallies and do not supply that premise. The verification shows the possible reconciled counts under the challenged logic are 7, 8, 9, 10, so the challenge supplies an upper-bound coincidence rather than a paper-stated counting rule. This does not overturn the 48-study unclear/biased total (23+48=71); it is a conclusive unexplained 7-versus-10 discrepancy in the breakdown of reasons, affecting only the minor presentation of the no-validation count.
  - **Anchor (Section 3.4, Model validation, `text`, `parsed/paper.md`):**
    > studies (10%) did not validate performance, and for three studies (4%) the approach depended on
  - **Anchor (Table 2, validation methods at study level, `table`, `parsed/paper.md`):**
    > None 7 7 (10%)
  - **Anchor (Table 2, validation methods at study level, `table`, `parsed/paper.md`):**
    > Type depends on algorithm 3 3 (4%)
  - **Anchor (Table A.13, reasons for labeling validation as unclear or biased, `table`, `parsed/paper.md`):**
    > No validation of model performance | 10
  - **Anchor (Section 2.4, Data extraction and risk of bias, `text`, `parsed/paper.md`):**
    > between LR and ML algorithms, and we evaluated the signaling items per comparison. Each bias item
  - **Anchor (Section 2.4, Data extraction and risk of bias, study-level summary, `text`, `parsed/paper.md`):**
    > whole, by noting the worst case (no, unclear, yes) across all comparisons in the study.
  - **Anchor (Table A.13 caption, Appendix, `appendix`, `parsed/paper.md`):**
    > Table A.13. Reasons for labeling a validation approach as unclear or biased (n=71 studies). Multiple
  - **Verification Command (`analysis`):** `python3 -c 'none_type=7; depends=3; table_a13=10; possible=[none_type+x for x in range(depends+1)]; print("Table 2 None count =", none_type); print("Table 2 depends-on-algorithm count =", depends); print("Table A.13 no-validation count =", table_a13); print("Possible reconciled counts 7+x for x=0..3 =", possible); print("Observed 10 requires x=3: every depends-type study had an unvalidated algorithm"); print("Difference between reported counts =", table_a13-none_type)'` (exit `0` — Hardcoded Table 2 None=7, depends-on-algorithm=3, Table A.13 no-validation=10; possible reconciled counts 7+x for x=0..3 are [7, 8, 9, 10], difference = 3, and observed 10 requires x=3 (every depends-type study had an unvalidated algorithm), a premise no paper sentence states.)

### [LOW] Grouped calibration plot count differs between text and Table A.15 (`tkt_e580779cbf3c`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.4 says grouped calibration plots were used in 7 studies. Table A.15 lists 'Grouped calibration plot (or table)' in 8 studies. The total number of studies discussing calibration (15) and not discussing it (56) adds to 71 in both places, so only this method sub-count differs. Either way grouped plots or tables remain the most common calibration approach, so the main calibration message is unchanged.

**Evidence Anchors:**
- **Location:** Section 3.4, Model validation (`text`, file `parsed/paper.md`)
> calibration plots (n=7)
- **Location:** Table A.15, calibration methods (`table`, file `parsed/paper.md`)
> Grouped calibration plot (or table) | 8

**Math / Logic Trace:**

Direct comparison of the same method count: Section 3.4 text = 7 studies; Table A.15 row 'Grouped calibration plot (or table)' = 8 studies. Difference = 1 study. Context totals are consistent and do not resolve the sub-count: Table A.15 calibration not discussed 56 + discussed 15 = 71, and 56/71 = 78.87% (79%) and 15/71 = 21.13% (21%) as reported. The sub-method mentions in Table A.15 sum to 20 because some papers used more than one method (table footnote), but that explains why sub-counts exceed 15 in total, not why the text and table differ for the same row. Impact is minor because the ranking (most common method) and the 56/71 not-discussed claim are unchanged.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.4 says grouped calibration plots were used in 7 studies. Table A.15 lists 'Grouped calibration plot (or table)' in 8 studies. The total number of studies discussing calibration (15) and not discussing it (56) adds to 71 in both places, so only this method sub-count differs. Either way grouped plots or tables remain the most common calibration approach, so the main calibration message is unchanged.
  - **Anchor (Section 3.4, Model validation, `text`, `parsed/paper.md`):**
    > calibration plots (n=7)
  - **Anchor (Table A.15, calibration methods, `table`, `parsed/paper.md`):**
    > Grouped calibration plot (or table) | 8
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed. Section 3.4, immediately after citing Table A.15 for calibration, states grouped calibration plots were used in n=7 studies, while Table A.15 lists the grouped calibration plot (or table) method in 8 studies. This is the same method category summarized in text and table; the Table A.15 footnote (some papers used more than one method, so sub-counts need not sum to 15) explains totals across methods but does not explain why the text and table differ for this row. Difference is 1 study. Impact is minor: grouped calibration remains the most common approach and the headline calibration totals (56 not discussed + 15 discussed = 71) are unchanged.
  - **Anchor (Section 3.4, Model validation, `text`, `parsed/paper.md`):**
    > calibration plots (n=7)
  - **Anchor (Table A.15, calibration methods, `table`, `parsed/paper.md`):**
    > Grouped calibration plot (or table) | 8

### [LOW] Missing-data imputation percentage in Section 3.1 is wrong (`tkt_087210edfe3c`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.1 states that nine studies (11%) used single or multiple stochastic imputation for missing data. Nine out of 71 studies is 12.7%, which rounds to 13%, not 11%. Table A.7 correctly reports this group as 9 (13%). The underlying count of 9 studies is the same in both places; only the percentage in the text is wrong. This does not change the missing-data summary, where the four groups (32 + 16 + 14 + 9) add to 71 studies.

**Evidence Anchors:**
- **Location:** Section 3.1, General study characteristics (`text`, file `parsed/paper.md`)
> and nine (11%) used single or multiple
- **Location:** Table A.7, missing-data approaches (`table`, file `parsed/paper.md`)
> see table S7 9 (13%)

**Math / Logic Trace:**

Denominator for Section 3.1 descriptive counts is 71 studies. Text pair: nine (11%). Arithmetic: 9/71*100 = 12.68%, rounds to 13%, not 11% (11% of 71 would be about 7.8 studies). Table A.7 reports the same group as 9 (13%), which matches the arithmetic. Missing-data group counts sum correctly: unclear/no information 32 + complete-case 16 + ad hoc 14 + stochastic imputation 9 = 71. So the error is localized to the percentage printed in the Section 3.1 sentence.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.1 states that nine studies (11%) used single or multiple stochastic imputation for missing data. Nine out of 71 studies is 12.7%, which rounds to 13%, not 11%. Table A.7 correctly reports this group as 9 (13%). The underlying count of 9 studies is the same in both places; only the percentage in the text is wrong. This does not change the missing-data summary, where the four groups (32 + 16 + 14 + 9) add to 71 studies.
  - **Anchor (Section 3.1, General study characteristics, `text`, `parsed/paper.md`):**
    > and nine (11%) used single or multiple
  - **Anchor (Table A.7, missing-data approaches, `table`, `parsed/paper.md`):**
    > see table S7 9 (13%)
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed. Section 3.1 states nine studies (11%) used single or multiple stochastic imputation, but with the Section 3.1 denominator of 71 studies, 9/71 = 12.68%, which rounds to 13%, not 11%. Table A.7 correctly reports the same group as 9 (13%), and the neighboring Section 3.1 percentages (32 studies = 45%, 16 = 23%, 14 = 20%) all use the same denominator correctly. Only the percentage in the text sentence is wrong; the count of 9 and the missing-data group total (32 + 16 + 14 + 9 = 71) are correct, so impact is minor.
  - **Anchor (Section 3.1, General study characteristics, `text`, `parsed/paper.md`):**
    > and nine (11%) used single or multiple
  - **Anchor (Table A.7, missing-data approaches, `table`, `parsed/paper.md`):**
    > see table S7 9 (13%)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (6)

### [HIGH] Low-risk result is framed as no benefit although its interval allows a meaningful machine-learning advantage (`tkt_4b2464ed04ac`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the Abstract and Section 3.5, the pooled difference in logit(AUC) between machine learning (ML) and logistic regression (LR) in low-risk-of-bias comparisons is 0.00 with a 95% confidence interval from -0.18 to 0.18 (145 comparisons), and the title and Key Findings present this as no performance benefit and similar performance in fair comparisons. No equivalence margin was specified or tested. The upper end of the interval, +0.18 on the logit scale, corresponds to AUC gains of roughly +0.036 at a baseline AUC of 0.70, +0.032 at 0.75, +0.027 at 0.80 and +0.015 at 0.90, so the data remain compatible with a potentially useful ML advantage as well as with no difference. The supported statement is the Abstract conclusion's hedge that no evidence of superior ML performance was found, not demonstrated equality or absence of benefit.

**Evidence Anchors:**
- **Location:** Abstract, low-risk-of-bias pooled result (`text`)
> For 145 comparisons at low risk of bias, the difference in logit(AUC) between LR and ML was 0.00
- **Location:** Abstract, low-risk and high-risk pooled results (`text`)
> (95% confidence interval, -0.18 to 0.18). For 137 comparisons at high risk of bias, logit(AUC) was 0.34
- **Location:** Title (`text`)
> A systematic review shows no performance benefit of machine learning over logistic regression for clinical prediction models
- **Location:** Abstract conclusions (`text`)
> Conclusions: We found no evidence of superior performance of ML over

**Math / Logic Trace:**

Convert the interval upper limit back to the AUC scale with AUC_new = logistic(logit(AUC_baseline) + 0.18). This gives gains of +0.0364, +0.0322, +0.0273 and +0.0151 at baseline AUCs of 0.70, 0.75, 0.80 and 0.90 respectively (see verification script). Because the interval includes +0.18 logit, equivalence to zero within any margin tighter than 0.18 logit is not established, and no equivalence margin is reported in Section 2.5 or the Abstract. A non-significant average difference is therefore spun into a no-benefit/equality claim.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the Abstract and Section 3.5, the pooled difference in logit(AUC) between machine learning (ML) and logistic regression (LR) in low-risk-of-bias comparisons is 0.00 with a 95% confidence interval from -0.18 to 0.18 (145 comparisons), and the title and Key Findings present this as no performance benefit and similar performance in fair comparisons. No equivalence margin was specified or tested. The upper end of the interval, +0.18 on the logit scale, corresponds to AUC gains of roughly +0.036 at a baseline AUC of 0.70, +0.032 at 0.75, +0.027 at 0.80 and +0.015 at 0.90, so the data remain compatible with a potentially useful ML advantage as well as with no difference. The supported statement is the Abstract conclusion's hedge that no evidence of superior ML performance was found, not demonstrated equality or absence of benefit.
  - **Anchor (Abstract, low-risk-of-bias pooled result, `text`):**
    > For 145 comparisons at low risk of bias, the difference in logit(AUC) between LR and ML was 0.00
  - **Anchor (Abstract, low-risk and high-risk pooled results, `text`):**
    > (95% confidence interval, -0.18 to 0.18). For 137 comparisons at high risk of bias, logit(AUC) was 0.34
  - **Anchor (Title, `text`):**
    > A systematic review shows no performance benefit of machine learning over logistic regression for clinical prediction models
  - **Anchor (Abstract conclusions, `text`):**
    > Conclusions: We found no evidence of superior performance of ML over

### [HIGH] Weighting by the square root of validation sample size does not measure the precision of an AUC difference (`tkt_be36174c3c8c`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 2.5 pools logit(AUC) differences with a random-effects meta-regression clustered by paper but weighted by the square root of the validation sample size, with no within-comparison standard errors. The precision of an AUC depends on the numbers of events and non-events (and on the AUC value and pairing), not on total sample size alone. The paper itself reports event rates ranging from 0.002 to 0.50, so a very large validation set can contain far fewer informative events than a smaller balanced set yet receive a much larger weight: at AUC 0.80, a set of 10,000 patients with only 20 events has a Hanley-McNeil standard error of about 0.060, versus about 0.020 for a balanced set of 500 with 250 events, but square-root weighting favours the large rare-event set by 4.47 times while inverse-variance precision favours the balanced set by about 9.1 times. Each comparison is also weighted separately, so the same validation sample reused across multiple algorithms, outcomes or subgroups within a paper multiplies that paper's weight, and no comparison-level weights, heterogeneity estimate or weighting sensitivity analysis is reported. Consistently, the Figure 4 overall estimates sit systematically closer to the high-risk stratum than the comparison counts imply (for example any-ML overall 0.25 versus a count-weighted strata mean of 0.165, and ANN overall 0.47 versus 0.279), showing that opaque weights rather than counts drive the headline pooled numbers.

**Evidence Anchors:**
- **Location:** Section 2.5 Data analysis (`text`)
> meta-regression of the difference between logit-transformed AUC using a random effect model to
- **Location:** Section 2.5 Data analysis (`text`)
> take clustering of comparisons by paper into account, and weighted by the square root of the
- **Location:** Section 2.5 Data analysis (`text`)
> validation sample size. Logit(AUC) was used to circumvent the bounded nature of the AUC [26].-
- **Location:** Section 3.1 General study characteristics, event rate range (`text`)
> rate was 0.18 (range 0.002-0.50). We defined the number of events as the number of participants in
- **Location:** Section 2.5 Data analysis, multiple comparisons within a paper (`text`)
> paper as a result of implementing multiple ML algorithms, developing models for more than one

**Math / Logic Trace:**

Hanley-McNeil variance for one AUC uses Q1=AUC/(2-AUC) and Q2=2*AUC^2/(1+AUC) with the event and non-event counts. At AUC=0.80: 20 events/9,980 non-events gives SE=0.0597 and inverse variance 281, while 250/250 gives SE=0.0198 and inverse variance 2,550. Square-root-of-N weights are 100.00 versus 22.36, favouring the rare-event set 4.47-fold, exactly opposite to precision weighting (9.08-fold the other way) - a roughly 40-fold misweighting for this pair. Paired AUC-difference precision additionally depends on the correlation between the two models' AUCs, which was not extracted. Figure 4 count benchmarks: any-ML (145*0.00+137*0.34)/282=0.165 versus reported overall 0.25; ANN (27*(-0.12)+25*0.71)/52=0.279 versus reported 0.47 (verification script).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 2.5 pools logit(AUC) differences with a random-effects meta-regression clustered by paper but weighted by the square root of the validation sample size, with no within-comparison standard errors. The precision of an AUC depends on the numbers of events and non-events (and on the AUC value and pairing), not on total sample size alone. The paper itself reports event rates ranging from 0.002 to 0.50, so a very large validation set can contain far fewer informative events than a smaller balanced set yet receive a much larger weight: at AUC 0.80, a set of 10,000 patients with only 20 events has a Hanley-McNeil standard error of about 0.060, versus about 0.020 for a balanced set of 500 with 250 events, but square-root weighting favours the large rare-event set by 4.47 times while inverse-variance precision favours the balanced set by about 9.1 times. Each comparison is also weighted separately, so the same validation sample reused across multiple algorithms, outcomes or subgroups within a paper multiplies that paper's weight, and no comparison-level weights, heterogeneity estimate or weighting sensitivity analysis is reported. Consistently, the Figure 4 overall estimates sit systematically closer to the high-risk stratum than the comparison counts imply (for example any-ML overall 0.25 versus a count-weighted strata mean of 0.165, and ANN overall 0.47 versus 0.279), showing that opaque weights rather than counts drive the headline pooled numbers.
  - **Anchor (Section 2.5 Data analysis, `text`):**
    > meta-regression of the difference between logit-transformed AUC using a random effect model to
  - **Anchor (Section 2.5 Data analysis, `text`):**
    > take clustering of comparisons by paper into account, and weighted by the square root of the
  - **Anchor (Section 2.5 Data analysis, `text`):**
    > validation sample size. Logit(AUC) was used to circumvent the bounded nature of the AUC [26].-
  - **Anchor (Section 3.1 General study characteristics, event rate range, `text`):**
    > rate was 0.18 (range 0.002-0.50). We defined the number of events as the number of participants in
  - **Anchor (Section 2.5 Data analysis, multiple comparisons within a paper, `text`):**
    > paper as a result of implementing multiple ML algorithms, developing models for more than one

### [HIGH] The five-item low-risk label omits penalisation, nonlinear effects and interactions in the logistic model (`tkt_f7ad4c9e63b3`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** A comparison was labelled low risk of bias only if all five signaling items were answered 'no', with 'unclear' counted as high risk (Section 2.4). The Discussion concedes that these items did not address whether LR models were penalized or included nonlinear and/or interaction effects, even though the paper notes that assuming additivity can reduce regression performance. A comparison pitting a plain linear main-effects LR against a flexible ML algorithm (or a tuned penalized LR against default-setting ML) can therefore still be labelled low-risk, and the Key Findings describe the low-risk stratum as 'fair comparisons'. The label also merges poorly reported comparisons ('unclear') with demonstrably biased ones ('yes') in the high-risk group, so the low-versus-high contrast mixes reporting clarity with actual bias and is not adjusted for algorithm mix or sample size. The headline fair-comparison interpretation of the 0.00 low-risk estimate is thus not secured by the paper's own risk-of-bias definition.

**Evidence Anchors:**
- **Location:** Key Findings, fair comparisons statement (`text`)
> similar when fair comparisons were made; ML performance was higher in comparisons that
- **Location:** Section 2.4 Data extraction and risk of bias (`text`)
> one item, we assumed high risk of bias. We also summarized the signaling items for each study as a
- **Location:** Discussion section 4, scope of the five signaling items (`text`)
> items did not address whether LR models were penalized or included nonlinear and/or interaction
- **Location:** Discussion section 4, linearity caveat for regression (`text`)
> additivity will reduce the performance of regression, although this may depend on sample size.

**Math / Logic Trace:**

Logical chain: (1) Low risk is defined exclusively by five items (Section 2.4). (2) The authors state those items omit penalisation and nonlinear/interaction specification for LR (Discussion). (3) Implementation choices for the LR arm are therefore free to vary systematically within the low-risk stratum, so 'low risk' does not identify a fair LR-versus-ML implementation comparison. (4) 'Unclear' reporting is pooled with confirmed bias in the high-risk stratum, so the stratum contrast also captures reporting quality. The 0.00 estimate consequently cannot be read as the effect in verified fair comparisons.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** A comparison was labelled low risk of bias only if all five signaling items were answered 'no', with 'unclear' counted as high risk (Section 2.4). The Discussion concedes that these items did not address whether LR models were penalized or included nonlinear and/or interaction effects, even though the paper notes that assuming additivity can reduce regression performance. A comparison pitting a plain linear main-effects LR against a flexible ML algorithm (or a tuned penalized LR against default-setting ML) can therefore still be labelled low-risk, and the Key Findings describe the low-risk stratum as 'fair comparisons'. The label also merges poorly reported comparisons ('unclear') with demonstrably biased ones ('yes') in the high-risk group, so the low-versus-high contrast mixes reporting clarity with actual bias and is not adjusted for algorithm mix or sample size. The headline fair-comparison interpretation of the 0.00 low-risk estimate is thus not secured by the paper's own risk-of-bias definition.
  - **Anchor (Key Findings, fair comparisons statement, `text`):**
    > similar when fair comparisons were made; ML performance was higher in comparisons that
  - **Anchor (Section 2.4 Data extraction and risk of bias, `text`):**
    > one item, we assumed high risk of bias. We also summarized the signaling items for each study as a
  - **Anchor (Discussion section 4, scope of the five signaling items, `text`):**
    > items did not address whether LR models were penalized or included nonlinear and/or interaction
  - **Anchor (Discussion section 4, linearity caveat for regression, `text`):**
    > additivity will reduce the performance of regression, although this may depend on sample size.

### [MEDIUM] Claim that non-tree algorithms performed similarly is unsupported and partly contradicted in Figure 4 (`tkt_252d3f31ffe9`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `multiple_comparisons`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.5 states that trees had worse performance than other ML algorithms and that otherwise results for different ML algorithms were similar. Figure 4 does not support blanket similarity: in the high-risk panel, ANN versus LR is 0.71 (95% CI 0.55 to 0.88, 25 comparisons) while Other ML versus LR is 0.31 (0.15 to 0.47, 40 comparisons), and the two intervals do not overlap. Deriving standard errors from the interval widths gives an indirect difference of 0.40 logit units (approximately 0.17 to 0.63 under independence of the separate subgroup fits). Overall, ANN (0.47) also sits well above SVM (0.24). No test of subgroup differences or interaction, and no handling of the 15 overall/low-risk/high-risk by algorithm estimates, is reported. The similarity claim therefore overstates homogeneity among the non-tree algorithms, at least in the high-risk stratum.

**Evidence Anchors:**
- **Location:** Section 3.5 Comparison between performance of LR and ML (`text`)
> worse performance than other ML algorithms. Otherwise, results for different ML algorithms were
- **Location:** Figure 4, high-risk ANN vs LR estimate (`text`)
> 0.71 (0.55;0.88)
- **Location:** Figure 4, high-risk Other ML vs LR estimate (`text`)
> 0.31 (0.15;0.47)
- **Location:** Figure 4, overall ANN vs LR estimate (`text`)
> 0.47 (0.32;0.62)
- **Location:** Figure 4, overall SVM vs LR estimate (`text`)
> 0.24 (0.10;0.39)

**Math / Logic Trace:**

SE = (upper-lower)/(2*1.96). High-risk ANN: SE=(0.88-0.55)/3.92=0.084; Other ML: SE=(0.47-0.15)/3.92=0.082; difference 0.71-0.31=0.40 with SE_diff=sqrt(0.084^2+0.082^2)=0.117, approximate 95% CI 0.17 to 0.63, and the intervals [0.55,0.88] and [0.15,0.47] are disjoint. Overall ANN versus SVM difference is 0.47-0.24=0.23 (verification script). Separate subgroup fits share papers and LR comparators, so the independence calculation is approximate, but non-overlap of 95% intervals is conservative descriptive evidence against equality; no formal interaction test was reported to justify 'similar'.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.5 states that trees had worse performance than other ML algorithms and that otherwise results for different ML algorithms were similar. Figure 4 does not support blanket similarity: in the high-risk panel, ANN versus LR is 0.71 (95% CI 0.55 to 0.88, 25 comparisons) while Other ML versus LR is 0.31 (0.15 to 0.47, 40 comparisons), and the two intervals do not overlap. Deriving standard errors from the interval widths gives an indirect difference of 0.40 logit units (approximately 0.17 to 0.63 under independence of the separate subgroup fits). Overall, ANN (0.47) also sits well above SVM (0.24). No test of subgroup differences or interaction, and no handling of the 15 overall/low-risk/high-risk by algorithm estimates, is reported. The similarity claim therefore overstates homogeneity among the non-tree algorithms, at least in the high-risk stratum.
  - **Anchor (Section 3.5 Comparison between performance of LR and ML, `text`):**
    > worse performance than other ML algorithms. Otherwise, results for different ML algorithms were
  - **Anchor (Figure 4, high-risk ANN vs LR estimate, `text`):**
    > 0.71 (0.55;0.88)
  - **Anchor (Figure 4, high-risk Other ML vs LR estimate, `text`):**
    > 0.31 (0.15;0.47)
  - **Anchor (Figure 4, overall ANN vs LR estimate, `text`):**
    > 0.47 (0.32;0.62)
  - **Anchor (Figure 4, overall SVM vs LR estimate, `text`):**
    > 0.24 (0.10;0.39)

### [LOW] More-than-100-predictors claim rests on an unweighted median of clustered comparisons with no uncertainty (`tkt_352b4258e230`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Discussion argues that even with more than 100 predictors there is no support for an ML advantage, because all 23 identified comparisons (from seven studies) were at high risk of bias and their median AUC difference was -0.005. Unlike the main analysis, this figure is an unweighted median on the raw AUC scale over 23 clustered comparisons (about 3.29 per study), reported with no confidence interval, weighting, clustering adjustment or comparison against high-risk comparisons with fewer predictors, even though the paper's pooled high-risk logit effect is +0.34. A comparison-level median can be dominated by whichever studies contribute the most comparisons and discards magnitude and precision information. It is a description of those 23 comparisons, not evidence that many-predictor settings show no ML advantage.

**Evidence Anchors:**
- **Location:** Discussion section 4, more-than-100-predictors comparisons (`text`)
> Unfortunately, all 23 comparisons that we identified from the seven included studies with >100
- **Location:** Discussion section 4, median AUC difference (`text`)
> predictors were at high risk of bias. Nevertheless, their median AUC difference was -0.005. In

**Math / Logic Trace:**

23 comparisons / 7 studies = 3.29 comparisons per study, so the median is a comparison-level statistic over clustered data, not a study-level or precision-weighted estimate. The -0.005 is on the raw AUC-difference scale (equal to about -0.031 logit at a baseline AUC of 0.80), whereas every headline pooled estimate in the Abstract, Section 3.5 and Figure 4 is on the logit scale with paper clustering and sample-size weights. Switching estimand, scale and weighting for this subgroup, with no interval, cannot support the contradiction claim made for many-predictor settings (verification script).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Discussion argues that even with more than 100 predictors there is no support for an ML advantage, because all 23 identified comparisons (from seven studies) were at high risk of bias and their median AUC difference was -0.005. Unlike the main analysis, this figure is an unweighted median on the raw AUC scale over 23 clustered comparisons (about 3.29 per study), reported with no confidence interval, weighting, clustering adjustment or comparison against high-risk comparisons with fewer predictors, even though the paper's pooled high-risk logit effect is +0.34. A comparison-level median can be dominated by whichever studies contribute the most comparisons and discards magnitude and precision information. It is a description of those 23 comparisons, not evidence that many-predictor settings show no ML advantage.
  - **Anchor (Discussion section 4, more-than-100-predictors comparisons, `text`):**
    > Unfortunately, all 23 comparisons that we identified from the seven included studies with >100
  - **Anchor (Discussion section 4, median AUC difference, `text`):**
    > predictors were at high risk of bias. Nevertheless, their median AUC difference was -0.005. In

### [LOW] Table A.17 study-level variable-selection percentage does not match its count (`tkt_ce29475a8a34`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table A.17 lists variable selection as unclear or bias present in 24 studies (32%) at study level, under a header of N=71 studies. But 24/71 = 33.8%, which rounds to 34%, not 32%; 32% would correspond to 23/71. The comparison-level entry in the same row (39/282 = 13.8%, shown as 14%) and the other study-level percentages in the table round correctly, isolating this cell. Either the count or the percentage is misreported. This is a localised descriptive error in the audit trail for the bias stratification and does not by itself change the Figure 4 pooled estimates, hence minor.

**Evidence Anchors:**
- **Location:** Table A.17 caption (`text`)
> Table A.17. Overview of the bias items for the 71 studies and the 282 comparisons. The table
- **Location:** Table A.17, Variable selection row, study-level column (`table`)
> 24 (32)

**Math / Logic Trace:**

24/71*100 = 33.8%, rounding to 34%, not the printed 32% (23/71*100 = 32.4%, which would round to 32%). Cross-check in the same row: 39/282*100 = 13.8%, rounding to the printed 14%. The verification script prints all three values.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table A.17 lists variable selection as unclear or bias present in 24 studies (32%) at study level, under a header of N=71 studies. But 24/71 = 33.8%, which rounds to 34%, not 32%; 32% would correspond to 23/71. The comparison-level entry in the same row (39/282 = 13.8%, shown as 14%) and the other study-level percentages in the table round correctly, isolating this cell. Either the count or the percentage is misreported. This is a localised descriptive error in the audit trail for the bias stratification and does not by itself change the Figure 4 pooled estimates, hence minor.
  - **Anchor (Table A.17 caption, `text`):**
    > Table A.17. Overview of the bias items for the 71 studies and the 282 comparisons. The table
  - **Anchor (Table A.17, Variable selection row, study-level column, `table`):**
    > 24 (32)


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
