# Audit Report: Updating guidance for reporting systematic reviews: development of the PRISMA 2020 statement

## Executive Summary

- **Paper ID:** `10_1016_j_jclinepi_2021_02_003_3fca6df606`
- **Status:** `completed`
- **Authors:** Matthew James Page, Joanne E. McKenzie, Patrick M. Bossuyt, Isabelle Boutron, Tammy Hoffmann, Cynthia D. Mulrow, Larissa Shamseer, Jennifer Tetzlaff, David Moher
- **Year:** 2021
- **Venue:** Journal of Clinical Epidemiology
- **Discipline:** Social Sciences
- **DOI:** `10.1016/j.jclinepi.2021.02.003`
- **Paper Type:** `methodological`
- **Identification Strategy:** No causal identification; descriptive guideline-development process combining a literature review of reporting guidance, a single-round cross-sectional survey of methodologists and editors with a >66% consensus rule, an in-person expert consensus meeting without voting, and iterative drafting
- **Generated At:** 2026-12-17 23:07:19 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 0 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 0 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Section 3.1 Step 1. Review of literature to inform the guideline]: Review of 60 reporting-guidance documents generated a bank of 221 unique reporting items and found every topic in PRISMA 2009 could be modified or supplemented with additional guidance.
  > resulted in the generation of a bank of 221 unique reporting items for systematic reviews, and revealed that all topics addressed by the PRISMA 2009 statement could be modified or supplemented with additional guidance
- **`C2`** [Abstract; Section 3.2 Step 2. Survey of systematic review methodologists and editors]: Of 110 survey respondents from 220 invited, more than 66% recommended keeping 6 PRISMA 2009 items unchanged and modifying 15 items using core-team wording, while 6 items failed to reach the >66% consensus threshold.
  > More than 66% of respondents recommended keeping six of the PRISMA 2009 checklist items as they were and modifying 15 of the checklist items using the wording suggested by the core team
- **`C3`** [Section 3.2 Step 2. Survey of systematic review methodologists and editors]: More than 66% of survey respondents supported including 5 of 12 proposed new items and 72% preferred changing the checklist to a list of sub-items, while support for removing any existing PRISMA 2009 item never exceeded 4%.
  > More than 66% of respondents supported the inclusion of five of 12 potential new items (supplement 4 in the Appendix). Also, 72% of respondents preferred changing the format of the checklist to a list of sub-items.
- **`C4`** [Section 3.3 Step 3. PRISMA update meeting; Section 2.3 Step 3. PRISMA update meeting]: The 21-member September 2018 PRISMA update meeting retained all 27 PRISMA 2009 items with current or modified wording and split multi-element items into sub-items, with decisions summarised by the chair rather than by formal vote.
  > retain all 27 items in the PRISMA 2009 statement using current or modified wording
- **`C5`** [Section 3.5 Differences between the PRISMA 2009 and 2020 statement; Section 3.4 Step 4. Post-meeting activities; Abstract]: PRISMA 2020 modified the wording of all checklist items and added new reporting expectations beyond PRISMA 2009, following iterative drafting and feedback from 15 reviewers that led only to minor clarity changes with no items added or removed.
  > The wording of all checklist items was modified to accommodate reporting guidance for new/updated methods

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_44b4dd09fb36` | `sample_drift` | `HIGH` | sec:3_february_2021 | max_N=220 | min_analysis_N=110 (-110, -50.0%) | Unexplained sample size drop from 220 (sec:3_2_step_2_survey_of_systematic_review_methodolo) to 110 (sec:3_february_2021): drop of 110 observations (50.0%) with no nearby exclusion/attrition explanation. (`220 people (sec:3_2_step_2_survey_of_systematic_review_methodolo) -> 110 respondents (sec:3_february_2021)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
