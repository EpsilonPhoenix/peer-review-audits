# Audit Report: Factors influencing variation in implementation outcomes of the redesigned community health fund in the Dodoma region of Tanzania: a mixed-methods study

## Executive Summary

- **Paper ID:** `10_1186_s12889_020_10013_y_ddea4682dd`
- **Status:** `completed`
- **Authors:** Albino Kalolo, Lara Gautier, Ralf Radermacher, Siddharth Srivastava, Menoris Meshack, Manuela De Allegri
- **Year:** 2021
- **Venue:** BMC Public Health
- **Discipline:** Health Sciences
- **DOI:** `10.1186/s12889-020-10013-y`
- **PMCID:** `PMC7777388`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Convergent mixed-methods study combining a census quantitative survey (N=68 district implementers), document review across 7 districts (N=7), and qualitative key informant interviews (N=39 across regional/district actors including N=18 frontline implementers)
- **Generated At:** 2026-12-28 22:18:31 UTC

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
| Deterministic Forensics Flags | 2 |
| Flags by Severity | high: 1, medium: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Results - Background information (sec18), Table 2] (Tables: tab1, tab2): The quantitative survey covers N=68 district-level implementers with socio-demographic distributions reported in Table 2 (including sex, age, occupation, tenure, time stayed in the district, and education).
  > We collected information from 68 participants, of which 47(69%) were males and 21(31%) were females.
- **`C2`** [Results, Table 4] (Tables: tab4): Document review scores for Adoption across the seven Dodoma districts and seven scheme components are presented in Table 4, with district mean scores ranging from 68 (D4) to 88 (D2).
  > The review of documents revealed that the highly scoring districts were D2 (88%), D5 (80%), D7 (80%) and D6 (77%).
- **`C3`** [Results, Table 5, Table 6] (Tables: tab5, tab6): Overall implementation fidelity (FOI) from the survey is 58% (Table 5), while document review scores for FOI across the seven districts are presented in Table 6 (identical values to Table 4 Adoption scores).
  > The lowest scoring districts were D3 (72%) and D4 (68%) (See Table 6).

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_751d3124d58f` | `sample_drift` | `HIGH` | sec:sec7 | max_N=68 | min_analysis_N=18 (-50, -73.5%) | Unexplained sample size drop from 68 (sec:sec6) to 18 (sec:sec7): drop of 50 observations (73.5%) with no nearby exclusion/attrition explanation. (`N = 68 (sec:sec6) -> N = 18 (sec:sec7)`) |
| `flg_4b93a08e38f8` | `table_math` | `MEDIUM` | table:tab2 | expected 100% | 710.00% | Percentage column 'Percent' in tab2 sums to 710.00% instead of 100% (tolerance ±7.50%). (`Column 'Percent' percentages (15 rows)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [HIGH] Table 4 (Adoption scores) and Table 6 (FOI scores) are 100% cell-for-cell identical across all 49 entries (`tkt_37699d93b263`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Table 4 ('Scores for adoption of the scheme components in the seven districts of Dodoma') and Table 6 ('Scores for FOI of the scheme components in the seven districts of Dodoma') report two distinct implementation outcomes—adoption versus fidelity of implementation (FOI)—yet all 49 district-component scores, all 7 row sums and means, and all 7 column totals and means are completely identical between the two tables (e.g., Total scores D1–D7 = 520, 620, 510, 480, 560, 540, 560; Means = 74, 88, 72, 68, 80, 77, 80). One table appears to have been duplicated in place of the other.

**Evidence Anchors:**
- **Location:** Table 4, Total score row (`table`, file `parsed/tables/tab4.json`)
> Total score | 520 | 620 | 510 | 480 | 560 | 540 | 560
- **Location:** Table 6, Total score row (`table`, file `parsed/tables/tab6.json`)
> Total score | 520 | 620 | 510 | 480 | 560 | 540 | 560
- **Location:** Table 6, Mean score per district row (`table`, file `parsed/tables/tab6.json`)
> Mean score per district | 74 | 88 | 72 | 68 | 80 | 77 | 80

**Math / Logic Trace:**

Comparing the 7x7 score matrices plus row totals/means and column totals/means between Table 4 (Adoption) and Table 6 (FOI) yields 0 differences out of 77 numeric cells (exact duplication).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Table 4 ('Scores for adoption of the scheme components in the seven districts of Dodoma') and Table 6 ('Scores for FOI of the scheme components in the seven districts of Dodoma') report two distinct implementation outcomes—adoption versus fidelity of implementation (FOI)—yet all 49 district-component scores, all 7 row sums and means, and all 7 column totals and means are completely identical between the two tables (e.g., Total scores D1–D7 = 520, 620, 510, 480, 560, 540, 560; Means = 74, 88, 72, 68, 80, 77, 80). One table appears to have been duplicated in place of the other.
  - **Anchor (Table 4, Total score row, `table`, `parsed/tables/tab4.json`):**
    > Total score | 520 | 620 | 510 | 480 | 560 | 540 | 560
  - **Anchor (Table 6, Total score row, `table`, `parsed/tables/tab6.json`):**
    > Total score | 520 | 620 | 510 | 480 | 560 | 540 | 560
  - **Anchor (Table 6, Mean score per district row, `table`, `parsed/tables/tab6.json`):**
    > Mean score per district | 74 | 88 | 72 | 68 | 80 | 77 | 80
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified by comparing Table 4 and Table 6 directly: all rows (7x7 district-component scores, row sums/means, column totals/means) are 100% identical despite representing two distinct constructs (Adoption vs Fidelity of Implementation). No text or footnote explains this duplication.

### [MEDIUM] Table 2 'Time stayed in the District' sums to 110% (23/68 reported as 44% instead of 34%) (`tkt_38b5a0aa3711`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Table 2 (N=68), the 'Time stayed in the District' variable reports <= 7 years: 45 (66%) and > 7 years: 23 (44%), summing to 110%. Since 23/68 = 33.82%, the correct rounded percentage is 34%, not 44%. Separately, under Occupation, 31/68 = 45.59% is reported as 47% (off by +1.41 pp) in both Table 2 and the prose.

**Evidence Anchors:**
- **Location:** Table 2, Time stayed in the District (<=7 years) (`table`, file `parsed/tables/tab2.json`)
> Time stayed in the District | <= 7 years | 45 | 66
- **Location:** Table 2, Time stayed in the District (>7 years) (`table`, file `parsed/tables/tab2.json`)
> Time stayed in the District | >  7 years | 23 | 44
- **Location:** Table 2, Occupation (CHF fund management) (`table`, file `parsed/tables/tab2.json`)
> Occupation | CHF fund management | 31 | 47

**Math / Logic Trace:**

45/68 = 66.18% (~66%). 23/68 = 33.82% (~34%, reported 44%; error +10.18 pp). Sum = 66% + 44% = 110% (explaining why the 7 variables in Table 2 sum to 710% instead of 700%). Occupation: 31/68 = 45.59% vs reported 47% (+1.41 pp).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 2 (N=68), the 'Time stayed in the District' variable reports <= 7 years: 45 (66%) and > 7 years: 23 (44%), summing to 110%. Since 23/68 = 33.82%, the correct rounded percentage is 34%, not 44%. Separately, under Occupation, 31/68 = 45.59% is reported as 47% (off by +1.41 pp) in both Table 2 and the prose.
  - **Anchor (Table 2, Time stayed in the District (<=7 years), `table`, `parsed/tables/tab2.json`):**
    > Time stayed in the District | <= 7 years | 45 | 66
  - **Anchor (Table 2, Time stayed in the District (>7 years), `table`, `parsed/tables/tab2.json`):**
    > Time stayed in the District | >  7 years | 23 | 44
  - **Anchor (Table 2, Occupation (CHF fund management), `table`, `parsed/tables/tab2.json`):**
    > Occupation | CHF fund management | 31 | 47
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 2 (N=68): 23/68 = 33.82% (~34%), reported as 44%, causing 'Time stayed in the District' to sum to 66% + 44% = 110% (and explaining the 710% column sum across 7 variables). Occupation 'CHF fund management' is also 31/68 = 45.59% reported as 47%.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
