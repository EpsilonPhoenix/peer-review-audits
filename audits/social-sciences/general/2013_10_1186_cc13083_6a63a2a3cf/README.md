# Audit Report: Randomized controlled trials in pediatric critical care: a scoping review

## Executive Summary

- **Paper ID:** `10_1186_cc13083_6a63a2a3cf`
- **Status:** `completed`
- **Authors:** Mark Duffett, Karen L. M. Choong, Lisa Hartling, Kusum Menon, Lehana Thabane, Deborah J Cook
- **Year:** 2013
- **Venue:** Critical Care
- **Discipline:** Social Sciences
- **DOI:** `10.1186/cc13083`
- **PMCID:** `PMC4057256`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Scoping review of 248 pediatric critical care RCTs (1986-2013; MEDLINE, EMBASE, LILACS, CENTRAL) with descriptive counts, percentages, Cochrane Risk of Bias assessment, and linear trend regression.
- **Generated At:** 2026-12-28 22:25:13 UTC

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

- **`C1`** [Abstract; Results / Trial publication] (Tables: t1): 248 RCTs randomizing 27,013 children (range 6 to 4,947) were included; the top five journals published 31+29+19+7+7 = 93 trials, reported as 32% of included trials.
  > The five journals that published the highest number of trials: Pediatric Critical Care Medicine (31), Critical Care Medicine (29), Intensive Care Medicine (19), Journal of Pediatrics (7) and The New England Journal of Medicine (7) published 32% of the included trials.
- **`C2`** [Results / Risk of bias]: Overall risk of bias was low for 11 (4%) trials, high for 108 (44%), and unclear for 129 (reported as 44%); 9 trials (reported as 6%) were quasi-randomized.
  > The overall risk of bias was low for 11 (4%) trials, high for 108 (44%) and unclear for the remaining 129 (44%).
- **`C3`** [Results / Description of included trials; Tables 1, 3, 4] (Tables: t1, t3, t4): Table 1 reports primary outcome types, funding sources, and early stopping (No 79, Yes 34 [15%], Unclear 133 [54%]); Table 3 reports conditions including Infection 33 (9%) and Cardiac 19 (8%); Table 4 reports Devices 27 (11%) and Acid suppression 8 (8%).
  > Similarly, pharmacological interventions were studied in the majority of RCTs; although 27% of RCTs studied devices, there were no trials focused on renal replacement therapy or extracorporal membrane oxygenation.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [MEDIUM] Risk of bias 'unclear' reported as 44% instead of 52% (129/248), and quasi-randomized as 6% instead of 3.6% (9/248) (`tkt_0ac9b3abb058`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Results (Risk of bias) states overall risk of bias was low in 11 (4%), high in 108 (44%), and unclear in 129 (44%) — summing to 92% instead of 100%, because 129/248 = 52.02%. The same paragraph states 'Nine (6%) trials were quasi-randomized trials', whereas 9/248 = 3.63% (4%).

**Evidence Anchors:**
- **Location:** Results / Risk of bias (`text`, file `parsed/paper.md`)
> The overall risk of bias was low for 11 (4%) trials, high for 108 (44%) and unclear for the remaining 129 (44%).
- **Location:** Results / Risk of bias (`text`, file `parsed/paper.md`)
> Nine (6%) trials were quasi-randomized trials: using a process such as alternation or date of admission to assign participants to treatment groups.

**Math / Logic Trace:**

N=248. Unclear RoB: 129/248 = 52.02% (reported 44%, diff +8.02 pp; 4+44+44=92% != 100%). Quasi-randomized: 9/248 = 3.63% (reported 6%, diff -2.37 pp).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Results (Risk of bias) states overall risk of bias was low in 11 (4%), high in 108 (44%), and unclear in 129 (44%) — summing to 92% instead of 100%, because 129/248 = 52.02%. The same paragraph states 'Nine (6%) trials were quasi-randomized trials', whereas 9/248 = 3.63% (4%).
  - **Anchor (Results / Risk of bias, `text`, `parsed/paper.md`):**
    > The overall risk of bias was low for 11 (4%) trials, high for 108 (44%) and unclear for the remaining 129 (44%).
  - **Anchor (Results / Risk of bias, `text`, `parsed/paper.md`):**
    > Nine (6%) trials were quasi-randomized trials: using a process such as alternation or date of admission to assign participants to treatment groups.
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against N=248: unclear risk of bias 129/248 = 52.02% (reported 44%, causing sum 4+44+44=92%); quasi-randomized 9/248 = 3.63% (reported 6%).

### [MEDIUM] Widespread count/percentage mismatches across prose, Table 3, and Table 4 (e.g., devices 27% vs 11%, top 5 journals 32% vs 37.5%) (`tkt_5fcc0bf32aef`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Multiple descriptive percentages in prose and tables contradict N=248: (1) Discussion states '27% of RCTs studied devices' whereas Table 4 and Abstract give 27 trials (10.9%, rounded 11%); (2) Results states cardiac conditions were 16% whereas Table 3 gives 19 (7.7%, rounded 8%); (3) Top 5 journals list 31+29+19+7+7 = 93 trials (37.5%) but prose reports 32%; (4) Table 3 lists Infection as 33 (9%) instead of 13.3%; (5) Table 4 lists Acid suppression as 8 (8%) instead of 3.2%.

**Evidence Anchors:**
- **Location:** Results / Trial publication (`text`, file `parsed/paper.md`)
> The five journals that published the highest number of trials: Pediatric Critical Care Medicine (31), Critical Care Medicine (29), Intensive Care Medicine (19), Journal of Pediatrics (7) and The New England Journal of Medicine (7) published 32% of the included trials.
- **Location:** Results / Description of included trials (`text`, file `parsed/paper.md`)
> Respiratory conditions were the most commonly studied (24%), followed by cardiac (16%) and gastrointestinal (15%) conditions.
- **Location:** Discussion (`text`, file `parsed/paper.md`)
> Similarly, pharmacological interventions were studied in the majority of RCTs; although 27% of RCTs studied devices, there were no trials focused on renal replacement therapy or extracorporal membrane oxygenation.

**Math / Logic Trace:**

N=248. Top 5 journals: (31+29+19+7+7)/248 = 93/248 = 37.50% (rep 32%). Devices: 27/248 = 10.89% (Discussion says 27%, count-as-percent error). Cardiac: 19/248 = 7.66% (prose says 16%). Infection (Table 3): 33/248 = 13.31% (rep 9%). Acid suppression (Table 4): 8/248 = 3.23% (rep 8%).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Multiple descriptive percentages in prose and tables contradict N=248: (1) Discussion states '27% of RCTs studied devices' whereas Table 4 and Abstract give 27 trials (10.9%, rounded 11%); (2) Results states cardiac conditions were 16% whereas Table 3 gives 19 (7.7%, rounded 8%); (3) Top 5 journals list 31+29+19+7+7 = 93 trials (37.5%) but prose reports 32%; (4) Table 3 lists Infection as 33 (9%) instead of 13.3%; (5) Table 4 lists Acid suppression as 8 (8%) instead of 3.2%.
  - **Anchor (Results / Trial publication, `text`, `parsed/paper.md`):**
    > The five journals that published the highest number of trials: Pediatric Critical Care Medicine (31), Critical Care Medicine (29), Intensive Care Medicine (19), Journal of Pediatrics (7) and The New England Journal of Medicine (7) published 32% of the included trials.
  - **Anchor (Results / Description of included trials, `text`, `parsed/paper.md`):**
    > Respiratory conditions were the most commonly studied (24%), followed by cardiac (16%) and gastrointestinal (15%) conditions.
  - **Anchor (Discussion, `text`, `parsed/paper.md`):**
    > Similarly, pharmacological interventions were studied in the majority of RCTs; although 27% of RCTs studied devices, there were no trials focused on renal replacement therapy or extracorporal membrane oxygenation.
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against N=248 and Tables 3/4: top 5 journals (31+29+19+7+7)=93/248=37.50% (rep 32%); devices 27/248=10.89% (Discussion says 27%); cardiac 19/248=7.66% (prose says 16%); Table 3 Infection 33/248=13.31% (rep 9%); Table 4 Acid suppression 8/248=3.23% (rep 8%).

### [LOW] Table 1 primary outcome and early stopping sums equal 246 (not 248), and 34/248 misreported as 15% (`tkt_a03eb86358ef`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Table 1 (N=248 trials), the mutually exclusive Type of primary outcome rows sum to 44+29+14+14+13+13+5+32+82 = 246 (2 missing). The Early stopping rows (No 79, Yes 34, Unclear 133) also sum to 246 (2 missing), and Yes=34/248 is 13.71% (14%), not the reported 15%. Additionally, the single cluster RCT is listed as 4,947 children in Abstract/Table 1 footnote vs 4,937 in Results.

**Evidence Anchors:**
- **Location:** Results / Sample size (`text`, file `parsed/paper.md`)
> Thirty-four trials (15% of all 248 trials) were stopped early, most frequently for futility or recruitment problems (Table 1).

**Math / Logic Trace:**

Primary outcome: 44+29+14+14+13+13+5+32+82 = 246 != 248. Early stopping: 79+34+133 = 246 != 248. 34/248 = 13.71% (rounds to 14%, not 15%).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 1 (N=248 trials), the mutually exclusive Type of primary outcome rows sum to 44+29+14+14+13+13+5+32+82 = 246 (2 missing). The Early stopping rows (No 79, Yes 34, Unclear 133) also sum to 246 (2 missing), and Yes=34/248 is 13.71% (14%), not the reported 15%. Additionally, the single cluster RCT is listed as 4,947 children in Abstract/Table 1 footnote vs 4,937 in Results.
  - **Anchor (Results / Sample size, `text`, `parsed/paper.md`):**
    > Thirty-four trials (15% of all 248 trials) were stopped early, most frequently for futility or recruitment problems (Table 1).
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 1: primary outcome sums to 246 (vs 248); early stopping sums to 246 (vs 248); 34/248=13.71% (rep 15%); cluster RCT size listed as 4,947 in Abstract/Table 1 footnote vs 4,937 in Results.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
