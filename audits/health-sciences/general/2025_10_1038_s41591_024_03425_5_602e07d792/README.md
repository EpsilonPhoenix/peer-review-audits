# Audit Report: The TRIPOD-LLM reporting guideline for studies using large language models

## Executive Summary

- **Paper ID:** `10_1038_s41591_024_03425_5_602e07d792`
- **Status:** `in_review`
- **Authors:** Jack Gallifant, Majid Afshar, Saleem Ameen, Yindalon Aphinyanaphongs, Shan Chen, Giovanni Enrico Cacciamani, Dina Demner‐Fushman, Dmitriy Dligach, Roxana Daneshjou, Chrystinne Oliveira Fernandes, Lasse Hyldig Hansen, Adam Landman, Lisa Soleymani Lehmann, Liam G. McCoy, Timothy A. Miller, Amy Catherine Moreno, Nikolaj Munch, David S. Restrepo, Guergana Savova, Renato Umeton, Judy Wawira Gichoya, Gary S. Collins, Karel G.M. Moons, Leo Anthony Celi, Danielle S. Bitterman
- **Year:** 2025
- **Venue:** Nature Medicine
- **Discipline:** Health Sciences
- **DOI:** `10.1038/s41591-024-03425-5`
- **PMCID:** `PMC12104976`
- **Paper Type:** `methodological`
- **Identification Strategy:** None (non-causal): expedited Delphi survey and expert consensus meeting to develop a reporting guideline
- **Generated At:** 2026-12-17 22:51:26 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 5 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 4 |
| Total Tickets | 9 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Results (sec:results), Table 2] (Tables: table_4, table_5, table_6, table_7): TRIPOD-LLM is a checklist of 19 main items and 50 subitems from title to discussion; 14 main items and 32 subitems apply to all research designs/LLM tasks, and the remaining 5 main items and 18 subitems are design- or task-specific. It is a reporting guideline, not a prescription for how to develop/evaluate LLMs and not a quality-appraisal tool.
  > of 19 main items and 50 subitems, covering key aspects from title to discussion. The guidelines introduce a
- **`C2`** [Methods (sec:methods): Candidate item list generation, Panelist recruitment, Delphi process, Round 1 participants, Consensus Meeting]: TRIPOD-LLM was developed by an expedited Delphi process and consensus meeting: an initial list standardised to 64 unique candidate items from TRIPOD-2015/TRIPOD+AI and LLM reporting literature was rated by Delphi participants, with Round 1 sent to 56 people and completed by 26 from 9 countries; items with <50% 'Essential to Include' were deliberated at the 22 and 24 April 2024 consensus meetings until consensus.
  > sent to 56 people. Of the 56 invited, 26 completed the survey. Survey participants came from 9 countries,
- **`C3`** [Results (sec:results); Methods (sec:methods) Consensus Meeting; Table 1] (Tables: table_3): The checklist is modular by research design (de novo LLM development, LLM methods, LLM evaluation, LLM evaluation in healthcare settings) and LLM task (Table 1 lists text processing, classification, long-form question-answering, information retrieval, conversational agent, documentation generation, summarization/simplification, machine translation, and outcome forecasting); studies may span multiple designs/tasks and items apply only where relevant.
  > introduces a modular format given the varied nature of LLM studies (Table 1), where some items are only
- **`C4`** [Results (sec:results); Table 3] (Tables: table_8): A separate TRIPOD-LLM for Abstracts checklist revises TRIPOD+AI for Abstracts, with items 2a-2l covering title, abstract/objectives, methods, results, discussion and registration for journal/conference abstracts of LLM development, fine-tuning or evaluation studies.
  > TRIPOD+AI for Abstracts statement18 is revised (TRIPOD-LLM for Abstracts), reflecting new content and
- **`C5`** [Abstract; Results (sec:results): TRIPOD-LLM Statement as a Living Document]: TRIPOD-LLM is issued as a living guideline via an interactive website (https://tripod-llm.vercel.app/) that presents design/task-relevant questions and renders a submission PDF, with public comments (GitHub/websites) and expert-panel review meetings every three months that can modify, merge, split or retire items, designs or tasks and release new versions.
  > completion and PDF generation for submission. As a living document, TRIPOD-LLM will evolve with the

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_a422fd90d890` | `sample_drift` | `HIGH` | sec:methods | max_N=352 | min_analysis_N=56 (-296, -84.1%) | Unexplained sample size drop from 352 (sec:methods) to 56 (sec:methods): drop of 296 observations (84.1%) with no nearby exclusion/attrition explanation. (`352 Participants (sec:methods) -> 56 people (sec:methods)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 5)

### [HIGH] Living guideline gives users no version to cite or archive to check (`tkt_a8975a698acb`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The living-document section says the guideline is hosted online to facilitate agile versioning, directs users to the most current version at the interactive website, and says a new version will be announced and journal editors emailed so that author instructions refer to the most current versioning. It never gives the current version a number, date, persistent identifier, changelog, or archived copy of superseded versions. Because items can be modified, merged, split, or retired at quarterly reviews, two studies citing the same guideline at the same web address at different times may have completed different checklists, and neither readers nor journals can tell from the paper which version a submitted PDF came from. That undermines the reproducibility the guideline is meant to support; it does not by itself show that any current checklist item is wrong.

**Evidence Anchors:**
- **Location:** Results: TRIPOD-LLM Statement as a Living Document (`text`, file `parsed/paper.md`)
> document hosted on an interactive website to facilitate agile versioning, refinement from user testing,
- **Location:** Results: TRIPOD-LLM Statement as a Living Document (`text`, file `parsed/paper.md`)
> reporting recommendations are anticipated to evolve; users are directed to the most current version of the
- **Location:** Results: TRIPOD-LLM Statement as a Living Document (`text`, file `parsed/paper.md`)
> guidelines at https://tripod-llm.vercel.app/.
- **Location:** Results: TRIPOD-LLM Statement as a Living Document (`text`, file `parsed/paper.md`)
> Release of a new version of the statement will be disseminated to the community through postings on the
- **Location:** Results: TRIPOD-LLM Statement as a Living Document (`text`, file `parsed/paper.md`)
> to inform them of the update and ensure that author instructions refer to the most current versioning. The

**Math / Logic Trace:**

1) The section twice tells users/editors to use the most current version and promises dissemination of a new version, i.e. the cited object at the single web address is expected to change over time (quarterly reviews can modify, merge, split, or retire components). 2) A changing cited object is only reproducible if each state has an identifier (version number/date/persistent identifier) that users can cite and an archive/changelog of prior states. 3) Search of the quoted living-document sentences (and, during the audit, the full section) finds: most-current-version mentions = 2, version numbers = 0, archive mentions = 0, changelog mentions = 0, superseded mentions = 0, persistent-identifier mentions = 0, DOI mentions in the section = 0. 4) Therefore, as written, a completed checklist PDF or citation cannot be tied to a specific superseded or current state of the guideline. Conclusion: the agile-versioning claim in C5 lacks the version-pinning mechanism needed to make it reproducible.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The living-document section says the guideline is hosted online to facilitate agile versioning, directs users to the most current version at the interactive website, and says a new version will be announced and journal editors emailed so that author instructions refer to the most current versioning. It never gives the current version a number, date, persistent identifier, changelog, or archived copy of superseded versions. Because items can be modified, merged, split, or retired at quarterly reviews, two studies citing the same guideline at the same web address at different times may have completed different checklists, and neither readers nor journals can tell from the paper which version a submitted PDF came from. That undermines the reproducibility the guideline is meant to support; it does not by itself show that any current checklist item is wrong.
  - **Anchor (Results: TRIPOD-LLM Statement as a Living Document, `text`, `parsed/paper.md`):**
    > document hosted on an interactive website to facilitate agile versioning, refinement from user testing,
  - **Anchor (Results: TRIPOD-LLM Statement as a Living Document, `text`, `parsed/paper.md`):**
    > reporting recommendations are anticipated to evolve; users are directed to the most current version of the
  - **Anchor (Results: TRIPOD-LLM Statement as a Living Document, `text`, `parsed/paper.md`):**
    > guidelines at https://tripod-llm.vercel.app/.
  - **Anchor (Results: TRIPOD-LLM Statement as a Living Document, `text`, `parsed/paper.md`):**
    > Release of a new version of the statement will be disseminated to the community through postings on the
  - **Anchor (Results: TRIPOD-LLM Statement as a Living Document, `text`, `parsed/paper.md`):**
    > to inform them of the update and ensure that author instructions refer to the most current versioning. The
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified: the living-document section directs users to the most current version at a single interactive-website address, promises dissemination of a new version, and says journal editors will be emailed so author instructions refer to the most current versioning, i.e. the cited object is expected to change at quarterly reviews that can modify, merge, split or retire components. Full-text stress test (Results living section, Box 2, Discussion and Methods) found no guideline version number or date, archive of superseded versions, changelog, or persistent identifier for users to cite. The journal article and supplementary fillable templates are snapshots, but the paper never labels them as the version to cite or states that superseded versions are archived; instead it directs users and editors to the most current version. That does not cure the version-pinning gap, although it does not show any current checklist item is wrong.
  - **Anchor (Results: TRIPOD-LLM Statement as a Living Document, `text`, `parsed/paper.md`):**
    > document hosted on an interactive website to facilitate agile versioning, refinement from user testing,
  - **Anchor (Results: TRIPOD-LLM Statement as a Living Document, `text`, `parsed/paper.md`):**
    > reporting recommendations are anticipated to evolve; users are directed to the most current version of the
  - **Anchor (Results: TRIPOD-LLM Statement as a Living Document, `text`, `parsed/paper.md`):**
    > guidelines at https://tripod-llm.vercel.app/.
  - **Anchor (Results: TRIPOD-LLM Statement as a Living Document, `text`, `parsed/paper.md`):**
    > Release of a new version of the statement will be disseminated to the community through postings on the
  - **Anchor (Results: TRIPOD-LLM Statement as a Living Document, `text`, `parsed/paper.md`):**
    > to inform them of the update and ensure that author instructions refer to the most current versioning. The

### [MEDIUM] Public-comment channels are not reachable as printed (`tkt_79b69f4a5a0c`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Results, the living-document section promises public comments through three avenues: a project GitHub repository, the TRIPOD-LLM website, and the main TRIPOD website. As printed, the GitHub avenue has no web address at all, and the main TRIPOD website address in that sentence is missing a hyphen ('tripodstatement.org') compared with the correctly hyphenated address used elsewhere in the same section ('tripod-statement.org'). A reader who follows the printed instructions therefore cannot use two of the three stated routes, which weakens the claim that comments are collected through multiple accessible avenues. This does not change any checklist item itself.

**Evidence Anchors:**
- **Location:** Results: TRIPOD-LLM Statement as a Living Document (`text`, file `parsed/paper.md`)
> the statement will be collected from the community via multiple avenues to enhance accessibility: a project-
- **Location:** Results: TRIPOD-LLM Statement as a Living Document (`text`, file `parsed/paper.md`)
> specific GitHub repository, the TRIPOD-LLM website, and the main TRIPOD website (https://www.tripodstatement.org/). We encourage input both on usability, such as language that may be ambiguous or
- **Location:** Results: TRIPOD-LLM Statement as a Living Document (`text`, file `parsed/paper.md`)
> TRIPOD-LLM website, the main TRIPOD website (https://www.tripod-statement.org/), the EQUATOR

**Math / Logic Trace:**

1) The section names 3 comment channels: (i) a project-specific GitHub repository, (ii) the TRIPOD-LLM website, (iii) the main TRIPOD website. 2) The GitHub channel is given with no address: the quoted sentence contains 0 occurrences of a github.com address. 3) The main TRIPOD website address in the same sentence is printed as https://www.tripodstatement.org/, which differs from https://www.tripod-statement.org/ printed for the same website later in the same section (missing hyphen after 'tripod'; the verification script extracts both URLs and shows they are not equal). 4) Only the TRIPOD-LLM website channel is identifiable from an address given in Results (https://tripod-llm.vercel.app/). Conclusion: as printed, 1 of 3 named channels is usable, so the multi-avenue accessibility claim in C5 is not supported by the printed instructions.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Results, the living-document section promises public comments through three avenues: a project GitHub repository, the TRIPOD-LLM website, and the main TRIPOD website. As printed, the GitHub avenue has no web address at all, and the main TRIPOD website address in that sentence is missing a hyphen ('tripodstatement.org') compared with the correctly hyphenated address used elsewhere in the same section ('tripod-statement.org'). A reader who follows the printed instructions therefore cannot use two of the three stated routes, which weakens the claim that comments are collected through multiple accessible avenues. This does not change any checklist item itself.
  - **Anchor (Results: TRIPOD-LLM Statement as a Living Document, `text`, `parsed/paper.md`):**
    > the statement will be collected from the community via multiple avenues to enhance accessibility: a project-
  - **Anchor (Results: TRIPOD-LLM Statement as a Living Document, `text`, `parsed/paper.md`):**
    > specific GitHub repository, the TRIPOD-LLM website, and the main TRIPOD website (https://www.tripodstatement.org/). We encourage input both on usability, such as language that may be ambiguous or
  - **Anchor (Results: TRIPOD-LLM Statement as a Living Document, `text`, `parsed/paper.md`):**
    > TRIPOD-LLM website, the main TRIPOD website (https://www.tripod-statement.org/), the EQUATOR
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in Results (TRIPOD-LLM Statement as a Living Document): the section names three public-comment avenues, gives no github.com address for the project-specific GitHub repository anywhere in the paper, and prints the main TRIPOD website in the comment sentence as https://www.tripodstatement.org/ (missing hyphen) versus https://www.tripod-statement.org/ for the same website later in the same section. Stress test: the correctly hyphenated address does appear elsewhere in Results, so a reader who searches the paper can recover the main TRIPOD site, and the TRIPOD-LLM site address is given; that mitigation does not supply the missing GitHub address or fix the misprinted address in the comment instruction itself, and no Discussion, footnote or appendix passage supplies either missing route. The core factual flaw therefore stands as printed in the comment sentence, with its extent confined to that sentence.
  - **Anchor (Results: TRIPOD-LLM Statement as a Living Document, `text`, `parsed/paper.md`):**
    > the statement will be collected from the community via multiple avenues to enhance accessibility: a project-
  - **Anchor (Results: TRIPOD-LLM Statement as a Living Document, `text`, `parsed/paper.md`):**
    > specific GitHub repository, the TRIPOD-LLM website, and the main TRIPOD website (https://www.tripodstatement.org/). We encourage input both on usability, such as language that may be ambiguous or
  - **Anchor (Results: TRIPOD-LLM Statement as a Living Document, `text`, `parsed/paper.md`):**
    > TRIPOD-LLM website, the main TRIPOD website (https://www.tripod-statement.org/), the EQUATOR
  - **Anchor (Results: TRIPOD-LLM Statement as a Living Document, `text`, `parsed/paper.md`):**
    > guidelines at https://tripod-llm.vercel.app/.

### [MEDIUM] Quarterly approval and retirement process has no stated decision rule (`tkt_3abc055818d8`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The living-document section says an expert panel will meet every three months, review the intercurrent literature, and discuss public comments; the steering committee will then revise the statement for the panel's final review and approval, after which a component can be modified, merged, split, or retired. It does not state what counts as approval (for example, any quorum, voting threshold, or defined consensus), what evidence or criteria justify retiring or merging a component rather than editing it, or how disagreements are resolved. The five possible actions are named, but the rule for choosing among them is not, so future updates cannot be audited against a stated standard from the paper alone. This gap does not directly change the initial checklist content.

**Evidence Anchors:**
- **Location:** Results: TRIPOD-LLM Statement as a Living Document (`text`, file `parsed/paper.md`)
> An expert panel will convene every three months to discuss updates. Before the meeting, members will
- **Location:** Results: TRIPOD-LLM Statement as a Living Document (`text`, file `parsed/paper.md`)
> review the intercurrent literature to inform any updates. The units for update will be checklist items, research
- **Location:** Results: TRIPOD-LLM Statement as a Living Document (`text`, file `parsed/paper.md`)
> The steering committee will revise the statement based on this discussion, and this will be
- **Location:** Results: TRIPOD-LLM Statement as a Living Document (`text`, file `parsed/paper.md`)
> circulated to the expert panel for final review and approval. Review can result in the following action for
- **Location:** Results: TRIPOD-LLM Statement as a Living Document (`text`, file `parsed/paper.md`)
> ## 5. Retiring the component from the statement

**Math / Logic Trace:**

1) The stated process is: panel meets every three months (1 mention), reviews intercurrent literature, steering committee revises, revised text is circulated for final review and approval (1 mention), and the outcome for each component is one of 5 named actions (no modification, substantive modification, merging, splitting, retiring). 2) For that process to be auditable, the paper would need a decision rule mapping discussion/evidence to an action and an approval definition. 3) Search of the quoted review-process sentences (and, during the audit, the full section) finds 0 mentions of quorum, voting, majority/supermajority, threshold, criteria, or a defined consensus rule, and no stated evidence standard for choosing retiring/merging over editing. 4) The action that can be taken is therefore named but its trigger and approval condition are undefined. Conclusion: C5's quarterly modify/merge/split/retire mechanism is described as a schedule and a menu of outcomes, not as a rule-governed process a reader could verify or reproduce.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The living-document section says an expert panel will meet every three months, review the intercurrent literature, and discuss public comments; the steering committee will then revise the statement for the panel's final review and approval, after which a component can be modified, merged, split, or retired. It does not state what counts as approval (for example, any quorum, voting threshold, or defined consensus), what evidence or criteria justify retiring or merging a component rather than editing it, or how disagreements are resolved. The five possible actions are named, but the rule for choosing among them is not, so future updates cannot be audited against a stated standard from the paper alone. This gap does not directly change the initial checklist content.
  - **Anchor (Results: TRIPOD-LLM Statement as a Living Document, `text`, `parsed/paper.md`):**
    > An expert panel will convene every three months to discuss updates. Before the meeting, members will
  - **Anchor (Results: TRIPOD-LLM Statement as a Living Document, `text`, `parsed/paper.md`):**
    > review the intercurrent literature to inform any updates. The units for update will be checklist items, research
  - **Anchor (Results: TRIPOD-LLM Statement as a Living Document, `text`, `parsed/paper.md`):**
    > The steering committee will revise the statement based on this discussion, and this will be
  - **Anchor (Results: TRIPOD-LLM Statement as a Living Document, `text`, `parsed/paper.md`):**
    > circulated to the expert panel for final review and approval. Review can result in the following action for
  - **Anchor (Results: TRIPOD-LLM Statement as a Living Document, `text`, `parsed/paper.md`):**
    > ## 5. Retiring the component from the statement
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified: the living section states a quarterly schedule (panel convenes every three months, reviews intercurrent literature, steering committee revises, revised text circulated for final review and approval) and names five possible actions including retiring a component, but states no quorum, voting or approval threshold and no evidence criteria for choosing retiring, merging or splitting over modification. Stress test: Methods does loosely define how consensus was reached at the initial 22 and 24 April 2024 meeting (discussion until no panel member had additional comments or disagreements), and the living section lists inputs to discussion (public comments, literature review, subject-matter expertise). That initial-meeting description is not stated as the quarterly final-approval rule, sets no quorum or threshold, and supplies no retire/merge/split criteria or disagreement rule for future updates, so the auditable decision-rule gap for C5 stands even though the initial consensus process was described.
  - **Anchor (Results: TRIPOD-LLM Statement as a Living Document, `text`, `parsed/paper.md`):**
    > An expert panel will convene every three months to discuss updates. Before the meeting, members will
  - **Anchor (Results: TRIPOD-LLM Statement as a Living Document, `text`, `parsed/paper.md`):**
    > review the intercurrent literature to inform any updates. The units for update will be checklist items, research
  - **Anchor (Results: TRIPOD-LLM Statement as a Living Document, `text`, `parsed/paper.md`):**
    > The steering committee will revise the statement based on this discussion, and this will be
  - **Anchor (Results: TRIPOD-LLM Statement as a Living Document, `text`, `parsed/paper.md`):**
    > circulated to the expert panel for final review and approval. Review can result in the following action for
  - **Anchor (Results: TRIPOD-LLM Statement as a Living Document, `text`, `parsed/paper.md`):**
    > ## 5. Retiring the component from the statement
  - **Anchor (Methods: Consensus Meeting, `text`, `parsed/paper.md`):**
    > discussed until no panel had additional comments or disagreements with the final disposition of the item.

### [MEDIUM] Table 3 applicability codes conflict with matched main-checklist items for 2b, 2e and 2i (`tkt_446b1e110362`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The text introducing Table 3 says the abstracts checklist maintains consistency with the main TRIPOD-LLM checklist, but the study-type codes do not always follow the matching main items. Table 3 item 2b repeats the main item 3a wording about healthcare context, use case and rationale, yet 2b is limited to evaluation studies (E and H: LLM evaluation and evaluation in healthcare settings) while main item 3a applies to all study types. Table 3 item 2e on detailing all data used is limited to methods, de novo development and evaluation (M, D, E), leaving out healthcare-settings evaluation (H), while the main data item 5a applies to all. Conversely, Table 3 item 2i asks for evaluation datasets, populations, endpoints and performance measures for all study types, while the matching main evaluation item 7c is limited to evaluation studies (E and H). A journal or author filtering the abstracts checklist by study type would therefore be told to include and exclude the wrong items for these three topics.

**Evidence Anchors:**
- **Location:** Results, paragraph introducing Table 3 (`text`, file `parsed/paper.md`)
> maintaining consistency with TRIPOD-LLM (Table 3).
- **Location:** Table 3, item 2b (Abstract) (`table`, file `parsed/paper.md`)
> | Abstract | 2b | Provide a brief explanation of the healthcare context, use case and
> rationale for developing or evaluating the performance of an LLM. | E
> H | All |
- **Location:** Table 2, item 3a (Background) (`table`, file `parsed/paper.md`)
> | Background | 3a | Explain the healthcare context / use case (e.g., administrative,
> diagnostic, therapeutic, clinical workflow) and rationale for
> developing or evaluating the LLM, including references to existing
> approaches and models. | All | All |
- **Location:** Table 3, item 2e (Methods) (`table`, file `parsed/paper.md`)
> | Methods | 2e | Detail all data used in the study, specify data splits and any selective
> use of data. | M
> D
> E | All |
- **Location:** Table 2, item 5a (Data) (`table`, file `parsed/paper.md`)
> | Data | 5a | Describe the sources of data separately for the training, tuning, and/or
> evaluation datasets and the rationale for using these data (e.g., web
> corpora, clinical research/trial data, EHR data, or unknown). | All | All |
- **Location:** Table 3, item 2i (Methods) (`table`, file `parsed/paper.md`)
> | Methods | 2i | Specify the evaluation datasets/populations used, including the
> endpoint evaluated, and detail whether this information was held out
> during training/tuning where relevant, and what measure(s) were
> used to evaluate LLM performance. | All | All |
- **Location:** Table 2, item 7c (LLM Output) (`table`, file `parsed/paper.md`)
> |  |  |  | 7c | Clearly define the outcome, how the LLM predictions were calculated
> (e.g., formula, code, object, API), the date of inference for closed-
> source LLMs, and evaluation metrics. |  |  | E
> H | All |

**Math / Logic Trace:**

Encode the four study designs as M (LLM methods), D (de novo LLM development), E (LLM evaluation) and H (evaluation in healthcare settings); All expands to {M,D,E,H}. Compare eight Table 3 items with their closest worded Table 2 counterparts: 2a vs 1 (All = All, match), 2b vs 3a ({E,H} vs All, mismatch, symmetric difference {D,M}), 2c vs 4 (All = All, match), 2e vs 5a ({M,D,E} vs All, mismatch, symmetric difference {H}), 2f vs 6a (All = All, match), 2g vs 6b ({M,D} = {M,D}, match), 2i vs 7c (All vs {E,H}, mismatch, symmetric difference {D,M}), 2l vs 14d ({H} = {H}, match). The embedded script performs exactly this set comparison and prints pairs checked: 8, design-code mismatches: 3, with the three differing pairs listed. This contradicts the stated consistency claim for those three items while confirming the other five pairs agree.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The text introducing Table 3 says the abstracts checklist maintains consistency with the main TRIPOD-LLM checklist, but the study-type codes do not always follow the matching main items. Table 3 item 2b repeats the main item 3a wording about healthcare context, use case and rationale, yet 2b is limited to evaluation studies (E and H: LLM evaluation and evaluation in healthcare settings) while main item 3a applies to all study types. Table 3 item 2e on detailing all data used is limited to methods, de novo development and evaluation (M, D, E), leaving out healthcare-settings evaluation (H), while the main data item 5a applies to all. Conversely, Table 3 item 2i asks for evaluation datasets, populations, endpoints and performance measures for all study types, while the matching main evaluation item 7c is limited to evaluation studies (E and H). A journal or author filtering the abstracts checklist by study type would therefore be told to include and exclude the wrong items for these three topics.
  - **Anchor (Results, paragraph introducing Table 3, `text`, `parsed/paper.md`):**
    > maintaining consistency with TRIPOD-LLM (Table 3).
  - **Anchor (Table 3, item 2b (Abstract), `table`, `parsed/paper.md`):**
    > | Abstract | 2b | Provide a brief explanation of the healthcare context, use case and
    > rationale for developing or evaluating the performance of an LLM. | E
    > H | All |
  - **Anchor (Table 2, item 3a (Background), `table`, `parsed/paper.md`):**
    > | Background | 3a | Explain the healthcare context / use case (e.g., administrative,
    > diagnostic, therapeutic, clinical workflow) and rationale for
    > developing or evaluating the LLM, including references to existing
    > approaches and models. | All | All |
  - **Anchor (Table 3, item 2e (Methods), `table`, `parsed/paper.md`):**
    > | Methods | 2e | Detail all data used in the study, specify data splits and any selective
    > use of data. | M
    > D
    > E | All |
  - **Anchor (Table 2, item 5a (Data), `table`, `parsed/paper.md`):**
    > | Data | 5a | Describe the sources of data separately for the training, tuning, and/or
    > evaluation datasets and the rationale for using these data (e.g., web
    > corpora, clinical research/trial data, EHR data, or unknown). | All | All |
  - **Anchor (Table 3, item 2i (Methods), `table`, `parsed/paper.md`):**
    > | Methods | 2i | Specify the evaluation datasets/populations used, including the
    > endpoint evaluated, and detail whether this information was held out
    > during training/tuning where relevant, and what measure(s) were
    > used to evaluate LLM performance. | All | All |
  - **Anchor (Table 2, item 7c (LLM Output), `table`, `parsed/paper.md`):**
    > |  |  |  | 7c | Clearly define the outcome, how the LLM predictions were calculated
    > (e.g., formula, code, object, API), the date of inference for closed-
    > source LLMs, and evaluation metrics. |  |  | E
    > H | All |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 2 footnotes (M=LLM methods, D=de novo development, E=LLM evaluation, H=evaluation in healthcare settings; All={M,D,E,H}), all 12 Table 3 rows, the Discussion, and the Methods overlap caveat. Re-running the set comparison gives pairs checked: 8, design-code mismatches: 3 (2b vs 3a {D,M} differ; 2e vs 5a {H} differs; 2i vs 7c {D,M} differs), while 2a, 2c, 2f, 2g and 2l agree, so the count is not overstated. Alternative mappings do not rescue it: 2i is a Methods item on evaluation datasets/endpoints/measures matching main 7b/7c (both E,H), not Results item 17; 2e on all data/data splits matches the Data items 5a-5e (all All); and 2b is internally contradictory because its text says 'for developing or evaluating' yet codes only the two evaluation designs E,H, excluding the developing designs D and M. No footnote, Discussion passage or Methods text explains a deliberate recoding, and the caveat that designs overlap and studies may span several designs does not help, since H is treated as a separately selectable design (the worked example lists de novo development, LLM evaluation and healthcare-settings evaluation as distinct applicable categories) and D/M are still excluded from 2b. Because the accompanying website is stated to present required questions based on research design(s), a user filtering by design would include/exclude the wrong abstract items for these three topics, contradicting the stated consistency with the main checklist. Major tier agreed.
  - **Anchor (Results, paragraph introducing Table 3, `text`, `parsed/paper.md`):**
    > maintaining consistency with TRIPOD-LLM (Table 3).
  - **Anchor (Table 3, item 2b (Abstract), `table`, `parsed/paper.md`):**
    > | Abstract | 2b | Provide a brief explanation of the healthcare context, use case and
    > rationale for developing or evaluating the performance of an LLM. | E
    > H | All |
  - **Anchor (Table 2, item 3a (Background), `table`, `parsed/paper.md`):**
    > | Background | 3a | Explain the healthcare context / use case (e.g., administrative,
    > diagnostic, therapeutic, clinical workflow) and rationale for
    > developing or evaluating the LLM, including references to existing
    > approaches and models. | All | All |
  - **Anchor (Table 3, item 2e (Methods), `table`, `parsed/paper.md`):**
    > | Methods | 2e | Detail all data used in the study, specify data splits and any selective
    > use of data. | M
    > D
    > E | All |
  - **Anchor (Table 2, item 5a (Data), `table`, `parsed/paper.md`):**
    > | Data | 5a | Describe the sources of data separately for the training, tuning, and/or
    > evaluation datasets and the rationale for using these data (e.g., web
    > corpora, clinical research/trial data, EHR data, or unknown). | All | All |
  - **Anchor (Table 3, item 2i (Methods), `table`, `parsed/paper.md`):**
    > | Methods | 2i | Specify the evaluation datasets/populations used, including the
    > endpoint evaluated, and detail whether this information was held out
    > during training/tuning where relevant, and what measure(s) were
    > used to evaluate LLM performance. | All | All |
  - **Anchor (Table 2, item 7c (LLM Output), `table`, `parsed/paper.md`):**
    > |  |  |  | 7c | Clearly define the outcome, how the LLM predictions were calculated
    > (e.g., formula, code, object, API), the date of inference for closed-
    > source LLMs, and evaluation metrics. |  |  | E
    > H | All |

### [LOW] Reference 18 does not support the TRIPOD+AI for Abstracts claim (`tkt_a88c0d35ecc2`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Results paragraph that introduces Table 3 says the TRIPOD+AI for Abstracts statement is being revised and attaches citation 18 to that sentence. In the paper's own reference list, entry 18 is a paper about GLUE, a language-understanding benchmark, not a reporting checklist for abstracts. A reader who follows the citation therefore cannot verify the claimed predecessor statement. This is a provenance error for Table 3; it does not by itself change any checklist item wording.

**Evidence Anchors:**
- **Location:** Results, paragraph introducing Table 3 (`text`, file `parsed/paper.md`)
> TRIPOD+AI for Abstracts statement18 is revised (TRIPOD-LLM for Abstracts), reflecting new content and
- **Location:** Reference list, entry 18 (`text`, file `parsed/paper.md`)
> 18. Wang, A. et al. GLUE: A Multi-Task Benchmark and Analysis Platform for Natural Language Understanding.

**Math / Logic Trace:**

Step 1: The in-text claim attached to citation 18 is that the TRIPOD+AI for Abstracts statement exists and is being revised (see first anchor). Step 2: Reference-list entry 18 is hard-coded in the verification script; its title is about the GLUE language-understanding benchmark and contains neither TRIPOD nor any abstracts reporting checklist. Step 3: The script tests mentions_tripod_or_abstracts and prints False followed by MISMATCH, confirming the cited entry cannot support the claim it is attached to.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Results paragraph that introduces Table 3 says the TRIPOD+AI for Abstracts statement is being revised and attaches citation 18 to that sentence. In the paper's own reference list, entry 18 is a paper about GLUE, a language-understanding benchmark, not a reporting checklist for abstracts. A reader who follows the citation therefore cannot verify the claimed predecessor statement. This is a provenance error for Table 3; it does not by itself change any checklist item wording.
  - **Anchor (Results, paragraph introducing Table 3, `text`, `parsed/paper.md`):**
    > TRIPOD+AI for Abstracts statement18 is revised (TRIPOD-LLM for Abstracts), reflecting new content and
  - **Anchor (Reference list, entry 18, `text`, `parsed/paper.md`):**
    > 18. Wang, A. et al. GLUE: A Multi-Task Benchmark and Analysis Platform for Natural Language Understanding.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. The Results sentence introducing Table 3 attaches citation 18 to the claim that the TRIPOD+AI for Abstracts statement is being revised, but reference-list entry 18 is Wang et al. on GLUE, a language-understanding benchmark, containing neither TRIPOD nor any abstracts reporting checklist. I searched the full text, Discussion, Methods and footnotes for a defence or correction and found none: the only other use of reference 18 is inside the Introduction range 17-19 on automated text-overlap metrics, where GLUE/BLEU genuinely fit as benchmarks, confirming the numbering is coherent rather than a parsing shift; no TRIPOD+AI-for-Abstracts entry appears elsewhere in the reference list (reference 11 is the main TRIPOD+AI statement). Re-running the reviewer's standalone script prints ref18_mentions_tripod_or_abstracts=False and MISMATCH. This is a minor provenance error for Table 3 and does not itself change checklist wording, so I agree with the minor tier.
  - **Anchor (Results, paragraph introducing Table 3, `text`, `parsed/paper.md`):**
    > TRIPOD+AI for Abstracts statement18 is revised (TRIPOD-LLM for Abstracts), reflecting new content and
  - **Anchor (Reference list, entry 18, `text`, `parsed/paper.md`):**
    > 18. Wang, A. et al. GLUE: A Multi-Task Benchmark and Analysis Platform for Natural Language Understanding.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (4)

### [HIGH] Delphi timetable precedes the ethics exemption and overlaps the consensus meeting (`tkt_fd19e02ff226`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Methods dates cannot all describe the sequence as written. Round 1 ran from 01 March to 23 April 2024, but the MIT ethics exemption is dated 26 March 2024, 25 days after the survey opened. The first consensus meeting was on 22 April 2024, one day before Round 1 closed, even though the meeting is described as examining the responses to each question. Registration with EQUATOR on 02 May 2024 also came eight days after the second consensus meeting. Either some dates are wrong or parts of the process happened before oversight was in place and before all responses were in, so the reported sequence cannot be verified.

**Evidence Anchors:**
- **Location:** Methods — Round 1 participants (`text`, file `parsed/paper.md`)
> The first round was conducted between 01 March 2024 and 23 April 2024, where the participation link was
- **Location:** Methods — Ethics (`text`, file `parsed/paper.md`)
> This study received an exemption from the MIT COUHES IRB review board on March 26, 2024 (Exempt
- **Location:** Methods — Consensus Meeting (`text`, file `parsed/paper.md`)
> An online consensus meeting was held on the 22nd and 24th of April, chaired by DSB and JG via Zoom.
- **Location:** Methods — guideline development and registration (`text`, file `parsed/paper.md`)
> on May 2, 2024, with the EQUATOR Network as a reporting guideline under development (www.equator-

**Math / Logic Trace:**

01 March 2024 (Round 1 start) precedes 26 March 2024 (ethics exemption) by 25 days. 22 April 2024 (first consensus meeting) precedes 23 April 2024 (Round 1 end) by 1 day, so that meeting could not have examined the complete Round 1 responses. 24 April to 02 May 2024 is 8 days, placing registration after both consensus meetings.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Methods dates cannot all describe the sequence as written. Round 1 ran from 01 March to 23 April 2024, but the MIT ethics exemption is dated 26 March 2024, 25 days after the survey opened. The first consensus meeting was on 22 April 2024, one day before Round 1 closed, even though the meeting is described as examining the responses to each question. Registration with EQUATOR on 02 May 2024 also came eight days after the second consensus meeting. Either some dates are wrong or parts of the process happened before oversight was in place and before all responses were in, so the reported sequence cannot be verified.
  - **Anchor (Methods — Round 1 participants, `text`, `parsed/paper.md`):**
    > The first round was conducted between 01 March 2024 and 23 April 2024, where the participation link was
  - **Anchor (Methods — Ethics, `text`, `parsed/paper.md`):**
    > This study received an exemption from the MIT COUHES IRB review board on March 26, 2024 (Exempt
  - **Anchor (Methods — Consensus Meeting, `text`, `parsed/paper.md`):**
    > An online consensus meeting was held on the 22nd and 24th of April, chaired by DSB and JG via Zoom.
  - **Anchor (Methods — guideline development and registration, `text`, `parsed/paper.md`):**
    > on May 2, 2024, with the EQUATOR Network as a reporting guideline under development (www.equator-

### [HIGH] No per-item ratings or auditable rule for retaining the 64 candidate items (`tkt_04b26607296e`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Participants rated each of 64 candidate items as omit, possibly include, desirable, or essential, and items below 50 percent Essential were highlighted for discussion. The paper reports no count or percentage of Essential ratings for any item, no number of items below the threshold, no denominator per item, and no accounting of how many items were dropped, merged, reworded, or added after free-text comments. Consensus is described only as discussion until nobody had further comments, with no attendance count, vote, or fixed percentage threshold. Readers therefore cannot reproduce which items were flagged or why the final items were kept.

**Evidence Anchors:**
- **Location:** Methods — Candidate item list generation (`text`, file `parsed/paper.md`)
> ultimately standardizing it to 64 unique items across the following sections: title, abstract, introduction,
- **Location:** Methods — Delphi process (`text`, file `parsed/paper.md`)
> Participants were asked to rate each item as ‘can be omitted,’ ‘possibly include,’ ‘desirable for inclusion,’
- **Location:** Methods — Consensus Meeting (`text`, file `parsed/paper.md`)
> ‘Essential to Include’ were highlighted and deliberated for the importance of inclusion. Agreement by
- **Location:** Methods — Consensus Meeting (`text`, file `parsed/paper.md`)
> consensus without needing a third party was reached in all cases. To arrive at a consensus, the item was
- **Location:** Methods — Consensus Meeting (`text`, file `parsed/paper.md`)
> discussed until no panel had additional comments or disagreements with the final disposition of the item.
- **Location:** Methods — Delphi process (`text`, file `parsed/paper.md`)
> invited to comment on any item and suggest new items. DSB and JG collated and analyzed the free text

**Math / Logic Trace:**

With 26 completers, strictly below 50 percent Essential means at most 12 of 26 (46.2 percent); 13 of 26 is exactly 50.0 percent and is not flagged. The paper gives zero per-item Essential rows for the 64 candidates, so the flagged set, any excluded or merged items, and the effect of suggested new items cannot be checked from the reported numbers.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Participants rated each of 64 candidate items as omit, possibly include, desirable, or essential, and items below 50 percent Essential were highlighted for discussion. The paper reports no count or percentage of Essential ratings for any item, no number of items below the threshold, no denominator per item, and no accounting of how many items were dropped, merged, reworded, or added after free-text comments. Consensus is described only as discussion until nobody had further comments, with no attendance count, vote, or fixed percentage threshold. Readers therefore cannot reproduce which items were flagged or why the final items were kept.
  - **Anchor (Methods — Candidate item list generation, `text`, `parsed/paper.md`):**
    > ultimately standardizing it to 64 unique items across the following sections: title, abstract, introduction,
  - **Anchor (Methods — Delphi process, `text`, `parsed/paper.md`):**
    > Participants were asked to rate each item as ‘can be omitted,’ ‘possibly include,’ ‘desirable for inclusion,’
  - **Anchor (Methods — Consensus Meeting, `text`, `parsed/paper.md`):**
    > ‘Essential to Include’ were highlighted and deliberated for the importance of inclusion. Agreement by
  - **Anchor (Methods — Consensus Meeting, `text`, `parsed/paper.md`):**
    > consensus without needing a third party was reached in all cases. To arrive at a consensus, the item was
  - **Anchor (Methods — Consensus Meeting, `text`, `parsed/paper.md`):**
    > discussed until no panel had additional comments or disagreements with the final disposition of the item.
  - **Anchor (Methods — Delphi process, `text`, `parsed/paper.md`):**
    > invited to comment on any item and suggest new items. DSB and JG collated and analyzed the free text

### [MEDIUM] The same two authors drafted the items, analysed the feedback, and chaired the consensus meetings (`tkt_010d096fdd2f`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** DSB and JG drafted the initial candidate list, collated and analysed all free-text responses and used the themes to rephrase, merge, or suggest new items, and then chaired both consensus meetings. Steering group members were also invited into the Delphi survey, the steering committee approved the final groupings, and consensus was reached without an independent third party. No independent facilitator or anonymous vote at the meeting is described. This concentration means the people who proposed the items also interpreted the feedback, ran the discussion, and approved the result, with no independent check described in the paper.

**Evidence Anchors:**
- **Location:** Methods — Candidate item list generation (`text`, file `parsed/paper.md`)
> reporting guidelines for LLMs were used to inform the initial candidate item list drafted by DSB and
- **Location:** Methods — Delphi process (`text`, file `parsed/paper.md`)
> invited to comment on any item and suggest new items. DSB and JG collated and analyzed the free text
- **Location:** Methods — Delphi process (`text`, file `parsed/paper.md`)
> responses then used the themes generated to inform item rephrasing, merging, or suggesting new items. All
- **Location:** Methods — Delphi process (`text`, file `parsed/paper.md`)
> steering group members were invited to participate in the Delphi surveys.
- **Location:** Methods — Consensus Meeting (`text`, file `parsed/paper.md`)
> An online consensus meeting was held on the 22nd and 24th of April, chaired by DSB and JG via Zoom.
- **Location:** Methods — Consensus Meeting (`text`, file `parsed/paper.md`)
> approach was agreed upon during the meeting, and the steering committee approved the final groupings.
- **Location:** Methods — Consensus Meeting (`text`, file `parsed/paper.md`)
> consensus without needing a third party was reached in all cases. To arrive at a consensus, the item was

**Math / Logic Trace:**

Counting only roles stated in Methods, DSB and JG each hold 3 distinct process roles: draft the initial list, collate and analyse free-text feedback to rephrase/merge/suggest items, and chair the consensus meetings. Steering-group membership and approval of final groupings add a further decision role for the same leadership group, and the text states agreement was reached without a third party.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** DSB and JG drafted the initial candidate list, collated and analysed all free-text responses and used the themes to rephrase, merge, or suggest new items, and then chaired both consensus meetings. Steering group members were also invited into the Delphi survey, the steering committee approved the final groupings, and consensus was reached without an independent third party. No independent facilitator or anonymous vote at the meeting is described. This concentration means the people who proposed the items also interpreted the feedback, ran the discussion, and approved the result, with no independent check described in the paper.
  - **Anchor (Methods — Candidate item list generation, `text`, `parsed/paper.md`):**
    > reporting guidelines for LLMs were used to inform the initial candidate item list drafted by DSB and
  - **Anchor (Methods — Delphi process, `text`, `parsed/paper.md`):**
    > invited to comment on any item and suggest new items. DSB and JG collated and analyzed the free text
  - **Anchor (Methods — Delphi process, `text`, `parsed/paper.md`):**
    > responses then used the themes generated to inform item rephrasing, merging, or suggesting new items. All
  - **Anchor (Methods — Delphi process, `text`, `parsed/paper.md`):**
    > steering group members were invited to participate in the Delphi surveys.
  - **Anchor (Methods — Consensus Meeting, `text`, `parsed/paper.md`):**
    > An online consensus meeting was held on the 22nd and 24th of April, chaired by DSB and JG via Zoom.
  - **Anchor (Methods — Consensus Meeting, `text`, `parsed/paper.md`):**
    > approach was agreed upon during the meeting, and the steering committee approved the final groupings.
  - **Anchor (Methods — Consensus Meeting, `text`, `parsed/paper.md`):**
    > consensus without needing a third party was reached in all cases. To arrive at a consensus, the item was

### [MEDIUM] Low and skewed Round 1 response does not support the claimed participant diversity (`tkt_0ab60b353d1f`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Only 26 of 56 invited people completed Round 1 (46.4 percent), with no minimum sample size set in advance and no comparison of responders with the 30 non-responders. Recruitment through the steering committee and participant recommendations adds self-selection. The respondents were concentrated in North America (14 of 26, and 60.9 percent of those who gave a region) and in AI-related fields (20 of 26), while 3 gave no country. The paper does not break the 9-country claim down by country or report counts for several target stakeholder groups such as patient advocates, funders, policymakers, and journal editors, so the claimed geographical and disciplinary diversity cannot be assessed from the reported breakdown. The regional counts do sum to 26 and the reported 77 percent for 20 of 26 is correctly rounded; the problem is representativeness and reporting, not that arithmetic.

**Evidence Anchors:**
- **Location:** Methods — Round 1 participants (`text`, file `parsed/paper.md`)
> sent to 56 people. Of the 56 invited, 26 completed the survey. Survey participants came from 9 countries,
- **Location:** Methods — Round 1 participants (`text`, file `parsed/paper.md`)
> of which 14 were from North America, five from Europe, two from Asia, one from South America, and one
- **Location:** Methods — Round 1 participants (`text`, file `parsed/paper.md`)
> from Australasia. Three participants did not provide this information. Participants reported their primary
- **Location:** Methods — Round 1 participants (`text`, file `parsed/paper.md`)
> fields of work and could select more than one field. 20/26 (77 %) had a primary field in AI, Machine
- **Location:** Methods — Round 1 participants (`text`, file `parsed/paper.md`)
> Learning, Clinical Informatics, or NLP, and 14/26 selected healthcare.
- **Location:** Methods — Panelist recruitment (`text`, file `parsed/paper.md`)
> through personal recommendations, including experts recommended by other Delphi participants. The
- **Location:** Methods — Panelist recruitment (`text`, file `parsed/paper.md`)
> steering group identified participants representing geographical and disciplinary diversity, including key
- **Location:** Methods — Panelist recruitment (`text`, file `parsed/paper.md`)
> regulators, and patient advocate groups. No minimum sample size was placed on the number of participants.

**Math / Logic Trace:**

26/56 = 46.4 percent responded and 30 did not. Regional counts 14+5+2+1+1 = 23 known plus 3 missing = 26, so the total checks out. North America is 14/26 = 53.8 percent of all completers and 14/23 = 60.9 percent of those with a region; missing country is 3/26 = 11.5 percent. AI, machine learning, clinical informatics, or NLP is 20/26 = 76.9 percent, correctly rounded to the reported 77 percent, and healthcare selection is 14/26 = 53.8 percent.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Only 26 of 56 invited people completed Round 1 (46.4 percent), with no minimum sample size set in advance and no comparison of responders with the 30 non-responders. Recruitment through the steering committee and participant recommendations adds self-selection. The respondents were concentrated in North America (14 of 26, and 60.9 percent of those who gave a region) and in AI-related fields (20 of 26), while 3 gave no country. The paper does not break the 9-country claim down by country or report counts for several target stakeholder groups such as patient advocates, funders, policymakers, and journal editors, so the claimed geographical and disciplinary diversity cannot be assessed from the reported breakdown. The regional counts do sum to 26 and the reported 77 percent for 20 of 26 is correctly rounded; the problem is representativeness and reporting, not that arithmetic.
  - **Anchor (Methods — Round 1 participants, `text`, `parsed/paper.md`):**
    > sent to 56 people. Of the 56 invited, 26 completed the survey. Survey participants came from 9 countries,
  - **Anchor (Methods — Round 1 participants, `text`, `parsed/paper.md`):**
    > of which 14 were from North America, five from Europe, two from Asia, one from South America, and one
  - **Anchor (Methods — Round 1 participants, `text`, `parsed/paper.md`):**
    > from Australasia. Three participants did not provide this information. Participants reported their primary
  - **Anchor (Methods — Round 1 participants, `text`, `parsed/paper.md`):**
    > fields of work and could select more than one field. 20/26 (77 %) had a primary field in AI, Machine
  - **Anchor (Methods — Round 1 participants, `text`, `parsed/paper.md`):**
    > Learning, Clinical Informatics, or NLP, and 14/26 selected healthcare.
  - **Anchor (Methods — Panelist recruitment, `text`, `parsed/paper.md`):**
    > through personal recommendations, including experts recommended by other Delphi participants. The
  - **Anchor (Methods — Panelist recruitment, `text`, `parsed/paper.md`):**
    > steering group identified participants representing geographical and disciplinary diversity, including key
  - **Anchor (Methods — Panelist recruitment, `text`, `parsed/paper.md`):**
    > regulators, and patient advocate groups. No minimum sample size was placed on the number of participants.


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
