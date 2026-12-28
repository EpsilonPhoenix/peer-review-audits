# Audit Report: Key influences on university students’ physical activity: a systematic review using the Theoretical Domains Framework and the COM-B model of human behaviour

## Executive Summary

- **Paper ID:** `10_1186_s12889_023_17621_4_6461f6ed04`
- **Status:** `completed`
- **Authors:** Catherine E. B. Brown, Karyn E. Richardson, Bengianni Pizzirani, Lou Atkins, Murat Yücel, Rebecca Anne Segrave
- **Year:** 2024
- **Venue:** BMC Public Health
- **Discipline:** Health Sciences
- **DOI:** `10.1186/s12889-023-17621-4`
- **PMCID:** `PMC10854129`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Systematic review (PRISMA) using deductive framework analysis (TDF/COM-B) and inductive thematic analysis; qualitative, quantitative (>=50% endorsement cutoff), and mixed-methods studies
- **Generated At:** 2026-12-28 21:48:00 UTC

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
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract (sec:abstract) and Study characteristics (sec:sec10)] (Tables: tab1, tab2, tab3): Thirty-nine studies involving 17,771 participants met inclusion criteria (out of 6,152 screened after duplicate removal, 157 full-text assessed plus 1 via citation search).
  > Thirty-nine studies involving 17,771 participants met the inclusion criteria.
- **`C2`** [Abstract (sec:abstract), Results (sec:sec11), and Table 2 (tab2)] (Tables: tab2, tab3): Twelve of the 14 TDF domains and all six COM-B subcomponents were identified as relevant to university students' physical activity, with two domains (memory, attention and decision process; optimism) having zero studies.
  > Twelve of the 14 TDF domains and all six subcomponents of the COM-B model were identified as relevant to university students' PA.
- **`C3`** [Abstract (sec:abstract) and Results (sec:sec12)] (Tables: tab2, tab3): Fifty-six total themes were identified across TDF domains, comprising 26 mixed barriers/facilitators, 18 facilitators, and 12 barriers.
  > Within the TDF domains, 56 total themes were identified, including 26 mixed barriers/facilitators, 18 facilitators and 12 barriers (Table 3).
- **`C4`** [Abstract (sec:abstract), Results (sec:sec11-sec12), Table 2 (tab2)] (Tables: tab2, tab3): Three TDF domains ranked highest in relative importance (>50% of studies): environmental context and resources (35/39, 90%), social influences (28/39, 72%), and goals (21/39, 54%).
  > The three most important domains were identified in at least 54% of studies.
- **`C5`** [Table 2 (tab2) vs Table 3 (tab3)] (Tables: tab2, tab3): In Table 2, Social/professional role and identity (3/39, 8%, 2 themes) is reported as having 'No' evidence of mixed barriers/facilitators, while Intentions has 3 themes and Reinforcement has 8 themes.
  > The rank order of relative importance of TDF domains and associated COM-B subcomponents are presented in Table 2.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_c8da0152c137` | `sample_drift` | `HIGH` | sec:sec12 | max_N=17771 | min_analysis_N=15 (-17756, -99.9%) | Unexplained sample size drop from 17771 (sec:abstract) to 15 (sec:sec12): drop of 17756 observations (99.9%) with no nearby exclusion/attrition explanation. (`17,771 participants (sec:abstract) -> n = 15 (sec:sec12)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [MEDIUM] Theme count, category breakdown, and Table 2 vs Table 3 discrepancies (`tkt_642339699a39`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The Abstract and Results state 56 total themes (26 mixed, 18 facilitators, 12 barriers). However, Table 2's Elaboration column sums to 54, and Table 3 contains 54 theme rows (24 mixed, 17 facilitators, 13 barriers). Moreover, Table 2 and Table 3 disagree on two domains: Intentions (3 in Table 2 vs 4 in Table 3) and Reinforcement (8 in Table 2 vs 7 in Table 3). Finally, Table 2 marks 'Social/professional role and identity' as having 'No' evidence of mixed barriers/facilitators, whereas Table 3 classifies 'Perceiving PA as a part of one's self-identity' as 'Mixed' (Barrier [50], Facilitator [38]). The ranking of the top three TDF domains is unaffected.

**Evidence Anchors:**
- **Location:** Results, Barriers and facilitators to student's physical activity (sec:sec12) (`text`, file `parsed/paper.md`)
> Within the TDF domains, 56 total themes were identified, including 26 mixed barriers/facilitators, 18 facilitators and 12 barriers (Table 3).
- **Location:** Table 2, row 12 (`table`, file `parsed/tables/tab2.json`)
> 12 | Social/professional role and identity | Reflective motivation | 3(8) | 2 | No
- **Location:** Table 3, Social professional role and identity (`table`, file `parsed/tables/tab3.json`)
> Perceiving PA as a part of one’s self-identity

**Math / Logic Trace:**

Table 2 sum: 12+7+3+3+8+2+5+4+3+2+1+2+2 = 54 (vs 56 claimed). Table 3 theme rows: 24 mixed + 17 facilitator + 13 barrier = 54 (vs 26 + 18 + 12 = 56 claimed). Per-domain mismatches: Intentions (Table 2=3, Table 3=4); Reinforcement (Table 2=8, Table 3=7). Mixed-evidence flag mismatch: Social/professional role and identity is 'No' in Table 2 but has 1 'Mixed' theme in Table 3.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The Abstract and Results state 56 total themes (26 mixed, 18 facilitators, 12 barriers). However, Table 2's Elaboration column sums to 54, and Table 3 contains 54 theme rows (24 mixed, 17 facilitators, 13 barriers). Moreover, Table 2 and Table 3 disagree on two domains: Intentions (3 in Table 2 vs 4 in Table 3) and Reinforcement (8 in Table 2 vs 7 in Table 3). Finally, Table 2 marks 'Social/professional role and identity' as having 'No' evidence of mixed barriers/facilitators, whereas Table 3 classifies 'Perceiving PA as a part of one's self-identity' as 'Mixed' (Barrier [50], Facilitator [38]). The ranking of the top three TDF domains is unaffected.
  - **Anchor (Results, Barriers and facilitators to student's physical activity (sec:sec12), `text`, `parsed/paper.md`):**
    > Within the TDF domains, 56 total themes were identified, including 26 mixed barriers/facilitators, 18 facilitators and 12 barriers (Table 3).
  - **Anchor (Table 2, row 12, `table`, `parsed/tables/tab2.json`):**
    > 12 | Social/professional role and identity | Reflective motivation | 3(8) | 2 | No
  - **Anchor (Table 3, Social professional role and identity, `table`, `parsed/tables/tab3.json`):**
    > Perceiving PA as a part of one’s self-identity
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against the full text, Table 2, and Table 3 with no explanatory footnote or addendum. Prose claims 56 total themes (26 mixed, 18 facilitators, 12 barriers), while Table 2 sums to 54 and Table 3 contains exactly 54 theme rows (24 mixed, 17 facilitators, 13 barriers). Per-domain mismatches between Table 2 and Table 3 are confirmed for Intentions (3 vs 4) and Reinforcement (8 vs 7), and Table 2 marks 'Social/professional role and identity' as 'No' mixed evidence despite Table 3 listing 'Perceiving PA as a part of one's self-identity' as 'Mixed' (Barrier [50], Facilitator [38]). The top-3 domain ranking is unaffected.
  - **Anchor (Results (sec:sec12), `text`, `parsed/paper.md`):**
    > Within the TDF domains, 56 total themes were identified, including 26 mixed barriers/facilitators, 18 facilitators and 12 barriers (Table 3).

### [LOW] Reported '12 of 14 TDF domains' contradicts 13 non-zero of 15 rows in Tables 2 and 3 (`tkt_4c67024fda2b`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The Abstract, Results, and Discussion repeatedly report that 12 of the 14 TDF domains were identified as relevant. However, Table 2 ranks 15 rows (13 non-zero rows plus 2 zero-study rows: 'Memory, attention and decision process' and 'Optimism') because the standard TDF 'Skills' domain is split into 'Physical skills' and 'Cognitive and interpersonal skills' without updating the reported counts. Table 3 likewise contains 13 domain headers.

**Evidence Anchors:**
- **Location:** Results, Relative importance of TDF domains and COM-B components (sec:sec11) (`text`, file `parsed/paper.md`)
> Twelve of the 14 TDF domains and all six subcomponents of the COM-B model were identified as relevant to university students' PA.
- **Location:** Table 2, row 13 (`table`, file `parsed/tables/tab2.json`)
> 13 | Behavioural regulation | Psychological capability | 1(3) | 2 | No

**Math / Logic Trace:**

Table 2 has 15 rows (ranks 1-15). Ranks 1-13 all have frequency >= 1 study (13 non-zero domains), while ranks 14-15 have 0 studies. The discrepancy (+1 identified, +1 total) stems from splitting TDF 'Skills' into 'Physical skills' (rank 9) and 'Cognitive and interpersonal skills' (rank 11).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The Abstract, Results, and Discussion repeatedly report that 12 of the 14 TDF domains were identified as relevant. However, Table 2 ranks 15 rows (13 non-zero rows plus 2 zero-study rows: 'Memory, attention and decision process' and 'Optimism') because the standard TDF 'Skills' domain is split into 'Physical skills' and 'Cognitive and interpersonal skills' without updating the reported counts. Table 3 likewise contains 13 domain headers.
  - **Anchor (Results, Relative importance of TDF domains and COM-B components (sec:sec11), `text`, `parsed/paper.md`):**
    > Twelve of the 14 TDF domains and all six subcomponents of the COM-B model were identified as relevant to university students' PA.
  - **Anchor (Table 2, row 13, `table`, `parsed/tables/tab2.json`):**
    > 13 | Behavioural regulation | Psychological capability | 1(3) | 2 | No
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified across Abstract, Results (sec:sec11), Discussion, Table 2, and Table 3. Prose repeatedly states 'Twelve of the 14 TDF domains' were identified, while Table 2 has 15 ranked rows with 13 non-zero domains (ranks 1-13) and 2 zero-study rows (ranks 14-15), and Table 3 has 13 domain headers, because the TDF 'Skills' domain is split into 'Physical skills' and 'Cognitive and interpersonal skills' without updating the domain count. No footnote clarifies this discrepancy.
  - **Anchor (Results (sec:sec11), `text`, `parsed/paper.md`):**
    > Twelve of the 14 TDF domains and all six subcomponents of the COM-B model were identified as relevant to university students' PA.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
