# Audit Report: A review of machine learning applications in wildfire science and management

## Executive Summary

- **Paper ID:** `10_1139_er_2020_0019_ff4d218425`
- **Status:** `completed`
- **Authors:** Piyush Jain, Sean C. P. Coogan, Sriram Ganapathi Subramanian, Mark Crowley, Steve Taylor, Mike D. Flannigan
- **Year:** 2020
- **Venue:** Environmental Reviews
- **Discipline:** Physical Sciences
- **DOI:** `10.1139/er-2020-0019`
- **arXiv ID:** `2003.00646`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Scoping literature review (Arksey and O'Malley, 2005; Levac et al., 2010) cataloging ML applications in wildfire science and management across six problem domains through 2019 (no original empirical experiments or statistical hypothesis tests).
- **Generated At:** 2026-12-28 21:54:25 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 4 total (3 passed, 1 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 0 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 0 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract and Section 'Literature search and scoping review'] (Tables: Table 3-32 (supplementary bibliography tables)): The scoping review identified 300 relevant publications on machine learning applications in wildfire science and management through the end of 2019, showing a sharp increase in recent years.
  > After performing our literature search, we identified a total of 300 publications relevant to the topic of ML applications in wildfire science and management (see supplementary material for a full bibliography).
- **`C2`** [Abstract] (Tables: Table 1, Table 3-32): Among the 300 reviewed publications, the most frequently used ML methods across problem domains include random forests, MaxEnt, artificial neural networks, decision trees, support vector machines, and genetic algorithms.
  > In total, we identified 300 relevant publications up to the end of 2019, where the most frequently used ML methods across problem domains included random forests, MaxEnt, artificial neural networks, decision trees, support vector machines, and genetic algorithms.
- **`C3`** [Section 5.2 (Model selection and accuracy)]: Among the reviewed studies, 29 papers compared ML and traditional statistical methods, with the majority finding ML methods more accurate or similar in performance; 14 of these comparative studies used logistic regression as a benchmark for classification.
  > In our review (see section 4 and the supplementary material), we found 29 papers comparing ML and statistical methods, where in the majority of these cases ML methods were found to be more accurate than traditional statistical methods (e.g., GLMs), or displayed similar performance
- **`C4`** [Section 5 (Discussion)]: Research on ML in wildfire science is predominantly descriptive or diagnostic (fire detection, mapping, susceptibility) rather than predictive or prescriptive (fire behavior prediction, fire management).
  > In our review, we found that studies incorporating ML methods in wildland fire science were predominantly associated with descriptive or diagnostic analytics, reflecting the large body of work on fire detection and mapping using classification methods, and on fire susceptibility mapping and landscape controls on fire using regression approaches.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
