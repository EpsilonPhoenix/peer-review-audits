# Audit Report: Advancing scoping study methodology: a web-based survey and consultation of perceptions on terminology, definition and methodological steps

## Executive Summary

- **Paper ID:** `10_1186_s12913_016_1579_z_056fa69f0e`
- **Status:** `completed`
- **Authors:** Kelly Kathleen O’Brien, Heather L. Colquhoun, Danielle Elaine Levac, Larry N. Baxter, Andrea C. Tricco, Sharon Elizabeth Straus, Lisa M. Wickerson, Ayesha Nayar, David Moher, Lisa O’Malley
- **Year:** 2016
- **Venue:** BMC Health Services Research
- **Discipline:** Social Sciences
- **DOI:** `10.1186/s12913-016-1579-z`
- **PMCID:** `PMC4962390`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Cross-sectional web-based descriptive survey (n=54/83 respondents, 65% response rate) combined with a 2-day multi-stakeholder consultation meeting (n=48 attendees) and qualitative content analysis.
- **Generated At:** 2026-12-28 22:19:32 UTC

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
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [sec:abstract; sec:sec8]: Of 83 invited stakeholders, 63 (76%) viewed the survey, 54 (65%) completed it, and 48 (58%) attended the 2-day consultation meeting.
  > Of the 83 invitations, 63 (76 %; 63/83) viewed the questionnaire, and 54 (65 %; 54/83) completed the questionnaire [16].
- **`C2`** [sec:sec10; Table 1] (Tables: tab1): Most respondents (85%) had scoping study experience, 46% (25/54) had published or had a scoping study in press, and 91% conducted them to examine the extent, range, and nature of research activity.
  > The majority of questionnaire respondents (85 %) had experience engaging in a scoping study with most (87 %) having completed at least one scoping study and almost half having had a scoping study published or in press in a peer-reviewed journal (46 %; 25/54) (Table 1).
- **`C3`** [sec:sec12; sec:sec14; Table 2] (Tables: tab2): Most respondents preferred the term 'scoping review' (68%) over 'scoping study' (11%) or unsure/depends (20%); 90% agreed scoping studies should include grey literature and 31% (16/54) felt quality assessment should be included.
  > The majority of respondents to the scoping questionnaire (90 %) agreed that scoping studies should involve grey literature, and 31 % (16/54) felt that quality assessments of individual included studies should become a part of scoping methodology.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Table 1 'Amount of Time Allocated' mixes denominators and reports impossible 28 (49%) for n=54; text reports 16/54 as 31% (`tkt_e654e4a9a4c6`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Under 'Amount of Time Allocated to Conduct One Scoping Study' in Table 1 (header n=54; counts sum to 7+9+28+6+4=54), four categories match denominator N=50 exactly (7/50=14%, 9/50=18%, 6/50=12%, 4/50=8%) rather than N=54, while '6–12 months' reports 28 (49%), which matches neither 28/54=51.85% nor 28/50=56.00%. Separately, the Methodological steps text states '31 % (16/54)', where 16/54=29.63% (rounds to 30%). These are minor localized arithmetic/percentage errors that do not affect the study's qualitative conclusions.

**Evidence Anchors:**
- **Location:** Table 1 (Amount of Time Allocated) (`table`, file `parsed/tables/tab1.json`)
> 6–12 months | 28 (49 %)
- **Location:** Table 1 (Amount of Time Allocated) (`table`, file `parsed/tables/tab1.json`)
> 0–3 months | 7 (14 %)
- **Location:** sec:sec14 (`text`, file `parsed/paper.md`)
> 31 % (16/54) felt that quality assessments of individual included studies should become a part of scoping methodology.

**Math / Logic Trace:**

Table 1 'Amount of Time Allocated': 7+9+28+6+4=54. Under N=54: 7/54=12.96%, 9/54=16.67%, 28/54=51.85%, 6/54=11.11%, 4/54=7.41%. Under N=50: 7/50=14.00%, 9/50=18.00%, 28/50=56.00%, 6/50=12.00%, 4/50=8.00%. Reported '28 (49%)' matches neither denominator (sum of reported % = 101%). In sec:sec14, 16/54=29.63% vs reported 31% (diff -1.37 pp).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_tab1_p11.py
```
- **Observed Summary:** Sum of counts=54; sum of reported %=101%; 4 rows match k/50 exactly while 28 (49%) matches neither 28/54=51.85% nor 28/50=56.00%; 16/54=29.63% vs reported 31%.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Under 'Amount of Time Allocated to Conduct One Scoping Study' in Table 1 (header n=54; counts sum to 7+9+28+6+4=54), four categories match denominator N=50 exactly (7/50=14%, 9/50=18%, 6/50=12%, 4/50=8%) rather than N=54, while '6–12 months' reports 28 (49%), which matches neither 28/54=51.85% nor 28/50=56.00%. Separately, the Methodological steps text states '31 % (16/54)', where 16/54=29.63% (rounds to 30%). These are minor localized arithmetic/percentage errors that do not affect the study's qualitative conclusions.
  - **Anchor (Table 1 (Amount of Time Allocated), `table`, `parsed/tables/tab1.json`):**
    > 6–12 months | 28 (49 %)
  - **Anchor (Table 1 (Amount of Time Allocated), `table`, `parsed/tables/tab1.json`):**
    > 0–3 months | 7 (14 %)
  - **Anchor (sec:sec14, `text`, `parsed/paper.md`):**
    > 31 % (16/54) felt that quality assessments of individual included studies should become a part of scoping methodology.
  - **Verification Command (`analysis`):** `python3 verify_tab1_p11.py` (exit `0` — Sum of counts=54; sum of reported %=101%; 4 rows match k/50 exactly while 28 (49%) matches neither 28/54=51.85% nor 28/50=56.00%; 16/54=29.63% vs reported 31%.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified Table 1 ('Amount of Time Allocated') and sec:sec14 text. No footnote explains an alternate N=50 denominator (counts sum to 54), and 28 (49%) matches neither 28/54=51.85% nor 28/50=56.00%. Similarly 16/54=29.63% vs reported 31%. Confirmed as a minor, localized percentage/arithmetic error that does not alter the paper's qualitative findings.
  - **Anchor (Table 1 (Amount of Time Allocated), `table`, `parsed/tables/tab1.json`):**
    > 6–12 months | 28 (49 %)
  - **Verification Command (`analysis`):** `python3 verify_tab1_p11.py` (exit `0` — Sum of counts=54; sum of reported %=101%; 4 rows match k/50 exactly while 28 (49%) matches neither 28/54=51.85% nor 28/50=56.00%; 16/54=29.63% vs reported 31%.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
