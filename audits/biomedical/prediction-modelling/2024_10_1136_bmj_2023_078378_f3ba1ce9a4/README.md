# Audit Report: TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods

## Executive Summary

- **Paper ID:** `10_1136_bmj_2023_078378_f3ba1ce9a4`
- **Status:** `completed`
- **Authors:** Gary S. Collins, Karel G.M. Moons, Paula Dhiman, Richard D Riley, Andrew L. Beam, Ben VAN CALSTER, Marzyeh Ghassemi, Xiaoxuan Liu, Johannes B. Reitsma, Maarten van Smeden, Anne‐Laure Boulesteix, Jennifer Camaradou, Leo Anthony Celi, Spiros Denaxas, Alastair Keith Denniston, Ben Glocker, Robert M Golub, Hugh Harvey, Georg Heinze, Michael M. Hoffman, André Pascal Kengne, Emily Lam, Naomi Lee, Elizabeth Loder, Lena Maier‐Hein, Bilal Akhter Mateen, Melissa D. McCradden, Lauren Oakden‐Rayner, Johan Ordish, Richard Parnell, Sherri Rose, Karandeep Singh, Laure Wynants, Patrícia Logullo
- **Year:** 2024
- **Venue:** BMJ
- **DOI:** `10.1136/bmj-2023-078378`
- **Paper Type:** `methodological`
- **Identification Strategy:** International multi-stakeholder consensus process following EQUATOR Network and ACCORD recommendations: literature reviews, harmonisation of 65 candidate checklist items, a two-round modified Delphi survey (Welphi online platform; 70% agreement threshold for inclusion), an online patient and public involvement and engagement (PPIE) consultation (9 HDR UK PPIE members), and an online consensus meeting (28 attendees) with plenary discussion and voting on 17 highlighted items.
- **Generated At:** 2026-11-28 22:57:00 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-hydrogen-medium`
- **`reviewer`:** `gemini-4-neon-high`
- **`meta_reviewer`:** `gemini-4-neon-high`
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

- **`C1`** [Main Text — Candidate item list generation & Round 1 participants (pp. 3–5)]: The steering group harmonised 65 unique candidate items from TRIPOD 2015, related AI/prediction reporting guidelines, and systematic reviews; in Round 1 of the modified Delphi survey (19 April–13 May 2021), 170 of 292 invited individuals across 22 countries completed the survey (including 8 partial responses).
  > Of 292 people invited, 170 completed the survey, including eight who provided partial responses. Survey participants came from 22 countries, predominantly the UK (n=52), US (n=31), Netherlands (n=23), and Canada (n=20), representing five continents (Europe: 100, South America: 2, North America: 51, Australasia: 4, Asia: 13).
- **`C2`** [Main Text — Round 2 participants & Checklist item evolution from round 1 to round 2 (p. 5)]: In Round 2 of the Delphi survey (16 December 2021–17 January 2022), 200 of 395 invited individuals across 27 countries and six continents completed ratings of 59 candidate items; the patient and public involvement item received 69% agreement (just below the 70% threshold) and was retained by the steering group for consensus meeting discussion.
  > Invitations for round 2 were sent to 395 people, of whom 200 completed the survey, including 15 who provided partial responses.
- **`C3`** [Main Text — Patient and public involvement and engagement meeting & Consensus meeting (pp. 5–6)]: Following an unplanned PPIE consultation with 9 HDR UK PPIE members on 8 April 2022 (the only protocol deviation), 28 participants (including 1 non-voting attendee) attended the online consensus meeting on 5 July 2022 and voted on 17 highlighted items to finalise the TRIPOD+AI checklist.
  > Twenty eight participants attended part or all of the meeting, including one non-voting attendee (PL).
- **`C4`** [Summary Points & Main Text — TRIPOD+AI statement (pp. 1–2, 6–8); Tables 2–3] (Tables: table_2, table_3, table_4): TRIPOD+AI provides harmonised minimum reporting recommendations for clinical prediction model studies using either regression or machine learning methods, comprising a 27-item main checklist (superseding TRIPOD 2015) and a 13-item TRIPOD+AI for Abstracts checklist.
  > The TRIPOD+AI statement consists of a 27 item checklist, an expanded checklist that details reporting recommendations for each item, and a TRIPOD+AI for Abstracts checklist containing 13 items
- **`C5`** [Box 2 & Discussion (pp. 8–10); Table 2 (table_2, table_3)] (Tables: table_2, table_3): TRIPOD+AI embeds fairness considerations across 12 checklist items (3c, 5a, 7, 8a, 8b, 9c, 12f, 14, 20b, 23a, 25, 26), introduces a dedicated Open Science section (items 18a–18f covering funding, conflicts of interest, protocol, registration, data sharing, and code sharing), and adds a Patient and Public Involvement item (item 19).
  > Therefore, TRIPOD+AI has embedded items on fairness throughout, including in the background (item 3c), methods (items 5a, 7, 8a, 8b, 9c, 12f, 14), results (items 20b, 23a), and discussion (items 25, 26).

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_8c4d2dbfbbb6` | `sample_drift` | `HIGH` | table:table_2 | max_N=395 | min_analysis_N=10 (-385, -97.5%) | Unexplained sample size drop from 395 (sec:10_december_2020_r73034_re001_participant) to 10 (table:table_2): drop of 385 observations (97.5%) with no nearby exclusion/attrition explanation. (`395 people (sec:10_december_2020_r73034_re001_participant) -> Sample size [] = 10 (table:table_2)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
