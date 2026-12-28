# Audit Report: Characteristics and knowledge synthesis approach for 456 network meta-analyses: a scoping review

## Executive Summary

- **Paper ID:** `10_1186_s12916_016_0764_6_4af38b8573`
- **Status:** `completed`
- **Authors:** Wasifa Zarin, Areti Angeliki Veroniki, Vera Nincic, Afshin Vafaei, Emily Reynen, Sanober S. Motiwala, Jesmin Antony, Shannon M. Sullivan, Patricia de los Rios, Caitlin Daly, Joycelyne Efua Ewusie, Μαρία Πετροπούλου, Adriani Nikolakopoulou, Anna Chaimani, Georgia Salanti, Sharon Elizabeth Straus, Andrea C. Tricco
- **Year:** 2017
- **Venue:** BMC Medicine
- **Discipline:** Social Sciences
- **DOI:** `10.1186/s12916-016-0764-6`
- **PMCID:** `PMC5215202`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Scoping review of 456 network meta-analyses (NMAs) appraised with AMSTAR (n=438) and ISPOR Analysis subdomain (n=456)
- **Generated At:** 2026-12-28 22:25:26 UTC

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
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Results (Literature search, Study characteristics); Table 1; Discussion] (Tables: Table 1): 456 NMAs were included after screening 3,538 unique citations and 877 full-text papers; Abstract states 'published between 1997 and 2015', whereas Results/Discussion/Table 1 state July 1999 to 2015.
  > These were published between 1997 and 2015, with 95% published after 2006.
- **`C2`** [Abstract; Results (Knowledge synthesis steps); Table 2] (Tables: Table 2): Abstract states 84% searched two or more electronic databases, whereas Results and Table 2 report 93% (407/438; 89.3% of all 456).
  > Overall, 84% searched two or more electronic databases, 62% searched for grey literature, 58% performed duplicate study selection and data abstraction (independently), and 62% assessed risk of bias.
- **`C3`** [Results (Knowledge synthesis steps); Table 2] (Tables: Table 2): Results reports duplicate quality assessment in 41% (n=186) of the 438 NMAs, whereas Table 2 lists n=181 (41.3%), which sums cleanly to 438.
  > More than half (54%, n = 238) of the NMAs completed data abstraction in duplicate, and 41% (n = 186) assessed quality in duplicate.
- **`C4`** [Results (AMSTAR assessment; ISPOR assessment)]: AMSTAR quality assessment (n=438) rated 25% (n=109) high, 57% (n=251) moderate, and 18% (n=78) low (median 6, IQR 4-7); ISPOR assessment (n=456) showed only 13% (n=57) reported random-effects heterogeneity assumptions.
  > Only 13% (n = 57) discussed the heterogeneity assumption (i.e., choosing between network-specific and comparison-specific heterogeneity) used for the random-effects model, while 81% (n = 368) failed to report this item.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_8c301054b152` | `sample_drift` | `HIGH` | sec:sec14 | max_N=456 | min_analysis_N=71 (-385, -84.4%) | Unexplained sample size drop from 456 (sec:sec13) to 71 (sec:sec14): drop of 385 observations (84.4%) with no nearby exclusion/attrition explanation. (`n = 456 (sec:sec13) -> n = 71 (sec:sec14)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [LOW] Abstract reports 84% searched >=2 electronic databases vs. 93% (407/438) in Results and Table 2 (89.3% of 456) (`tkt_1046f4a003b3`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The Abstract reports 'Overall, 84% searched two or more electronic databases'. However, both Results (Knowledge synthesis steps) and Table 2 report 407/438 = 92.9% (93%) searched more than one database. Even using the full denominator of 456 NMAs, 407/456 = 89.25%, still 5.25 percentage points higher than the Abstract's 84%.

**Evidence Anchors:**
- **Location:** Abstract, Results (`text`, file `parsed/paper.md`)
> Overall, 84% searched two or more electronic databases, 62% searched for grey literature, 58% performed duplicate study selection and data abstraction (independently), and 62% assessed risk of bias.
- **Location:** Results (Knowledge synthesis steps) (`text`, file `parsed/paper.md`)
> Ninety-three percent (n = 407) of the NMAs searched at least two databases

**Math / Logic Trace:**

407 / 438 = 92.92% (reported 93% in Results and Table 2). 407 / 456 = 89.25%. Neither matches the Abstract's 84%.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_nma_counts.py
```
- **Observed Summary:** 407/438 = 92.92%, 407/456 = 89.25%, both contradicting Abstract's 84%.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The Abstract reports 'Overall, 84% searched two or more electronic databases'. However, both Results (Knowledge synthesis steps) and Table 2 report 407/438 = 92.9% (93%) searched more than one database. Even using the full denominator of 456 NMAs, 407/456 = 89.25%, still 5.25 percentage points higher than the Abstract's 84%.
  - **Anchor (Abstract, Results, `text`, `parsed/paper.md`):**
    > Overall, 84% searched two or more electronic databases, 62% searched for grey literature, 58% performed duplicate study selection and data abstraction (independently), and 62% assessed risk of bias.
  - **Anchor (Results (Knowledge synthesis steps), `text`, `parsed/paper.md`):**
    > Ninety-three percent (n = 407) of the NMAs searched at least two databases
  - **Verification Command (`analysis`):** `python3 verify_nma_counts.py` (exit `0` — 407/438 = 92.92%, 407/456 = 89.25%, both contradicting Abstract's 84%.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified: 407/438 = 92.92% (reported 93% in Results and Table 2) and 407/456 = 89.25%; neither matches the Abstract's 84%. Confirmed (minor).
  - **Anchor (Abstract, Results, `text`, `parsed/paper.md`):**
    > Overall, 84% searched two or more electronic databases, 62% searched for grey literature, 58% performed duplicate study selection and data abstraction (independently), and 62% assessed risk of bias.
  - **Verification Command (`analysis`):** `python3 verify_nma_counts.py` (exit `0` — 407/438 = 92.92% and 407/456 = 89.25%, both contradicting Abstract's 84%.)

### [LOW] Results reports duplicate quality assessment in n=186 NMAs vs. n=181 in Table 2 (`tkt_c77a64610fcd`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Results (Knowledge synthesis steps), the text reports '41% (n = 186) assessed quality in duplicate.' However, Table 2 reports 'Two or more independent reviewers: 181 (41.3)'. The Table 2 rows sum cleanly to 438 (181 + 21 + 9 + 133 + 94 = 438), whereas substituting 186 yields 443 (+5 above n=438). This is a localized count mismatch.

**Evidence Anchors:**
- **Location:** Results (Knowledge synthesis steps) (`text`, file `parsed/paper.md`)
> More than half (54%, n = 238) of the NMAs completed data abstraction in duplicate, and 41% (n = 186) assessed quality in duplicate.

**Math / Logic Trace:**

Table 2 Quality appraisal rows: 181 + 21 + 9 + 133 + 94 = 438 (181/438 = 41.32%). Using Results' n=186 gives 186 + 21 + 9 + 133 + 94 = 443 (≠ 438).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_nma_counts.py
```
- **Observed Summary:** Table 2 Quality appraisal sums to 438 with n=181, vs. 443 with Results' n=186.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Results (Knowledge synthesis steps), the text reports '41% (n = 186) assessed quality in duplicate.' However, Table 2 reports 'Two or more independent reviewers: 181 (41.3)'. The Table 2 rows sum cleanly to 438 (181 + 21 + 9 + 133 + 94 = 438), whereas substituting 186 yields 443 (+5 above n=438). This is a localized count mismatch.
  - **Anchor (Results (Knowledge synthesis steps), `text`, `parsed/paper.md`):**
    > More than half (54%, n = 238) of the NMAs completed data abstraction in duplicate, and 41% (n = 186) assessed quality in duplicate.
  - **Verification Command (`analysis`):** `python3 verify_nma_counts.py` (exit `0` — Table 2 Quality appraisal sums to 438 with n=181, vs. 443 with Results' n=186.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified: Table 2 Quality appraisal sums to 181+21+9+133+94 = 438 exactly, whereas Results text reports n=186 (which would sum to 443). Confirmed (minor).
  - **Anchor (Results (Knowledge synthesis steps), `text`, `parsed/paper.md`):**
    > More than half (54%, n = 238) of the NMAs completed data abstraction in duplicate, and 41% (n = 186) assessed quality in duplicate.

### [LOW] Abstract reports publication span as 1997-2015 vs. July 1999-2015 in Results, Discussion, and Table 1 (`tkt_fdd447222abb`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The Abstract states that the 456 included NMAs 'were published between 1997 and 2015', whereas Results ('Study characteristics'), Discussion, and Table 1 all report that the earliest publication year is 1999 (July 1999 to 2015; Table 1 first bin is '1999–2002'). This is a localized 2-year reporting discrepancy.

**Evidence Anchors:**
- **Location:** Abstract, Results (`text`, file `parsed/paper.md`)
> These were published between 1997 and 2015, with 95% published after 2006.
- **Location:** Results (Study characteristics) (`text`, file `parsed/paper.md`)
> NMAs in our database were published between July 1999 and February 2015, with 95% (n = 432) published after 2006 (Table 1).

**Math / Logic Trace:**

1999 - 1997 = 2-year discrepancy in the stated earliest publication year (Abstract 1997 vs. Results/Discussion/Table 1 1999).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The Abstract states that the 456 included NMAs 'were published between 1997 and 2015', whereas Results ('Study characteristics'), Discussion, and Table 1 all report that the earliest publication year is 1999 (July 1999 to 2015; Table 1 first bin is '1999–2002'). This is a localized 2-year reporting discrepancy.
  - **Anchor (Abstract, Results, `text`, `parsed/paper.md`):**
    > These were published between 1997 and 2015, with 95% published after 2006.
  - **Anchor (Results (Study characteristics), `text`, `parsed/paper.md`):**
    > NMAs in our database were published between July 1999 and February 2015, with 95% (n = 432) published after 2006 (Table 1).
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified verbatim: Abstract states 'published between 1997 and 2015' while Results, Discussion, and Table 1 all start at 1999 (July 1999 to 2015). Confirmed (minor).
  - **Anchor (Abstract, Results, `text`, `parsed/paper.md`):**
    > These were published between 1997 and 2015, with 95% published after 2006.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
