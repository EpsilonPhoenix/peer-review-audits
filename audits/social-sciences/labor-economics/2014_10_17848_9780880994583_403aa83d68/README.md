# Audit Report: What Does the Minimum Wage Do?

## Executive Summary

- **Paper ID:** `10_17848_9780880994583_403aa83d68`
- **Status:** `completed`
- **Authors:** Dale L. Belman, Paul J. Wolfson
- **Year:** 2014
- **Venue:** Upjohn Research (W.E. Upjohn Institute for Employment Research)
- **Discipline:** Social Sciences
- **DOI:** `10.17848/9780880994583`
- **Paper Type:** `meta_analysis`
- **Identification Strategy:** Research monograph combining narrative literature review of post-1990 minimum wage studies with meta-analysis of employment/hours elasticities weighted by standard errors and adjusted for publication bias and article-specific effects.
- **Generated At:** 2026-12-28 22:22:24 UTC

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
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Chapter 1 overview (describing Chapter 4 meta-analysis)]: In the book's meta-analysis of employment and hours elasticities corrected for publication bias and article-specific effects, most estimates are statistically nonsignificant or too small in magnitude to be economically meaningful.
  > Chapter 4 presents a meta-analysis of the employment and hours research, providing estimates of the effect of the minimum wage corrected for publication bias and article-specific effects
- **`C2`** [Meta-Analysis chapter]: The book summarizes the cited UK meta-analysis by De Linde Leonard, Stanley, and Doucouliagos (2013), which covers 16 UK studies (1994-2010) and 236 elasticities with standard errors.
  > De Linde Leonard, Stanley, and Doucouliagos (2013) perform a similar meta-analysis of 16 studies of data from the United Kingdom that appeared between 1994 and 2010. From these 16 studies, they gather 236 elasticities and standard errors.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_0ba2033ed6b3` | `sample_drift` | `HIGH` | sec:374_belman_and_wolfson | max_N=244000 | min_analysis_N=13 (-243987, -100.0%) | Unexplained sample size drop from 244000 (sec:methods_67) to 13 (sec:374_belman_and_wolfson): drop of 243987 observations (100.0%) with no nearby exclusion/attrition explanation. (`244,000 individuals (sec:methods_67) -> 13 Firms (sec:374_belman_and_wolfson)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
