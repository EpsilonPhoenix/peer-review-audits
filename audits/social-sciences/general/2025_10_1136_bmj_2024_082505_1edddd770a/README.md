# Audit Report: PROBAST+AI: an updated quality, risk of bias, and applicability assessment tool for prediction models using regression or artificial intelligence methods

## Executive Summary

- **Paper ID:** `10_1136_bmj_2024_082505_1edddd770a`
- **Status:** `completed`
- **Authors:** Karel G.M. Moons, Johanna AAG Damen, Tabea Kaul, Lotty Hooft, Constanza L. Andaur Navarro, Paula Dhiman, Andrew L. Beam, Ben VAN CALSTER, Leo Anthony Celi, Spiros Denaxas, Alastair Keith Denniston, Marzyeh Ghassemi, Georg Heinze, André Pascal Kengne, Lena Maier‐Hein, Xiaoxuan Liu, Patrícia Logullo, Melissa D. McCradden, Nan Liu, Lauren Oakden‐Rayner, Karandeep Singh, Daniel Shu Wei Ting, Laure Wynants, Bada Yang, Johannes B. Reitsma, Richard D Riley, Gary S. Collins, Maarten van Smeden
- **Year:** 2025
- **Venue:** BMJ
- **Discipline:** Social Sciences
- **DOI:** `10.1136/bmj-2024-082505`
- **PMCID:** `PMC11931409`
- **Paper Type:** `methodological`
- **Identification Strategy:** Modified Delphi consensus process (three online survey rounds with feedback of aggregated results, at least 80% agreement threshold for inclusion, followed by a hybrid consensus meeting); no causal identification strategy
- **Generated At:** 2026-12-16 05:36:26 UTC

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

- **`C1`** [Abstract; PROBAST+AI section (sec:sec32), Table 2] (Tables: Table 2): PROBAST+AI has two parts covering four domains (participants and data sources, predictors, outcome, and analysis): 16 signalling questions for assessing quality and applicability of model development and 18 signalling questions for assessing risk of bias and applicability of model evaluation, for 34 signalling questions in total plus six applicability items.
  > In summary (table 2 and supplementary tables 3 and 4), PROBAST+AI includes four domains, 34 signalling questions (16 for model development, 18 for model evaluation), and six applicability items (three each for model development and for model evaluation).
- **`C2`** [Development of PROBAST+AI - Delphi process (sec:sec27)]: Candidate items derived from PROBAST-2019 (initially 26 signalling questions) were retained for PROBAST+AI only when at least 80% of Delphi panellists responded strongly agree or agree; items below the threshold could be reformulated and re-tested in the next round.
  > For an item to be included, a level of agreement (response to strongly agree or agree) of ≥80% had to be achieved.
- **`C3`** [Round 1 (sec:sec28), Round 2 (sec:sec29), Round 3 (sec:sec30), Consensus meeting (sec:sec31)]: Delphi participation was large but incomplete across rounds and the final decision meeting was a separate smaller body: Round 1 had 95 completions from 201 invited, Round 2 had 144 responses (including 12 partial) from 294 invited, Round 3 had 131 responses from 299 invited, and the consensus meeting had 26 attendees from 29 invited.
  > Of 299 people who received an invitation to participate in the third round, 131 responded to the survey (see supplementary information, figure 1 and table 1).
- **`C4`** [Development of PROBAST+AI (sec:sec24)]: Prior systematic reviews cited by the authors found that most studies of AI-based prediction models were poorly reported and poorly conducted, with both model development and model evaluation commonly rated at high risk of bias, motivating the update from PROBAST-2019.
  > These reviews consistently showed that most studies on AI based prediction models were poorly reported and poorly conducted, with both the development and the evaluation of such models rated at high risk of bias.
- **`C5`** [Abstract; Potential users and utility of PROBAST+AI (sec:sec34); Discussion (sec:sec41)] (Tables: Table 1): PROBAST+AI is intended to replace PROBAST-2019 and to be usable by all key stakeholders for any type of healthcare prediction model, irrespective of whether regression modelling or AI techniques were used.
  > PROBAST+AI may replace the original PROBAST tool and allows all key stakeholders (eg, model developers, AI companies, researchers, editors, reviewers, healthcare professionals, guideline developers, and policy organisations) to examine the quality, risk of bias, and applicability of any type of prediction model in the healthcare sector, irrespective of whether regression modelling or AI techniques are used.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_5d95d3eaeb3e` | `sample_drift` | `HIGH` | sec:sec31 | max_N=299 | min_analysis_N=29 (-270, -90.3%) | Unexplained sample size drop from 299 (sec:sec30) to 29 (sec:sec31): drop of 270 observations (90.3%) with no nearby exclusion/attrition explanation. (`299 people (sec:sec30) -> 29 participants (sec:sec31)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
