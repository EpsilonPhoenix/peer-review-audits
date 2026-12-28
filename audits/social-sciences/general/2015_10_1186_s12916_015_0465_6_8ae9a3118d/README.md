# Audit Report: A scoping review of rapid review methods

## Executive Summary

- **Paper ID:** `10_1186_s12916_015_0465_6_8ae9a3118d`
- **Status:** `completed`
- **Authors:** Andrea C. Tricco, Jesmin Antony, Wasifa Zarin, Lisa Strifler, Marco Ghassemi, John D. Ivory, Laure Perrier, Brian F. Hutton, David Moher, Sharon Elizabeth Straus
- **Year:** 2015
- **Venue:** BMC Medicine
- **Discipline:** Social Sciences
- **DOI:** `10.1186/s12916-015-0465-6`
- **PMCID:** `PMC4574114`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Scoping review following Arksey & O'Malley framework with dual independent screening, data abstraction, and descriptive content analysis
- **Generated At:** 2026-12-28 21:52:10 UTC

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

- **`C1`** [Abstract; Results (Literature search; Rapid review characteristics and assessment); Table 1] (Tables: tab1): The scoping review screened 3,397 citations and 262 full-text articles, including 100 articles plus one companion report published between 1997 and 2013 (84 application, 7 development, 6 impact, 4 comparison; one article in two categories).
  > We included 100 articles plus one companion report that were published between 1997 and 2013.
- **`C2`** [Results (Rapid review characteristics and assessment); Table 2] (Tables: tab2): Of 65 articles assessing rapid review characteristics relative to systematic reviews, 60% reported timeliness, 29% potential risk of bias, 23% accuracy, 8% comprehensiveness, 5% cost-effectiveness, and 6% feasibility.
  > Sixty-five articles assessed rapid review characteristics (Table
- **`C3`** [Abstract; Results (Operationalized steps); Table 4] (Tables: tab4): Across the 84 application papers, 50 unique rapid review approaches were identified, with only 16 occurring more than once (three occurred five times, two occurred four times, three occurred three times, and eight occurred two times).
  > Fifty unique rapid review methods were identified; 16 methods occurred more than once.
- **`C4`** [Abstract; Results (Operationalized steps); Table 5] (Tables: tab5): Across the 82 application studies reporting methods, failure to report specific systematic review steps ranged from 6% to 73%, and common streamlined steps included limiting by date (68%), language (49%), published literature only (24%), one reviewer data abstraction with verification (23%), no quality appraisal (7%), and narrative summary only (78%).
  > The included studies failed to report 6
- **`C5`** [Abstract; Results (Comparing results from rapid reviews to systematic reviews)]: Four comparison studies compared rapid reviews to systematic reviews; three found conclusions were congruent (1 to 8 reviews each), while one (Van de Velde et al.) found conflicting conclusions for potato peel treating burns.
  > Three studies found that the conclusions between rapid reviews and systematic reviews were congruent.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_dddfa4b30918` | `sample_drift` | `HIGH` | sec:sec20 | max_N=82 | min_analysis_N=18 (-64, -78.0%) | Unexplained sample size drop from 82 (sec:sec16) to 18 (sec:sec20): drop of 64 observations (78.0%) with no nearby exclusion/attrition explanation. (`n = 82 (sec:sec16) -> 18 individuals (sec:sec20)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [LOW] Table 1 'Year of publication' counts sum to 102 instead of n = 100 (`tkt_c39789f6738b`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Table 1 reports study characteristics for n = 100 rapid reviews (footnote a explicitly states the one companion report is not included in the table). Every other mutually exclusive category in Table 1 sums to 100 (Continent: 58+20+15+3+1+1+2 = 100; Topic of review including N/A: 62+10+4+4+2+2+16 = 100; Some methods reported: 82+18 = 100; Review question: 81+1+18 = 100). However, 'Year of publication' sums to 102: 2 (1997–2000) + 10 (2001–2004) + 30 (2005–2008) + 51 (2009–2012) + 5 (2013) + 4 (Not reported) = 102, exceeding the stated total by 2 studies.

**Evidence Anchors:**
- **Location:** Table 1 footnote a (`footnote`)
> 100 relevant articles and one companion report (companion report not included in this table)
- **Location:** Table 1, Year of publication (`table`)
> 2009–2012

**Math / Logic Trace:**

2 (1997–2000) + 10 (2001–2004) + 30 (2005–2008) + 51 (2009–2012) + 5 (2013) + 4 (Not reported) = 102. Expected total = 100 (footnote a excludes the 1 companion report). Discrepancy = +2.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Table 1 reports study characteristics for n = 100 rapid reviews (footnote a explicitly states the one companion report is not included in the table). Every other mutually exclusive category in Table 1 sums to 100 (Continent: 58+20+15+3+1+1+2 = 100; Topic of review including N/A: 62+10+4+4+2+2+16 = 100; Some methods reported: 82+18 = 100; Review question: 81+1+18 = 100). However, 'Year of publication' sums to 102: 2 (1997–2000) + 10 (2001–2004) + 30 (2005–2008) + 51 (2009–2012) + 5 (2013) + 4 (Not reported) = 102, exceeding the stated total by 2 studies.
  - **Anchor (Table 1 footnote a, `footnote`):**
    > 100 relevant articles and one companion report (companion report not included in this table)
  - **Anchor (Table 1, Year of publication, `table`):**
    > 2009–2012
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified directly against Table 1 and footnote a. Footnote a explicitly excludes the one companion report from Table 1 (leaving n = 100), and all other mutually exclusive categories in Table 1 sum to 100. Yet 'Year of publication' sums to 2 + 10 + 30 + 51 + 5 + 4 = 102 (+2 discrepancy). Confirmed as a genuine minor table arithmetic error.
  - **Anchor (Table 1 footnote a, `footnote`):**
    > 100 relevant articles and one companion report (companion report not included in this table)

### [LOW] Table 2 'Timeliness' row sums to 64 (99%) instead of n = 65 (`tkt_4f01f5b23c2c`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Table 2 reports assessments of rapid review characteristics across n = 65 studies (footnote a: '65 of the 100 studies reported this information'). Five of the six rows sum exactly to 65 (Accuracy: 15+5+3+42 = 65; Comprehensiveness: 5+46+4+10 = 65; Risk of bias: 19+19+3+24 = 65; Cost-effectiveness: 3+0+0+62 = 65; Feasibility: 4+3+0+58 = 65). However, the 'Timeliness' row sums to 64: 39 (60%) + 1 (2%) + 1 (2%) + 23 (35%) = 64 (99%), missing 1 study.

**Evidence Anchors:**
- **Location:** Table 2 footnote a (`footnote`)
> 65 of the 100 studies reported this information
- **Location:** Table 2, Timeliness row (`table`)
> Timeliness

**Math / Logic Trace:**

Timeliness: 39 (Yes) + 1 (Limited) + 1 (Unknown) + 23 (Not reported) = 64. Expected total = 65. Reported percentages: 60% + 2% + 2% + 35% = 99%. Discrepancy = -1 study.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Table 2 reports assessments of rapid review characteristics across n = 65 studies (footnote a: '65 of the 100 studies reported this information'). Five of the six rows sum exactly to 65 (Accuracy: 15+5+3+42 = 65; Comprehensiveness: 5+46+4+10 = 65; Risk of bias: 19+19+3+24 = 65; Cost-effectiveness: 3+0+0+62 = 65; Feasibility: 4+3+0+58 = 65). However, the 'Timeliness' row sums to 64: 39 (60%) + 1 (2%) + 1 (2%) + 23 (35%) = 64 (99%), missing 1 study.
  - **Anchor (Table 2 footnote a, `footnote`):**
    > 65 of the 100 studies reported this information
  - **Anchor (Table 2, Timeliness row, `table`):**
    > Timeliness
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified directly against Table 2 and footnote a ('65 of the 100 studies reported this information'). While the other five rows sum exactly to 65, 'Timeliness' sums to 39 + 1 + 1 + 23 = 64 (reported percentages: 60% + 2% + 2% + 35% = 99%), missing 1 study. Confirmed as a genuine minor table arithmetic error.
  - **Anchor (Table 2 footnote a, `footnote`):**
    > 65 of the 100 studies reported this information


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
