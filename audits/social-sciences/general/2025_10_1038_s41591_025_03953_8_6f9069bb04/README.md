# Audit Report: The STARD-AI reporting guideline for diagnostic accuracy studies using artificial intelligence

## Executive Summary

- **Paper ID:** `10_1038_s41591_025_03953_8_6f9069bb04`
- **Status:** `completed`
- **Authors:** Viknesh Sounderajah, Ahmad Guni, Xiaoxuan Liu, Gary S. Collins, Alan Karthikesalingam, Sheraz Rehan Markar, Robert M. Golub, Alastair Keith Denniston, Shravya Shetty, David Moher, Patrick M. Bossuyt, Ara Wardkes Darzi, Hutan Ashrafian, Amish Acharya, Bilal Akhter Mateen, Christopher J. Kelly, Daniel Shu Wei Ting, Darren E. Treanor, Dominic King, Felix Greaves, Hugh Harvey, Jeffrey De Fauw, Jérémie F. Cohen, Jonathan Godwin, Jonathan Pearson‐Stuttard, Karel G.M. Moons, Leanne Harling, Lena Maier‐Hein, Lotty Hooft, Matthew D. F. McInnes, Melissa D. McCradden, Nader Rifai, Nenad Tomašev, Pasha Normahani, Penny F. Whiting, Ravi Aggarwal, Sebastian J. Vollmer, Sheraz R. Markar, Trishan Panch, STARD-AI Consensus Group, Ben Glocker, David G. Taylor, David Moher, Diana S. Samuel, Johan Ordish, Karandeep Singh, Leo Anthony Celi, Patrick Bossuyt, Sherri Rose, Suchi Saria
- **Year:** 2025
- **Venue:** Nature Medicine
- **Discipline:** Social Sciences
- **DOI:** `10.1038/s41591-025-03953-8`
- **Paper Type:** `methodological`
- **Identification Strategy:** Modified Delphi consensus for guideline development (literature review, expert scoping survey, patient and public involvement and engagement, two online Delphi rounds, pre-consensus survey, and consensus meeting); no causal identification strategy
- **Generated At:** 2026-12-17 23:18:33 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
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

- **`C1`** [Abstract and section 'The STARD-AI statement'; Table 2] (Tables: Table 2): The final STARD-AI checklist contains 40 essential items for reporting AI-centered diagnostic accuracy studies, comprising 4 items modified from STARD 2015 (items 1, 3, 7 and 25) and 14 new AI-specific items (items 6, 11, 12, 13, 14, 15b, 15d, 23, 28, 29, 35, 39, 40a and 40b).
  > The final STARD-AI statement consists of 40 items that are considered essential in reporting of AI-centered diagnostic accuracy studies (Table 2).
- **`C2`** [Abstract; Methods; Fig. 1] (Tables: Fig. 1): STARD-AI was developed through a multistage, multistakeholder process combining a literature review, a scoping survey of international experts, and a patient and public involvement and engagement (PPIE) initiative, culminating in a modified Delphi consensus process involving over 240 international stakeholders and a consensus meeting.
  > The process involved a literature review, a scoping survey of international experts, and a patient and public involvement and engagement initiative, culminating in a modified Delphi consensus process involving over 240 international stakeholders and a consensus meeting.
- **`C3`** [Methods, 'Modified Delphi consensus process'; Fig. 1] (Tables: Fig. 1): In Delphi round 1, 528 participants were invited, 240 responded (45% response rate), and 209 fully completed the survey (87% completion rate); consensus decisions used a pre-set 75% threshold, and round 2 had 235 invited, 203 responding (86%) and 143 completing (70%).
  > Invitations were extended to 528 participants in total, of whom 240 responded (response rate of 45%). Of the participants who responded, 209 fully completed the survey (completion rate of 87%).
- **`C4`** [Methods, 'Candidate item generation'; Fig. 1] (Tables: Fig. 1): Candidate items were generated from a systematic review, an online survey of 80 international experts generating over 2,500 responses, and a PPIE focus group, yielding a finalized list of 55 items (45 candidate checklist items plus 10 terminology items) that entered the modified Delphi process.
  > A list of 55 items, including 10 terminology-related items and 45 candidate checklist items, was finalized by the Project Team and Steering Committee and entered the modified Delphi consensus process.
- **`C5`** [Abstract; Introduction; Table 1 and Table 2 scope comparison] (Tables: Table 1, Table 2): STARD-AI is intended to support comprehensive and transparent reporting in all AI-centered diagnostic accuracy studies and to help stakeholders evaluate the biases, applicability and generalizability of study findings, including dataset practices, the AI index test and its evaluation, and algorithmic bias and fairness.
  > The STARD-AI statement supports comprehensive and transparent reporting in all AI-centered diagnostic accuracy studies, and it can help key stakeholders to evaluate the biases, applicability and generalizability of study findings.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_b204d19b3d31` | `sample_drift` | `HIGH` | sec:discussion | max_N=528 | min_analysis_N=22 (-506, -95.8%) | Unexplained sample size drop from 528 (sec:methods_3) to 22 (sec:discussion): drop of 506 observations (95.8%) with no nearby exclusion/attrition explanation. (`528 participants (sec:methods_3) -> 22 participants (sec:discussion)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Discussion miscounts the checklist sub-items (`tkt_d22b7054c89b`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the Discussion, the authors describe how much the checklist grew compared with the earlier 30-item version as an addition of 10 main items and 14 subitems in total. Table 2 lists only 13 entries with letter suffixes (15a, 15b, 15c, 15d, 16a, 16b, 16c, 17a, 17b, 26a, 26b, 40a and 40b), and only four of those are marked as new (15b, 15d, 40a and 40b). The text elsewhere correctly lists 14 new items in total, made up of those four new sub-parts plus 10 new numbered items. The Discussion sentence therefore conflates the 14 new entries overall with sub-items, and read literally it implies 24 additions (10 plus 14) instead of 14. This does not change the checklist in Table 2 itself, which is correctly described elsewhere as 40 numbered items with 14 new and 4 modified entries, so the error is localised to the Discussion description of checklist length.

**Evidence Anchors:**
- **Location:** Discussion (`text`, file `parsed/paper.md`)
> The addition of 10 main items, and 14 subitems in total, increases
- **Location:** The STARD-AI statement (`text`, file `parsed/paper.md`)
> statement (items 1, 3, 7 and 25), and 14 new items were introduced to
- **Location:** The STARD-AI statement (`text`, file `parsed/paper.md`)
> account for AI-specific considerations (items 6, 11, 12, 13, 14, 15b, 15d,
- **Location:** The STARD-AI statement (`text`, file `parsed/paper.md`)
> 23, 28, 29, 35, 39, 40a and 40b). In a structure similar to STARD 2015,
- **Location:** Table 2, Test methods, item 15a (`table`, file `parsed/paper.md`)
> | Test methods | 15a | Index test, in sufficient detail to allow replication |
- **Location:** Table 2, Other information, item 40a (`table`, file `parsed/paper.md`)
> |  | 40a* | Availability of datasets and code, detailing any restrictions on their reuse and repurposing |
- **Location:** Table 2 footnote (`footnote`, file `parsed/paper.md`)
> * New items † Modified items

**Math / Logic Trace:**

Transcribing every Table 2 label gives 48 entries under the 40 numbered headings. Entries whose label contains a letter after the number are 15a, 15b, 15c, 15d, 16a, 16b, 16c, 17a, 17b, 26a, 26b, 40a and 40b: 13 in total, not 14 (claim minus table = 1). Entries starred as new are 14 in total, comprising 10 unlettered numbered items (6, 11, 12, 13, 14, 23, 28, 29, 35, 39) and only 4 lettered sub-items (15b, 15d, 40a, 40b), matching the new-item list in the text. The Discussion claim of 14 subitems therefore matches neither definition: it is 1 more than all lettered entries in Table 2 (13) and 10 more than the new lettered entries (4). Read as 10 main items plus 14 subitems added, it would imply 24 additions, whereas the starred list shows 14 new entries in total. The Table 2 checklist itself and the 40-item, 14-new, 4-modified counts elsewhere are correct, so the impact is minor and localised to the Discussion sentence.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the Discussion, the authors describe how much the checklist grew compared with the earlier 30-item version as an addition of 10 main items and 14 subitems in total. Table 2 lists only 13 entries with letter suffixes (15a, 15b, 15c, 15d, 16a, 16b, 16c, 17a, 17b, 26a, 26b, 40a and 40b), and only four of those are marked as new (15b, 15d, 40a and 40b). The text elsewhere correctly lists 14 new items in total, made up of those four new sub-parts plus 10 new numbered items. The Discussion sentence therefore conflates the 14 new entries overall with sub-items, and read literally it implies 24 additions (10 plus 14) instead of 14. This does not change the checklist in Table 2 itself, which is correctly described elsewhere as 40 numbered items with 14 new and 4 modified entries, so the error is localised to the Discussion description of checklist length.
  - **Anchor (Discussion, `text`, `parsed/paper.md`):**
    > The addition of 10 main items, and 14 subitems in total, increases
  - **Anchor (The STARD-AI statement, `text`, `parsed/paper.md`):**
    > statement (items 1, 3, 7 and 25), and 14 new items were introduced to
  - **Anchor (The STARD-AI statement, `text`, `parsed/paper.md`):**
    > account for AI-specific considerations (items 6, 11, 12, 13, 14, 15b, 15d,
  - **Anchor (The STARD-AI statement, `text`, `parsed/paper.md`):**
    > 23, 28, 29, 35, 39, 40a and 40b). In a structure similar to STARD 2015,
  - **Anchor (Table 2, Test methods, item 15a, `table`, `parsed/paper.md`):**
    > | Test methods | 15a | Index test, in sufficient detail to allow replication |
  - **Anchor (Table 2, Other information, item 40a, `table`, `parsed/paper.md`):**
    > |  | 40a* | Availability of datasets and code, detailing any restrictions on their reuse and repurposing |
  - **Anchor (Table 2 footnote, `footnote`, `parsed/paper.md`):**
    > * New items † Modified items
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 2 and the checklist description elsewhere in the paper, with no valid defence in the Discussion, footnotes or tables. Table 2 contains 40 numbered headings and 48 entries in total. Only 13 entries are lettered sub-items (15a, 15b, 15c, 15d, 16a, 16b, 16c, 17a, 17b, 26a, 26b, 40a and 40b), not 14. Only 4 of those lettered entries are starred as new (15b, 15d, 40a and 40b). The text elsewhere correctly lists 14 new entries in total, made up of 10 new numbered items (6, 11, 12, 13, 14, 23, 28, 29, 35 and 39) plus those 4 new lettered sub-items. The Discussion sentence saying the addition was '10 main items, and 14 subitems in total' therefore mislabels the 14 new entries overall as sub-items: 14 is one more than all 13 lettered entries in Table 2 and ten more than the 4 new lettered entries, and read literally it implies 24 additions (10 plus 14) instead of the actual 14 new entries. This is a localised, minor wording/counting error in the Discussion; the Table 2 checklist itself and the 40-item, 14-new and 4-modified counts stated elsewhere are correct.
  - **Anchor (Discussion, `text`, `parsed/paper.md`):**
    > The addition of 10 main items, and 14 subitems in total, increases
  - **Anchor (The STARD-AI statement, `text`, `parsed/paper.md`):**
    > statement (items 1, 3, 7 and 25), and 14 new items were introduced to
  - **Anchor (The STARD-AI statement, `text`, `parsed/paper.md`):**
    > account for AI-specific considerations (items 6, 11, 12, 13, 14, 15b, 15d,
  - **Anchor (The STARD-AI statement, `text`, `parsed/paper.md`):**
    > 23, 28, 29, 35, 39, 40a and 40b). In a structure similar to STARD 2015,
  - **Anchor (Table 2, Test methods, item 15a, `table`, `parsed/paper.md`):**
    > | Test methods | 15a | Index test, in sufficient detail to allow replication |
  - **Anchor (Table 2, Test methods, item 15b, `table`, `parsed/paper.md`):**
    > |  | 15b* | How the index test was developed, including any training, validation, testing and external evaluation, detailing sample sizes, when
  - **Anchor (Table 2, Participants and dataset, item 26a, `table`, `parsed/paper.md`):**
    > |  | 26a | Distribution of severity of disease in those with the target condition |
  - **Anchor (Table 2, Other information, item 40a, `table`, `parsed/paper.md`):**
    > |  | 40a* | Availability of datasets and code, detailing any restrictions on their reuse and repurposing |
  - **Anchor (Table 2 footnote, `footnote`, `parsed/paper.md`):**
    > * New items † Modified items
  - **Verification Command (`analysis`):** `python3 -c "lettered=['15a','15b*','15c','15d*','16a','16b','16c','17a','17b','26a','26b','40a*','40b*']; new_lettered=[x for x in lettered if '*' in x]; print(f'lettered_total={len(lettered)} new_lettered={len(new_lettered)}:{chr(44).join(new_lettered)} discussion_claim_subitems=14 claim_minus_lettered_total={14-len(lettered)} implied_additions_10_plus_14={10+14} actual_new_total=14 (10 main + 4 lettered)')"` (exit `0` — lettered_total=13 new_lettered=4:15b*,15d*,40a*,40b* discussion_claim_subitems=14 claim_minus_lettered_total=1 implied_additions_10_plus_14=24 actual_new_total=14 (10 main + 4 lettered))


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
