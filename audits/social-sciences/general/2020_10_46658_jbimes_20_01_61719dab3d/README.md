# Audit Report: JBI Manual for Evidence Synthesis

## Executive Summary

- **Paper ID:** `10_46658_jbimes_20_01_61719dab3d`
- **Status:** `completed`
- **Authors:** Peters, M., Godfrey, C., McInerney, P., Munn, Z., Trico, A., Khalil, H.
- **Year:** 2020
- **Venue:** JBI eBooks
- **Discipline:** Social Sciences
- **DOI:** `10.46658/jbimes-20-01`
- **Paper Type:** `methodological`
- **Identification Strategy:** Not applicable - methodological guidance for scoping reviews; no causal identification strategy or empirical estimation
- **Generated At:** 2026-12-17 23:38:19 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 2 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 2 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 1.1 Why a scoping review?]: Scoping reviews are used to map the key concepts underpinning a research area and clarify working definitions and conceptual boundaries, unlike systematic reviews that answer relatively precise effectiveness questions about a specific intervention and outcomes.
  > Unlike other reviews that address relatively precise questions, such as a systematic review of the effectiveness of a particular intervention based on a precise set of outcomes, scoping reviews can be used to map the key concepts underpinning a research area as well as to clarify working definitions, and/or the conceptual boundaries of a topic (Arksey and O’Malley, 2005).
- **`C2`** [Section 1.2 JBI scoping reviews]: Unlike systematic reviews, scoping reviews provide an overview of existing evidence regardless of quality to map what evidence has been produced, and a formal assessment of methodological quality of included studies is generally not performed.
  > Another important distinction between scoping reviews and systematic reviews is that, unlike systematic reviews, scoping reviews provide an overview of the existing evidence, regardless of quality. This is because scoping reviews aim to provide a map of what evidence has been produced as opposed to seeking only the best available evidence to answer more specific questions related to policy and practice. Hence, unless otherwise specified, a formal assessment of methodological quality of the included studies of a scoping review is generally not performed or congruent with the purpose of scoping reviews.
- **`C3`** [Section 2 Development of a JBI scoping review protocol] (Tables: table_1): An a-priori protocol must be developed before undertaking a JBI scoping review, pre-defining its objectives and methods to provide transparency and limit reporting bias.
  > As with all systematic reviews using JBI methodologies, an a-priori protocol must be developed before undertaking the scoping review. A scoping review protocol is important as it pre-defines the objectives and methods of the scoping review.
- **`C4`** [Section 2.2 Developing the title, objective, and question; Section 2.4 Inclusion criteria] (Tables: table_1, table_2): Scoping review titles, objectives, questions and inclusion criteria should be constructed around and be congruent with the PCC mnemonic: Population, Concept, and Context.
  > It is suggested that the “PCC” mnemonic be used as a guide to construct a clear and meaningful title for a scoping review. The PCC mnemonic stands for the Population, Concept, and Context.
- **`C5`** [Section 2.5 Search strategy] (Tables: table_1): The search for a JBI scoping review should be as comprehensive as possible for published and unpublished sources using a three-step search strategy, beginning with an initial limited search of at least two appropriate databases, followed by analysis of text words and index terms and a second search, then searching reference lists of identified studies.
  > The search strategy for a scoping review should ideally aim to be as comprehensive as possible within the constraints of time and resources in order to identify both published and unpublished (grey literature) primary studies as well as reviews. Any limitations in terms of the breadth and comprehensiveness of the search strategy should be detailed and justified. As recommended in all JBI types of reviews, a three-step search strategy is to be utilized. Each step must be clearly stated in this section of the protocol. The first step is an initial limited search of at least two appropriate online databases relevant to the topic.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [HIGH] Contradictory instructions on grading practice recommendations (`tkt_719170c9e591`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.7.1 states that because no rating of evidence quality is provided in a scoping review, recommendations for practice cannot be graded. Section 3.7.4 states that no assessment of methodological quality takes place, yet says that if implications for practice are included the JBI Grades of Recommendation must be used. A reader following the chapter therefore receives opposite unconditional instructions: grading practice recommendations is impossible, and grading is mandatory whenever practice implications are offered. Neither passage mentions the Section 1.2 qualification that a formal quality assessment is generally not performed unless otherwise specified, which is the only stated route that could reconcile the two instructions. Authors cannot tell whether to omit grades, supply grades without an appraisal to base them on, or first add an appraisal that the rest of the chapter says is not performed.

**Evidence Anchors:**
- **Location:** Section 3.7.1 Discussion (`text`, file `parsed/paper.md`)
> recommendations for practice cannot be graded.
- **Location:** Section 3.7.1 Discussion (`text`, file `parsed/paper.md`)
> In a scoping review no rating of the quality of evidence is provided
- **Location:** Section 3.7.4 Implications for practice (`text`, file `parsed/paper.md`)
> no assessment of methodological quality takes place
- **Location:** Section 3.7.4 Implications for practice (`text`, file `parsed/paper.md`)
> Grades of Recommendation must be used (The Joanna Briggs Institute, 2014).
- **Location:** Section 1.2 JBI scoping reviews (`text`, file `parsed/paper.md`)
> assessment of methodological quality of the included studies of a scoping review is generally

**Math / Logic Trace:**

Premise A (Section 3.7.1): no quality rating is provided, therefore recommendations for practice cannot be graded. Premise B (Section 3.7.4): no methodological quality assessment takes place, but if practice implications are included the Grades of Recommendation must be used. B presupposes a gradeable practice recommendation while A denies gradeability under the chapter's own no-appraisal rule. The Section 1.2 exception (assessment generally not performed unless otherwise specified) is not invoked in either passage, so no stated condition distinguishes when A applies from when B applies. An author complying with B therefore violates A, and an author complying with A therefore violates B.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.7.1 states that because no rating of evidence quality is provided in a scoping review, recommendations for practice cannot be graded. Section 3.7.4 states that no assessment of methodological quality takes place, yet says that if implications for practice are included the JBI Grades of Recommendation must be used. A reader following the chapter therefore receives opposite unconditional instructions: grading practice recommendations is impossible, and grading is mandatory whenever practice implications are offered. Neither passage mentions the Section 1.2 qualification that a formal quality assessment is generally not performed unless otherwise specified, which is the only stated route that could reconcile the two instructions. Authors cannot tell whether to omit grades, supply grades without an appraisal to base them on, or first add an appraisal that the rest of the chapter says is not performed.
  - **Anchor (Section 3.7.1 Discussion, `text`, `parsed/paper.md`):**
    > recommendations for practice cannot be graded.
  - **Anchor (Section 3.7.1 Discussion, `text`, `parsed/paper.md`):**
    > In a scoping review no rating of the quality of evidence is provided
  - **Anchor (Section 3.7.4 Implications for practice, `text`, `parsed/paper.md`):**
    > no assessment of methodological quality takes place
  - **Anchor (Section 3.7.4 Implications for practice, `text`, `parsed/paper.md`):**
    > Grades of Recommendation must be used (The Joanna Briggs Institute, 2014).
  - **Anchor (Section 1.2 JBI scoping reviews, `text`, `parsed/paper.md`):**
    > assessment of methodological quality of the included studies of a scoping review is generally
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the full text. Section 3.7.1 states categorically that no quality rating is provided and therefore practice recommendations cannot be graded, while Section 3.7.4 in the same paragraph states that no methodological quality assessment takes place yet mandates JBI Grades of Recommendation if practice implications are included. I checked the possible defenses elsewhere in the chapter: Section 1.2 says formal assessment is generally not performed unless otherwise specified, and the executive-summary implications passage repeats that no appraisal takes place and the section may be left out. Neither passage is invoked in Sections 3.7.1 or 3.7.4, and Section 3.7.4 does not say to add an appraisal before grading. The contradiction for an author who includes practice implications therefore remains.
  - **Anchor (Section 3.7.1 Discussion, `text`, `parsed/paper.md`):**
    > recommendations for practice cannot be graded.
  - **Anchor (Section 3.7.1 Discussion, `text`, `parsed/paper.md`):**
    > In a scoping review no rating of the quality of evidence is provided
  - **Anchor (Section 3.7.4 Implications for practice, `text`, `parsed/paper.md`):**
    > no assessment of methodological quality takes place
  - **Anchor (Section 3.7.4 Implications for practice, `text`, `parsed/paper.md`):**
    > Grades of Recommendation must be used (The Joanna Briggs Institute, 2014).
  - **Anchor (Section 1.2 JBI scoping reviews, `text`, `parsed/paper.md`):**
    > assessment of methodological quality of the included studies of a scoping review is generally

### [HIGH] Conflicting minimum numbers of appended search strategies for the final review (`tkt_8934d3721002`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.4.4, for the final scoping review report, requires the detailed search strategy for a minimum of three major databases to be appended, ideally for every database searched, and calls clear search documentation vital to scientific validity. Appendix I, listed under the two required appendices for a JBI scoping review, requires only that a detailed search strategy for at least one major database must be appended. A final review that appends just one full strategy satisfies Appendix I but falls two databases short of Section 3.4.4. The chapter also gives the at-least-one rule for the earlier protocol stage in Section 2.5, but it does not explain that the final-report Appendix I rule is meant to be read subject to the stricter three-database rule, leaving two different minima for the same final report.

**Evidence Anchors:**
- **Location:** Section 3.4.4 Search strategy (`text`, file `parsed/paper.md`)
> minimum of three major bibliographic citation databases
- **Location:** Appendix I Search strategy, Section 4 Review Appendices (`appendix`, file `parsed/paper.md`)
> A detailed search strategy for at least one of the major databases searched must be appended.
- **Location:** Section 2.5 Search strategy (`text`, file `parsed/paper.md`)
> strategy for at least one database should be included as an appendix to the protocol.
- **Location:** Section 3.4.4 Search strategy (`text`, file `parsed/paper.md`)
> Clear documentation of the search strategy is a vital component of the scientific validity of any

**Math / Logic Trace:**

Let the Section 3.4.4 minimum be 3 databases and the Appendix I minimum be 1 database. Shortfall = 3 - 1 = 2 databases. Any final report appending exactly 1 full strategy passes Appendix I (1 >= 1) and fails Section 3.4.4 (1 < 3). No priority or superseding rule is stated. The Section 2.5 at-least-one rule applies to the protocol appendix, a different stage from the final review governed by Section 3.4.4 and Appendix I, so it does not resolve which final-report minimum applies.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.4.4, for the final scoping review report, requires the detailed search strategy for a minimum of three major databases to be appended, ideally for every database searched, and calls clear search documentation vital to scientific validity. Appendix I, listed under the two required appendices for a JBI scoping review, requires only that a detailed search strategy for at least one major database must be appended. A final review that appends just one full strategy satisfies Appendix I but falls two databases short of Section 3.4.4. The chapter also gives the at-least-one rule for the earlier protocol stage in Section 2.5, but it does not explain that the final-report Appendix I rule is meant to be read subject to the stricter three-database rule, leaving two different minima for the same final report.
  - **Anchor (Section 3.4.4 Search strategy, `text`, `parsed/paper.md`):**
    > minimum of three major bibliographic citation databases
  - **Anchor (Appendix I Search strategy, Section 4 Review Appendices, `appendix`, `parsed/paper.md`):**
    > A detailed search strategy for at least one of the major databases searched must be appended.
  - **Anchor (Section 2.5 Search strategy, `text`, `parsed/paper.md`):**
    > strategy for at least one database should be included as an appendix to the protocol.
  - **Anchor (Section 3.4.4 Search strategy, `text`, `parsed/paper.md`):**
    > Clear documentation of the search strategy is a vital component of the scientific validity of any
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the full text. Section 3.4.4 for the final report requires appending the detailed search strategy for a minimum of three major bibliographic citation databases, while Appendix I in Section 4 Review Appendices, presented as one of the two required appendices for a JBI scoping review, requires only at least one major database. A final report appending one strategy satisfies Appendix I but falls two short of Section 3.4.4. I checked for a reconciling rule: Section 2.5 gives the at-least-one rule for the protocol appendix, a different stage, and no passage states that Appendix I is subject to or superseded by the stricter Section 3.4.4 minimum. Choosing to append three would satisfy both wordings, but that does not remove the conflicting stated minima for the same final report.
  - **Anchor (Section 3.4.4 Search strategy, `text`, `parsed/paper.md`):**
    > minimum of three major bibliographic citation databases
  - **Anchor (Appendix I Search strategy, Section 4 Review Appendices, `appendix`, `parsed/paper.md`):**
    > A detailed search strategy for at least one of the major databases searched must be appended.
  - **Anchor (Section 2.5 Search strategy, `text`, `parsed/paper.md`):**
    > strategy for at least one database should be included as an appendix to the protocol.
  - **Anchor (Section 3.4.4 Search strategy, `text`, `parsed/paper.md`):**
    > Clear documentation of the search strategy is a vital component of the scientific validity of any


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
