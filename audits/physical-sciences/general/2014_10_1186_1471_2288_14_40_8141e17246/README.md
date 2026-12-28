# Audit Report: External validation of multivariable prediction models: a systematic review of methodological conduct and reporting

## Executive Summary

- **Paper ID:** `10_1186_1471_2288_14_40_8141e17246`
- **Status:** `completed`
- **Authors:** Gary S. Collins, Joris A. H. de Groot, Susan J. Dutton, Omar Omar, Milensu Shanyinde, Abdelouahid Tajar, Merryn Voysey, Rose M. Wharton, Ly‐Mee Yu, Karel G.M. Moons, Douglas G. Altman
- **Year:** 2014
- **Venue:** BMC Medical Research Methodology
- **Discipline:** Physical Sciences
- **DOI:** `10.1186/1471-2288-14-40`
- **PMCID:** `PMC3999945`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Systematic review of published external validation studies (2010 PubMed core clinical journals, n=78 articles evaluating 120 multivariable prediction models)
- **Generated At:** 2026-12-28 22:11:08 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 3 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 3 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Results, paragraphs 1-4; Table 1] (Tables: Table 1): From 11,826 retrieved PubMed articles, 78 articles evaluating 120 prediction models were included: 33 combined development+validation articles and 45 external validation-only articles (reported as 67 models in Results vs. 68 in Table 1).
  > Forty-five articles (45/78; 58% 95% CI to 46% to 69%) described the evaluation (only) of 67 existing published prediction models (Table 1). Of these, 30 evaluated only a single model, whilst ten studies evaluated two models, four studies evaluated three models, and one study evaluated five prediction models.
- **`C2`** [Abstract; Results (Model presentation; Model validation: study design); Table 2] (Tables: Table 2): The Abstract reports that 16% of articles failed to report outcome events in validation datasets and 57% of models were presented and evaluated as simplified scoring systems, whereas Results/Table 2 report 16/78 articles (21%) missing events and 62/120 models (52%) as simplified scoring systems.
  > Fifty-seven percent of the prediction models were presented and evaluated as simplified scoring systems. Sixteen percent of articles failed to report the number of outcome events in the validation datasets.
- **`C3`** [Results (Model validation: handling of missing data); Table 3] (Tables: Table 3): Forty-two studies (54%) made no explicit mention of missing data, 50 (64%) explicitly or implicitly conducted complete-case analyses, and Results reports 7 studies used multiple imputation while Table 3 counts 2 + 7 = 9 validation studies.
  > Seven studies used multiple imputation to replace missing values.
- **`C4`** [Abstract; Results (Model validation: model performance measures); Table 4] (Tables: Table 4): Fifty-three articles (68%) did not report evaluating calibration (Abstract: 67%); Results says 15 studies (15/78; 21%) calculated the Hosmer-Lemeshow test, whereas Table 4 lists 16 (21%) including one Grønnesby-Borgan test.
  > Fifteen studies (15/78; 21%; 95% CI 12% to 30%) calculated the Hosmer-Lemeshow goodness-of-fit test, and only 11 studies (11/78; 14% 95% CI 8% to 24%) presented a calibration plot.
- **`C5`** [Results (para 1; Model validation: study design); Discussion (paras 3, 6)]: The term 'validation' or 'validity' appeared in the title of 21/78 articles (27%) in Results, vs. 24% in Discussion; and datasets with <100 events are reported as 48% in Results vs. 46% in Discussion.
  > Twenty-one articles (21/78; 27%; 95% CI 18% to 38%) had the term ‘validation’ or ‘validity’ in the title of the article

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_b96a3dd9e303` | `sample_drift` | `HIGH` | document | max_N=120 | min_analysis_N=18 (-102, -85.0%) | Unexplained sample size drop from 120 (document) to 18 (document): drop of 102 observations (85.0%) with no nearby exclusion/attrition explanation. (`n = 120 (document) -> n = 18 (document)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [MEDIUM] Abstract confuses count (16 articles) with percentage (16%) for missing outcome events (`tkt_20eaa8293c1d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The Abstract states that 'Sixteen percent of articles failed to report the number of outcome events in the validation datasets.' However, the Results section and Table 2 show that 16 out of 78 articles (20.5%, reported as 21%) failed to report outcome events (7 of 33 development+validation articles and 9 of 45 validation-only articles). The Abstract appears to have transcribed the raw count (16) as a percentage (16%).

**Evidence Anchors:**
- **Location:** Abstract, Results (`text`, file `parsed/paper.md`)
> Sixteen percent of articles failed to report the number of outcome events in the validation datasets.
- **Location:** Results (Model validation: study design) (`text`, file `parsed/paper.md`)
> 16 articles (16/78; 21% 95% CI 13% to 31%) failed to report the number of events in the validation datasets, see Table 2.

**Math / Logic Trace:**

Table 2 validation columns report events in 26/33 (79%) dev+val articles and 36/45 (80%) val-only articles. Missing count = (33 - 26) + (45 - 36) = 7 + 9 = 16 articles. 16 / 78 = 20.51% (rounds to 21%), not 16%.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_events_pct.py
```
- **Observed Summary:** 16 / 78 = 20.51% (rounds to 21%), contradicting Abstract's 16%.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The Abstract states that 'Sixteen percent of articles failed to report the number of outcome events in the validation datasets.' However, the Results section and Table 2 show that 16 out of 78 articles (20.5%, reported as 21%) failed to report outcome events (7 of 33 development+validation articles and 9 of 45 validation-only articles). The Abstract appears to have transcribed the raw count (16) as a percentage (16%).
  - **Anchor (Abstract, Results, `text`, `parsed/paper.md`):**
    > Sixteen percent of articles failed to report the number of outcome events in the validation datasets.
  - **Anchor (Results (Model validation: study design), `text`, `parsed/paper.md`):**
    > 16 articles (16/78; 21% 95% CI 13% to 31%) failed to report the number of events in the validation datasets, see Table 2.
  - **Verification Command (`analysis`):** `python3 verify_events_pct.py` (exit `0` — 16 / 78 = 20.51% (rounds to 21%), contradicting Abstract's 16%.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Results and Table 2: (33-26) + (45-36) = 16 articles failed to report outcome events, which is 16/78 = 20.51% (reported as 21% in Results), not 16% as stated in the Abstract. No footnote or explanation resolves this count-vs-percentage error.
  - **Anchor (Abstract, Results, `text`, `parsed/paper.md`):**
    > Sixteen percent of articles failed to report the number of outcome events in the validation datasets.
  - **Verification Command (`analysis`):** `python3 verify_events_pct.py` (exit `0` — 16/78 = 20.51% (21%), confirming count-vs-percentage error in Abstract.)

### [LOW] Abstract reports 57% simplified scoring systems vs. 52% (62/120) in Results (`tkt_6ba8b19cafa3`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The Abstract reports that 'Fifty-seven percent of the prediction models were presented and evaluated as simplified scoring systems.' In contrast, the Results section ('Model presentation (development) & evaluation (validation)') reports 62/120 models (52%; 95% CI 42% to 61%). The 57% figure matches Table 1's percentage for 'External validation only' models (68/120 = 56.7%), suggesting a cross-reference slip.

**Evidence Anchors:**
- **Location:** Abstract, Results (`text`, file `parsed/paper.md`)
> Fifty-seven percent of the prediction models were presented and evaluated as simplified scoring systems.
- **Location:** Results (Model presentation (development) & evaluation (validation)) (`text`, file `parsed/paper.md`)
> Sixty-two of the models evaluated (62/120; 52%; 95% CI 42% to 61%) were presented in the original development articles as simplified scoring systems

**Math / Logic Trace:**

62 / 120 = 51.67% (rounds to 52%), a 5 percentage-point gap from the Abstract's 57%. (Note: Table 1 lists 68/120 = 56.67% ≈ 57% for external-validation-only models.)

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_hl_and_mi.py
```
- **Observed Summary:** 62/120 = 51.67% (rounds to 52%), vs. Abstract 57%.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The Abstract reports that 'Fifty-seven percent of the prediction models were presented and evaluated as simplified scoring systems.' In contrast, the Results section ('Model presentation (development) & evaluation (validation)') reports 62/120 models (52%; 95% CI 42% to 61%). The 57% figure matches Table 1's percentage for 'External validation only' models (68/120 = 56.7%), suggesting a cross-reference slip.
  - **Anchor (Abstract, Results, `text`, `parsed/paper.md`):**
    > Fifty-seven percent of the prediction models were presented and evaluated as simplified scoring systems.
  - **Anchor (Results (Model presentation (development) & evaluation (validation)), `text`, `parsed/paper.md`):**
    > Sixty-two of the models evaluated (62/120; 52%; 95% CI 42% to 61%) were presented in the original development articles as simplified scoring systems
  - **Verification Command (`analysis`):** `python3 verify_hl_and_mi.py` (exit `0` — 62/120 = 51.67% (rounds to 52%), vs. Abstract 57%.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified: Abstract states 57% of prediction models were presented and evaluated as simplified scoring systems, whereas Results states 62/120 = 51.67% (52%). No explanation reconciles this 5 pp gap (57% matches Table 1's 68/120 external-validation-only share).
  - **Anchor (Results (Model presentation (development) & evaluation (validation)), `text`, `parsed/paper.md`):**
    > Sixty-two of the models evaluated (62/120; 52%; 95% CI 42% to 61%) were presented in the original development articles as simplified scoring systems

### [LOW] Internal count discrepancies: validation-only models (67 vs. 68), multiple imputation (7 vs. 9), and Hosmer-Lemeshow (15/78 = 19% vs. 16/78 = 21%) (`tkt_f57e20dec931`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Three localized count discrepancies exist between the Results prose and Tables 1, 3, and 4: (1) Results states 45 validation-only articles evaluated 67 models (explicit breakdown 30×1 + 10×2 + 4×3 + 1×5 = 67), whereas Table 1 lists 68 models (sum 14 + 38 + 68 = 120); (2) Results states 'Seven studies used multiple imputation', whereas Table 3's two validation columns sum to 2 + 7 = 9 studies; (3) Results reports 'Fifteen studies (15/78; 21%)' for the Hosmer-Lemeshow test, whereas 15/78 = 19.2% and Table 4 lists 16 (21%) including one Grønnesby-Borgan test. Additionally, Discussion cites 24% with 'validation' in the title (vs. 21/78 = 27% in Results) and 46% of datasets with <100 events (vs. 48% in Results).

**Evidence Anchors:**
- **Location:** Results, paragraph 3 (`text`, file `parsed/paper.md`)
> Forty-five articles (45/78; 58% 95% CI to 46% to 69%) described the evaluation (only) of 67 existing published prediction models (Table 1). Of these, 30 evaluated only a single model, whilst ten studies evaluated two models, four studies evaluated three models, and one study evaluated five prediction models.
- **Location:** Results (Model validation: handling of missing data) (`text`, file `parsed/paper.md`)
> Seven studies used multiple imputation to replace missing values.
- **Location:** Results (Model validation: model performance measures) (`text`, file `parsed/paper.md`)
> Fifteen studies (15/78; 21%; 95% CI 12% to 30%) calculated the Hosmer-Lemeshow goodness-of-fit test

**Math / Logic Trace:**

1) 30*1 + 10*2 + 4*3 + 1*5 = 67 models vs. Table 1 row 'External validation only' = 68 models (14+38+68 = 120). 2) Table 3 validation columns: 2 (dev+val) + 7 (val-only) = 9 studies vs. Results 'Seven studies'. 3) 15/78 = 19.23% (not 21%); 16/78 = 20.51% (21%), matching Table 4's '16 (21)'.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_model_counts.py
```
- **Observed Summary:** Results breakdown = 67 models across 45 articles; Table 1 = 68 models (column sum 120).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Three localized count discrepancies exist between the Results prose and Tables 1, 3, and 4: (1) Results states 45 validation-only articles evaluated 67 models (explicit breakdown 30×1 + 10×2 + 4×3 + 1×5 = 67), whereas Table 1 lists 68 models (sum 14 + 38 + 68 = 120); (2) Results states 'Seven studies used multiple imputation', whereas Table 3's two validation columns sum to 2 + 7 = 9 studies; (3) Results reports 'Fifteen studies (15/78; 21%)' for the Hosmer-Lemeshow test, whereas 15/78 = 19.2% and Table 4 lists 16 (21%) including one Grønnesby-Borgan test. Additionally, Discussion cites 24% with 'validation' in the title (vs. 21/78 = 27% in Results) and 46% of datasets with <100 events (vs. 48% in Results).
  - **Anchor (Results, paragraph 3, `text`, `parsed/paper.md`):**
    > Forty-five articles (45/78; 58% 95% CI to 46% to 69%) described the evaluation (only) of 67 existing published prediction models (Table 1). Of these, 30 evaluated only a single model, whilst ten studies evaluated two models, four studies evaluated three models, and one study evaluated five prediction models.
  - **Anchor (Results (Model validation: handling of missing data), `text`, `parsed/paper.md`):**
    > Seven studies used multiple imputation to replace missing values.
  - **Anchor (Results (Model validation: model performance measures), `text`, `parsed/paper.md`):**
    > Fifteen studies (15/78; 21%; 95% CI 12% to 30%) calculated the Hosmer-Lemeshow goodness-of-fit test
  - **Verification Command (`analysis`):** `python3 verify_model_counts.py` (exit `0` — Results breakdown = 67 models across 45 articles; Table 1 = 68 models (column sum 120).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** All three internal count discrepancies between Results prose and Tables 1, 3, and 4 are independently confirmed: (1) 30*1+10*2+4*3+1*5 = 67 validation-only models vs. 68 in Table 1; (2) 2+7 = 9 validation studies using multiple imputation in Table 3 vs. 7 in Results; (3) 15/78 = 19.23% in Results text labeled '21%' vs. 16/78 = 20.51% (21%) in Table 4 (footnote 7 notes 1 Grønnesby-Borgan test). None undermine the paper's overarching conclusion that external validation reporting is poor.
  - **Anchor (Results (Model validation: model performance measures), `text`, `parsed/paper.md`):**
    > Fifteen studies (15/78; 21%; 95% CI 12% to 30%) calculated the Hosmer-Lemeshow goodness-of-fit test
  - **Verification Command (`analysis`):** `python3 verify_model_counts.py` (exit `0` — Results breakdown = 67 models across 45 articles vs. Table 1 = 68 models.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
