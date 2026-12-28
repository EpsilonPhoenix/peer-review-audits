# Audit Report: Factors influencing data saturation in qualitative studies

## Executive Summary

- **Paper ID:** `10_20525_ijrbs_v11i4_1776_ee1c20b7bb`
- **Status:** `completed`
- **Authors:** Kelvin Mwita
- **Year:** 2022
- **Venue:** International Journal of Research in Business and Social Science (2147-4478)
- **Discipline:** Social Sciences
- **DOI:** `10.20525/ijrbs.v11i4.1776`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Systematic literature review of 24 qualitative journal articles (2018-2022) selected from 67 articles retrieved via Google Scholar.
- **Generated At:** 2026-12-28 21:58:09 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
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

- **`C1`** [Abstract, Methods, Table 1] (Tables: Table 1): From 67 initially scanned qualitative articles (2018-2022) retrieved via Google Scholar, 24 journal articles using the saturation principle were included in the review (Table 1).
  > A total of 67 articles were initially downloaded and scanned. In the process of analysis, twenty-four (24) journal articles published in a range of five years from 2018 to 2022 were included in the review.
- **`C2`** [Findings]: Across the 24 reviewed articles, 17 used pre-determined codes or themes, 24/24 used non-probability sampling (21/24 purposive sampling), and 5 used focus group discussions and interviews concurrently.
  > Out of 24 reviewed articles, 21 used purposive sampling which is a non-probability sampling technique.
- **`C3`** [Findings (Sample size)]: Sample sizes in the 24 reviewed articles ranged from 10 subjects (smallest) to 102 respondents (largest), with a reported average of 56 subjects per article.
  > The smallest sample size in the reviewed articles had 10 subjects while the biggest sample size was 102 respondents making an average of 56 subjects per article.
- **`C4`** [Findings (Length of data collection sessions)]: Reported data collection session lengths averaged 59 minutes per session (minimum 15 minutes, maximum 120 minutes).
  > Averagely, data collection in the reviewed studies lasted for 59 minutes per each session with minimum of 15 minutes and maximum of 120 minutes per session.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_06be7deb586d` | `sample_drift` | `HIGH` | sec:results | max_N=102 | min_analysis_N=10 (-92, -90.2%) | Unexplained sample size drop from 102 (sec:results) to 10 (sec:results): drop of 92 observations (90.2%) with no nearby exclusion/attrition explanation. (`102 respondents (sec:results) -> 10 subjects (sec:results)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
