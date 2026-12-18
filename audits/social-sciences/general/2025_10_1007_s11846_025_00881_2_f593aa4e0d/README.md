# Audit Report: Purposeful sampling and saturation in qualitative research methodologies: recommendations and review

## Executive Summary

- **Paper ID:** `10_1007_s11846_025_00881_2_f593aa4e0d`
- **Status:** `in_review`
- **Authors:** Ricarda B. Bouncken, Wojciech Czakon, Florian Schmitt
- **Year:** 2025
- **Venue:** Review of Managerial Science
- **Discipline:** Social Sciences
- **DOI:** `10.1007/s11846-025-00881-2`
- **Paper Type:** `review_survey`
- **Identification Strategy:** None - narrative methodological literature review and conceptual synthesis of exemplary qualitative studies (Gioia, Eisenhardt, and flexible pattern matching/Bouncken approaches) coded in Tables 1-3; no causal identification strategy and no primary empirical estimation
- **Generated At:** 2026-12-18 00:24:30 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 6 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 3 |
| Total Tickets | 9 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 5.2 Case selection and saturation of the Gioia approach] (Tables: Table 1): Saturation is seldom detailed in Gioia-approach studies: of the 16 reviewed studies following the Gioia approach, only 6 report saturation.
  > the Gioia approach, only 6 report saturation.
- **`C2`** [Section 6.2 Case selection and saturation in the Eisenhardt approach] (Tables: Table 2): Saturation is reported more systematically in Eisenhardt-approach studies: in only 3 out of 16 cases is no information about saturation found, unlike the Gioia studies.
  > saturation occurs more systematically in the Eisenhardt approach.
- **`C3`** [Section 7.1 Case selection and saturation in the Bouncken approach] (Tables: Table 3): In flexible pattern matching (Bouncken approach) studies, 6 out of 13 reviewed studies did not report saturation, and greater variety of cases tends to occur with greater departure in the form of emergent patterns or findings.
  > Regarding saturation, 6 out of 13 studies did not report
- **`C4`** [Section 8 Concluding Discussion - and the matter of harmony and discord (see also Fig. 3)] (Tables: Table 1, Table 2, Table 3): The three approaches differ in the role of harmony and discord: the Gioia approach opts for harmony in seeking concept definitions, the Eisenhardt approach involves discord in the design of studies, and the Bouncken approach incorporates a duality of harmony and discord in the research design.
  > seeking concept definitions, the Eisenhardt approach involves discord in the design
- **`C5`** [Section 8 Concluding Discussion - and the matter of harmony and discord; also Abstract and Section 4] (Tables: Table 1, Table 2, Table 3): Saturation in business and management studies must take account of the level of analysis (individual, group, hierarchical, firm, inter-firm, or industry) and complement case selection with informant saturation, because management cases are often collective entities nested across levels rather than single individuals.
  > account the level of analysis- such as the individual, group, hierarchical level but also

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 6)

### [HIGH] Table 3 saturation count: '6 out of 13' cannot be reproduced from the 14 listed studies (`tkt_1e1c46ce5bd8`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 7.1 says 6 out of 13 flexible pattern matching studies did not report saturation, but Table 3 lists 14 studies. Only five entries say saturation was not explicitly reported. Two further entries make no claim that saturation was reached: Gartner et al. (2024) describe triangulation, reliability and quality control, and Lingens et al. (2022) describe getting as many interviews as possible to check inconsistencies. One more entry, Yigit and Kanbach (2023), describes searching for additional data without saying saturation was reached, so it is ambiguous. Six entries clearly report reaching saturation. Neither the total of 13 nor the count of 6 can be reproduced from the table under a consistent counting rule.

**Evidence Anchors:**
- **Location:** Section 7.1 Case selection and saturation in the Bouncken approach (`text`)
> Regarding saturation, 6 out of 13 studies did not report it; others reported data saturation (Kallmuenzer et al. 2024)
- **Location:** Table 3 The flexible pattern approach (Bouncken approach) (`table`)
> Saturation: not explicitly reported.
- **Location:** Table 3 The flexible pattern approach (Bouncken approach), Gartner et al. (2024) (`table`)
> Saturation: By using multiple types of data,
> creating a database of materials, and following
> our case study protocol, able to ensure triangu
> lation, reliability, and quality control.
- **Location:** Table 3 (continued), Lingens et al. (2022) (`table`)
> Saturation: get as many as possible (internally
> and externally) to check for any inconsistencies
> with statements made in the interviews and to
> get more background knowledge on the cases.

**Math / Logic Trace:**

Recount all Table 3 rows: Kallmuenzer, Leso, Gernsheimer, Antonio, Gartner, Bouncken and Tiberius, Cardinali, Bootz and Lievre, Schonherr, Gatignon and Capron, Yigit and Kanbach, Czakon, Lingens, Smiljic = 14 studies, not 13. Saturation coding per row: explicit 'not explicitly reported' = Leso, Bouncken and Tiberius, Bootz and Lievre, Gatignon and Capron, Smiljic = 5. Clear saturation-reached reports = Kallmuenzer (data saturation), Gernsheimer, Antonio (no further theoretical insights), Cardinali, Schonherr, Czakon = 6. No saturation-reached claim = Gartner (triangulation only) and Lingens (as many as possible) = 2, plus ambiguous Yigit and Kanbach = 1. Rule A gives 5 of 14; Rule B gives 8 of 14 (or 7 of 14 if Yigit is counted as reported). No consistent rule gives 6 of 13.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 7.1 says 6 out of 13 flexible pattern matching studies did not report saturation, but Table 3 lists 14 studies. Only five entries say saturation was not explicitly reported. Two further entries make no claim that saturation was reached: Gartner et al. (2024) describe triangulation, reliability and quality control, and Lingens et al. (2022) describe getting as many interviews as possible to check inconsistencies. One more entry, Yigit and Kanbach (2023), describes searching for additional data without saying saturation was reached, so it is ambiguous. Six entries clearly report reaching saturation. Neither the total of 13 nor the count of 6 can be reproduced from the table under a consistent counting rule.
  - **Anchor (Section 7.1 Case selection and saturation in the Bouncken approach, `text`):**
    > Regarding saturation, 6 out of 13 studies did not report it; others reported data saturation (Kallmuenzer et al. 2024)
  - **Anchor (Table 3 The flexible pattern approach (Bouncken approach), `table`):**
    > Saturation: not explicitly reported.
  - **Anchor (Table 3 The flexible pattern approach (Bouncken approach), Gartner et al. (2024), `table`):**
    > Saturation: By using multiple types of data,
    > creating a database of materials, and following
    > our case study protocol, able to ensure triangu
    > lation, reliability, and quality control.
  - **Anchor (Table 3 (continued), Lingens et al. (2022), `table`):**
    > Saturation: get as many as possible (internally
    > and externally) to check for any inconsistencies
    > with statements made in the interviews and to
    > get more background knowledge on the cases.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independent recount of Table 3 (parsed tables table_7 and table_8) confirms 14 distinct studies, not 13: Kallmuenzer, Leso, Gernsheimer, Antonio, Gartner, Bouncken and Tiberius, Cardinali, Bootz and Lievre, Schonherr, Gatignon and Capron, Yigit and Kanbach, Czakon, Lingens, and Smiljic. Coding the Saturation cells as printed gives 5 entries stating 'not explicitly reported' (Leso, Bouncken and Tiberius, Bootz and Lievre, Gatignon and Capron, Smiljic), 6 clear saturation-reached reports, 2 entries with no saturation-reached claim (Gartner describes only triangulation/reliability/quality control; Lingens describes getting as many interviews as possible to check inconsistencies), and 1 ambiguous entry (Yigit and Kanbach describe searching for additional data without stating saturation was reached). Depending on whether the ambiguous/no-claim entries are counted as reported, natural rules give 5, 7 or 8 of 14, never the printed pair 6 of 13. A count of 6 in isolation could only be manufactured by silently treating one no-claim entry differently from the others or by silently excluding one listed study, and the paper states no such exclusion or coding rule. I checked Section 8 (Discussion), Section 9 (Limitations), table footnotes (none/footnotes [] in the parsed tables), appendices and footnotes in parsed/document.json (both empty), and there is no replication code; none of these supplies a defense or a corrected denominator. The denominator error alone (14 listed vs 13 claimed) is objective, and the saturation count is irreproducible as a pair under a consistent, stated rule.
  - **Anchor (Section 7.1 Case selection and saturation in the Bouncken approach, `text`):**
    > Regarding saturation, 6 out of 13 studies did not report it; others reported data saturation (Kallmuenzer et al. 2024)
  - **Anchor (Table 3 The flexible pattern approach (Bouncken approach), `table`):**
    > Saturation: not explicitly reported.
  - **Anchor (Table 3 The flexible pattern approach (Bouncken approach), Gartner et al. (2024), `table`):**
    > Saturation: By using multiple types of data,
    > creating a database of materials, and following
    > our case study protocol, able to ensure triangu
    > lation, reliability, and quality control.
  - **Anchor (Table 3 (continued), Lingens et al. (2022), `table`):**
    > Saturation: get as many as possible (internally
    > and externally) to check for any inconsistencies
    > with statements made in the interviews and to
    > get more background knowledge on the cases.

### [HIGH] Table 2 has 16 studies, not 18 (`tkt_9eb6bdaf09db`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `sample_size_drift`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 6.2 first describes the single-case designs as 6 out of 18 studies and says they dominate, then a few paragraphs later uses 16 for the saturation count (3 out of 16). Counting every row in Table 2 gives 16 studies in total and 6 single-case studies, so the 18 denominator is unexplained and 6 of 16 is a minority, not a dominant majority. A reader cannot tell which denominator underlies the section's shares for single- versus multiple-case designs.

**Evidence Anchors:**
- **Location:** Section 6.2, discussion of Table 2 single-case designs (`text`, file `parsed/paper.md`)
> of cases while studies follow purposes. The single-case designs dominate with 6 out
- **Location:** Section 6.2, discussion of Table 2 single-case designs (`text`, file `parsed/paper.md`)
> of 18 studies (Crosina 2024; Zeng et al. 2024; Séran et al. 2024). Interestingly, these
- **Location:** Section 6.2, saturation reporting in Table 2 studies (`text`, file `parsed/paper.md`)
> and data saturation (Su et al. 2023). In 3 out of 16 cases, we find no information about
- **Location:** Table 2 heading (`table`, file `parsed/paper.md`)
> Table 2 Exemplary studies in the Eisenhardt approach

**Math / Logic Trace:**

List the 16 Table 2 studies with their case numbers (Liu 1, Seran 1, Crosina 1, Su 4, Zeng 1, Dattee 1, Soluk 15, Zuzul 4, Li 7, Ozcan 5, Murray 8, Cohen 8, McDonald 2, Hannah 5, Dalpiaz 1, Davis 8). Total = 16, single-case (Case #=1) = 6. Hence 6/18=33.3% in the text uses a denominator 2 larger than the table, while the correct share is 6/16=37.5%, still a minority. The later '3 out of 16' uses the table's actual total, confirming the internal switch from 18 to 16.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 6.2 first describes the single-case designs as 6 out of 18 studies and says they dominate, then a few paragraphs later uses 16 for the saturation count (3 out of 16). Counting every row in Table 2 gives 16 studies in total and 6 single-case studies, so the 18 denominator is unexplained and 6 of 16 is a minority, not a dominant majority. A reader cannot tell which denominator underlies the section's shares for single- versus multiple-case designs.
  - **Anchor (Section 6.2, discussion of Table 2 single-case designs, `text`, `parsed/paper.md`):**
    > of cases while studies follow purposes. The single-case designs dominate with 6 out
  - **Anchor (Section 6.2, discussion of Table 2 single-case designs, `text`, `parsed/paper.md`):**
    > of 18 studies (Crosina 2024; Zeng et al. 2024; Séran et al. 2024). Interestingly, these
  - **Anchor (Section 6.2, saturation reporting in Table 2 studies, `text`, `parsed/paper.md`):**
    > and data saturation (Su et al. 2023). In 3 out of 16 cases, we find no information about
  - **Anchor (Table 2 heading, `table`, `parsed/paper.md`):**
    > Table 2 Exemplary studies in the Eisenhardt approach
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recounting Table 2 in parsed/paper.md (the Table 2 continuations headed table_4, table_5 and table_6) gives 16 source rows: Liu (2024b) 1, Seran (2024) 1, Crosina (2024) 1, Su (2023) 4, Zeng (2023) 1, Dattee (2022) 1, Soluk and Kammerlander (2021) 15, Zuzul and Tripsas (2020) 4, Li and Piezunka (2020) 7, Ozcan and Hannah (2020b) 5, Murray (2020a) 8, Cohen (2019) 8, McDonald and Gao (2019) 2, Hannah and Eisenhardt (2018) 5, Dalpiaz (2016) 1, Davis and Eisenhardt (2011) 8. That is 16 studies total and 6 single-case studies, matching the later saturation denominator of 16, not the earlier 6 out of 18. Section 9 Limitations contains only a generic statement that the overview is brief and not exhaustive; no footnote, appendix or other text explains an 18-study denominator or two excluded studies. Even on a modal-category reading of 'dominate', the unexplained 18 versus 16 switch is a genuine flaw, and 6 of 16 single-case versus 10 of 16 multiple-case is a minority in the single-versus-multiple dichotomy.
  - **Anchor (Section 6.2, discussion of Table 2 single-case designs, `text`, `parsed/paper.md`):**
    > of cases while studies follow purposes. The single-case designs dominate with 6 out
  - **Anchor (Section 6.2, discussion of Table 2 single-case designs, `text`, `parsed/paper.md`):**
    > of 18 studies (Crosina 2024; Zeng et al. 2024; Séran et al. 2024). Interestingly, these
  - **Anchor (Section 6.2, saturation reporting in Table 2 studies, `text`, `parsed/paper.md`):**
    > and data saturation (Su et al. 2023). In 3 out of 16 cases, we find no information about
  - **Anchor (Table 2 heading, `table`, `parsed/paper.md`):**
    > Table 2 Exemplary studies in the Eisenhardt approach

### [HIGH] Single-case interview counts are presented as informant counts (`tkt_ea486c006202`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** For single-case studies Section 6.2 says informants include 69 for Liu et al. and even 119 for Crosina, then later says informants range from 26 (Dalpiaz) to 116 (Crosina). Table 2 shows Dalpiaz had 26 interviews with 20 informants, Liu had 69 interviews (no informant-person count in the row), and Crosina had 116 interviews with 49 informants interviewed twice. The text therefore treats repeated interviews as separate informants and invents a 119 figure that matches neither 116 interviews nor 49 informants. This distorts the paper's evidence about how many people support saturation in single-case Eisenhardt studies.

**Evidence Anchors:**
- **Location:** Section 6.2, single-case studies and informant numbers (`text`, file `parsed/paper.md`)
> provided multiple informants contribute, such as 20 (Dalpiaz et al. 2016), 69 (Liu et
- **Location:** Section 6.2, single-case studies and informant numbers (`text`, file `parsed/paper.md`)
> al. 2024b), or even 119 (Crosina 2024). Saturation appears to be highly dependent on
- **Location:** Section 6.2, Table 2 single-case informant range (`text`, file `parsed/paper.md`)
> studies involve various and typically high numbers of informants ranging from 26
- **Location:** Section 6.2, Table 2 single-case informant range (`text`, file `parsed/paper.md`)
> (Dalpiaz et al. 2016) to 116 (Crosina 2024), often interviewed over extended peri
- **Location:** Table 2, Crosina (2024) row, Informants column (`table`, file `parsed/paper.md`)
> 116 interviews
- **Location:** Table 2, Crosina (2024) row, Informants column (`table`, file `parsed/paper.md`)
> 49 informants
- **Location:** Table 2, Dalpiaz et al. (2016) row, Informants column (`table`, file `parsed/paper.md`)
> 26 interviews.
- **Location:** Table 2, Dalpiaz et al. (2016) row, Informants column (`table`, file `parsed/paper.md`)
> 20 informants:
- **Location:** Table 2, Liu et al. (2024b) row, Informants column (`table`, file `parsed/paper.md`)
> 69 interviews

**Math / Logic Trace:**

Table 2: Dalpiaz 26 interviews/20 informants, Liu 69 interviews/no person count in the row, Crosina 116 interviews/49 informants. First text claim: 20, 69, 119 as informants -> Crosina 119-116=3 above the interview count and 119-49=70 above the informant count; Liu's 69 is the interview count. Later text claim: informants range 26 to 116 -> 26 is Dalpiaz's interviews (person count 20) and 116 is Crosina's interviews (person count 49, excess 67). Interviews with the same person counted twice cannot be added as people.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** For single-case studies Section 6.2 says informants include 69 for Liu et al. and even 119 for Crosina, then later says informants range from 26 (Dalpiaz) to 116 (Crosina). Table 2 shows Dalpiaz had 26 interviews with 20 informants, Liu had 69 interviews (no informant-person count in the row), and Crosina had 116 interviews with 49 informants interviewed twice. The text therefore treats repeated interviews as separate informants and invents a 119 figure that matches neither 116 interviews nor 49 informants. This distorts the paper's evidence about how many people support saturation in single-case Eisenhardt studies.
  - **Anchor (Section 6.2, single-case studies and informant numbers, `text`, `parsed/paper.md`):**
    > provided multiple informants contribute, such as 20 (Dalpiaz et al. 2016), 69 (Liu et
  - **Anchor (Section 6.2, single-case studies and informant numbers, `text`, `parsed/paper.md`):**
    > al. 2024b), or even 119 (Crosina 2024). Saturation appears to be highly dependent on
  - **Anchor (Section 6.2, Table 2 single-case informant range, `text`, `parsed/paper.md`):**
    > studies involve various and typically high numbers of informants ranging from 26
  - **Anchor (Section 6.2, Table 2 single-case informant range, `text`, `parsed/paper.md`):**
    > (Dalpiaz et al. 2016) to 116 (Crosina 2024), often interviewed over extended peri
  - **Anchor (Table 2, Crosina (2024) row, Informants column, `table`, `parsed/paper.md`):**
    > 116 interviews
  - **Anchor (Table 2, Crosina (2024) row, Informants column, `table`, `parsed/paper.md`):**
    > 49 informants
  - **Anchor (Table 2, Dalpiaz et al. (2016) row, Informants column, `table`, `parsed/paper.md`):**
    > 26 interviews.
  - **Anchor (Table 2, Dalpiaz et al. (2016) row, Informants column, `table`, `parsed/paper.md`):**
    > 20 informants:
  - **Anchor (Table 2, Liu et al. (2024b) row, Informants column, `table`, `parsed/paper.md`):**
    > 69 interviews
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** The Table 2 rows state Dalpiaz et al. (2016) had 26 interviews with 20 informants, Liu et al. (2024b) had 69 interviews with no informant-person count in the row, and Crosina (2024) had 116 interviews with 49 informants interviewed twice. Section 6.2 nevertheless first gives 20, 69 and 119 as informant numbers and later gives an informant range from 26 (Dalpiaz) to 116 (Crosina). The 69, 26 and 116 values are interview counts, not distinct people, and 119 matches neither Crosina's 116 interviews nor its 49 informants. No footnote or limitation explains 119 or redefines the counts, so repeated interviews are presented as additional informants and the people-versus-interviews evidence for saturation in single-case studies is distorted.
  - **Anchor (Section 6.2, single-case studies and informant numbers, `text`, `parsed/paper.md`):**
    > provided multiple informants contribute, such as 20 (Dalpiaz et al. 2016), 69 (Liu et
  - **Anchor (Section 6.2, single-case studies and informant numbers, `text`, `parsed/paper.md`):**
    > al. 2024b), or even 119 (Crosina 2024). Saturation appears to be highly dependent on
  - **Anchor (Section 6.2, Table 2 single-case informant range, `text`, `parsed/paper.md`):**
    > studies involve various and typically high numbers of informants ranging from 26
  - **Anchor (Section 6.2, Table 2 single-case informant range, `text`, `parsed/paper.md`):**
    > (Dalpiaz et al. 2016) to 116 (Crosina 2024), often interviewed over extended peri
  - **Anchor (Table 2, Crosina (2024) row, Informants column, `table`, `parsed/paper.md`):**
    > 116 interviews
  - **Anchor (Table 2, Crosina (2024) row, Informants column, `table`, `parsed/paper.md`):**
    > 49 informants
  - **Anchor (Table 2, Dalpiaz et al. (2016) row, Informants column, `table`, `parsed/paper.md`):**
    > 26 interviews.
  - **Anchor (Table 2, Dalpiaz et al. (2016) row, Informants column, `table`, `parsed/paper.md`):**
    > 20 informants:
  - **Anchor (Table 2, Liu et al. (2024b) row, Informants column, `table`, `parsed/paper.md`):**
    > 69 interviews

### [MEDIUM] Table 3 case range misstated: maximum is 19 cases, not 15 (`tkt_34ffd94bdc6d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 7.1 says Table 3 studies go up to 15 cases and names Antonio et al. (2024) and Bouncken and Tiberius (2023) as the 15-case examples. In Table 3, Antonio et al. (2024) do have 15 cases, but Bouncken and Tiberius (2023) have 17 cases, and Cardinali et al. (2023) have 19 cases, the largest number in the table. The stated maximum is therefore four cases too low, and one of the two named examples does not have the stated number of cases.

**Evidence Anchors:**
- **Location:** Section 7.1 Case selection and saturation in the Bouncken approach (`text`)
> The studies presented in Table 3 vary from single case (Gartner et al. 2024) to
> multi-case studies with 15 cases (Antonio et al. 2024; Bouncken and Tiberius 2023).
- **Location:** Table 3 The flexible pattern approach (Bouncken approach), Bouncken and Tiberius (2023) (`table`)
> Bounck
> en and | 17 | 114 interviews,
> 52 informants
- **Location:** Table 3 The flexible pattern approach (Bouncken approach), Cardinali et al. (2023) (`table`)
> Cardi
> nali et al.
> (2023) | 19 | 19 interviews,

**Math / Logic Trace:**

Claimed maximum = 15 cases, with Antonio et al. (2024) and Bouncken and Tiberius (2023) named as examples. Table 3 Case # column gives Antonio = 15, Bouncken and Tiberius = 17, Cardinali = 19. Maximum over all 14 Case # values (7,4,3,15,1,17,19,1,12,1,13,15,8,5) = 19. 19 - 15 = 4. The Bouncken and Tiberius example also contradicts its own stated value (17 != 15).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 7.1 says Table 3 studies go up to 15 cases and names Antonio et al. (2024) and Bouncken and Tiberius (2023) as the 15-case examples. In Table 3, Antonio et al. (2024) do have 15 cases, but Bouncken and Tiberius (2023) have 17 cases, and Cardinali et al. (2023) have 19 cases, the largest number in the table. The stated maximum is therefore four cases too low, and one of the two named examples does not have the stated number of cases.
  - **Anchor (Section 7.1 Case selection and saturation in the Bouncken approach, `text`):**
    > The studies presented in Table 3 vary from single case (Gartner et al. 2024) to
    > multi-case studies with 15 cases (Antonio et al. 2024; Bouncken and Tiberius 2023).
  - **Anchor (Table 3 The flexible pattern approach (Bouncken approach), Bouncken and Tiberius (2023), `table`):**
    > Bounck
    > en and | 17 | 114 interviews,
    > 52 informants
  - **Anchor (Table 3 The flexible pattern approach (Bouncken approach), Cardinali et al. (2023), `table`):**
    > Cardi
    > nali et al.
    > (2023) | 19 | 19 interviews,
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independent check of the Case # column in Table 3 confirms the reviewer: Antonio et al. (2024) have 15 cases, but Bouncken and Tiberius (2023), named in Section 7.1 as the other 15-case example, are listed with 17 cases, and Cardinali et al. (2023) are listed with 19 cases, which is the maximum over all 14 values (7, 4, 3, 15, 1, 17, 19, 1, 12, 1, 13, 15, 8, 5). The stated maximum of 15 is therefore four cases too low and one of its two named examples contradicts its own table entry. Section 8, Section 9, table footnotes, appendices and footnotes provide no redefinition of 'Case #' or correction that would rescue the 15-case maximum.
  - **Anchor (Section 7.1 Case selection and saturation in the Bouncken approach, `text`):**
    > The studies presented in Table 3 vary from single case (Gartner et al. 2024) to
    > multi-case studies with 15 cases (Antonio et al. 2024; Bouncken and Tiberius 2023).
  - **Anchor (Table 3 The flexible pattern approach (Bouncken approach), Bouncken and Tiberius (2023), `table`):**
    > Bounck
    > en and | 17 | 114 interviews,
    > 52 informants
  - **Anchor (Table 3 The flexible pattern approach (Bouncken approach), Cardinali et al. (2023), `table`):**
    > Cardi
    > nali et al.
    > (2023) | 19 | 19 interviews,

### [MEDIUM] The multiple-case informant range starts with a case count (`tkt_dff3ec03d234`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 6.2 first uses 15 correctly as Soluk and Kammerlander's number of cases, then says multiple-case informants range from 15 (Soluk and Kammerlander) to 183 (Li and Piezunka). In Table 2, 15 is Soluk's case number and the study reports 127 interviews, so 15 is not a count of people for that study. Among the multiple-case rows the smallest interview count is 18 (Zuzul and Tripsas), not 15, and 183 is Li and Piezunka's interview count rather than a stated number of distinct informants. The low end of the stated range is therefore misattributed, although correcting it to 18 interviews does not by itself overturn the section's broader saturation point.

**Evidence Anchors:**
- **Location:** Section 6.2, multiple-case study case-number range (`text`, file `parsed/paper.md`)
> to 15 (Soluk and Kammerlander 2021), with a majority involving an even number
- **Location:** Section 6.2, multiple-case informant range (`text`, file `parsed/paper.md`)
> multiple case studies, the number of informants ranges from 15 (Soluk and Kam
- **Location:** Section 6.2, multiple-case informant range (`text`, file `parsed/paper.md`)
> merlander 2021) to 183 (Li and Piezunka 2020). Most studies show a high level of
- **Location:** Table 2, Soluk and Kammerlander (2021) row, Informants column (`table`, file `parsed/paper.md`)
> 127 interviews.
- **Location:** Table 2, Zuzul and Tripsas (2020) row, Informants column (`table`, file `parsed/paper.md`)
> 18 interviews
- **Location:** Table 2, Li and Piezunka (2020) row, Informants column (`table`, file `parsed/paper.md`)
> 183 interviews

**Math / Logic Trace:**

Multiple-case Table 2 interview counts are Su 31, Soluk 127, Zuzul 18, Li 183, Ozcan 56, Murray 38, Cohen 70, McDonald 89, Hannah 95, Davis 72. Minimum is 18 (Zuzul) and maximum is 183 (Li). The text's low end, 15 attributed to Soluk, equals Soluk's Case # (used as the case range maximum two sentences earlier), not its 127 interviews and not any stated informant-person count. Hence 15 cannot be the informant-range minimum for Table 2.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 6.2 first uses 15 correctly as Soluk and Kammerlander's number of cases, then says multiple-case informants range from 15 (Soluk and Kammerlander) to 183 (Li and Piezunka). In Table 2, 15 is Soluk's case number and the study reports 127 interviews, so 15 is not a count of people for that study. Among the multiple-case rows the smallest interview count is 18 (Zuzul and Tripsas), not 15, and 183 is Li and Piezunka's interview count rather than a stated number of distinct informants. The low end of the stated range is therefore misattributed, although correcting it to 18 interviews does not by itself overturn the section's broader saturation point.
  - **Anchor (Section 6.2, multiple-case study case-number range, `text`, `parsed/paper.md`):**
    > to 15 (Soluk and Kammerlander 2021), with a majority involving an even number
  - **Anchor (Section 6.2, multiple-case informant range, `text`, `parsed/paper.md`):**
    > multiple case studies, the number of informants ranges from 15 (Soluk and Kam
  - **Anchor (Section 6.2, multiple-case informant range, `text`, `parsed/paper.md`):**
    > merlander 2021) to 183 (Li and Piezunka 2020). Most studies show a high level of
  - **Anchor (Table 2, Soluk and Kammerlander (2021) row, Informants column, `table`, `parsed/paper.md`):**
    > 127 interviews.
  - **Anchor (Table 2, Zuzul and Tripsas (2020) row, Informants column, `table`, `parsed/paper.md`):**
    > 18 interviews
  - **Anchor (Table 2, Li and Piezunka (2020) row, Informants column, `table`, `parsed/paper.md`):**
    > 183 interviews
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Section 6.2 first correctly uses 15 as Soluk and Kammerlander's maximum number of cases, then reuses 15 as the low end of the multiple-case informant range attributed to the same study. In Table 2, 15 is Soluk and Kammerlander's Case # and the row reports 127 interviews, with no 15-person informant count. The multiple-case interview counts in Table 2 are Su 31, Soluk 127, Zuzul 18, Li 183, Ozcan 56, Murray 38, Cohen 70, McDonald 89, Hannah 95 and Davis 72, so the smallest interview count is 18 (Zuzul and Tripsas) and the largest is 183 (Li and Piezunka). The stated low end is therefore a misattributed case count. As the ticket states, this is minor: using 18 interviews as the low end does not by itself overturn the section's broader saturation point, and no footnote or limitation defends the 15 figure.
  - **Anchor (Section 6.2, multiple-case study case-number range, `text`, `parsed/paper.md`):**
    > to 15 (Soluk and Kammerlander 2021), with a majority involving an even number
  - **Anchor (Section 6.2, multiple-case informant range, `text`, `parsed/paper.md`):**
    > multiple case studies, the number of informants ranges from 15 (Soluk and Kam
  - **Anchor (Section 6.2, multiple-case informant range, `text`, `parsed/paper.md`):**
    > merlander 2021) to 183 (Li and Piezunka 2020). Most studies show a high level of
  - **Anchor (Table 2, Soluk and Kammerlander (2021) row, Informants column, `table`, `parsed/paper.md`):**
    > 127 interviews.
  - **Anchor (Table 2, Zuzul and Tripsas (2020) row, Informants column, `table`, `parsed/paper.md`):**
    > 18 interviews
  - **Anchor (Table 2, Li and Piezunka (2020) row, Informants column, `table`, `parsed/paper.md`):**
    > 183 interviews

### [LOW] Section 7.1 attributes four cases to Artyukhov et al. (2024), which is not a Table 3 study (`tkt_96754a8bc777`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 7.1 describes Artyukhov et al. (2024) as a four-case study. No Artyukhov study appears in Table 3. The only four-case study listed in Table 3 is Leso et al. (2024), with 13 interviews on digital transformation capability. The Artyukhov et al. (2024) entry in the reference list is a bibliometric analysis of educational resilience, not a four-case empirical study. The name and the case count in the text therefore appear to come from different studies.

**Evidence Anchors:**
- **Location:** Section 7.1 Case selection and saturation in the Bouncken approach (`text`)
> mediate studies are Kallmuenzer et al. (2024), with seven cases, and Artyukhov et
> al. (2024), with four cases.
- **Location:** Table 3 The flexible pattern approach (Bouncken approach), Leso et al. (2024) (`table`)
> Leso
> et al.
> (2024) | 4 | 13 interviews
- **Location:** References, Artyukhov et al. (2024) (`text`)
> Artyukhov A, Lapidus A, Yeremenko O, Artyukhova N, Churikanova O (2024) Educational resilience through the armed conflicts: a bibliometric analysis.

**Math / Logic Trace:**

Text claim: Artyukhov et al. (2024) = 4 cases. Table 3 source list (14 names) contains no Artyukhov entry; filtering Table 3 Case # = 4 gives exactly one study, Leso et al. (2024). The reference-list title for Artyukhov et al. (2024) is a bibliometric analysis, which is inconsistent with a four-case empirical study. Hence the text misattributes the four-case count or names the wrong study.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 7.1 describes Artyukhov et al. (2024) as a four-case study. No Artyukhov study appears in Table 3. The only four-case study listed in Table 3 is Leso et al. (2024), with 13 interviews on digital transformation capability. The Artyukhov et al. (2024) entry in the reference list is a bibliometric analysis of educational resilience, not a four-case empirical study. The name and the case count in the text therefore appear to come from different studies.
  - **Anchor (Section 7.1 Case selection and saturation in the Bouncken approach, `text`):**
    > mediate studies are Kallmuenzer et al. (2024), with seven cases, and Artyukhov et
    > al. (2024), with four cases.
  - **Anchor (Table 3 The flexible pattern approach (Bouncken approach), Leso et al. (2024), `table`):**
    > Leso
    > et al.
    > (2024) | 4 | 13 interviews
  - **Anchor (References, Artyukhov et al. (2024), `text`):**
    > Artyukhov A, Lapidus A, Yeremenko O, Artyukhova N, Churikanova O (2024) Educational resilience through the armed conflicts: a bibliometric analysis.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independent check confirms Section 7.1 attributes four cases to Artyukhov et al. (2024), yet no Artyukhov study appears among the 14 sources in Table 3; the sole four-case entry in Table 3 is Leso et al. (2024) with 13 interviews. The only Artyukhov et al. (2024) entry in the parsed reference list is 'Educational resilience through the armed conflicts: a bibliometric analysis', which is inconsistent with a four-case empirical flexible-pattern-matching study. Section 8, Section 9, footnotes and appendices contain no erratum or alternative Artyukhov reference. As printed, the name and the four-case count come from different studies; at most this is a name/count substitution error, but it remains a genuine minor citation misattribution in the published text and table comparison.
  - **Anchor (Section 7.1 Case selection and saturation in the Bouncken approach, `text`):**
    > mediate studies are Kallmuenzer et al. (2024), with seven cases, and Artyukhov et
    > al. (2024), with four cases.
  - **Anchor (Table 3 The flexible pattern approach (Bouncken approach), Leso et al. (2024), `table`):**
    > Leso
    > et al.
    > (2024) | 4 | 13 interviews
  - **Anchor (References, Artyukhov et al. (2024), `text`):**
    > Artyukhov A, Lapidus A, Yeremenko O, Artyukhova N, Churikanova O (2024) Educational resilience through the armed conflicts: a bibliometric analysis.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (3)

### [HIGH] Section 5.2 saturation count for Gioia studies does not match Table 1 (16 and 6 claimed; 17 rows and 8 clear reports counted) (`tkt_c5dc82d77aa7`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 5.2 states that, out of 16 Gioia-approach studies, only 6 report saturation. Table 1 actually contains 17 distinct studies. Eight of them describe saturation as reached or as continuing until no new insights emerged (Weniger and Jarchow 2024; Bouncken et al. 2023; Buesching et al. 2023; Schell et al. 2023; Piepponen et al. 2022; Diaz-Moriana et al. 2024; Tiberius et al. 2021; Nag and Gioia 2012). Eight say saturation was not explicitly reported, and one (Klammer et al. 2023) only says 'Referencing (Guest et al. 2006)', which is neither a clear report that saturation was reached nor a 'not reported' entry. Even excluding that ambiguous row, the clear count is 8 of 17 (47.1%), not 6 of 16 (37.5%); counting the ambiguous row as reporting would give 9 of 17 (52.9%). The published denominator and numerator therefore distort how rarely saturation is reported in this group.

**Evidence Anchors:**
- **Location:** Table 1 caption (`table`)
> Table 1 Exemplary studies in the Gioia approach
- **Location:** Section 5.2, sentence giving the denominator (`text`)
> tices are not detailed on a regular basis. Out of the 16 reviewed studies that followed
- **Location:** Section 5.2, sentence giving the numerator (`text`)
> the Gioia approach, only 6 report saturation.
- **Location:** Table 1, Weniger and Jarchow (2024) row, saturation entry (first part) (`table`)
> Saturation: coding until most relevant categories
- **Location:** Table 1, Weniger and Jarchow (2024) row, saturation entry (second part) (`table`)
> could be integrated into theoretical framework.
- **Location:** Table 1, Tiberius et al. (2021) row, saturation entry (`table`)
> collection and continued until a saturation point
- **Location:** Table 1, Klammer et al. (2023) row, saturation entry (`table`)
> Saturation: Referencing (Guest et al. 2006)
- **Location:** Table 1, example of a 'not explicitly reported' saturation entry (repeated for several studies) (`table`)
> Saturation: not explicitly reported.
- **Location:** Table 1, Piepponen et al. (2022) row, saturation entry (`table`)
> emerging categories and reached data saturation

**Math / Logic Trace:**

Transcribed every distinct Table 1 source row: Weniger and Jarchow 2024, Fehrer et al. 2024, van Offenbeek et al. 2024, Klammer et al. 2023, Jia et al. 2023, Bouncken et al. 2023, Buesching et al. 2023, Principato et al. 2023, Schell et al. 2023, Piepponen et al. 2022, Diaz-Moriana et al. 2024, Suseno and Abbott 2021, Tiberius et al. 2021, Soto-Simeone and Kautonen 2021, van Burg et al. 2014, Nag and Gioia 2012, Clark et al. 2010 = 17 rows, not 16. Classified each row by its Table 1 saturation entry: 8 describe continuing until saturation/no new insights (clear reports), 8 say 'not explicitly reported', and 1 (Klammer) only references Guest et al. 2006. Hence 8 clear reporters (8/17=0.471), or 9/17=0.529 at most if the ambiguous row is counted, versus the claimed 6/16=0.375. The mismatch is +1 on the denominator and at least +2 on the numerator.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 5.2 states that, out of 16 Gioia-approach studies, only 6 report saturation. Table 1 actually contains 17 distinct studies. Eight of them describe saturation as reached or as continuing until no new insights emerged (Weniger and Jarchow 2024; Bouncken et al. 2023; Buesching et al. 2023; Schell et al. 2023; Piepponen et al. 2022; Diaz-Moriana et al. 2024; Tiberius et al. 2021; Nag and Gioia 2012). Eight say saturation was not explicitly reported, and one (Klammer et al. 2023) only says 'Referencing (Guest et al. 2006)', which is neither a clear report that saturation was reached nor a 'not reported' entry. Even excluding that ambiguous row, the clear count is 8 of 17 (47.1%), not 6 of 16 (37.5%); counting the ambiguous row as reporting would give 9 of 17 (52.9%). The published denominator and numerator therefore distort how rarely saturation is reported in this group.
  - **Anchor (Table 1 caption, `table`):**
    > Table 1 Exemplary studies in the Gioia approach
  - **Anchor (Section 5.2, sentence giving the denominator, `text`):**
    > tices are not detailed on a regular basis. Out of the 16 reviewed studies that followed
  - **Anchor (Section 5.2, sentence giving the numerator, `text`):**
    > the Gioia approach, only 6 report saturation.
  - **Anchor (Table 1, Weniger and Jarchow (2024) row, saturation entry (first part), `table`):**
    > Saturation: coding until most relevant categories
  - **Anchor (Table 1, Weniger and Jarchow (2024) row, saturation entry (second part), `table`):**
    > could be integrated into theoretical framework.
  - **Anchor (Table 1, Tiberius et al. (2021) row, saturation entry, `table`):**
    > collection and continued until a saturation point
  - **Anchor (Table 1, Klammer et al. (2023) row, saturation entry, `table`):**
    > Saturation: Referencing (Guest et al. 2006)
  - **Anchor (Table 1, example of a 'not explicitly reported' saturation entry (repeated for several studies), `table`):**
    > Saturation: not explicitly reported.
  - **Anchor (Table 1, Piepponen et al. (2022) row, saturation entry, `table`):**
    > emerging categories and reached data saturation

### [MEDIUM] Section 5.2 list of saturation-reporting Gioia studies names a non-Table 1 study, omits two Table 1 reporters, and misclassifies Piepponen et al. (`tkt_00ccd8753ccb`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 5.2 names six studies by saturation type: data saturation for 'Bouncken and Tiberius 2023' and Buesching et al. 2023, code saturation for Nag and Gioia 2012, and theoretical saturation for Diaz-Moriana et al. 2024, Piepponen et al. 2022 and Schell et al. 2023. 'Bouncken and Tiberius (2023)' is not a Table 1 Gioia study; the paper discusses that study in the Bouncken-approach section and Table 3, whereas Table 1's similarly named study is 'Bouncken et al. (2023)', whose Table 1 entry does describe continuing until a saturation point. Two Table 1 studies that describe saturation in those terms, Weniger and Jarchow (2024) and Tiberius et al. (2021), are omitted from the Section 5.2 list. Piepponen et al. (2022) is also classified differently in the two places: Table 1 says 'reached data saturation', while the Section 5.2 list places it under theoretical saturation. Only five of the six text-named studies are clear Table 1 saturation reporters under their stated names, so the named evidence for the 'only 6' claim does not correspond to Table 1.

**Evidence Anchors:**
- **Location:** Section 5.2, saturation-type list (first part) (`text`)
> Some studies indicate data saturation (Bouncken and Tiberius 2023; Buesching
- **Location:** Section 5.2, saturation-type list (second part) (`text`)
> et al. 2023), code saturation (Nag and Gioia 2012), and theoretical saturation (Diaz-
- **Location:** Section 5.2, saturation-type list (third part) (`text`)
> Moriana et al. 2024; Piepponen et al. 2022; Schell et al. 2023). Yet, saturation prac
- **Location:** Section 7.1 (Bouncken approach), discussion of Bouncken and Tiberius (2023) outside the Gioia section (`text`)
> the diversity of cases and perspectives (Bouncken and Tiberius 2023).
- **Location:** Section 7.1, sentence introducing the Table 3 studies (`text`)
> The studies presented in Table 3 vary from single case (Gartner et al. 2024) to
- **Location:** Table 1, Weniger and Jarchow (2024) row, saturation entry omitted from the Section 5.2 list (`table`)
> Saturation: coding until most relevant categories
- **Location:** Table 1, Tiberius et al. (2021) row, saturation entry omitted from the Section 5.2 list (`table`)
> collection and continued until a saturation point
- **Location:** Table 1, Bouncken et al. (2023) row, saturation entry (the Table 1 Bouncken study, distinct from 'Bouncken and Tiberius 2023') (`table`)
> process until reaching a saturation point where
- **Location:** Table 1, Piepponen et al. (2022) row, which calls it data saturation rather than theoretical saturation (`table`)
> emerging categories and reached data saturation

**Math / Logic Trace:**

Set comparison. Text-named set (6): {Bouncken and Tiberius 2023, Buesching et al. 2023, Nag and Gioia 2012, Diaz-Moriana et al. 2024, Piepponen et al. 2022, Schell et al. 2023}. Table 1 clear-reporter set (8): {Weniger and Jarchow 2024, Bouncken et al. 2023, Buesching et al. 2023, Schell et al. 2023, Piepponen et al. 2022, Diaz-Moriana et al. 2024, Tiberius et al. 2021, Nag and Gioia 2012}. Intersection = 5 (Buesching, Nag and Gioia, Diaz-Moriana, Piepponen, Schell). Text-only = 1 (Bouncken and Tiberius 2023, a Table 3/Bouncken-approach study in the paper). Table-only = 3 (Weniger and Jarchow, Bouncken et al., Tiberius et al.). Piepponen type: Table 1 = data saturation; Section 5.2 list = theoretical saturation.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 5.2 names six studies by saturation type: data saturation for 'Bouncken and Tiberius 2023' and Buesching et al. 2023, code saturation for Nag and Gioia 2012, and theoretical saturation for Diaz-Moriana et al. 2024, Piepponen et al. 2022 and Schell et al. 2023. 'Bouncken and Tiberius (2023)' is not a Table 1 Gioia study; the paper discusses that study in the Bouncken-approach section and Table 3, whereas Table 1's similarly named study is 'Bouncken et al. (2023)', whose Table 1 entry does describe continuing until a saturation point. Two Table 1 studies that describe saturation in those terms, Weniger and Jarchow (2024) and Tiberius et al. (2021), are omitted from the Section 5.2 list. Piepponen et al. (2022) is also classified differently in the two places: Table 1 says 'reached data saturation', while the Section 5.2 list places it under theoretical saturation. Only five of the six text-named studies are clear Table 1 saturation reporters under their stated names, so the named evidence for the 'only 6' claim does not correspond to Table 1.
  - **Anchor (Section 5.2, saturation-type list (first part), `text`):**
    > Some studies indicate data saturation (Bouncken and Tiberius 2023; Buesching
  - **Anchor (Section 5.2, saturation-type list (second part), `text`):**
    > et al. 2023), code saturation (Nag and Gioia 2012), and theoretical saturation (Diaz-
  - **Anchor (Section 5.2, saturation-type list (third part), `text`):**
    > Moriana et al. 2024; Piepponen et al. 2022; Schell et al. 2023). Yet, saturation prac
  - **Anchor (Section 7.1 (Bouncken approach), discussion of Bouncken and Tiberius (2023) outside the Gioia section, `text`):**
    > the diversity of cases and perspectives (Bouncken and Tiberius 2023).
  - **Anchor (Section 7.1, sentence introducing the Table 3 studies, `text`):**
    > The studies presented in Table 3 vary from single case (Gartner et al. 2024) to
  - **Anchor (Table 1, Weniger and Jarchow (2024) row, saturation entry omitted from the Section 5.2 list, `table`):**
    > Saturation: coding until most relevant categories
  - **Anchor (Table 1, Tiberius et al. (2021) row, saturation entry omitted from the Section 5.2 list, `table`):**
    > collection and continued until a saturation point
  - **Anchor (Table 1, Bouncken et al. (2023) row, saturation entry (the Table 1 Bouncken study, distinct from 'Bouncken and Tiberius 2023'), `table`):**
    > process until reaching a saturation point where
  - **Anchor (Table 1, Piepponen et al. (2022) row, which calls it data saturation rather than theoretical saturation, `table`):**
    > emerging categories and reached data saturation

### [LOW] Section 5.2 calls Fehrer et al. (2024) and Klammer et al. (2023) heterogeneous-view multiple-case studies, but Table 1 codes both cases as high homogeneity (`tkt_d5a23d0a135c`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `code_table_mismatch`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 5.2 says multiple-case studies, naming Fehrer et al. (2024) and Klammer et al. (2023), 'offer heterogeneous views across different contexts', and links this to increasing external validity. Table 1 instead codes Fehrer et al. (2024) as 'Case homogeneity high (case and informant)' and Klammer et al. (2023) as 'Case homogeneity high' for cases. Section 5.2 itself, a few sentences later, also describes Fehrer et al. (2024) as a case of informant homogeneity. The heterogeneity/external-validity example therefore contradicts the paper's own Table 1 coding for both named studies. This is a localized misdescription of the sampling pattern; it does not by itself change the saturation recount, but it weakens the section's use of these studies as evidence for varied-context benefits.

**Evidence Anchors:**
- **Location:** Section 5.2, heterogeneous-views sentence (first part) (`text`)
> the focal environment. On the other hand, multiple-case studies (Fehrer et al. 2024;
- **Location:** Section 5.2, heterogeneous-views sentence (second part) (`text`)
> Klammer et al. 2023) offer heterogeneous views across different contexts, increas
- **Location:** Table 1, Fehrer et al. (2024) row, homogeneity coding (`table`)
> Case homogeneity high (case and informant)
- **Location:** Table 1, Klammer et al. (2023) row, case homogeneity coding (informant word is cut off in the table entry) (`table`)
> Case homogeneity high, Informant
- **Location:** Section 5.2, later sentence in the same section describing Fehrer et al. (2024) as informant homogeneity (`text`)
> Nevertheless, several works contain cases of informant homogeneity (Fehrer et al.

**Math / Logic Trace:**

Logic check on the two named studies. Text claim: Fehrer et al. (2024) and Klammer et al. (2023) are presented as multiple-case studies offering heterogeneous views across contexts. Table 1 coding: Fehrer = case homogeneity high (case and informant); Klammer = case homogeneity high. Homogeneity high is the opposite coding direction from heterogeneous cases. Count of named studies whose Table 1 case coding contradicts the heterogeneous-views description = 2 of 2. The later Section 5.2 sentence independently confirms Fehrer informant homogeneity.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 5.2 says multiple-case studies, naming Fehrer et al. (2024) and Klammer et al. (2023), 'offer heterogeneous views across different contexts', and links this to increasing external validity. Table 1 instead codes Fehrer et al. (2024) as 'Case homogeneity high (case and informant)' and Klammer et al. (2023) as 'Case homogeneity high' for cases. Section 5.2 itself, a few sentences later, also describes Fehrer et al. (2024) as a case of informant homogeneity. The heterogeneity/external-validity example therefore contradicts the paper's own Table 1 coding for both named studies. This is a localized misdescription of the sampling pattern; it does not by itself change the saturation recount, but it weakens the section's use of these studies as evidence for varied-context benefits.
  - **Anchor (Section 5.2, heterogeneous-views sentence (first part), `text`):**
    > the focal environment. On the other hand, multiple-case studies (Fehrer et al. 2024;
  - **Anchor (Section 5.2, heterogeneous-views sentence (second part), `text`):**
    > Klammer et al. 2023) offer heterogeneous views across different contexts, increas
  - **Anchor (Table 1, Fehrer et al. (2024) row, homogeneity coding, `table`):**
    > Case homogeneity high (case and informant)
  - **Anchor (Table 1, Klammer et al. (2023) row, case homogeneity coding (informant word is cut off in the table entry), `table`):**
    > Case homogeneity high, Informant
  - **Anchor (Section 5.2, later sentence in the same section describing Fehrer et al. (2024) as informant homogeneity, `text`):**
    > Nevertheless, several works contain cases of informant homogeneity (Fehrer et al.


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
