# Audit Report: Perceptions of work stress causes and effective interventions in employees working in public, private and non-governmental organisations: a qualitative study

## Executive Summary

- **Paper ID:** `10_1192_pb_bp_115_050823_97c670b30f`
- **Status:** `completed`
- **Authors:** Kamaldeep Singh Bhui, Sokratis Dinos, Magdalena Galant-Miecznikowska, Bertine De Jongh, Stephen Alfred Stansfeld
- **Year:** 2016
- **Venue:** BJPsych Bulletin
- **Discipline:** Health Sciences
- **DOI:** `10.1192/pb.bp.115.050823`
- **PMCID:** `PMC5353523`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Qualitative interview study (framework thematic analysis and content-analysis frequency counts) of 51 employees across 12 UK organisations (6 public [n=27], 4 private [n=13], 2 NGOs [n=11]).
- **Generated At:** 2026-12-28 22:18:36 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 1 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 1 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Results (Causes of stress at work); Table 1] (Tables: t1): Working conditions (n=42/51), nature of job (n=40), management practices (n=32), life events (n=21), and financial factors (n=6) were reported as causes of work stress.
  > The majority of participants (n = 42/51) referred to working conditions as a main source of stress.
- **`C2`** [Results (Individual and organisational stress management interventions); Table 2] (Tables: t2): Management practices (n=35/51), team culture (n=27/51), education/training (n=22/51), and health promotion interventions (stated n=9/51 in prose, 5+1+0=6 in Table 2) were reported as effective organisational stress management interventions.
  > Finally, a small number of participants (n = 9/51) reported that there were a number of health promotion interventions (e.g. courses, exercise) at their workplace to help them prevent work stress.
- **`C3`** [Results (Personal interventions to manage work stress); Table 3] (Tables: t3): Support (n=35/51), leisure/interests (n=31/51), structure/organisation (n=26/51), health promotion (n=24/51), and cognitive strategies (n=23/51) were reported as effective personal interventions.
  > Support from colleagues and friends was the most frequently reported personal intervention for managing stress at work.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_7a7c3d348284` | `sample_drift` | `HIGH` | sec:s7 | max_N=42 | min_analysis_N=21 (-21, -50.0%) | Unexplained sample size drop from 42 (sec:s7) to 21 (sec:s7): drop of 21 observations (50.0%) with no nearby exclusion/attrition explanation. (`n = 42 (sec:s7) -> n = 21 (sec:s7)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Results text reports n=9/51 for organisational health promotion interventions while Table 2 sums to 6 (`tkt_6a723cf53e58`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Results -> Individual and organisational stress management interventions, the paper reports 'a small number of participants (n = 9/51) reported that there were a number of health promotion interventions (e.g. courses, exercise) at their workplace to help them prevent work stress.' However, Table 2's row 'Organisational: health promotion' lists Public = 5, Private = 1, and NGO = 0, summing to 6 (11.8%), not 9 (17.6%) — a discrepancy of 3 participants. (Likely a 6/9 digit transposition.)

**Evidence Anchors:**
- **Location:** Results (Individual and organisational stress management interventions) (`text`)
> Finally, a small number of participants (n = 9/51) reported that there were a number of health promotion interventions (e.g. courses, exercise) at their workplace to help them prevent work stress.
- **Location:** Table 2 (`table`)
> Organisational: health promotion |  | 5 | 1 | 0

**Math / Logic Trace:**

Table 2 row sum: 5 (Public) + 1 (Private) + 0 (NGO) = 6 (11.8% of 51). Results prose states n = 9/51 (17.6%). Difference = 9 - 6 = 3 participants.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_p8_t1.py
```
- **Observed Summary:** Confirmed Table 2 health promotion row sums to 6 (5+1+0) vs Results prose n=9/51 (diff = 3).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Results -> Individual and organisational stress management interventions, the paper reports 'a small number of participants (n = 9/51) reported that there were a number of health promotion interventions (e.g. courses, exercise) at their workplace to help them prevent work stress.' However, Table 2's row 'Organisational: health promotion' lists Public = 5, Private = 1, and NGO = 0, summing to 6 (11.8%), not 9 (17.6%) — a discrepancy of 3 participants. (Likely a 6/9 digit transposition.)
  - **Anchor (Results (Individual and organisational stress management interventions), `text`):**
    > Finally, a small number of participants (n = 9/51) reported that there were a number of health promotion interventions (e.g. courses, exercise) at their workplace to help them prevent work stress.
  - **Anchor (Table 2, `table`):**
    > Organisational: health promotion |  | 5 | 1 | 0
  - **Verification Command (`analysis`):** `python3 verify_p8_t1.py` (exit `0` — Confirmed Table 2 health promotion row sums to 6 (5+1+0) vs Results prose n=9/51 (diff = 3).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 2 and Results text: Table 2's 'Organisational: health promotion' row lists Public=5, Private=1, NGO=0 (sum=6, 11.8%), while Results prose states n=9/51 (17.6%). Confirmed as a genuine minor reporting discrepancy (likely a 6/9 transposition) with no impact on the study's qualitative conclusions.
  - **Anchor (Results (Individual and organisational stress management interventions), `text`):**
    > Finally, a small number of participants (n = 9/51) reported that there were a number of health promotion interventions (e.g. courses, exercise) at their workplace to help them prevent work stress.
  - **Anchor (Table 2, `table`):**
    > Organisational: health promotion |  | 5 | 1 | 0
  - **Verification Command (`analysis`):** `python3 verify_p8_t1.py` (exit `0` — Confirmed Table 2 health promotion sum=6 vs prose n=9/51.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
