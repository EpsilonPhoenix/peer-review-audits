# Audit Report: PRISMA Extension for Scoping Reviews (PRISMA-ScR): Checklist and Explanation

## Executive Summary

- **Paper ID:** `10_7326_m18_0850_4d28ea0fd8`
- **Status:** `completed`
- **Authors:** Andrea C. Tricco, Erin Lillie, Wasifa Zarin, Kelly Kathleen O’Brien, Heather L. Colquhoun, Danielle Elaine Levac, David Moher, Micah D.J. Peters, Tanya Horsley, Laura Weeks, Susanne Hempel, Elie A. Akl, Christine Chang, Jessie McGowan, Lesley A. Stewart, Lisa Hartling, Adrian Aldcroft, Michael G. Wilson, Chantelle Garritty, Simon A. Lewin, Christina M. Godfrey, Marilyn Macdonald, Étienne V Langlois, Karla Soares‐Weiser, Jo Moriarty, Tammy Clifford, Özge Tunçalp, Sharon Elizabeth Straus
- **Year:** 2018
- **Venue:** Annals of Internal Medicine
- **DOI:** `10.7326/m18-0850`
- **Paper Type:** `methodological`
- **Identification Strategy:** Modified Delphi consensus process (3 rounds across in-person and online E-Delphi arms with an 85% a priori agreement threshold on a 7-point Likert scale, teleconference working groups, and an interactive workshop test)
- **Generated At:** 2026-11-28 22:53:41 UTC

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

- **`C1`** [sec:3_1_expert_panel (Section 3.1, pp. 12-13)]: Of 37 invited experts, 31 completed Round 1 and 24 completed all 3 rounds of Delphi scoring for the PRISMA-ScR checklist.
  > A total of 37 individuals were invited to participate – of these, 31 people completed
- **`C2`** [sec:3_2_round_1_of_delphi (Section 3.2, p. 13)]: In Round 1, 9 of 27 items reached the >=85% agreement threshold in the in-person arm (n=16; discrepant items 56%-81%) and 8 of 27 items met the threshold in the E-Delphi arm (n=15; discrepant items 40%-80%).
  > For the in-person arm, which involved 16 individuals, 9 of the 27 items reached
- **`C3`** [sec:3_3_in_person_meeting_and_round_2_of_delphi; sec:discussion (Sections 3.3-3.4, pp. 13-14)]: In Round 2, 11 of 18 discrepant items were re-scored in the in-person arm (10 reached >=85% agreement; item 7 reached 83%), while in the E-Delphi arm 11 of 15 panelists completed re-scoring of 19 discrepant items (5 reached 85% agreement).
  > Of the 18 discrepant items from round 1, 11 were re-scored
- **`C4`** [sec:3_5_working_groups_and_round_3_of_delphi (Section 3.5, pp. 14-15)]: Following 6 working groups, 24 of 27 invited panelists completed Round 3 scoring of the 16 remaining non-consensus items (3 withdrew); 14 met the 85% threshold while items 10 and 15 failed.
  > Overall, 24 out of 27 completed the
- **`C5`** [sec:3_7_prisma_scr_checklist (Section 3.7, pp. 15-16); Table 1 (pp. 22-25)] (Tables: table_1, table_2, table_3): The final PRISMA-ScR checklist comprises 20 essential items (10 agreed in Rounds 1-2, 10 in Round 3), 2 optional items (items 12 and 19 on critical appraisal), and 5 excluded original PRISMA items (items 13, 15, 16, 22, and 23).
  > The final checklist, with 20 items plus two optional items, is presented in Table 1.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_8d78394c42da` | `sample_drift` | `HIGH` | sec:3_5_working_groups_and_round_3_of_delphi | max_N=259 | min_analysis_N=27 (-232, -89.6%) | Unexplained sample size drop from 259 (sec:3_2_round_1_of_delphi) to 27 (sec:3_5_working_groups_and_round_3_of_delphi): drop of 232 observations (89.6%) with no nearby exclusion/attrition explanation. (`259 individuals (sec:3_2_round_1_of_delphi) -> 27 people (sec:3_5_working_groups_and_round_3_of_delphi)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
