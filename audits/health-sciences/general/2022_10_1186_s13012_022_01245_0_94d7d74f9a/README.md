# Audit Report: The updated Consolidated Framework for Implementation Research based on user feedback

## Executive Summary

- **Paper ID:** `10_1186_s13012_022_01245_0_94d7d74f9a`
- **Status:** `completed`
- **Authors:** Laura J. Damschroder, Caitlin M. Reardon, Marilla A. Opra Widerquist, Julie C. Lowery
- **Year:** 2022
- **Venue:** Implementation Science
- **Discipline:** Health Sciences
- **DOI:** `10.1186/s13012-022-01245-0`
- **PMCID:** `PMC9617234`
- **Paper Type:** `methodological`
- **Identification Strategy:** Descriptive: systematic literature search plus survey of published CFIR authors, synthesised by team consensus to revise the framework; no causal identification strategy (no RCT, quasi-experiment, IV, DiD or RDD)
- **Generated At:** 2026-12-16 05:46:48 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 1 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 1 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Methods: Literature review (sec:sec5) and Author survey (sec:sec6); Results Overview (sec:sec10)] (Tables: Table 1, Table 2): The feedback base was 376 articles from a systematic search (2009 to July 6, 2020, CFIR in title/abstract), 334 unique authors contacted, 59 articles containing CFIR feedback, and 134 survey completers (40% of 334; 157 authors responded).
  > The systematic search yielded 376 articles and 334 unique authors with contact information; 59 articles included feedback on the CFIR.
- **`C2`** [Results Overview (sec:sec10); Table 1] (Tables: Table 1): Survey respondents were experienced, predominantly healthcare-based CFIR users: nearly 20% had used the CFIR in five or more projects and over 65% in at least two projects; over 80% reported healthcare settings and using the CFIR to guide data collection, analysis, and/or interpretation.
  > Over 80% of authors reported use of the CFIR in healthcare settings and to guide data collection, analysis, and/or interpretation (see Table 1).
- **`C3`** [Results Overview (sec:sec10); Table 2] (Tables: Table 2): Respondents rated the original CFIR positively on most sensibility items, but found it hard to use: applicable across settings (67%) and innovations (81%), useful for reporting determinants (77%) and designing implementation strategies (65%), yet only 50% felt it was easy for implementation science researchers and 16% for non-researchers, and 58% felt it was more complicated than necessary.
  > While 50% of respondents felt the CFIR was easy to use for implementation science researchers, only 16% felt it was easy to use for non-researchers. In addition, 58% felt the CFIR was more complicated than necessary.
- **`C4`** [Results: Overall framework (sec:sec12); Table 3] (Tables: Table 3): Consensus updates produced a revised CFIR with 48 constructs and 19 subconstructs across 5 domains (the Individuals domain has Roles and Characteristics subdomains), with numbers of constructs/subconstructs increasing in all domains except the Innovation domain.
  > the updated CFIR contains 48 constructs and 19 subconstructs across 5 domains (with one domain including two subdomains)
- **`C5`** [Abstract; Results: Inner Setting (sec:sec21), Individuals domain (sec:sec23-sec:sec25); Table 3] (Tables: Table 3): Updates centre innovation recipients and deliverers and add equity-related determinants, including four Culture subconstructs (Human Equality-Centeredness, Recipient-Centeredness, Deliverer-Centeredness, Learning-Centeredness) and Innovation Recipient/Deliverer roles in the Individuals domain.
  > As a result, four subconstructs were added to Culture, including Human Equality-Centeredness, Recipient-Centeredness, Deliverer-Centeredness, and Learning-Centeredness, which serve to orient users to determinants that may influence equity in implementation.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_45c185e38b08` | `sample_drift` | `HIGH` | sec:sec2 | max_N=134 | min_analysis_N=10 (-124, -92.5%) | Unexplained sample size drop from 134 (sec:abstract) to 10 (sec:sec2): drop of 124 observations (92.5%) with no nearby exclusion/attrition explanation. (`n = 134 (sec:abstract) -> n = 10 (sec:sec2)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Four Table 2 percentages are off by 0.1 percentage point (`tkt_5b8ce370b003`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Table 2, four percentages do not match their own counts when rounded to one decimal place. The counts in every row add up correctly to the row total, so the underlying data are consistent; only the printed percentages are wrong, each by 0.1 percentage point. Three of the errors are in "Partially" or "No" cells that the text does not quote. The fourth is the Clarity "Yes" cell (87 of 113), where correct rounding gives 77.0% rather than the printed 76.9%; the text's rounded summary of 77% is still correct. No conclusion in the paper changes.

**Evidence Anchors:**
- **Location:** Table 2, Usability row: Easy for implementation researchers to use (`table`, file `parsed/paper.md`)
> | Usability | Easy for implementation researchers to use | 64 (50.4) | 57 (44.8) | 2 (1.6) | 4 (3.1) | 127 |
- **Location:** Table 2, Usefulness row: Useful for designing implementation strategies (`table`, file `parsed/paper.md`)
> | Usefulness | Useful for designing implementation strategies | 83 (65.4) | 33 (25.9) | 4 (3.1) | 7 (5.5) | 127 |
- **Location:** Table 2, Clarity row: Labeled/explained in a way that is easy to understand (`table`, file `parsed/paper.md`)
> | Clarity | Labeled/explained in a way that is easy to understanda | 87 (76.9) | – | 10 (8.8) | 16 (14.2) | 113 |
- **Location:** Table 2, Relevance row: Recommendations to remove domains constructs (`table`, file `parsed/paper.md`)
> | Relevance | Recommendations to remove domains constructsb | 27 (28.1) | – | 69 (71.8) | – | 96 |

**Math / Logic Trace:**

Recomputing each Table 2 percentage as count/row N x 100, rounded half-up to one decimal place: (1) Easy for implementation researchers, Partially: 57/127 = 44.8819% -> 44.9%, but Table 2 reports 44.8%. (2) Useful for designing implementation strategies, Partially: 33/127 = 25.9843% -> 26.0%, but Table 2 reports 25.9%. (3) Labeled/explained in a way that is easy to understand, Yes: 87/113 = 76.9912% -> 77.0%, but Table 2 reports 76.9%. (4) Recommendations to remove domains constructs, No: 69/96 = 71.8750% -> 71.9%, but Table 2 reports 71.8%. The other 47 of 51 percentages match correct rounding, so this is not a consistent truncation convention (for example, 50/127 = 39.3701% is correctly reported as 39.4%, and 104/128 = 81.25% is correctly reported as 81.3%). Each of the four affected rows consequently sums to 99.9% instead of 100.0% under correct rounding. All row counts sum exactly to the stated row N, confirming the numerators and denominators are as printed.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 2, four percentages do not match their own counts when rounded to one decimal place. The counts in every row add up correctly to the row total, so the underlying data are consistent; only the printed percentages are wrong, each by 0.1 percentage point. Three of the errors are in "Partially" or "No" cells that the text does not quote. The fourth is the Clarity "Yes" cell (87 of 113), where correct rounding gives 77.0% rather than the printed 76.9%; the text's rounded summary of 77% is still correct. No conclusion in the paper changes.
  - **Anchor (Table 2, Usability row: Easy for implementation researchers to use, `table`, `parsed/paper.md`):**
    > | Usability | Easy for implementation researchers to use | 64 (50.4) | 57 (44.8) | 2 (1.6) | 4 (3.1) | 127 |
  - **Anchor (Table 2, Usefulness row: Useful for designing implementation strategies, `table`, `parsed/paper.md`):**
    > | Usefulness | Useful for designing implementation strategies | 83 (65.4) | 33 (25.9) | 4 (3.1) | 7 (5.5) | 127 |
  - **Anchor (Table 2, Clarity row: Labeled/explained in a way that is easy to understand, `table`, `parsed/paper.md`):**
    > | Clarity | Labeled/explained in a way that is easy to understanda | 87 (76.9) | – | 10 (8.8) | 16 (14.2) | 113 |
  - **Anchor (Table 2, Relevance row: Recommendations to remove domains constructs, `table`, `parsed/paper.md`):**
    > | Relevance | Recommendations to remove domains constructsb | 27 (28.1) | – | 69 (71.8) | – | 96 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** I independently recomputed every Table 2 percentage as count/row N x 100, rounded half-up to one decimal place. Exactly four cells mismatch, each by 0.1 percentage point: 57/127 = 44.8819% -> 44.9% (reported 44.8%); 33/127 = 25.9843% -> 26.0% (reported 25.9%); 87/113 = 76.9912% -> 77.0% (reported 76.9%); and 69/96 = 71.8750% -> 71.9% (reported 71.8%). All row counts sum exactly to the stated row N, so the counts and denominators are as printed. No footnote or text states a truncation or alternative-denominator convention (the Table 2 footnotes only list the response options), and the rest of Table 2 rules truncation out: for example 104/128 = 81.25% is reported as 81.3% and 50/127 = 39.3701% is reported as 39.4%, both correct half-up rounding. Each affected row therefore sums to 99.9% instead of 100.0%. Impact is minor: three errors are in Partially/No cells not quoted in the text, the Clarity Yes cell still rounds to the text's 77%, and no conclusion changes. No valid defence exists in the paper, so the ticket is confirmed as a genuine minor flaw.
  - **Anchor (Table 2, Usability row: Easy for implementation researchers to use, `table`, `parsed/paper.md`):**
    > | Usability | Easy for implementation researchers to use | 64 (50.4) | 57 (44.8) | 2 (1.6) | 4 (3.1) | 127 |
  - **Anchor (Table 2, Usefulness row: Useful for designing implementation strategies, `table`, `parsed/paper.md`):**
    > | Usefulness | Useful for designing implementation strategies | 83 (65.4) | 33 (25.9) | 4 (3.1) | 7 (5.5) | 127 |
  - **Anchor (Table 2, Clarity row: Labeled/explained in a way that is easy to understand, `table`, `parsed/paper.md`):**
    > | Clarity | Labeled/explained in a way that is easy to understanda | 87 (76.9) | – | 10 (8.8) | 16 (14.2) | 113 |
  - **Anchor (Table 2, Relevance row: Recommendations to remove domains constructs, `table`, `parsed/paper.md`):**
    > | Relevance | Recommendations to remove domains constructsb | 27 (28.1) | – | 69 (71.8) | – | 96 |
  - **Anchor (Table 2, Applicability row (control: 104/128 = 81.25% correctly reported as 81.3%), `table`, `parsed/paper.md`):**
    > | Applicability | Applicable for different types of innovations | 104 (81.3) | 13 (10.2) | 1 (0.8) | 10 (7.8) | 128 |
  - **Anchor (Table 2, Simplicity row (control: 50/127 = 39.3701% correctly reported as 39.4%), `table`, `parsed/paper.md`):**
    > | Simplicity | More complicated than necessary | 20 (15.7) | 54 (42.5) | 50 (39.4) | 3 (2.4) | 127 |


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
