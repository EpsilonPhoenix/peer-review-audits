# Audit Report: Game-based Learning and 21st century skills: A review of recent research

## Executive Summary

- **Paper ID:** `10_1016_j_chb_2016_05_023_7f3c0cfe73`
- **Status:** `completed`
- **Authors:** Meihua Qian, Karen Rebecca Clark
- **Year:** 2016
- **Venue:** Computers in Human Behavior
- **Discipline:** Social Sciences
- **DOI:** `10.1016/j.chb.2016.05.023`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Systematic literature review of quantitative game-based learning (GBL) studies published 2010-2014 across six journals (Academic Search Complete initial yield 3,118; 397 journal articles screened by two raters, kappa=0.82; 137 included; 29 targeting 21st century skills analyzed in depth).
- **Generated At:** 2026-12-28 21:51:40 UTC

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

- **`C1`** [Section 3.2 & Section 4.1] (Tables: Table 3): From 137 quantitative GBL studies (2010-2014, six journals; interrater reliability kappa = 0.82), 29 papers (21%) investigated 21st century skills as outcomes.
  > A total of 29 papers (21%) investigated 21st century skills.
- **`C2`** [Section 4.2.3, Table 1, Section 5] (Tables: Table 1): Across the 29 papers targeting 21st century skills, 76% (22/29) explicitly referenced at least one established learning theory, led by constructivism (13 papers) and constructionism (4 papers).
  > Analysis of the 29 studies investigating 21st century skills development using GBL reveals that the majority of the studies (76%) explicitly referenced at least one established learning theory in the research design and/or in the game design (Table 1)
- **`C3`** [Section 4.2.5, Table 3, Figure 3] (Tables: Table 3): The 29 papers reported 97 total outcomes, of which 85% were statistically significant (p < 0.05) and 34% (33/97) were associated with medium to large effect sizes.
  > Twenty nine papers investigating the effects of GBL on 21st century skills reported a total of 97 outcomes, with 85% of the re-sults being significant (i.e., p < 0.05), and roughly one-third (34%) being associated with medium to large effect sizes (Fig. 3).
- **`C4`** [Section 4.2.6, Table 3, Section 5] (Tables: Table 3): Table 3 reports that design-based games produced 17 of 28 moderate-to-large effect sizes (13 large, 4 moderate, 1 small), whereas 6 mobile (AR) papers reported 12 results with zero effect sizes.
  > Design-based games seemed to be more effective than educational or entertainment games as 17 out of 28 results were practically significant (see Table 3).
- **`C5`** [Section 4.2.7, Table 4] (Tables: Table 4): Table 4 maps game design elements to reported effect sizes with column totals stated as 74 large, 36 moderate, and 4 small effect sizes.
  > Table 4 displays the relationship between game design elements implemented in the 29 studies and the practical significance of the empirical findings.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [LOW] Table 4 'Large effect size' column sums to 64, not the printed total of 74 (`tkt_640d5fef5396`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Table 4 (effect sizes by game design element), the column header prints 'total = 74' for Large effect size, 'total = 36' for Moderate effect size, and 'total = 4' for Small effect size. Summing all 17 rows yields 64 (not 74, a discrepancy of -10) for Large effect size, while Moderate (36) and Small (4) match their printed totals exactly.

**Evidence Anchors:**
- **Location:** Table 4, column header (page 56) (`table`, file `parsed/paper.md`)
> Large effect sizea (total 1⁄4 74)

**Math / Logic Trace:**

Table 4 Large effect size rows: Challenge 2 + Collaboration 8 + Competition 10 + Complexity 5 + Control 3 + Exploration & Discovery 8 + Goals 2 + Interactivity 4 + Low Stakes Failure 3 + Narrative 2 + Realism 1 + Role Play 6 + Rules 2 + Scaffolds 0 + Self-Expression 7 + Strategy 1 + Surprise & Uncertainty 0 = 64. Printed header says total = 74 (diff = -10). Moderate sums to 36 (= 36) and Small sums to 4 (= 4).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 /tmp/verify_qian2016_table4.py
```
- **Observed Summary:** Table 4 Large column sums to 64 vs printed 74 (-10); Moderate sums to 36 (=36); Small sums to 4 (=4).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 4 (effect sizes by game design element), the column header prints 'total = 74' for Large effect size, 'total = 36' for Moderate effect size, and 'total = 4' for Small effect size. Summing all 17 rows yields 64 (not 74, a discrepancy of -10) for Large effect size, while Moderate (36) and Small (4) match their printed totals exactly.
  - **Anchor (Table 4, column header (page 56), `table`, `parsed/paper.md`):**
    > Large effect sizea (total 1⁄4 74)
  - **Verification Command (`analysis`):** `python3 /tmp/verify_qian2016_table4.py` (exit `0` — Table 4 Large column sums to 64 vs printed 74 (-10); Moderate sums to 36 (=36); Small sums to 4 (=4).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 4 and its column header/note. The 17 rows in the 'Large effect size' column sum to 64, whereas the column header prints 'total = 74' (-10 discrepancy). Both other columns match exactly (Moderate = 36, Small = 4). No footnote accounts for 10 missing counts.
  - **Anchor (Table 4, column header (page 56), `table`, `parsed/paper.md`):**
    > Large effect sizea (total 1⁄4 74)
  - **Verification Command (`analysis`):** `python3 /tmp/verify_qian2016_table4.py` (exit `0` — Confirmed Large column sums to 64 vs printed 74 (-10); Moderate = 36; Small = 4.)

### [LOW] Table 1 lists 24 unique studies (82.8%), whereas Sections 4.2.3 and 5 report 22 studies (76%) (`tkt_eb2f338e65c6`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Section 4.2.3 states that 76% of the 29 studies referenced an established learning theory (and Section 5 states 22 of 29, since 22/29 = 75.9%), citing Table 1. Deduplicating the 28 total study entries listed across the 10 rows of Table 1 yields 24 unique studies (82.8%), a discrepancy of +2 papers.

**Evidence Anchors:**
- **Location:** Section 5 (Discussion), page 56 (`text`, file `parsed/paper.md`)
> A further review of the 29 articles investigating 21st century outcomes indicates that 22 referenced one or more learning theories as a theoretical framework.
- **Location:** Section 4.2.3 (Learning theories), page 54 (`text`, file `parsed/paper.md`)
> Analysis of the 29 studies investigating 21st century skills development using GBL reveals that the majority of the studies (76%) explicitly referenced at least one established learning theory in the research design and/or in the game design (Table 1)

**Math / Logic Trace:**

Table 1 has 28 entries across 10 rows. Repeated studies are Hou and Li (2014) (appears 4 times: Constructivism, Constructionism, Flow theory, Situated learning theory) and Ryu and Parsons (2012) (appears 2 times: Activity theory, Flow theory). Removing the 3 + 1 = 4 duplicate entries gives 28 - 4 = 24 unique studies (24/29 = 82.8%), not 22 (22/29 = 75.9%).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 /tmp/verify_qian2016_table1.py
```
- **Observed Summary:** Verified 28 total entries in Table 1 deduplicate to 24 unique studies (82.8% of 29) vs 22 (76%) reported in text.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Section 4.2.3 states that 76% of the 29 studies referenced an established learning theory (and Section 5 states 22 of 29, since 22/29 = 75.9%), citing Table 1. Deduplicating the 28 total study entries listed across the 10 rows of Table 1 yields 24 unique studies (82.8%), a discrepancy of +2 papers.
  - **Anchor (Section 5 (Discussion), page 56, `text`, `parsed/paper.md`):**
    > A further review of the 29 articles investigating 21st century outcomes indicates that 22 referenced one or more learning theories as a theoretical framework.
  - **Anchor (Section 4.2.3 (Learning theories), page 54, `text`, `parsed/paper.md`):**
    > Analysis of the 29 studies investigating 21st century skills development using GBL reveals that the majority of the studies (76%) explicitly referenced at least one established learning theory in the research design and/or in the game design (Table 1)
  - **Verification Command (`analysis`):** `python3 /tmp/verify_qian2016_table1.py` (exit `0` — Verified 28 total entries in Table 1 deduplicate to 24 unique studies (82.8% of 29) vs 22 (76%) reported in text.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified all 28 study entries across the 10 rows of Table 1. After removing duplicates for Hou and Li (2014) (4 appearances -> 3 duplicates) and Ryu and Parsons (2012) (2 appearances -> 1 duplicate), 24 unique studies remain (82.8% of 29), contradicting the text's claim of 22 studies (76% = 22/29). Severity is minor because both figures confirm a large majority of reviewed studies referenced a learning theory.
  - **Anchor (Section 5 (Discussion), page 56, `text`, `parsed/paper.md`):**
    > A further review of the 29 articles investigating 21st century outcomes indicates that 22 referenced one or more learning theories as a theoretical framework.
  - **Verification Command (`analysis`):** `python3 /tmp/verify_qian2016_table1.py` (exit `0` — Confirmed 28 total entries in Table 1 deduplicate to 24 unique studies (82.8% of 29) vs 22 (76%) stated in text.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
