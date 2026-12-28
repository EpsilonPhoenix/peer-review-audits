# Audit Report: A systematic review of the use of the Consolidated Framework for Implementation Research

## Executive Summary

- **Paper ID:** `10_1186_s13012_016_0437_z_d39746ec16`
- **Status:** `completed`
- **Authors:** M. Alexis Kirk, Caitlin Kelley, Nicholas R. Yankey, Sarah Abigail Birken, Brenton Abadie, Laura J. Damschroder
- **Year:** 2015
- **Venue:** Implementation Science
- **Discipline:** Health Sciences
- **DOI:** `10.1186/s13012-016-0437-z`
- **PMCID:** `PMC4869309`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Systematic review of articles citing the 2009 Consolidated Framework for Implementation Research (CFIR) paper in Scopus and Web of Science (716 retrieved, 429 unique, 26 included).
- **Generated At:** 2026-12-28 21:57:54 UTC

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
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Results (p. 3) and Fig. 1] (Tables: tab2): Of 429 unique articles citing the 2009 CFIR paper, 356 (82.9%) were excluded for non-meaningful use and 47 for being syntheses/protocols, leaving 26 included studies (6%).
  > Three hundred fifty-six articles were excluded because they were non-meaningful uses of the CFIR (e.g., use of the CFIR as background or plans for future research in the discussion), and 47 were excluded because they were syntheses, study protocols, etc.; 26 articles (6 % of 429) were included in the final sample.
- **`C2`** [Results — Objective 1 and Table 2] (Tables: tab2): Most included studies used mixed methods (n = 13) or qualitative (n = 10) designs, with only 3 purely quantitative; units of analysis are reported as organization (n = 12), provider (n = 11), programs (n = 2), departments (n = 2), and patient (n = 2).
  > The unit of analysis was most often the organization in which implementation occurred (n = 12) or the providers involved in implementation (n = 11); other units of analysis included programs (n = 2), departments (n = 2), and patient (n = 2).
- **`C3`** [Results — Application of the CFIR in the methods and Table 3] (Tables: tab3): In the Results text, 14 studies (54%) are reported as using CFIR for data analysis only, 3 for data collection only, and 6 for both.
  > The majority of included studies (n = 14 (54 %)) used the CFIR to guide data analysis only. Three studies used the CFIR to guide data collection only, and six studies used the CFIR to guide both data collection and analysis.
- **`C4`** [Results — Investigation of outcomes using the CFIR]: Most included articles (n = 15, 58%) did not investigate implementation outcomes, while 11 (42%) assessed outcomes (6 linking CFIR constructs to outcomes).
  > The majority of articles (n = 15 (58 %)) did not investigate outcomes and focused primarily on descriptive objectives to identify barriers and facilitators of implementation.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [MEDIUM] Results text disagrees with every count in Table 3 (CFIR application in methods) (`tkt_701970c57756`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Under 'Application of the CFIR in the methods', the Results text states that 14 studies (54%) used CFIR for data analysis only, 3 for data collection only, and 6 for both. Summing across the three study-design rows in Table 3 (Qualitative n=10, Quantitative n=3, Mixed n=13) yields completely different totals for every category: Data collection = 1+1+4 = 6 (vs 3), Data analysis = 7+0+5 = 12 (46.2%, vs 14 / 54%), Both = 0+1+3 = 4 (vs 6), and Neither = 2+1+1 = 4 (vs implied 3).

**Evidence Anchors:**
- **Location:** Results — Application of the CFIR in the methods (`text`, file `parsed/paper.md`)
> The majority of included studies (n = 14 (54 %)) used the CFIR to guide data analysis only. Three studies used the CFIR to guide data collection only, and six studies used the CFIR to guide both data collection and analysis.
- **Location:** Table 3 (`table`, file `parsed/paper.md`)
> | Qualitative: n = 10 | Data collection: 1 (10 %)Data analysis: 7 (70 %)Both: 0 (0 %)Neither: 2 (20 %) |

**Math / Logic Trace:**

Table 3 column sums: collection 1+1+4=6 (text: 3); analysis 7+0+5=12 (text: 14); both 0+1+3=4 (text: 6); neither 2+1+1=4 (text sum 14+3+6=23 implies 3 neither). Every single category disagrees.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Under 'Application of the CFIR in the methods', the Results text states that 14 studies (54%) used CFIR for data analysis only, 3 for data collection only, and 6 for both. Summing across the three study-design rows in Table 3 (Qualitative n=10, Quantitative n=3, Mixed n=13) yields completely different totals for every category: Data collection = 1+1+4 = 6 (vs 3), Data analysis = 7+0+5 = 12 (46.2%, vs 14 / 54%), Both = 0+1+3 = 4 (vs 6), and Neither = 2+1+1 = 4 (vs implied 3).
  - **Anchor (Results — Application of the CFIR in the methods, `text`, `parsed/paper.md`):**
    > The majority of included studies (n = 14 (54 %)) used the CFIR to guide data analysis only. Three studies used the CFIR to guide data collection only, and six studies used the CFIR to guide both data collection and analysis.
  - **Anchor (Table 3, `table`, `parsed/paper.md`):**
    > | Qualitative: n = 10 | Data collection: 1 (10 %)Data analysis: 7 (70 %)Both: 0 (0 %)Neither: 2 (20 %) |
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified directly against Table 3: column sums are collection=6 (1+1+4), analysis=12 (7+0+5), both=4 (0+1+3), neither=4 (2+1+1), contradicting Results text (14 analysis, 3 collection, 6 both, implied 3 neither) in every category.
  - **Anchor (Results — Application of the CFIR in the methods, `text`, `parsed/paper.md`):**
    > The majority of included studies (n = 14 (54 %)) used the CFIR to guide data analysis only. Three studies used the CFIR to guide data collection only, and six studies used the CFIR to guide both data collection and analysis.

### [LOW] Unit-of-analysis counts in Results text disagree with Table 2 for Organization and Department (`tkt_2dd6cfdff815`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Under 'Setting and unit of analysis', the Results text states: 'organization in which implementation occurred (n = 12) or the providers involved in implementation (n = 11); other units of analysis included programs (n = 2), departments (n = 2), and patient (n = 2).' Table 2's summary row (and individual study rows) reports: Organization: 10, Provider: 10, Program: 2, Department: 1, Provider and patient: 1, Organization and patient: 1, NA: 1 — which yields Organization = 11 (not 12) and Department = 1 (not 2) when dual-unit studies are included.

**Evidence Anchors:**
- **Location:** Results — Setting and unit of analysis (`text`, file `parsed/paper.md`)
> The unit of analysis was most often the organization in which implementation occurred (n = 12) or the providers involved in implementation (n = 11); other units of analysis included programs (n = 2), departments (n = 2), and patient (n = 2).
- **Location:** Table 2 summary row (`table`, file `parsed/paper.md`)
> | Total n = 26 | NA | Qualitative: 10Quantitative : 3Mixed: 13 | Organization: 10Provider: 10Program: 2Department: 1Provider and patient: 1Organization and patient: 1NA: 1 | Pre: 2Post: 15During: 8Not specified: 1 |

**Math / Logic Trace:**

Table 2 counts (including dual units): Organization 10+1=11 (text: 12); Provider 10+1=11 (matches); Program 2 (matches); Department 1 (text: 2); Patient 1+1=2 (matches).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Under 'Setting and unit of analysis', the Results text states: 'organization in which implementation occurred (n = 12) or the providers involved in implementation (n = 11); other units of analysis included programs (n = 2), departments (n = 2), and patient (n = 2).' Table 2's summary row (and individual study rows) reports: Organization: 10, Provider: 10, Program: 2, Department: 1, Provider and patient: 1, Organization and patient: 1, NA: 1 — which yields Organization = 11 (not 12) and Department = 1 (not 2) when dual-unit studies are included.
  - **Anchor (Results — Setting and unit of analysis, `text`, `parsed/paper.md`):**
    > The unit of analysis was most often the organization in which implementation occurred (n = 12) or the providers involved in implementation (n = 11); other units of analysis included programs (n = 2), departments (n = 2), and patient (n = 2).
  - **Anchor (Table 2 summary row, `table`, `parsed/paper.md`):**
    > | Total n = 26 | NA | Qualitative: 10Quantitative : 3Mixed: 13 | Organization: 10Provider: 10Program: 2Department: 1Provider and patient: 1Organization and patient: 1NA: 1 | Pre: 2Post: 15During: 8Not specified: 1 |
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified directly against Table 2 summary row: Organization appears 11 times (10 sole + 1 dual) rather than 12, and Department appears 1 time rather than 2.
  - **Anchor (Results — Setting and unit of analysis, `text`, `parsed/paper.md`):**
    > The unit of analysis was most often the organization in which implementation occurred (n = 12) or the providers involved in implementation (n = 11); other units of analysis included programs (n = 2), departments (n = 2), and patient (n = 2).


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
