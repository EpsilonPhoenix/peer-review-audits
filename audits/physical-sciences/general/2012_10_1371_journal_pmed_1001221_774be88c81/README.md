# Audit Report: Reporting and Methods in Clinical Prediction Research: A Systematic Review

## Executive Summary

- **Paper ID:** `10_1371_journal_pmed_1001221_774be88c81`
- **Status:** `completed`
- **Authors:** Walter Bouwmeester, Nicolaas P. A. Zuithoff, Susan Mallett, Mirjam I. Geerlings, Yvonne Vergouwe, Ewout Willem Steyerberg, Douglas G. Altman, Karel G.M. Moons
- **Year:** 2012
- **Venue:** PLoS Medicine
- **Discipline:** Physical Sciences
- **DOI:** `10.1371/journal.pmed.1001221`
- **PMCID:** `PMC3358324`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Hand-searched systematic review of 2008 articles across 6 high-impact general medical journals (NEJM, Lancet, JAMA, Annals of Internal Medicine, BMJ, PLoS Medicine), extracting reporting and methodological quality items across 71 included multivariable clinical prediction studies (135 models).
- **Generated At:** 2026-12-28 22:17:31 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 2 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 2 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Results (sec:s3, sec:s3b) and Table 1] (Tables: pmed_1001221_t001): Of 1,204 hand-searched articles published in six high-impact general medical journals in 2008, 71 multivariable prediction studies (135 models) met inclusion criteria: 51 predictor finding, 11 model development without external validation, 3 with external validation, 3 external validation, and 3 impact studies.
  > We identified 1,204 articles by hand searching, of which 71 met the inclusion criteria (Figure 1 and Text S2).
- **`C2`** [Results / Statistical Power (sec:s3g) and Table 5] (Tables: pmed_1001221_t005): Among predictor finding and model development studies (124 models), the text reports statistical power >10 events per variable in 84 (11+60+1+13) models based on final predictors, and <10 EPV in 50% (n=21) of models that reported candidate predictors.
  > Based on the former, as expected, the statistical power was indeed >10 events per variable in 84 (11+60+1+13) of the 124 (96+28) models fitted in these studies.
- **`C3`** [Results / Selection of Candidate and Final Predictors (sec:s3h) and Table 6] (Tables: pmed_1001221_t006): The text states that predictor selection methods within multivariable models were not described in 19% of studies, whereas Table 6 lists 29% (n=19/65).
  > The method of selection of predictors within multivariable models was not described in 19% of the studies.
- **`C4`** [Results / Missing Values (sec:s3i) and Table 7] (Tables: pmed_1001221_t007): Complete case analysis was used in the majority of studies (65%, 45/69 in Table 7), while multiple imputation was reported in 8% of studies in prose (7%, 5/69 in Table 7) and the missing indicator method in 13% (9/69).
  > multiple imputation, the most rigorous strategy for dealing with missing values, was used in only 8% of all studies.
- **`C5`** [Results / Model Performance (sec:s3k) and Table 9] (Tables: pmed_1001221_t009): Internal validation was performed in 33% (n=5) of the 14 model development studies, and discrimination (C-statistic/AUC-ROC) was reported in 80% (12/15) of development and external validation studies combined.
  > Internal validation was performed in 33% (n = 5) of the 14 model development studies, and external validation in only four studies.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_64dffd8f433d` | `sample_drift` | `HIGH` | sec:s3b | max_N=100 | min_analysis_N=11 (-89, -89.0%) | Unexplained sample size drop from 100 (sec:s3g) to 11 (sec:s3b): drop of 89 observations (89.0%) with no nearby exclusion/attrition explanation. (`100 participants (sec:s3g) -> n = 11 (sec:s3b)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [MEDIUM] Multiple arithmetic, row-sum, and prose-vs-table errors in Table 6 (predictor selection) (`tkt_69c907cfccec`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Table 6 and Results (Selection of Candidate and Final Predictors): (1) prose states 'The method of selection of predictors within multivariable models was not described in 19% of the studies', whereas Table 6 reports 29% (n=19/65 = 29.2%), confusing the count n=19 with a percentage; (2) for Bayesian Information Criterion in Primary Aim (n=48, selection subset n=35), Table 6 prints '2; 6 (1)', but 1/35 = 2.86% (rounds to 3%, not 6%); (3) for Change in C-statistic, Primary=5 and Secondary=0 sum to 5, yet the Total column prints '9; 13 (6)'; (4) footnote e refers to '48 predictor finding studies, 17 model development studies' instead of the column headers Primary Aim (n=48) and Secondary Aim (n=17).

**Evidence Anchors:**
- **Location:** Results / Selection of Candidate and Final Predictors (`text`, file `parsed/paper.md`)
> The method of selection of predictors within multivariable models was not described in 19% of the studies.
- **Location:** Table 6 (`table`, file `parsed/tables/pmed_1001221_t006.json`)
> Bayesian Information Criterion | 2; 6 (1) | 6; 9 (1) | 3; 4 (2)
- **Location:** Table 6 (`table`, file `parsed/tables/pmed_1001221_t006.json`)
> Change in C-statistic | 10; 14 (5) | 0; 0 (0) | 9; 13 (6)

**Math / Logic Trace:**

19/65 = 29.23% (prose says 19%, Table 6 says 29% (19)). BIC primary: 1/48 = 2.08% (2%), 1/35 = 2.86% (~3%, Table 6 says 6%). Change in C-stat: 5 + 0 = 5 (5/65 = 7.69%, 5/46 = 10.87%) != Total 6 (6/65 = 9.23%, 6/46 = 13.04%). None alter the qualitative finding that multivariable selection is poorly reported.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_table6.py
```
- **Observed Summary:** 19/65=29.23% (prose 19%); BIC primary 1/35=2.86% (table 6%); C-stat 5+0=5 (table total 6).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 6 and Results (Selection of Candidate and Final Predictors): (1) prose states 'The method of selection of predictors within multivariable models was not described in 19% of the studies', whereas Table 6 reports 29% (n=19/65 = 29.2%), confusing the count n=19 with a percentage; (2) for Bayesian Information Criterion in Primary Aim (n=48, selection subset n=35), Table 6 prints '2; 6 (1)', but 1/35 = 2.86% (rounds to 3%, not 6%); (3) for Change in C-statistic, Primary=5 and Secondary=0 sum to 5, yet the Total column prints '9; 13 (6)'; (4) footnote e refers to '48 predictor finding studies, 17 model development studies' instead of the column headers Primary Aim (n=48) and Secondary Aim (n=17).
  - **Anchor (Results / Selection of Candidate and Final Predictors, `text`, `parsed/paper.md`):**
    > The method of selection of predictors within multivariable models was not described in 19% of the studies.
  - **Anchor (Table 6, `table`, `parsed/tables/pmed_1001221_t006.json`):**
    > Bayesian Information Criterion | 2; 6 (1) | 6; 9 (1) | 3; 4 (2)
  - **Anchor (Table 6, `table`, `parsed/tables/pmed_1001221_t006.json`):**
    > Change in C-statistic | 10; 14 (5) | 0; 0 (0) | 9; 13 (6)
  - **Verification Command (`analysis`):** `python3 verify_table6.py` (exit `0` — 19/65=29.23% (prose 19%); BIC primary 1/35=2.86% (table 6%); C-stat 5+0=5 (table total 6).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 6 and Results (Selection of Candidate and Final Predictors): 19/65 = 29.23% (prose misstates as 19%), BIC Primary subset 1/35 = 2.86% (table reports 6%), Change in C-statistic 5+0=5 (table Total reports 6; 9; 13), and footnote e mislabels columns as predictor finding/model development rather than primary/secondary aim. Confirmed at minor impact.
  - **Anchor (Results / Selection of Candidate and Final Predictors, `text`, `parsed/paper.md`):**
    > The method of selection of predictors within multivariable models was not described in 19% of the studies.
  - **Anchor (Table 6, `table`, `parsed/tables/pmed_1001221_t006.json`):**
    > Change in C-statistic | 10; 14 (5) | 0; 0 (0) | 9; 13 (6)
  - **Verification Command (`analysis`):** `python3 verify_table6.py` (exit `0` — Confirmed: 19/65=29.23% vs prose 19%; BIC 1/35=2.86% vs table 6%; C-stat 5+0=5 vs table 6.)

### [LOW] Minor arithmetic and denominator inconsistencies across Tables 3, 5, 7, and 9 and Results prose (`tkt_e48342159da3`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Four localized arithmetic/denominator errors occur in the descriptive summaries: (1) Statistical Power prose writes '84 (11+60+1+13)' models, but 11+60+1+13 = 85; (2) Table 3 divides Continuous (6/68=9%), Binary (23/68=34%), and Categorical (8/68=12%) by N=68, but divides Time to event (30) by 63 (30/63=47.6%->48%, vs 30/68=44.1%); (3) Table 7 reports Primary Aim 'Not reported or unclear' as '35 (18)' where 18/48=37.5%, and Missing Values prose cites multiple imputation as '8%' vs Table 7 '7% (5)' (5/69=7.25%); (4) Model Performance prose states 'Internal validation was performed in 33% (n=5) of the 14 model development studies' (5/14=35.7%; 33.3% uses denominator 15 from Table 9).

**Evidence Anchors:**
- **Location:** Results / Statistical Power (`text`, file `parsed/paper.md`)
> Based on the former, as expected, the statistical power was indeed >10 events per variable in 84 (11+60+1+13) of the 124 (96+28) models fitted in these studies.
- **Location:** Table 3 (`table`, file `parsed/tables/pmed_1001221_t003.json`)
> Time to event | 48 (30)
- **Location:** Results / Model Performance (`text`, file `parsed/paper.md`)
> Internal validation was performed in 33% (n = 5) of the 14 model development studies, and external validation in only four studies.

**Math / Logic Trace:**

11+60+1+13 = 85 (not 84). Table 3: 6/68=8.8%, 23/68=33.8%, 8/68=11.8%, vs 30/68=44.1% (reported 48% = 30/63). Table 7: 18/48=37.5% (reported 35%); 5/69=7.25% (Table 7: 7%, prose: 8%). Table 9 / prose: 5/14=35.7% (reported 33% = 5/15). All errors are 1-4 percentage points or 1 count and do not alter the paper's substantive conclusions.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_tables_3_5_7_9.py
```
- **Observed Summary:** 11+60+1+13=85 (prose 84); Table 3 30/68=44.1% vs 30/63=47.6%; Table 7 18/48=37.5% (rep 35%), MI 7.25% (prose 8%); 5/14=35.7% vs 5/15=33.3%.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Four localized arithmetic/denominator errors occur in the descriptive summaries: (1) Statistical Power prose writes '84 (11+60+1+13)' models, but 11+60+1+13 = 85; (2) Table 3 divides Continuous (6/68=9%), Binary (23/68=34%), and Categorical (8/68=12%) by N=68, but divides Time to event (30) by 63 (30/63=47.6%->48%, vs 30/68=44.1%); (3) Table 7 reports Primary Aim 'Not reported or unclear' as '35 (18)' where 18/48=37.5%, and Missing Values prose cites multiple imputation as '8%' vs Table 7 '7% (5)' (5/69=7.25%); (4) Model Performance prose states 'Internal validation was performed in 33% (n=5) of the 14 model development studies' (5/14=35.7%; 33.3% uses denominator 15 from Table 9).
  - **Anchor (Results / Statistical Power, `text`, `parsed/paper.md`):**
    > Based on the former, as expected, the statistical power was indeed >10 events per variable in 84 (11+60+1+13) of the 124 (96+28) models fitted in these studies.
  - **Anchor (Table 3, `table`, `parsed/tables/pmed_1001221_t003.json`):**
    > Time to event | 48 (30)
  - **Anchor (Results / Model Performance, `text`, `parsed/paper.md`):**
    > Internal validation was performed in 33% (n = 5) of the 14 model development studies, and external validation in only four studies.
  - **Verification Command (`analysis`):** `python3 verify_tables_3_5_7_9.py` (exit `0` — 11+60+1+13=85 (prose 84); Table 3 30/68=44.1% vs 30/63=47.6%; Table 7 18/48=37.5% (rep 35%), MI 7.25% (prose 8%); 5/14=35.7% vs 5/15=33.3%.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified every discrepancy across Tables 3, 5, 7, and 9: 11+60+1+13 = 85 (not 84); Table 3 Time to event divides 30 by 63 (47.6%->48%) instead of 68 (44.1%) used by other rows; Table 7 Primary Not reported or unclear 18/48 = 37.5% (reported 35%) and MI prose 8% vs Table 7 7% (5/69 = 7.25%); internal validation 5/14 = 35.7% (prose says 33%, which corresponds to 5/15). All localized minor errors; main conclusions unchanged.
  - **Anchor (Results / Statistical Power, `text`, `parsed/paper.md`):**
    > Based on the former, as expected, the statistical power was indeed >10 events per variable in 84 (11+60+1+13) of the 124 (96+28) models fitted in these studies.
  - **Anchor (Results / Model Performance, `text`, `parsed/paper.md`):**
    > Internal validation was performed in 33% (n = 5) of the 14 model development studies, and external validation in only four studies.
  - **Verification Command (`analysis`):** `python3 verify_tables_3_5_7_9.py` (exit `0` — Confirmed: 11+60+1+13=85; 30/68=44.1% vs 30/63=47.6%; 18/48=37.5% vs 35%; 5/14=35.7% vs 5/15=33.3%.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
