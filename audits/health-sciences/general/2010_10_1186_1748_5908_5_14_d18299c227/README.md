# Audit Report: A systematic review of the use of theory in the design of guideline dissemination and implementation strategies and interpretation of the results of rigorous evaluations

## Executive Summary

- **Paper ID:** `10_1186_1748_5908_5_14_d18299c227`
- **Status:** `completed`
- **Authors:** Philippa A. Davies, Anne E. Walker, Jeremy Grimshaw
- **Year:** 2010
- **Venue:** Implementation Science
- **Discipline:** Health Sciences
- **DOI:** `10.1186/1748-5908-5-14`
- **PMCID:** `PMC2832624`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Systematic review and descriptive coding of theory use in 235 rigorous evaluations of clinical guideline dissemination and implementation strategies
- **Generated At:** 2026-12-28 22:17:15 UTC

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
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Methods; Results, paragraph 1]: 235 studies (published 1966-1998 per Abstract; 1976-1998 per Methods) were included; 53/235 (22.5%) employed theories (14 explicitly, 39 with some conceptual basis), 10 used individual constructs only, and 172 used neither.
  > Fifty-three of 235 studies (22.5%) were judged to have employed theories of behaviour or behaviour change (see Additional File 1) [5-67]. Of these, fourteen did so explicitly and thirty-nine were considered to have some conceptual basis. A further ten studies used individual constructs from theories only.
- **`C2`** [Results, paragraph 2; Table 1] (Tables: Table 1): 25 different theories accounted for 66 occasions of theory use (14 explicit across 11 theories; 52 with some conceptual basis across 'sixteen theories' in Results vs. 18 non-zero rows in Table 1).
  > Thirty-nine studies used sixteen theories within some conceptual basis.
- **`C3`** [Results, paragraph 2] (Tables: Table 1): Across the 66 occasions of theory use, theory was used in intervention choice/design 49 times (74.2%), process/mediator/moderator analyses 7 times (10.6%), and post hoc explanation 10 times (reported as 16.6%; actual 15.15%).
  > Theory was used during the intervention choice/design stage 49 times (74.2%), for process/mediator/moderator analyses seven times (10.6%) and for post hoc explanation 10 times (16.6%).

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [LOW] Stage-of-use percentage for post hoc explanation reported as 16.6% instead of 15.2% (sum = 101.4%) (`tkt_b2f5ad08b83f`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Results (paragraph 2), the authors break down the 66 occasions of theory use across mutually exclusive stages as 49 times (74.2%) for intervention choice/design, 7 times (10.6%) for process/mediator/moderator analyses, and 10 times (16.6%) for post hoc explanation. Computing 10/66 gives 15.15% (rounds to 15.2%), not 16.6% (an error of 1.45 percentage points). The three reported percentages sum to 101.4% instead of 100.0%. This is a localized arithmetic error that does not alter the study's conclusions.

**Evidence Anchors:**
- **Location:** Results, paragraph 2 (`text`, file `parsed/paper.md`)
> Theory was used during the intervention choice/design stage 49 times (74.2%), for process/mediator/moderator analyses seven times (10.6%) and for post hoc explanation 10 times (16.6%).

**Math / Logic Trace:**

Total occasions = 49 + 7 + 10 = 66. 49/66 = 74.24% (74.2%); 7/66 = 10.61% (10.6%); 10/66 = 15.15% (15.2%, not 16.6%). Reported sum = 74.2 + 10.6 + 16.6 = 101.4%.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_stage_pct.py
```
- **Observed Summary:** 10/66 = 15.15% (15.2%), not 16.6%; reported percentages sum to 101.4%.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Results (paragraph 2), the authors break down the 66 occasions of theory use across mutually exclusive stages as 49 times (74.2%) for intervention choice/design, 7 times (10.6%) for process/mediator/moderator analyses, and 10 times (16.6%) for post hoc explanation. Computing 10/66 gives 15.15% (rounds to 15.2%), not 16.6% (an error of 1.45 percentage points). The three reported percentages sum to 101.4% instead of 100.0%. This is a localized arithmetic error that does not alter the study's conclusions.
  - **Anchor (Results, paragraph 2, `text`, `parsed/paper.md`):**
    > Theory was used during the intervention choice/design stage 49 times (74.2%), for process/mediator/moderator analyses seven times (10.6%) and for post hoc explanation 10 times (16.6%).
  - **Verification Command (`analysis`):** `python3 verify_stage_pct.py` (exit `0` — 10/66 = 15.15% (15.2%), not 16.6%; reported percentages sum to 101.4%.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified: 49/66 = 74.24%, 7/66 = 10.61%, and 10/66 = 15.15% (15.2%), not 16.6%. The three reported percentages sum to 101.4%. No footnote or appendix note explains this arithmetic error; confirmed (minor).
  - **Anchor (Results, paragraph 2, `text`, `parsed/paper.md`):**
    > Theory was used during the intervention choice/design stage 49 times (74.2%), for process/mediator/moderator analyses seven times (10.6%) and for post hoc explanation 10 times (16.6%).
  - **Verification Command (`analysis`):** `python3 verify_stage_pct.py` (exit `0` — 10/66 = 15.15% (15.2%), not 16.6%; sum of reported percentages = 101.4%.)

### [LOW] Results states 16 theories used with 'some conceptual basis', while Table 1 lists 18 distinct theories (`tkt_7cd8bfa1df11`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Results (paragraph 2), the text states 'Thirty-nine studies used sixteen theories within some conceptual basis.' Counting the non-zero entries in the 'Used with some conceptual basis' column of Table 1 yields 18 distinct theories (summing to 52 occasions), not 16. By contrast, the 'Used explicitly' column matches the text exactly (14 occasions across 11 distinct theories). This is a localized count mismatch between prose and Table 1.

**Evidence Anchors:**
- **Location:** Results, paragraph 2 (`text`, file `parsed/paper.md`)
> Thirty-nine studies used sixteen theories within some conceptual basis.

**Math / Logic Trace:**

Non-zero entries in Table 1 'Used with some conceptual basis' column: PRECEDE (8), Diffusion of innovation (8), Information overload (7), Academic detailing (8), Social cognitive theory (4), Theory of reasoned action (2), Social influence (2), Social learning theory (2), Behaviour modification techniques (1), Field theory (2), Dual task theory (1), Four-step intervention (1), Goals/Emotions/personal capabilities (1), Health belief model (1), Learning styles (1), Rule-based expert system (1), Shot-gun method (1), Stages of change (1) = 18 distinct theories (sum = 52), vs. 16 stated in Results.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_table1_theories.py
```
- **Observed Summary:** Table 1 has 18 distinct non-zero theories in conceptual basis column (sum=52), contradicting text's 16.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Results (paragraph 2), the text states 'Thirty-nine studies used sixteen theories within some conceptual basis.' Counting the non-zero entries in the 'Used with some conceptual basis' column of Table 1 yields 18 distinct theories (summing to 52 occasions), not 16. By contrast, the 'Used explicitly' column matches the text exactly (14 occasions across 11 distinct theories). This is a localized count mismatch between prose and Table 1.
  - **Anchor (Results, paragraph 2, `text`, `parsed/paper.md`):**
    > Thirty-nine studies used sixteen theories within some conceptual basis.
  - **Verification Command (`analysis`):** `python3 verify_table1_theories.py` (exit `0` — Table 1 has 18 distinct non-zero theories in conceptual basis column (sum=52), contradicting text's 16.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 1: the 'Used with some conceptual basis' column has 18 non-zero rows (summing to 52 occasions), contradicting 'sixteen theories' in Results paragraph 2. Confirmed (minor).
  - **Anchor (Results, paragraph 2, `text`, `parsed/paper.md`):**
    > Thirty-nine studies used sixteen theories within some conceptual basis.
  - **Verification Command (`analysis`):** `python3 verify_table1_theories.py` (exit `0` — Table 1 lists 18 distinct theories in the 'some conceptual basis' column, not 16.)

### [LOW] 10-year discrepancy in review search period between Abstract (1966-1998) and Methods (1976-1998) (`tkt_2f62320c6ee6`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The Abstract describes a systematic review of studies 'published between 1966 and 1998', whereas the Methods section reports searching databases 'between 1976 and 1998 [4]'. This 10-year start-date discrepancy is localized and does not alter the coding of the 235 included studies, though it introduces ambiguity regarding the exact search timeframe.

**Evidence Anchors:**
- **Location:** Abstract, Methods (`text`, file `parsed/paper.md`)
> We conducted a systematic review of use of theory in 235 rigorous evaluations of guideline dissemination and implementation studies published between 1966 and 1998.
- **Location:** Methods, paragraph 1 (`text`, file `parsed/paper.md`)
> Briefly, we searched Medline, EMBASE, Health Star, the Cochrane Controlled Trials Register, and SIGLE (System for Information on Grey Literature in Europe) using a highly sensitive search strategy developed for the Cochrane Effective Practice and Organisation of Care (EPOC) group between 1976 and 1998 [4].

**Math / Logic Trace:**

1976 - 1966 = 10-year discrepancy between the stated study publication period in the Abstract (1966-1998) and the database search period in Methods (1976-1998).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The Abstract describes a systematic review of studies 'published between 1966 and 1998', whereas the Methods section reports searching databases 'between 1976 and 1998 [4]'. This 10-year start-date discrepancy is localized and does not alter the coding of the 235 included studies, though it introduces ambiguity regarding the exact search timeframe.
  - **Anchor (Abstract, Methods, `text`, `parsed/paper.md`):**
    > We conducted a systematic review of use of theory in 235 rigorous evaluations of guideline dissemination and implementation studies published between 1966 and 1998.
  - **Anchor (Methods, paragraph 1, `text`, `parsed/paper.md`):**
    > Briefly, we searched Medline, EMBASE, Health Star, the Cochrane Controlled Trials Register, and SIGLE (System for Information on Grey Literature in Europe) using a highly sensitive search strategy developed for the Cochrane Effective Practice and Organisation of Care (EPOC) group between 1976 and 1998 [4].
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified verbatim: Abstract states 'published between 1966 and 1998' while Methods states 'between 1976 and 1998 [4]'. Confirmed as a localized 10-year reporting discrepancy (minor).
  - **Anchor (Abstract, Methods, `text`, `parsed/paper.md`):**
    > We conducted a systematic review of use of theory in 235 rigorous evaluations of guideline dissemination and implementation studies published between 1966 and 1998.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
