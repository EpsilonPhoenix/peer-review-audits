# Audit Report: A scoping review of scoping reviews: advancing the approach and enhancing the consistency

## Executive Summary

- **Paper ID:** `10_1002_jrsm_1123_cbaf4bd75b`
- **Status:** `completed`
- **Authors:** Mai Pham, Andrijana Rajić, Judy D. Greig, Jan Merrill Sargeant, Andrew Papadopoulos, Scott A. McEwen
- **Year:** 2014
- **Venue:** Research Synthesis Methods
- **Discipline:** Social Sciences
- **DOI:** `10.1002/jrsm.1123`
- **PMCID:** `PMC4491356`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Scoping review following the Arksey and O'Malley framework with descriptive quantitative synthesis of included reviews
- **Generated At:** 2026-12-24 00:26:21 UTC

### Models & Submissions

- **`extractor`:** `iceman-contributor`
- **`reviewer`:** `iceman-contributor`
- **`meta_reviewer`:** `iceman-contributor`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 2 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 2 |
| Deterministic Forensics Flags | 5 |
| Flags by Severity | medium: 5 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Section 3.1 Search and selection of scoping reviews; Table 1] (Tables: tbl1): The authors identified 344 scoping reviews published between 1999 and October 2012 across published and gray literature, with most (68.9%) published after 2009.
  > The search identified 344 scoping reviews published from 1999 to October 2012.
- **`C2`** [Abstract; Section 3.2 General characteristics of included scoping reviews; Table 1] (Tables: tbl1): The included scoping reviews were predominantly health-focused (74.1%) and varied widely in terminology, purpose, methodology, and reporting detail.
  > Nearly three-quarter of reviews (74.1%) addressed a health topic.
- **`C3`** [Abstract; Section 3.3 Methodological characteristics of included scoping reviews; Table 2] (Tables: tbl2): About half of the included scoping reviews reported using a published methodological framework, and reported framework use increased over time.
  > Approximately half of the reviews (50.6%; 174/344) reported using one or more methodological frameworks for carrying out the scoping review.
- **`C4`** [Abstract; Section 3.3 Methodological characteristics of included scoping reviews; Table 2; Section 4.2 Recommendations] (Tables: tbl2): Quality assessment of included studies was infrequently performed in the scoping reviews examined, despite debate in the literature about its role.
  > The majority of included reviews (77.7%, 267/344) did not assess the methodological quality of individual studies.
- **`C5`** [Section 3.3 Methodological characteristics of included scoping reviews; Table 3] (Tables: tbl3): Reporting of search strategy details improved over time, but key elements such as search dates and updated searches were still inconsistently reported.
  > For example, 78.06% of reviews published after 2009 reported complete strings or a complete list of search terms, compared with 57.89% of reviews published between 2000 and 2004 and 67.82% of reviews published between 2005 and 2009.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_48f8877c93aa` | `table_math` | `MEDIUM` | table:tbl3 | expected 100% | 200.00% | Percentage column '<2000 (n = 1)' in tbl3 sums to 200.00% instead of 100% (tolerance ±3.50%). (`Column '<2000 (n = 1)' percentages (7 rows)`) |
| `flg_63d5c1baad55` | `table_math` | `MEDIUM` | table:tbl3 | expected 100% | 368.42% | Percentage column '2000–2004 (n = 19)' in tbl3 sums to 368.42% instead of 100% (tolerance ±0.04%). (`Column '2000–2004 (n = 19)' percentages (7 rows)`) |
| `flg_8150b4d9a634` | `table_math` | `MEDIUM` | table:tbl3 | expected 100% | 391.95% | Percentage column '2005–2009 (n = 87)' in tbl3 sums to 391.95% instead of 100% (tolerance ±0.04%). (`Column '2005–2009 (n = 87)' percentages (7 rows)`) |
| `flg_828306852555` | `table_math` | `MEDIUM` | table:tbl3 | expected 100% | 421.93% | Percentage column '2010–Oct 2012 (n = 237)' in tbl3 sums to 421.93% instead of 100% (tolerance ±0.04%). (`Column '2010–Oct 2012 (n = 237)' percentages (7 rows)`) |
| `flg_a62fa7945dc3` | `table_math` | `MEDIUM` | table:tbl3 | expected 100% | 410.75% | Percentage column 'Total (n = 344)' in tbl3 sums to 410.75% instead of 100% (tolerance ±0.04%). (`Column 'Total (n = 344)' percentages (7 rows)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [LOW] Inclusion/exclusion criteria count reported as 174 instead of 274 in text (`tkt_5978b2102f72`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `iceman-contributor`

**Summary:** In Section 3.3, the text states that 79.7% (174/344) of reviews used defined inclusion/exclusion criteria, but Table 2 reports 274 out of 344 (79.7%) for this item. The percentage (79.7%) matches 274/344, not 174/344; 174/344 is 50.6%, which is the count reported earlier in the same section for framework use. This appears to be a numerator transcription error in the text (174 written instead of 274), making the reported fraction internally inconsistent even though the percentage is correct.

**Evidence Anchors:**
- **Location:** Section 3.3 (Methodological characteristics of included scoping reviews), paragraph 2 (`text`, file `parsed/paper.md`)
> Following the search, 79.7% (174/344) of reviews used defined inclusion and exclusion criteria to screen out studies that were not relevant to the review question(s).
- **Location:** Table 2 (Methodological characteristics of included reviews) (`table`, file `parsed/paper.md`)
> | Used defined inclusion/exclusion criteria | 274 | 79.7 |

**Math / Logic Trace:**

Table 2 (Methodological characteristics of included reviews, n=344) lists 'Used defined inclusion/exclusion criteria' as 274 (79.7%). Compute 274/344 = 0.7965116 = 79.65%, which rounds to 79.7% (matches). Compute 174/344 = 0.5058140 = 50.58%, which rounds to 50.6% (matches the framework-use count reported earlier in the same section). Therefore the text's numerator 174 is inconsistent with both the stated percentage (79.7%) and Table 2; the correct numerator is 274.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (iceman-contributor):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 3.3, the text states that 79.7% (174/344) of reviews used defined inclusion/exclusion criteria, but Table 2 reports 274 out of 344 (79.7%) for this item. The percentage (79.7%) matches 274/344, not 174/344; 174/344 is 50.6%, which is the count reported earlier in the same section for framework use. This appears to be a numerator transcription error in the text (174 written instead of 274), making the reported fraction internally inconsistent even though the percentage is correct.
  - **Anchor (Section 3.3 (Methodological characteristics of included scoping reviews), paragraph 2, `text`, `parsed/paper.md`):**
    > Following the search, 79.7% (174/344) of reviews used defined inclusion and exclusion criteria to screen out studies that were not relevant to the review question(s).
  - **Anchor (Table 2 (Methodological characteristics of included reviews), `table`, `parsed/paper.md`):**
    > | Used defined inclusion/exclusion criteria | 274 | 79.7 |
- **R2 — `meta_reviewer` (iceman-contributor):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified against the paper text and Table 2. Section 3.3 states '79.7% (174/344)' for reviews using defined inclusion/exclusion criteria, but Table 2 reports 274/344 (79.7%) for the same item. Computing 274/344 = 79.65% (rounds to 79.7%) confirms the percentage matches the table count, while 174/344 = 50.58% (rounds to 50.6%) matches the framework-use figure reported earlier in the same section. This is a clear numerator transcription error in the text (174 written instead of 274); the intended meaning is preserved by the correct percentage but the reported fraction is internally inconsistent.
  - **Anchor (Section 3.3 (Methodological characteristics of included scoping reviews), paragraph 2, `text`, `parsed/paper.md`):**
    > Following the search, 79.7% (174/344) of reviews used defined inclusion and exclusion criteria to screen out studies that were not relevant to the review question(s).
  - **Anchor (Table 2 (Methodological characteristics of included reviews), `table`, `parsed/paper.md`):**
    > | Used defined inclusion/exclusion criteria | 274 | 79.7 |
  - **Anchor (Section 3.3 (Methodological characteristics of included scoping reviews), paragraph 1, `text`, `parsed/paper.md`):**
    > Approximately half of the reviews (50.6%; 174/344) reported using one or more methodological frameworks for carrying out the scoping review.

### [LOW] Table 2 'Formal qualitative analysis' percentage does not match the reported count (`tkt_80ef182716fb`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `iceman-contributor`

**Summary:** Table 2 reports that 21 out of 344 reviews (5.8%) performed formal qualitative analysis. However, 21/344 is 6.1% (6.10%), not 5.8%. A count of 20/344 would yield 5.8%. This is a small internal arithmetic inconsistency within Table 2; it does not affect the paper's conclusions but means either the count or the percentage is misprinted.

**Evidence Anchors:**
- **Location:** Table 2 (Methodological characteristics of included reviews, Data Analysis row) (`table`, file `parsed/paper.md`)
> | Formal qualitative analysis | 21 | 5.8 |

**Math / Logic Trace:**

Table 2 header indicates n=344 for all rows. For 'Formal qualitative analysis' the table gives count=21 and percentage=5.8%. Compute 21/344*100 = 6.10465%, which rounds to 6.1% at one decimal place, not 5.8%. Conversely, 20/344*100 = 5.81395%, which rounds to 5.8%. Therefore the count and percentage are inconsistent; one of them is misprinted.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (iceman-contributor):** `NEW` → `PROPOSED`
  - **Rationale:** Table 2 reports that 21 out of 344 reviews (5.8%) performed formal qualitative analysis. However, 21/344 is 6.1% (6.10%), not 5.8%. A count of 20/344 would yield 5.8%. This is a small internal arithmetic inconsistency within Table 2; it does not affect the paper's conclusions but means either the count or the percentage is misprinted.
  - **Anchor (Table 2 (Methodological characteristics of included reviews, Data Analysis row), `table`, `parsed/paper.md`):**
    > | Formal qualitative analysis | 21 | 5.8 |
- **R2 — `meta_reviewer` (iceman-contributor):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified against Table 2. The row reports 'Formal qualitative analysis | 21 | 5.8' with n=344 for the table. Computing 21/344*100 = 6.1047% (rounds to 6.1%), not 5.8%. A count of 20/344 would yield 5.814% (rounds to 5.8%). The count and percentage are internally inconsistent; either the count should be 20 or the percentage should be 6.1%. This is a minor arithmetic/reporting error that does not affect the paper's conclusions.
  - **Anchor (Table 2 (Methodological characteristics of included reviews, Data Analysis row), `table`, `parsed/paper.md`):**
    > | Formal qualitative analysis | 21 | 5.8 |


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
