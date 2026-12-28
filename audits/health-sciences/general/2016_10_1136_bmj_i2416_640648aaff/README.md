# Audit Report: Prediction models for cardiovascular disease risk in the general population: systematic review

## Executive Summary

- **Paper ID:** `10_1136_bmj_i2416_640648aaff`
- **Status:** `completed`
- **Authors:** Johanna AAG Damen, Lotty Hooft, Ewoud Schuit, Thomas P. A. Debray, Gary S. Collins, Ioanna Tzoulaki, Camille M. Lassale, George C.M. Siontis, Virginia Chiocchia, Corran Roberts, Michael Maia Schlüssel, Stephen Gerry, James A Black, Pauline Heus, Yvonne T. van der Schouw, Linda M. Peelen, Karel G.M. Moons
- **Year:** 2016
- **Venue:** BMJ
- **Discipline:** Health Sciences
- **DOI:** `10.1136/bmj.i2416`
- **PMCID:** `PMC4868251`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Systematic review (Cochrane Prognosis Methods Group / CHARMS checklist) of multivariable CVD risk prediction model development and external validation studies (Medline and Embase to June 2013)
- **Generated At:** 2026-12-28 21:53:54 UTC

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

- **`C1`** [Abstract and Results (sec:abstract, sec:results)] (Tables: tbl1, tbl2, tbl3): 212 articles met inclusion criteria (from 9,965 screened, 1,388 full-text), describing 363 developed prediction models (125 articles) and 473 external validations (136 articles).
  > 9965 references were screened, of which 212 articles were included in the review, describing the development of 363 prediction models and 473 external validations.
- **`C2`** [Abstract (sec:abstract) and Study designs (sec:study_designs_and_study_populations)]: Most models were developed in Europe (n=167, 46% in Abstract; n=168, 46% in Results) or the US and Canada (n=132, 36%).
  > Most models were developed in Europe (n=167, 46%), predicted risk of fatal or non-fatal coronary heart disease (n=118, 33%) over a 10 year period (n=209, 58%).
- **`C3`** [Abstract and External validation (sec:studies_describing_external_validation_of_a_pred)] (Tables: tbl3, tbl4): Only 132 developed models (36%) were externally validated (231, 64% never validated), and 70 (19% of 363; 53% of 132) were validated by independent investigators.
  > Only 132 developed models (36%) were externally validated and only 70 (19%) by independent investigators.
- **`C4`** [Abstract, Table 1 (tbl1), Table 2 (tbl2)] (Tables: tbl1, tbl2): In Table 1, discrimination and calibration were reported for 306 (65%) and 277 (58%) external validations out of a reported Total of 474 (Table 2 sums to 473).
  > Model performance was heterogeneous and measures such as discrimination and calibration were reported for only 65% and 58% of the external validations, respectively.
- **`C5`** [Results and Table 4 (tbl4)] (Tables: tbl4): Table 4 summarizes validation characteristics for the seven most often (>10 times) validated models (total 342 validations), including age range, sex, location, C statistic, and O:E ratio.
  > For example, for the seven aforementioned models, 13% of the validation studies were performed in the same age range for which the model was originally developed.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_0f2b7aeadb5d` | `sample_drift` | `HIGH` | sec:predictive_performance | max_N=325 | min_analysis_N=12 (-313, -96.3%) | Unexplained sample size drop from 325 (sec:abstract) to 12 (sec:predictive_performance): drop of 313 observations (96.3%) with no nearby exclusion/attrition explanation. (`n=325 (sec:abstract) -> n=12 (sec:predictive_performance)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [MEDIUM] Table 4 reports 33/44 as 25% instead of 75% (complement error) for Framingham D'Agostino 2008 Age 'Other' (`tkt_8aeead0d1a49`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Table 4, the Age distribution for the Framingham D'Agostino 2008 model (n=44 validations) lists Same age range = 5 (11%), Young (<50) = 3 (7%), Older (>60) = 3 (7%), and Other = 33 (25%). The counts sum cleanly to 44, but 33/44 = 75.00% rather than 25% (the reported percentage sum is 50%, off by 50 percentage points). This appears to be a localized complement typo (100% - 75% = 25%) and does not affect the paper's overall conclusions.

**Evidence Anchors:**
- **Location:** Table 4, Age: Other row (`table`, file `parsed/tables/tbl4.json`)
> Other | 79 (89) | 39 (53) | 51 (81) | 33 (25) | 18 (58) | 29 (97) | 0 (0)

**Math / Logic Trace:**

For Framingham D'Agostino 2008 (n=44): 5 + 3 + 3 + 33 = 44. Percentages: 5/44 = 11.36% (11%), 3/44 = 6.82% (7%), 3/44 = 6.82% (7%), 33/44 = 75.00% (reported as 25%, sum = 11+7+7+25 = 50% instead of 100%).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 4, the Age distribution for the Framingham D'Agostino 2008 model (n=44 validations) lists Same age range = 5 (11%), Young (<50) = 3 (7%), Older (>60) = 3 (7%), and Other = 33 (25%). The counts sum cleanly to 44, but 33/44 = 75.00% rather than 25% (the reported percentage sum is 50%, off by 50 percentage points). This appears to be a localized complement typo (100% - 75% = 25%) and does not affect the paper's overall conclusions.
  - **Anchor (Table 4, Age: Other row, `table`, `parsed/tables/tbl4.json`):**
    > Other | 79 (89) | 39 (53) | 51 (81) | 33 (25) | 18 (58) | 29 (97) | 0 (0)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in Table 4. For Framingham D'Agostino 2008 (n=44), counts sum to 44 (5+3+3+33=44), yet Age 'Other' is printed as 33 (25%) instead of 33 (75%), leaving the percentages summing to 50% rather than 100%. Clear localized complement typo; main conclusions unaffected.
  - **Anchor (Table 4, Age: Other row, `table`, `parsed/tables/tbl4.json`):**
    > Other | 79 (89) | 39 (53) | 51 (81) | 33 (25) | 18 (58) | 29 (97) | 0 (0)

### [LOW] Minor count discrepancies: Table 1 total validations 474 vs 473 elsewhere, and Europe models n=167 vs n=168 (`tkt_13683a43e55d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Two localized off-by-one discrepancies appear across the paper. First, the Abstract, Results, and Table 2 period totals (38 + 93 + 105 + 237 = 473) all report 473 external validations, whereas Table 1 reports a Total of 474 (and uses 474 as its denominator, giving 277/474 = 58.44% -> 58% vs 277/473 = 58.56% -> 59%). Second, the Abstract reports n=167 (46%) developed models from Europe, while the Results section reports n=168 (46%). Neither discrepancy alters any substantive conclusion.

**Evidence Anchors:**
- **Location:** Table 1, Total row (`table`, file `parsed/tables/tbl1.json`)
> Total | 363 | 474
- **Location:** Table 2, Validation Total row (`table`, file `parsed/tables/tbl2.json`)
> Total | 38 | 93 | 105 | 237
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> Most models were developed in Europe (n=167, 46%)
- **Location:** Results, Study designs and study populations (`text`, file `parsed/paper.md`)
> most originated from Europe (n=168, 46%)

**Math / Logic Trace:**

Table 2 Validation period totals: 38 + 93 + 105 + 237 = 473 (matching Abstract and Results). Table 1 reports Total = 474 (+1). With n=277 reporting calibration: 277/473 = 58.56% (rounds to 59%) vs 277/474 = 58.44% (rounds to 58%). Europe models: Abstract n=167 (46.01%) vs Results n=168 (46.28%).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Two localized off-by-one discrepancies appear across the paper. First, the Abstract, Results, and Table 2 period totals (38 + 93 + 105 + 237 = 473) all report 473 external validations, whereas Table 1 reports a Total of 474 (and uses 474 as its denominator, giving 277/474 = 58.44% -> 58% vs 277/473 = 58.56% -> 59%). Second, the Abstract reports n=167 (46%) developed models from Europe, while the Results section reports n=168 (46%). Neither discrepancy alters any substantive conclusion.
  - **Anchor (Table 1, Total row, `table`, `parsed/tables/tbl1.json`):**
    > Total | 363 | 474
  - **Anchor (Table 2, Validation Total row, `table`, `parsed/tables/tbl2.json`):**
    > Total | 38 | 93 | 105 | 237
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > Most models were developed in Europe (n=167, 46%)
  - **Anchor (Results, Study designs and study populations, `text`, `parsed/paper.md`):**
    > most originated from Europe (n=168, 46%)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified across Abstract, Results, Table 1, and Table 2. Table 2 validation period totals sum to 473 (38+93+105+237=473), matching the Abstract and Results, whereas Table 1 reports Total=474 and divides by 474 (277/474=58.44%->58% vs 277/473=58.56%->59%). Europe models are n=167 in Abstract vs n=168 in Results. Genuine minor off-by-one discrepancies.
  - **Anchor (Table 1, Total row, `table`, `parsed/tables/tbl1.json`):**
    > Total | 363 | 474


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
