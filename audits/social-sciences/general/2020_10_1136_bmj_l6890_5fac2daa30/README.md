# Audit Report: Synthesis without meta-analysis (SWiM) in systematic reviews: reporting guideline

## Executive Summary

- **Paper ID:** `10_1136_bmj_l6890_5fac2daa30`
- **Status:** `completed`
- **Authors:** Mhairi Campbell, Joanne E. McKenzie, Amanda J. Sowden, Srinivasa Vittal Katikireddi, Sue Brennan, Simon Ellis, Jamie Hartmann‐Boyce, Rebecca E. Ryan, Sasha Shepperd, James Thomas, Vivian Andrea Welch, Hilary Thomson
- **Year:** 2020
- **Venue:** BMJ
- **Discipline:** Social Sciences
- **DOI:** `10.1136/bmj.l6890`
- **PMCID:** `PMC7190266`
- **Paper Type:** `methodological`
- **Identification Strategy:** No causal identification strategy; consensus-based reporting guideline development using a three-round Delphi exercise, expert consensus meeting, piloting with eight systematic reviewers, and revision after expert comment
- **Generated At:** 2026-12-17 22:44:52 UTC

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

- **`C1`** [Abstract (sec:abstract)] (Tables: tbl1): The SWiM guideline was developed to guide clear reporting in systematic reviews of interventions where alternative synthesis methods to meta-analysis of effect estimates are used, and the article presents nine reporting items with explanations and examples.
  > presents the nine SWiM reporting items with accompanying explanations and examples.
- **`C2`** [Development of SWiM reporting guideline (sec:development_of_swim_reporting_guideline)]: SWiM was developed through a three-round Delphi exercise inviting 91 systematic review methodologists or relevant review authors, with response rates of 48% (44/91) in round one, 54% (37/68) in round two, and 82% (32/39) in round three, followed by an expert consensus meeting and piloting by eight systematic reviewers not involved in the Delphi.
  > with a response rate of 48% (n=44/91) in round one, 54% (n=37/68) in round two, and 82% (n=32/39) in round three.
- **`C3`** [Synthesis without meta-analysis reporting items (sec:results) and Table 1 (tbl1)] (Tables: tbl1): The final SWiM guideline contains nine items (1 to 9, with sub-items 1a/1b and two parts under item 7) covering grouping studies, standardised metric and transformations, synthesis methods, prioritisation criteria, heterogeneity investigation, certainty of evidence, data presentation, reporting results, and limitations of the synthesis.
  > We identified nine items to guide the reporting of synthesis without meta-analysis.
- **`C4`** [Item 3 Explanation (sec:explanation_2) and Table 2 (tbl2)] (Tables: tbl2): Table 2 maps research questions to synthesis methods and minimum data required: meta-analysis answers common/average effect questions and requires effect estimates and variance; summarising effect estimates requires effect estimates; combining P values requires direction of effect and precise P values; vote counting based on direction of effect requires direction of effect.
  > See table 2 for a summary of possible synthesis methods
- **`C5`** [Discussion (sec:discussion)] (Tables: tbl1): SWiM is a reporting guideline to be used alongside other guidelines such as PRISMA, and should not be used to guide the conduct of the synthesis or to assess quality as if it were a conduct/quality checklist.
  > SWiM should not be used to guide the conduct of the synthesis.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_de1116744e94` | `sample_drift` | `HIGH` | sec:development_of_swim_reporting_guideline | max_N=91 | min_analysis_N=32 (-59, -64.8%) | Unexplained sample size drop from 91 (sec:development_of_swim_reporting_guideline) to 32 (sec:development_of_swim_reporting_guideline): drop of 59 observations (64.8%) with no nearby exclusion/attrition explanation. (`91 people (sec:development_of_swim_reporting_guideline) -> n=32 (sec:development_of_swim_reporting_guideline)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
