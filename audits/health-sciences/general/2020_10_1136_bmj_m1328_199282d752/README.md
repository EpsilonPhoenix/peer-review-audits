# Audit Report: Prediction models for diagnosis and prognosis of covid-19: systematic review and critical appraisal

## Executive Summary

- **Paper ID:** `10_1136_bmj_m1328_199282d752`
- **Status:** `in_review`
- **Authors:** Laure Wynants, Ben VAN CALSTER, Gary S. Collins, Richard D Riley, Georg Heinze, Ewoud Schuit, Elena Albu, Banafsheh Arshi, Vanesa Bellou, Marc J. M. Bonten, Darren Lawrence Dahly, Johanna AAG Damen, Thomas P. A. Debray, Valentijn M. T. de Jong, Maarten De Vos, Paula Dhiman, Joie Ensor, Shan Gao, Maria C. Haller, Michael Oscar Harhay, Liesbet Henckaerts, Pauline Heus, Jeroen Hoogland, Mohammed T Hudda, Kevin Jenniskens, Michael Kammer, Nina Kreuzberger, Anna Lohmann, Brooke Levis, Kim Luijken, Jie Ma, Glen Philip Martin, David J. McLernon, Constanza L. Andaur Navarro, Johannes B. Reitsma, Jamie C. Sergeant, Chunhu Shi, Nicole Skoetz, Luc J.M. Smits, Kym I E Snell, Matthew Sperrin, René Spijker, Ewout Willem Steyerberg, Toshihiko Takada, Ioanna Tzoulaki, Sander M. J. van Kuijk, Bas C. T. van Bussel, Iwan C.C. van der Horst, Kelly A. Reeve, Florien Sophie-Anne van Royen, Jan Yvan Jos Verbakel, Christine Wallisch, Jack Wilkinson, Robert F. Wolff, Lotty Hooft, Karel G.M. Moons, Maarten van Smeden
- **Year:** 2020
- **Venue:** BMJ
- **Discipline:** Health Sciences
- **DOI:** `10.1136/bmj.m1328`
- **PMCID:** `PMC7222643`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Living systematic review and critical appraisal with duplicate screening and data extraction (CHARMS checklist) and PROBAST risk-of-bias assessment; no causal identification strategy and no pooled meta-analysis
- **Generated At:** 2026-12-17 23:09:37 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 2 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 1 |
| Total Tickets | 3 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract (Results); Results, Introduction to model categories (sec13, sec18-sec20)] (Tables: Table 1, Table 2): The review included 51 studies describing 66 prediction models: 3 models for hospital admission in the general population (using proxy outcomes), 47 diagnostic models for detecting covid-19 (34 based on medical imaging), and 16 prognostic models for mortality, progression to severe disease, or length of hospital stay.
  > The review identified three models for predicting hospital admission from pneumonia and other events (as proxy outcomes for covid-19 pneumonia) in the general population; 47 diagnostic models for detecting covid-19 (34 were based on medical imaging); and 16 prognostic models for predicting mortality risk, progression to severe disease, or length of hospital stay.
- **`C2`** [Abstract (Results); Diagnostic models (sec19); Prognostic models (sec20); Table 1] (Tables: Table 1): Reported discrimination was often high: C index estimates ranged from 0.73 to 0.81 for general-population models, from 0.65 to more than 0.99 for diagnostic models, and from 0.85 to 0.99 for prognostic models, based on the strongest form of validation reported for each model.
  > C index estimates ranged from 0.73 to 0.81 in prediction models for the general population, from 0.65 to more than 0.99 in diagnostic models, and from 0.85 to 0.99 in prognostic models.
- **`C3`** [Abstract (Results); Risk of bias (sec21); Discussion (sec25)] (Tables: Table 1, Table 2): All included models were rated at high or unclear risk of bias, mainly because of non-representative selection of control patients, exclusion of patients who had not experienced the event of interest by the end of the study, high risk of model overfitting, and vague reporting; calibration was rarely assessed and most models lacked a description of the study population or intended use.
  > All models were rated at high or unclear risk of bias, mostly because of non-representative selection of control patients, exclusion of patients who had not experienced the event of interest by the end of the study, high risk of model overfitting, and vague reporting.
- **`C4`** [Abstract (Results); Diagnostic models (sec19); Prognostic models (sec20); Table 1] (Tables: Table 1): The most frequently reported predictors of covid-19 presence were age, body temperature, signs and symptoms, sex, blood pressure, and creatinine; the most frequently reported predictors of severe prognosis were age and features derived from computed tomography scans.
  > The most frequently reported predictors of presence of covid-19 included age, body temperature, signs and symptoms, sex, blood pressure, and creatinine. The most frequently reported predictors of severe prognosis in patients with covid-19 included age and features derived from computed tomography scans.
- **`C5`** [Abstract (Conclusion); Discussion (sec25); Implications for practice (sec28); Conclusion (sec29)] (Tables: Table 1, Table 2): Because the models are poorly reported, at high risk of bias, and their reported performance is probably optimistic, the authors do not recommend any of the 66 reported prediction models for use in current clinical practice.
  > Hence, we do not recommend any of these reported prediction models to be used in current practice.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_918296ccb3d3` | `sample_drift` | `HIGH` | sec:sec21 | max_N=78 | min_analysis_N=27 (-51, -65.4%) | Unexplained sample size drop from 78 (sec:sec21) to 27 (sec:sec21): drop of 51 observations (65.4%) with no nearby exclusion/attrition explanation. (`78 participants (sec:sec21) -> 27 participants (sec:sec21)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [LOW] Discussion says every model reported performance, but some reported none (`tkt_31263e6edc53`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the Discussion the review states that all models reported good to excellent predictive performance. That universal statement conflicts with the review's own Risk of bias section, which says three studies did not report predictive performance, and with Table 1, which lists performance as not reported for four models (including a length-of-hospital-stay model from Wang et al42, whose other diagnostic model did report performance). The error is localized wording overstatement: it does not change the high-risk-of-bias ratings or the recommendation against clinical use, but the Discussion sentence should have said that models which reported performance generally looked good.

**Evidence Anchors:**
- **Location:** Discussion (`text`)
> All models reported good to excellent predictive performance, but all were appraised to have high risk of bias
- **Location:** Risk of bias section (`text`)
> Three studies did not report the predictive performance of the developed model

**Math / Logic Trace:**

Universal claim 'all models reported performance' requires zero models/studies with missing performance. The Risk of bias section states three studies did not report performance, and Table 1 lists four models with performance 'Not reported' (Caramelo et al18, Lu et al19, Shi et al37, and the Wang et al42 length-of-hospital-stay model; Wang et al42 is not counted among the three wholly non-reporting studies because its separate diagnostic model did report performance). Three studies (four models) is greater than zero, so the universal Discussion statement is false as written.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the Discussion the review states that all models reported good to excellent predictive performance. That universal statement conflicts with the review's own Risk of bias section, which says three studies did not report predictive performance, and with Table 1, which lists performance as not reported for four models (including a length-of-hospital-stay model from Wang et al42, whose other diagnostic model did report performance). The error is localized wording overstatement: it does not change the high-risk-of-bias ratings or the recommendation against clinical use, but the Discussion sentence should have said that models which reported performance generally looked good.
  - **Anchor (Discussion, `text`):**
    > All models reported good to excellent predictive performance, but all were appraised to have high risk of bias
  - **Anchor (Risk of bias section, `text`):**
    > Three studies did not report the predictive performance of the developed model
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the full text and Table 1. The Discussion states that all models reported good to excellent predictive performance, but the Risk of bias section states that three studies did not report predictive performance, and Table 1 lists performance as Not reported for four models (Caramelo et al18, Lu et al19, Shi et al37, and the Wang et al42 length-of-hospital-stay model, whose separate diagnostic model did report). I found no qualifying footnote, limitation, appendix, or other passage that reconciles the universal Discussion wording. This is a minor wording overstatement: it does not change the high risk-of-bias ratings or the recommendation against clinical use.
  - **Anchor (Discussion (sec25), `text`):**
    > All models reported good to excellent predictive performance, but all were appraised to have high risk of bias
  - **Anchor (Risk of bias (sec21), `text`):**
    > Three studies did not report the predictive performance of the developed model

### [LOW] External validation count says six models, but only five are cited and accounted for (`tkt_9bf23fd01bd9`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Risk of bias section says nine models were developed and externally validated in the same study, then says six of these had unrepresentative external-validation datasets. Only five references are cited for that six, and the following sentences account for the rest of the nine as two with unclear representativeness (Gozes et al52 and Fu et al51) and two with probably unbiased but small datasets (Gong et al32 and Wang et al43). Five cited plus two plus two equals the stated total of nine; six plus two plus two would equal ten. This is a small counting slip in one sentence and does not affect the broader conclusion that external validation was scarce and often unrepresentative.

**Evidence Anchors:**
- **Location:** Risk of bias section (`text`)
> Nine models were developed and externally validated in the same study (in an independent dataset, excluding random training test splits and temporal splits).7
- **Location:** Risk of bias section (`text`)
> in six of these models, the datasets used for the external validation were not representative of the target population.7
- **Location:** Risk of bias section (`text`)
> Gozes and colleagues52 and Fu and colleagues51 had satisfactory predictive performance on an external validation set, but it is unclear how the data for the external validation were collected, and whether they are representative.
- **Location:** Risk of bias section (`text`)
> Gong and colleagues32 and Wang and colleagues43 obtained satisfactory discrimination on probably unbiased but small external validation datasets.

**Math / Logic Trace:**

Nine models are listed: references 7, 12, 25, 32, 42, 43, 51, 52, 59. The unrepresentative sentence cites only five references (7, 12, 25, 42, 59), not six. The next sentences classify references 51 and 52 as unclear whether representative (2) and references 32 and 43 as probably unbiased (2). With the cited five, 5 + 2 + 2 = 9, matching the total. With the claimed six, 6 + 2 + 2 = 10, exceeding the stated nine.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Risk of bias section says nine models were developed and externally validated in the same study, then says six of these had unrepresentative external-validation datasets. Only five references are cited for that six, and the following sentences account for the rest of the nine as two with unclear representativeness (Gozes et al52 and Fu et al51) and two with probably unbiased but small datasets (Gong et al32 and Wang et al43). Five cited plus two plus two equals the stated total of nine; six plus two plus two would equal ten. This is a small counting slip in one sentence and does not affect the broader conclusion that external validation was scarce and often unrepresentative.
  - **Anchor (Risk of bias section, `text`):**
    > Nine models were developed and externally validated in the same study (in an independent dataset, excluding random training test splits and temporal splits).7
  - **Anchor (Risk of bias section, `text`):**
    > in six of these models, the datasets used for the external validation were not representative of the target population.7
  - **Anchor (Risk of bias section, `text`):**
    > Gozes and colleagues52 and Fu and colleagues51 had satisfactory predictive performance on an external validation set, but it is unclear how the data for the external validation were collected, and whether they are representative.
  - **Anchor (Risk of bias section, `text`):**
    > Gong and colleagues32 and Wang and colleagues43 obtained satisfactory discrimination on probably unbiased but small external validation datasets.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the Risk of bias paragraph and cross-checked against Table 1. Nine models are listed as developed and externally validated in the same study, with references 7, 12, 25, 32, 42, 43, 51, 52 and 59. The next sentence claims six of these had non-representative external-validation datasets but cites only five references (7, 12, 25, 42 and 59). The following sentences classify references 51 and 52 as unclear whether representative and references 32 and 43 as probably unbiased, giving 5 + 2 + 2 = 9 with the cited five, whereas the claimed six would give 6 + 2 + 2 = 10. A possible double-counting defence does not rescue the sentence: Table 1 shows one externally validated model for each listed reference, and the second Wang et al42 model has validation and performance listed as Not reported, so it cannot supply a sixth externally validated non-representative model. No footnote or limitation reconciles the count. This remains a minor counting slip that does not affect the broader conclusion that external validation was scarce.
  - **Anchor (Risk of bias (sec21), `text`):**
    > Nine models were developed and externally validated in the same study (in an independent dataset, excluding random training test splits and temporal splits).7
  - **Anchor (Risk of bias (sec21), `text`):**
    > in six of these models, the datasets used for the external validation were not representative of the target population.7
  - **Anchor (Risk of bias (sec21), `text`):**
    > Gozes and colleagues52 and Fu and colleagues51 had satisfactory predictive performance on an external validation set, but it is unclear how the data for the external validation were collected, and whether they are representative.
  - **Anchor (Risk of bias (sec21), `text`):**
    > Gong and colleagues32 and Wang and colleagues43 obtained satisfactory discrimination on probably unbiased but small external validation datasets.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 1)

Preserved for precision auditing, false-positive analysis, and prompt tuning.

<details>
<summary>Expand 1 withdrawn ticket(s)</summary>

### [LOW] Risk-of-bias table has 52 rows for a stated 51 studies, with one study rated twice differently (`tkt_6f03c5c3951e`)

- **Verdict:** `WITHDRAWN`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 2 is described as covering 51 studies, but it contains 52 assessment rows. Wang et al42 appears twice, once in the diagnostic imaging group and once in the prognosis group, with different Predictor ratings (Unclear versus Low) and different Outcome ratings (Unclear versus Low). Because the text gives domain counts out of 51 studies, a reader counting table rows gets 52 rather than 51 and cannot tell from the table alone which Wang et al42 rating belongs in study-level totals. The quoted High counts in the text (24 for Participants, 6 for Predictors, and 18 for Outcome) still match both the row counts and the distinct-study counts, and every distinct study still has at least one High domain, so the overall high-risk conclusion is unchanged.

**Evidence Anchors:**
- **Location:** Table 2 caption (`table`)
> Table 2: Risk of bias assessment (using PROBAST) based on four domains across 51 studies that created prediction models for coronavirus disease 2019
- **Location:** Table 2, Diagnostic imaging row for Wang et al42 (`table`)
> Wang et al42 | Low | Unclear | Unclear | High
- **Location:** Table 2, Prognosis row for Wang et al42 (`table`)
> Wang et al42 | Low | Low | Low | High

**Math / Logic Trace:**

Counting the assessment rows in Table 2 gives 52 rows but only 51 distinct author labels. The sole duplicate is Wang et al42, rated Predictors Unclear and Outcome Unclear in its diagnostic imaging row, but Predictors Low and Outcome Low in its prognosis row. Row counts are Participants High 24, Predictors High 6, Outcome High 18, and Analysis High 51 rows. At distinct-study level the Analysis High count is 50, which matches the text statement that all but one study (Chaganti et al50) were High for Analysis. The table therefore mixes a 52-row presentation with 51-study denominators without explaining the duplicate.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 2 is described as covering 51 studies, but it contains 52 assessment rows. Wang et al42 appears twice, once in the diagnostic imaging group and once in the prognosis group, with different Predictor ratings (Unclear versus Low) and different Outcome ratings (Unclear versus Low). Because the text gives domain counts out of 51 studies, a reader counting table rows gets 52 rather than 51 and cannot tell from the table alone which Wang et al42 rating belongs in study-level totals. The quoted High counts in the text (24 for Participants, 6 for Predictors, and 18 for Outcome) still match both the row counts and the distinct-study counts, and every distinct study still has at least one High domain, so the overall high-risk conclusion is unchanged.
  - **Anchor (Table 2 caption, `table`):**
    > Table 2: Risk of bias assessment (using PROBAST) based on four domains across 51 studies that created prediction models for coronavirus disease 2019
  - **Anchor (Table 2, Diagnostic imaging row for Wang et al42, `table`):**
    > Wang et al42 | Low | Unclear | Unclear | High
  - **Anchor (Table 2, Prognosis row for Wang et al42, `table`):**
    > Wang et al42 | Low | Low | Low | High
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** The ticket overstates a justified table structure as an arithmetic error. Table 1 shows that Wang et al42 contributed two distinct models in different categories: a diagnostic model for covid-19 in inpatients with suspected covid-19 and a prognostic model for length of hospital stay in inpatients with confirmed covid-19, with different predictors. Table 2 is grouped by model category, so Wang et al42 legitimately appears once under Diagnostic imaging and once under Prognosis, with model-specific Predictor and Outcome ratings (Unclear/Unclear for the imaging diagnostic model and Low/Low for the prognostic model). The caption's reference to 51 studies correctly counts distinct studies represented, even though the grouped presentation has 52 category rows because one study contributes models to two categories. The quoted text totals are also unaffected by the duplicate, because Wang et al42 is not High in either differing domain, so the Participants/Predictors/Outcome High counts (24, 6 and 18) match under either counting. There is therefore no demonstrated numbering contradiction in the stated domain totals or in the overall high risk-of-bias conclusion.
  - **Anchor (Table 1, diagnostic model by Wang et al42, `table`):**
    > Wang et al42; data from China, inpatients with suspected covid-19; covid-19
  - **Anchor (Table 1, prognostic model by Wang et al42, `table`):**
    > Wang et al42; data from China, inpatients with confirmed covid-19; length of hospital stay
  - **Anchor (Table 2, Diagnostic imaging row for Wang et al42, `table`):**
    > Wang et al42 | Low | Unclear | Unclear | High
  - **Anchor (Table 2, Prognosis row for Wang et al42, `table`):**
    > Wang et al42 | Low | Low | Low | High
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `WITHDRAWN`
  - **Rationale:** WITHDRAWN. The Meta-Reviewer's Table 1 evidence genuinely invalidates my Round 1 arithmetic-error framing, as I verified independently. Table 1 lists Wang et al42 for two different models: a diagnostic model in inpatients with suspected covid-19, with predictors listed as 'Not applicable', and a prognostic model in inpatients with confirmed covid-19 predicting length of hospital stay, with predictors 'Age and CT features'. Table 2 is grouped by model category, so its two Wang et al42 rows (Predictors/Outcome Unclear/Unclear under Diagnostic imaging and Low/Low under Prognosis) are category-specific ratings for those distinct models, not a contradictory duplicate rating of one study model. The caption's reference to 51 studies counts distinct studies: the table has 52 category rows because one study contributed models to two categories. My new hardcoded recount (VerificationCommand, zero local file reads) confirms the text's distinct-study totals: High counts are 24 for Participants, 6 for Predictors and 18 for Outcome under both row and distinct-study counting, and 50 distinct studies (all but one) are High for Analysis, because Wang et al42 is not High in either differing domain. There is therefore no numbering contradiction in the stated domain totals or in the overall high risk-of-bias conclusion, and I withdraw this ticket as an overstated presentation complaint rather than a table arithmetic error.
  - **Anchor (Table 1, diagnostic model by Wang et al42, `table`):**
    > Wang et al42; data from China, inpatients with suspected covid-19; covid-19
  - **Anchor (Table 1, prognostic model by Wang et al42, `table`):**
    > Wang et al42; data from China, inpatients with confirmed covid-19; length of hospital stay
  - **Anchor (Table 1, Wang et al42 diagnostic model row (predictors and development sample size), `table`):**
    > covid-19 | Not applicable | 709 (560)
  - **Anchor (Table 1, Wang et al42 prognostic model row (predictors and development sample size), `table`):**
    > length of hospital stay | Age and CT features | 301 (not applicable)
  - **Anchor (Table 2, Diagnostic imaging row for Wang et al42, `table`):**
    > Wang et al42 | Low | Unclear | Unclear | High
  - **Anchor (Table 2, Prognosis row for Wang et al42, `table`):**
    > Wang et al42 | Low | Low | Low | High
  - **Anchor (Table 2 caption, `table`):**
    > Table 2: Risk of bias assessment (using PROBAST) based on four domains across 51 studies that created prediction models for coronavirus disease 2019
  - **Anchor (Risk of bias section (sec21), `text`):**
    > Twenty four of the 51 studies had a high risk of bias for the participants domain (table 2)
  - **Verification Command (`analysis`):** `python3 - <<'PY'
from collections import Counter
# Hardcoded Table 2 assessment rows (Authors, Participants, Predictors, Outcome, Analysis),
# transcribed from Table 2 of the paper. Footnote symbols * and dagger are stripped for counting.
rows = [('DeCaprio et al8', 'High', 'Low', 'High', 'High'), ('Feng et al10', 'Low', 'Unclear', 'High', 'High'), ('Lopez-Rincon et al35', 'Unclear', 'Low', 'Low', 'High'), ('Meng et al12', 'High', 'Low', 'High', 'High'), ('Song et al30', 'High', 'Unclear', 'Low', 'High'), ('Yu et al24', 'Unclear', 'Unclear', 'Unclear', 'High'), ('Martin et al41', 'High', 'High', 'High', 'High'), ('Sun et al40', 'Low', 'Low', 'Unclear', 'High'), ('Wang et al43', 'Low', 'Unclear', 'Unclear', 'High'), ('Wu et al45', 'High', 'Unclear', 'Low', 'High'), ('Zhou et al46', 'Unclear', 'Low', 'High', 'High'), ('Barstugan et al31', 'Unclear', 'Unclear', 'Unclear', 'High'), ('Chen et al26', 'High', 'Unclear', 'Low', 'High*'), ('Gozes et al25', 'Unclear', 'Unclear', 'High', 'High'), ('Jin et al11', 'High', 'Unclear', 'Unclear', 'High†'), ('Jin et al33', 'High', 'Unclear', 'High', 'High*'), ('Li et al34', 'Low', 'Unclear', 'Low', 'High'), ('Shan et al28', 'Unclear', 'Unclear', 'High', 'High†'), ('Shi et al36', 'High', 'Unclear', 'Low', 'High'), ('Wang et al29', 'High', 'Unclear', 'Low', 'High'), ('Xu et al27', 'High', 'Unclear', 'High', 'High'), ('Song et al23', 'Unclear', 'Unclear', 'Low', 'High'), ('Zheng et al38', 'Unclear', 'Unclear', 'High', 'High'), ('Abbas et al47', 'High', 'Unclear', 'Unclear', 'High'), ('Apostolopoulos et al48', 'High', 'Unclear', 'High', 'High'), ('Bukhari et al49', 'Unclear', 'Unclear', 'Unclear', 'High'), ('Chaganti et al50', 'High', 'Unclear', 'Low', 'Unclear'), ('Chowdhury et al39', 'High', 'Unclear', 'Unclear', 'High'), ('Fu et al51', 'High', 'Unclear', 'Unclear', 'High'), ('Gozes et al52', 'High', 'Unclear', 'Unclear', 'High'), ('Imran et al53', 'High', 'Unclear', 'Unclear', 'High*'), ('Li et al54', 'Low', 'Low', 'Unclear', 'High'), ('Li et al55', 'High', 'Unclear', 'High', 'High*'), ('Hassanien et al56', 'Unclear', 'Unclear', 'Unclear', 'High*'), ('Tang et al57', 'Unclear', 'Unclear', 'High', 'High'), ('Wang et al42', 'Low', 'Unclear', 'Unclear', 'High'), ('Zhang et al58', 'High', 'Unclear', 'High', 'High'), ('Zhou et al59', 'High', 'Unclear', 'High', 'High*'), ('Bai et al9', 'Low', 'Unclear', 'Unclear', 'High'), ('Caramelo et al18', 'High', 'High', 'High', 'High'), ('Gong et al32', 'Low', 'Unclear', 'Unclear', 'High'), ('Lu et al19', 'Low', 'Low', 'Low', 'High'), ('Qi et al20', 'Unclear', 'Low', 'Low', 'High'), ('Shi et al37', 'High', 'High', 'High', 'High'), ('Xie et al7', 'Low', 'Low', 'Low', 'High'), ('Yan et al21', 'Low', 'High', 'Low', 'High'), ('Yuan et al22', 'Low', 'High', 'Low', 'High'), ('Huang et al60', 'Unclear', 'Unclear', 'Unclear', 'High'), ('Pourhomayoun et al61', 'Low', 'Low', 'Unclear', 'High'), ('Sarkar et al44', 'High', 'High', 'High', 'High'), ('Wang et al42', 'Low', 'Low', 'Low', 'High'), ('Zeng et al62', 'Low', 'Low', 'Low', 'High')]
def clean(v):
    return v.rstrip("*\u2020")
domains = ["participants", "predictors", "outcome", "analysis"]
print(f"table2_rows={len(rows)}")
print(f"distinct_studies={len(set(r[0] for r in rows))}")
print(f"duplicate_studies={[a for a, c in Counter(r[0] for r in rows).items() if c > 1]}")
distinct_high = {}
for idx, name in enumerate(domains, start=1):
    row_high = sum(1 for r in rows if clean(r[idx]) == "High")
    distinct_high[name] = len(set(r[0] for r in rows if clean(r[idx]) == "High"))
    print(f"{name}_high_rows={row_high} distinct_studies_with_any_high={distinct_high[name]}")
wang = [r for r in rows if r[0] == "Wang et al42"]
print(f"wang_et_al42_table2_rows={wang}")
print(f"wang_differing_domains_any_high={any(clean(r[2]) == 'High' or clean(r[3]) == 'High' for r in wang)}")
# Hardcoded Table 1 entries for Wang et al42: (setting/outcome, predictors in final model)
wang_table1 = [
    ("inpatients with suspected covid-19; covid-19", "Not applicable"),
    ("inpatients with confirmed covid-19; length of hospital stay", "Age and CT features"),
]
print(f"wang_et_al42_table1_models={wang_table1}")
print(f"wang_table1_models_distinct={len(set(wang_table1)) == len(wang_table1)}")
expected_distinct_high = {"participants": 24, "predictors": 6, "outcome": 18, "analysis": 50}
print(f"text_distinct_high_counts_match={distinct_high == expected_distinct_high}")

PY` (exit `0` — table2_rows=52
distinct_studies=51
duplicate_studies=['Wang et al42']
participants_high_rows=24 distinct_studies_with_any_high=24
predictors_high_rows=6 distinct_studies_with_any_high=6
outcome_high_rows=18 distinct_studies_with_any_high=18
analysis_high_rows=51 distinct_studies_with_any_high=50
wang_et_al42_table2_rows=[('Wang et al42', 'Low', 'Unclear', 'Unclear', 'High'), ('Wang et al42', 'Low', 'Low', 'Low', 'High')]
wang_differing_domains_any_high=False
wang_et_al42_table1_models=[('inpatients with suspected covid-19; covid-19', 'Not applicable'), ('inpatients with confirmed covid-19; length of hospital stay', 'Age and CT features')]
wang_table1_models_distinct=True
text_distinct_high_counts_match=True)

</details>
