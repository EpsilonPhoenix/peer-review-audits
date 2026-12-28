# Audit Report: CONSORT for Reporting Randomized Controlled Trials in Journal and Conference Abstracts: Explanation and Elaboration

## Executive Summary

- **Paper ID:** `10_1371_journal_pmed_0050020_fbd124d0b2`
- **Status:** `completed`
- **Authors:** Sally L Hopewell, Mike J Clarke, David Moher, Elizabeth Wager, Philippa Middleton, Douglas G. Altman, Kenneth F. KF Schulz, and the CONSORT Group
- **Year:** 2008
- **Venue:** PLoS Medicine
- **Discipline:** Social Sciences
- **DOI:** `10.1371/journal.pmed.0050020`
- **PMCID:** `PMC2211558`
- **Paper Type:** `methodological`
- **Identification Strategy:** Modified three-round Delphi consensus survey (109 invited, 61% reported response rate, n=63 in round 1) followed by a January 2007 CONSORT Group meeting (26 participants) to develop the CONSORT for Abstracts reporting checklist.
- **Generated At:** 2026-12-28 22:18:20 UTC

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

- **`C1`** [Abstract; Methods (sec:s2a)]: 109 participants were invited to a three-round modified-Delphi survey to rate 27 candidate checklist items, with a reported round-1 response rate of 61% (n=63).
  > A total of 109 participants, who were known to have an interest in the reporting of RCTs, the structure of abstracts, or both were invited (by e-mail) to participate in a Web-based survey and rate the importance of 27 suggested checklist items. The response rate was 61% (n = 63) for the first round of the Delphi survey.
- **`C2`** [Abstract; Methods (sec:s2a)] (Tables: pmed_0050020_t001): Survey results were reviewed at a January 2007 CONSORT Group meeting in Montebello, Canada, attended by 26 participants to finalize the CONSORT for Abstracts checklist.
  > Survey results were presented at a meeting of the CONSORT Group in Montebello, Canada, January 2007, involving 26 participants, including clinical trialists, statisticians, epidemiologists, and biomedical editors.
- **`C3`** [Abstract; Checklist Items (sec:s3)] (Tables: pmed_0050020_t001): The guideline recommends a structured RCT abstract covering objectives, trial design, participants (eligibility, randomized, analyzed), interventions, primary outcome and harms, conclusions, trial registration, and funding source.
  > CONSORT for Abstracts recommends that abstracts relating to RCTs have a structured format.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_9416d55ca197` | `sample_drift` | `HIGH` | sec:abstract | max_N=109 | min_analysis_N=26 (-83, -76.1%) | Unexplained sample size drop from 109 (sec:abstract) to 26 (sec:abstract): drop of 83 observations (76.1%) with no nearby exclusion/attrition explanation. (`109 participants (sec:abstract) -> 26 participants (sec:abstract)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Delphi round-1 response rate reported as 61% (n=63/109 = 57.8%) and '7%' trialists is impossible for n=63 (`tkt_85bf4774e1cf`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Methods and Abstract state that 109 participants were invited to the Delphi survey with a round-1 response rate of 61% (n = 63). However, 63 / 109 = 57.80%, which rounds to 58% rather than 61% (61% of 109 requires 66 or 67 respondents; n = 63 gives 61% only if 5-6 invitations were undeliverable/excluded, leaving denominator 103-104, which is not disclosed). Additionally, in the same paragraph, 'trialists (7%)' has no integer count out of n = 63 (4/63 = 6.35%, 5/63 = 7.94%).

**Evidence Anchors:**
- **Location:** Methods (sec:s2a) (`text`, file `parsed/paper.md`)
> A total of 109 participants, who were known to have an interest in the reporting of RCTs, the structure of abstracts, or both were invited (by e-mail) to participate in a Web-based survey and rate the importance of 27 suggested checklist items. The response rate was 61% (n = 63) for the first round of the Delphi survey. Respondents included journal editors (13%), health-care professionals (22%), methodologists (40%), statisticians (5%), trialists (7%), and other individuals with expertise in the reporting of RCTs (13%).

**Math / Logic Trace:**

63 / 109 = 0.57798 (57.80%), which is 3.20 percentage points below the reported 61%. Reaching 61% (rounded to nearest integer) requires n in {66, 67} when denominator=109, or denominator in {103, 104} when n=63 (no bounced/ineligible invitations are reported in the main text). For the respondent composition percentages (13+22+40+5+7+13 = 100%), '7%' is mathematically impossible for n=63 because 4/63 = 6.35% (rounds to 6%) and 5/63 = 7.94% (rounds to 8%).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Methods and Abstract state that 109 participants were invited to the Delphi survey with a round-1 response rate of 61% (n = 63). However, 63 / 109 = 57.80%, which rounds to 58% rather than 61% (61% of 109 requires 66 or 67 respondents; n = 63 gives 61% only if 5-6 invitations were undeliverable/excluded, leaving denominator 103-104, which is not disclosed). Additionally, in the same paragraph, 'trialists (7%)' has no integer count out of n = 63 (4/63 = 6.35%, 5/63 = 7.94%).
  - **Anchor (Methods (sec:s2a), `text`, `parsed/paper.md`):**
    > A total of 109 participants, who were known to have an interest in the reporting of RCTs, the structure of abstracts, or both were invited (by e-mail) to participate in a Web-based survey and rate the importance of 27 suggested checklist items. The response rate was 61% (n = 63) for the first round of the Delphi survey. Respondents included journal editors (13%), health-care professionals (22%), methodologists (40%), statisticians (5%), trialists (7%), and other individuals with expertise in the reporting of RCTs (13%).
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Methods (sec:s2a) and Abstract: 63/109 = 57.80% (not 61%, which requires 66-67 respondents or an undisclosed smaller denominator of 103-104), and no integer count out of n=63 rounds to 7% (4/63=6.35%, 5/63=7.94%). Impact correctly rated minor because it does not affect the CONSORT for Abstracts reporting recommendations.
  - **Anchor (Methods (sec:s2a), `text`, `parsed/paper.md`):**
    > The response rate was 61% (n = 63) for the first round of the Delphi survey.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
