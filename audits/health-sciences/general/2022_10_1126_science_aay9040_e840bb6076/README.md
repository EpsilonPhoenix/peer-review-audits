# Audit Report: Early detection of cancer

## Executive Summary

- **Paper ID:** `10_1126_science_aay9040_e840bb6076`
- **Status:** `completed`
- **Authors:** David L. Crosby, Sangeeta N. Bhatia, Kevin Michael Brindle, Lisa M. Coussens, Caroline Dive, Mark Emberton, Sadik C. Esener, Rebecca Claire Fitzgerald, Sanjiv Sam Gambhir, Peter Kühn, Timothy Richard Rebbeck, Shankar Balasubramanian
- **Year:** 2022
- **Venue:** Science
- **Discipline:** Health Sciences
- **DOI:** `10.1126/science.aay9040`
- **Paper Type:** `review_survey`
- **Identification Strategy:** None applicable - narrative review/synthesis of prior literature (including cited trials and registries); no original experiment, observational analysis, or causal identification strategy
- **Generated At:** 2026-12-18 01:08:03 UTC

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

- **`C1`** [Front matter/Abstract and Background (sec:introduction); Introduction and Figure 1 legend (sec:figures)] (Tables: Figure 1): Cancer detected early has markedly better survival, yet around 50% of cancers are still detected at an advanced stage, creating the unmet need motivating early detection.
  > Yet around 50% of cancers are still detected at an advanced stage.
- **`C2`** [Introduction (sec:introduction_2)]: Cancer caused 10 million deaths worldwide in 2020 (one in six deaths), with about 70% occurring in low- and middle-income countries where late diagnosis and inequitable mortality are concentrated.
  > there were 10 million deaths from cancer
- **`C3`** [Challenge 1: understanding the biology of early cancer (sec:challenge_1_understanding_the_biology_of_early_c)]: Pre-cancers carry very different progression risks - MGUS progresses to multiple myeloma at only about 1% per year, whereas Barrett's esophagus progression risk is cited as 0.3% to 30% per year - so early detection must distinguish consequential from inconsequential lesions.
  > multiple myeloma (a lethal cancer) of only 1% per year (11)
- **`C4`** [Challenge 3: finding and validating cancer detection biomarkers (sec:results); Figure 3 legend (sec:figures)] (Tables: Figure 3): Candidate early-detection biomarkers can fail on mortality or cause overdiagnosis: PSA is not generally recommended as a primary population screen, and CA-125 for ovarian cancer increased early-stage (and decreased late-stage) diagnoses without improving mortality.
  > and decreased the number of late stage diagnoses, this was not accompanied by improvement
- **`C5`** [Challenge 5: evaluating early detection approaches (sec:challenge_5_evaluating_early_detection_approache)]: Demonstrating mortality benefit requires very large, long trials: US low-dose CT lung screening in heavy smokers took 7 years and 53,454 participants, the European trial over 10 years with 15,789 participants, while ovarian and prostate screening trials involved over 200,000 women and 184,000 men respectively. The 53,454 and 15,789 figures are separate trials, not attrition within one sample.
  > lung cancer in heavy smokers took 7 years and 53,454 participants in the US (112) and over
10 years with 15,789 participants in Europe (113).

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_6350541b2ea0` | `sample_drift` | `HIGH` | sec:challenge_5_evaluating_early_detection_approache | max_N=53454 | min_analysis_N=15789 (-37665, -70.5%) | Unexplained sample size drop from 53454 (sec:challenge_5_evaluating_early_detection_approache) to 15789 (sec:challenge_5_evaluating_early_detection_approache): drop of 37665 observations (70.5%) with no nearby exclusion/attrition explanation. (`53,454 participants (sec:challenge_5_evaluating_early_detection_approache) -> 15,789 participants (sec:challenge_5_evaluating_early_detection_approache)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
