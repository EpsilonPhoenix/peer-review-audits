# Audit Report: Reporting quality of studies using machine learning models for medical diagnosis: a systematic review

## Executive Summary

- **Paper ID:** `10_1136_bmjopen_2019_034568_9a35edb81b`
- **Status:** `completed`
- **Authors:** Mohamed Yusuf, Ignacio Atal, Jacques Li, Philip Smith, Philippe Ravaud, Martin Fergie, Michael James Callaghan, James Selfe
- **Year:** 2020
- **Venue:** BMJ Open
- **Discipline:** Social Sciences
- **DOI:** `10.1136/bmjopen-2019-034568`
- **PMCID:** `PMC7103817`
- **Paper Type:** `review_survey`
- **Identification Strategy:** PRISMA systematic review of N=28 ML diagnostic studies in Medline Core Clinical Journals (July 2015–July 2018), scored against a TRIPOD-derived reporting quality checklist
- **Generated At:** 2026-12-28 22:23:49 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 4 total (3 passed, 1 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 1 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 1 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract, Results - Study characteristics (s3_1), Table 2] (Tables: t2): The systematic review identified 28 eligible ML diagnostic studies from 161 screened papers (mostly 2017 [43%], Radiology [29%], Oncology [47%], development and evaluation [97%]).
  > The search yielded 161 papers, of which 28 conformed to the eligibility criteria, see figure 1.
- **`C2`** [Results - Reporting quality (s3_2), Table 3] (Tables: t3): Reporting quality was high for data split methods (28/28, 100%), data source (24/28, 86%), eligibility criteria (23/28, 82%), and diagnosis classification (23/28, 82%), but poor for reporting guidelines (0/28, 0%), disease severity (8/28, 29%), flow diagram (10/28, 36%), and alternative diagnoses (10/28, 36%).
  > The least-reported items were use of reporting guideline (0%), distribution of disease severity (29%), patient flow diagram (36%), distribution of alternative diagnosis (36%) and baseline characteristic (61%).
- **`C3`** [Results - Presence of bias (s3_3), Table 4] (Tables: t4): Most studies (23/28, 82%) had a time interval between the reference standard and ML test, and for 15/28 (54%) it was unclear whether the test population matched the target clinical setting (8/28, 29% did not).
  > Within the eligible studies, 82% had a a time interval between the conduct of the reference standard and ML test (table 4).

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Table 2 Journals section sums to 27 studies (89%) instead of 28 studies (100%) (`tkt_09a65a05802a`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Table 2 (Study characteristics), Year (4+9+12+3=28), Clinical Specialty (13+5+2+2+6=28), and Task (27+1=28) all account for the 28 eligible studies, whereas the Journals section lists only 17 journals summing to 27 studies (Radiology 8, JAMA 2, Brain 2, AJR 2, plus 13 single-study journals). One eligible study's journal is omitted. In addition, 1/28 (3.57%) is truncated to 3% throughout Table 2 (whereas Tables 3 and 4 round 1/28 to 4%), causing the Journals percentage column to sum to only 89% (29+21+39=89%).

**Evidence Anchors:**
- **Location:** Table 2, Journals - Radiology (`table`, file `parsed/tables/t2.json`)
> Radiology | 8 (29)
- **Location:** Table 2, Journals - last entry (`table`, file `parsed/tables/t2.json`)
> Pediatrics | 1 (3)
- **Location:** Results (s3) (`text`, file `parsed/paper.md`)
> The search yielded 161 papers, of which 28 conformed to the eligibility criteria, see figure 1.

**Math / Logic Trace:**

Journals counts: 8 + 2 + 2 + 2 + 13*1 = 27 != 28 (1 study missing). Reported percentages: 29 + 3*7 + 13*3 = 29 + 21 + 39 = 89% (11 pp short of 100%). Exact 1/28 = 3.57% (rounds to 4%, matching Tables 3 and 4).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 2 (Study characteristics), Year (4+9+12+3=28), Clinical Specialty (13+5+2+2+6=28), and Task (27+1=28) all account for the 28 eligible studies, whereas the Journals section lists only 17 journals summing to 27 studies (Radiology 8, JAMA 2, Brain 2, AJR 2, plus 13 single-study journals). One eligible study's journal is omitted. In addition, 1/28 (3.57%) is truncated to 3% throughout Table 2 (whereas Tables 3 and 4 round 1/28 to 4%), causing the Journals percentage column to sum to only 89% (29+21+39=89%).
  - **Anchor (Table 2, Journals - Radiology, `table`, `parsed/tables/t2.json`):**
    > Radiology | 8 (29)
  - **Anchor (Table 2, Journals - last entry, `table`, `parsed/tables/t2.json`):**
    > Pediatrics | 1 (3)
  - **Anchor (Results (s3), `text`, `parsed/paper.md`):**
    > The search yielded 161 papers, of which 28 conformed to the eligibility criteria, see figure 1.
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 2: Journals counts sum to 8+2+2+2+13*1=27 (missing 1 of the 28 included studies), and truncating 1/28=3.57% to 3% (unlike Tables 3 and 4 which round 1/28 to 4%) produces a percentage sum of 89%.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
