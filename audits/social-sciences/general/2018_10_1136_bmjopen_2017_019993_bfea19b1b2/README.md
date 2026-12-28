# Audit Report: Can rapid approaches to qualitative analysis deliver timely, valid findings to clinical leaders? A mixed methods study comparing rapid and thematic analysis

## Executive Summary

- **Paper ID:** `10_1136_bmjopen_2017_019993_bfea19b1b2`
- **Status:** `completed`
- **Authors:** Beck Taylor, Catherine L. Henshall, Sara L. Kenyon, Ian J Litchfield, Sheila Margaret Greenfield
- **Year:** 2018
- **Venue:** BMJ Open
- **Discipline:** Social Sciences
- **DOI:** `10.1136/bmjopen-2017-019993`
- **PMCID:** `PMC6194404`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Mixed methods comparative evaluation of rapid analysis (RA) vs thematic analysis (TA) using the framework method on the same UK NHS home birth service evaluation dataset (21 interviews, 1 focus group, 8 documents)
- **Generated At:** 2026-12-28 22:14:12 UTC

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
| Deterministic Forensics Flags | 4 |
| Flags by Severity | high: 2, medium: 2 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract & Results (Comparison of time) & Table 3] (Tables: Table 3): Rapid analysis data management took 43 hours vs 116.5 hours for thematic analysis, while total time was 100 hours vs 126.5 hours (with interpretation/write-up taking 52 hours vs 8 hours).
  > Rapid analysis data management took less time than thematic analysis (43 hours vs 116.5 hours). Rapid analysis took 100 hours, and thematic analysis took 126.5 hours in total, with interpretation and write up taking much longer in the rapid analysis (52 hours vs 8 hours).
- **`C2`** [Table 3] (Tables: Table 3): Table 3 breaks down time taken into Primary data review and management (RA: 48h, TA: 118.5h) and Interpretation and report writing (RA: 52h, TA: 8h), summing to totals of 100h (RA) and 126.5h (TA).
  > Total | 25 | 23 | 48 | Total | 108 | 10.5 | 118.5
- **`C3`** [Abstract & Discussion (Possible explanations for the difference in findings)] (Tables: Table 4): Rapid analysis findings overlapped with 79% of thematic analysis findings, stated in Discussion as 78 of 153 (79%).
  > The RA findings accounted for 78 of the 153, or 79% of the findings delivered by the TA.
- **`C4`** [Results (Comparison of findings), Table 4, Table 5] (Tables: Table 4, Table 5): Eighty findings could not be matched across the two teams, reported in text and Table 5 as 46 (37%) RA and 34 (21%) TA, versus Table 4 reporting 48 (37%) RA and 32 (21%) TA.
  > Eighty findings could not be matched: 46 or 37% of all RA findings and 34 (21%) of the TA findings.
- **`C5`** [Results (Comparison of recommendations) & Table 4] (Tables: Table 4): Rapid analysis generated 64 recommendations (26 unmatched, 41%) and thematic analysis generated 93 recommendations (42 unmatched, 45%), with 32 matched and 26 partially matched.
  > A further 26 (41%) of the RA recommendations and 42 (43%) of the TA recommendations had no match.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_3f0d3bca4977` | `table_math` | `HIGH` | table:t3 | 100 | 200 | Column total mismatch in t3 [Rapid analysis team / Time taken (hours) / Total]: reported total is 100, but constituent rows sum to 200 (tolerance ±0.5). (`Total [Rapid analysis team / Time taken (hours) / Total]: 100`) |
| `flg_974e090a28fb` | `table_math` | `HIGH` | table:t3 | 126.5 | 253 | Column total mismatch in t3 [Thematic analysis team / Time taken (hours) / Total]: reported total is 126.5, but constituent rows sum to 253 (tolerance ±0.45). (`Total [Thematic analysis team / Time taken (hours) / Total]: 126.5`) |
| `flg_f8fc7096abe8` | `table_math` | `MEDIUM` | table:t4 | expected 100% | 219.00% | Percentage column 'Rapid analysis' in t4 sums to 219.00% instead of 100% (tolerance ±3.50%). (`Column 'Rapid analysis' percentages (7 rows)`) |
| `flg_fe1c8bffea3f` | `table_math` | `MEDIUM` | table:t4 | expected 100% | 205.00% | Percentage column 'Thematic analysis' in t4 sums to 205.00% instead of 100% (tolerance ±3.50%). (`Column 'Thematic analysis' percentages (7 rows)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [MEDIUM] Abstract and Results misreport Table 3 data management hours (43h vs 48h; 116.5h vs 118.5h) (`tkt_ae7acfa7d698`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The Abstract and Results ('Comparison of time') state that data management took 43 hours for rapid analysis (RA) and 116.5 hours for thematic analysis (TA), while also stating that interpretation/write-up took 52 hours (RA) and 8 hours (TA) and that totals were 100 hours (RA) and 126.5 hours (TA). However, 43 + 52 = 95 (not 100) and 116.5 + 8 = 124.5 (not 126.5). Table 3 reports 48 hours for RA data management (11+4+24+4+5 = 48; 48+52 = 100) and 118.5 hours for TA data management (20.5+4+82+4+8 = 118.5; 118.5+8 = 126.5). The 5-hour RA discrepancy exactly matches the 'Reviewing matrix' row (5h) in Table 3.

**Evidence Anchors:**
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> Rapid analysis data management took less time than thematic analysis (43 hours vs 116.5 hours). Rapid analysis took 100 hours, and thematic analysis took 126.5 hours in total, with interpretation and write up taking much longer in the rapid analysis (52 hours vs 8 hours).
- **Location:** Results — Comparison of time (`text`, file `parsed/paper.md`)
> The RA data review and management took around a third of the time of the TA (43 hours and 116.5 hours, respectively). The reverse was true of the report writing; RA was more than six times longer at 52 hours.

**Math / Logic Trace:**

Table 3 RA data management rows: 11 + 4 + 24 + 4 + 5 = 48h (plus 52h IR = 100h). Abstract/Results report 43h (43 + 52 = 95h, 5h short). Table 3 TA data management rows: 20.5 + 4 + 82 + 4 + 8 = 118.5h (plus 8h IR = 126.5h). Abstract/Results report 116.5h (116.5 + 8 = 124.5h, 2h short).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_t3_text.py
```
- **Observed Summary:** RA DM=48h in Table 3 vs 43h in text (diff=5h); TA DM=118.5h in Table 3 vs 116.5h in text (diff=2.0h).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The Abstract and Results ('Comparison of time') state that data management took 43 hours for rapid analysis (RA) and 116.5 hours for thematic analysis (TA), while also stating that interpretation/write-up took 52 hours (RA) and 8 hours (TA) and that totals were 100 hours (RA) and 126.5 hours (TA). However, 43 + 52 = 95 (not 100) and 116.5 + 8 = 124.5 (not 126.5). Table 3 reports 48 hours for RA data management (11+4+24+4+5 = 48; 48+52 = 100) and 118.5 hours for TA data management (20.5+4+82+4+8 = 118.5; 118.5+8 = 126.5). The 5-hour RA discrepancy exactly matches the 'Reviewing matrix' row (5h) in Table 3.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > Rapid analysis data management took less time than thematic analysis (43 hours vs 116.5 hours). Rapid analysis took 100 hours, and thematic analysis took 126.5 hours in total, with interpretation and write up taking much longer in the rapid analysis (52 hours vs 8 hours).
  - **Anchor (Results — Comparison of time, `text`, `parsed/paper.md`):**
    > The RA data review and management took around a third of the time of the TA (43 hours and 116.5 hours, respectively). The reverse was true of the report writing; RA was more than six times longer at 52 hours.
  - **Verification Command (`analysis`):** `python3 verify_t3_text.py` (exit `0` — RA DM=48h in Table 3 vs 43h in text (diff=5h); TA DM=118.5h in Table 3 vs 116.5h in text (diff=2.0h).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified via verify_t3_text.py and Table 3: RA data management rows sum to 48h (48+52=100h), not 43h (43+52=95h), and TA data management rows sum to 118.5h (118.5+8=126.5h), not 116.5h (116.5+8=124.5h). Both the Abstract and Results misreport these subtotals while citing the correct grand totals.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > Rapid analysis data management took less time than thematic analysis (43 hours vs 116.5 hours).
  - **Verification Command (`analysis`):** `python3 verify_t3_text.py` (exit `0` — Confirmed: Table 3 RA DM=48h vs text 43h; TA DM=118.5h vs text 116.5h.)

### [MEDIUM] Discussion states 78 of 153 equals 79% (actual value is 50.98%) (`tkt_dd7e0136a88e`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Discussion ('Possible explanations for the difference in findings'), the paper states: 'The RA findings accounted for 78 of the 153, or 79% of the findings delivered by the TA.' Actually, 78 / 153 = 50.98% (which Table 4 correctly reports as 51%). The 79% figure equals 100% − 21% (the complement of the TA 'No match found' rate of 21% in Table 4), which overstates the full-match overlap by 28 percentage points when attributed to 78/153.

**Evidence Anchors:**
- **Location:** Discussion — Possible explanations for the difference in findings (`text`, file `parsed/paper.md`)
> The RA findings accounted for 78 of the 153, or 79% of the findings delivered by the TA.

**Math / Logic Trace:**

78 / 153 = 0.5098 = 50.98% (Table 4 reports 51%), whereas 100% - 21% = 79%.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_t4_t5.py
```
- **Observed Summary:** 78/153 = 50.98% (Table 4 reports 51%), not 79% (which is 100% - 21%).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Discussion ('Possible explanations for the difference in findings'), the paper states: 'The RA findings accounted for 78 of the 153, or 79% of the findings delivered by the TA.' Actually, 78 / 153 = 50.98% (which Table 4 correctly reports as 51%). The 79% figure equals 100% − 21% (the complement of the TA 'No match found' rate of 21% in Table 4), which overstates the full-match overlap by 28 percentage points when attributed to 78/153.
  - **Anchor (Discussion — Possible explanations for the difference in findings, `text`, `parsed/paper.md`):**
    > The RA findings accounted for 78 of the 153, or 79% of the findings delivered by the TA.
  - **Verification Command (`analysis`):** `python3 verify_t4_t5.py` (exit `0` — 78/153 = 50.98% (Table 4 reports 51%), not 79% (which is 100% - 21%).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified via verify_t4_t5.py: 78/153 = 50.98% (Table 4 correctly shows 51%), not 79%. The 79% figure is 100% - 21% (the complement of the TA unmatched rate), creating a 28-percentage-point error in the Discussion's parenthetical/statement.
  - **Anchor (Discussion — Possible explanations for the difference in findings, `text`, `parsed/paper.md`):**
    > The RA findings accounted for 78 of the 153, or 79% of the findings delivered by the TA.
  - **Verification Command (`analysis`):** `python3 verify_t4_t5.py` (exit `0` — Confirmed: 78/153 = 50.98% (Table 4: 51%), not 79%.)

### [LOW] Table 4 disagrees with Results and Table 5 on unmatched findings counts (48/32 vs 46/34) and TA recommendation unmatched % (45% vs 43%) (`tkt_37a1b775bd50`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Table 4 reports 'No match found' findings as 48 (37%) for RA and 32 (21%) for TA (total 80). However, Results ('Comparison of findings') and Table 5 report 46 (37%) for RA and 34 (21%) for TA (also summing to 80)—a shift of exactly 2 findings between columns, while keeping the percentages from Table 4 (46/131 = 35.1%, not 37%; 34/153 = 22.2%, not 21%). Separately, Results ('Comparison of recommendations') reports '42 (43%)' unmatched TA recommendations, whereas 42/93 = 45.16% (Table 4 correctly lists 45%).

**Evidence Anchors:**
- **Location:** Results — Comparison of findings (`text`, file `parsed/paper.md`)
> Eighty findings could not be matched: 46 or 37% of all RA findings and 34 (21%) of the TA findings.
- **Location:** Results — Comparison of recommendations (`text`, file `parsed/paper.md`)
> A further 26 (41%) of the RA recommendations and 42 (43%) of the TA recommendations had no match.

**Math / Logic Trace:**

RA unmatched: Table 4 = 48/131 = 36.64% (37%), Text/Table 5 = 46/131 = 35.11% (35%). TA unmatched: Table 4 = 32/153 = 20.92% (21%), Text/Table 5 = 34/153 = 22.22% (22%). TA unmatched recs: 42/93 = 45.16% (Table 4: 45%; Results text: 43%).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_t4_t5.py
```
- **Observed Summary:** RA 46/131=35.11% vs Table 4 48/131=36.64%; TA 34/153=22.22% vs 32/153=20.92%; TA rec 42/93=45.16% vs text 43%.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Table 4 reports 'No match found' findings as 48 (37%) for RA and 32 (21%) for TA (total 80). However, Results ('Comparison of findings') and Table 5 report 46 (37%) for RA and 34 (21%) for TA (also summing to 80)—a shift of exactly 2 findings between columns, while keeping the percentages from Table 4 (46/131 = 35.1%, not 37%; 34/153 = 22.2%, not 21%). Separately, Results ('Comparison of recommendations') reports '42 (43%)' unmatched TA recommendations, whereas 42/93 = 45.16% (Table 4 correctly lists 45%).
  - **Anchor (Results — Comparison of findings, `text`, `parsed/paper.md`):**
    > Eighty findings could not be matched: 46 or 37% of all RA findings and 34 (21%) of the TA findings.
  - **Anchor (Results — Comparison of recommendations, `text`, `parsed/paper.md`):**
    > A further 26 (41%) of the RA recommendations and 42 (43%) of the TA recommendations had no match.
  - **Verification Command (`analysis`):** `python3 verify_t4_t5.py` (exit `0` — RA 46/131=35.11% vs Table 4 48/131=36.64%; TA 34/153=22.22% vs 32/153=20.92%; TA rec 42/93=45.16% vs text 43%.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified across Table 4, Table 5, and Results text: Table 4 reports 48 (37%) RA / 32 (21%) TA unmatched findings whereas Results and Table 5 report 46 (37%) / 34 (21%); also 42/93 = 45.16% (Table 4: 45%) vs Results text citing 43%. Minor localized inconsistencies.
  - **Anchor (Results — Comparison of findings, `text`, `parsed/paper.md`):**
    > Eighty findings could not be matched: 46 or 37% of all RA findings and 34 (21%) of the TA findings.
  - **Verification Command (`analysis`):** `python3 verify_t4_t5.py` (exit `0` — Confirmed: 46/131=35.11% vs 48/131=36.64%; 34/153=22.22% vs 32/153=20.92%; 42/93=45.16% vs 43%.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
