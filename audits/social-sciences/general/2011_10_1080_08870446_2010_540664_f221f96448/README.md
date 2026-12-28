# Audit Report: A refined taxonomy of behaviour change techniques to help people change their physical activity and healthy eating behaviours: The CALO-RE taxonomy

## Executive Summary

- **Paper ID:** `10_1080_08870446_2010_540664_f221f96448`
- **Status:** `completed`
- **Authors:** Susan Michie, Stefanie L. Williams, Falko F. Sniehotta, Stephan U Dombrowski, Alex Bishop, David French
- **Year:** 2011
- **Venue:** Psychology and Health
- **Discipline:** Social Sciences
- **DOI:** `10.1080/08870446.2010.540664`
- **Paper Type:** `methodological`
- **Identification Strategy:** Iterative expert-consensus taxonomy refinement across 3 UK study centres (UCL, Coventry, Aberdeen) applying the 26-item Abraham & Michie (2008) BCT taxonomy to two systematic reviews (Dombrowski et al., n=44 studies; Ashford et al., n=28 studies; total 72 studies), evaluated via inter-rater reliability (Cohen's kappa).
- **Generated At:** 2026-12-28 21:49:35 UTC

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

- **`C1`** [Abstract (Results) & Section 'Methods' (sec:methods_2)]: Applying the 26-item taxonomy to two systematic reviews (n=44 and n=28 studies, totaling 72 studies) and refining definitions/labels across 4 iterative cycles expanded the taxonomy by 14 techniques to 40 items (CALO-RE).
  > These reviews comprised a total of 72 studies (n=44, ranging from 1-16 techniques and n=28, ranging from 1-12 techniques respectively) and ranged across a variety of populations, behaviours and settings.
- **`C2`** [Section 'Results' (Aberdeen findings, sec:results_2)]: The Aberdeen team's slightly revised 26-item taxonomy achieved good inter-rater agreement (kappa = 0.59 to 0.78) on the Dombrowski et al. review.
  > The resultant inter-rater agreement was ‘good’ (Altman, 1991) with kappas ranging from .59- .78 (Dombrowski et al., in press).
- **`C3`** [Section 'Results' (Coventry findings, sec:results_2) & Abstract]: The Coventry team's baseline reliability with the original 26-item taxonomy was kappa = 0.45 to 0.69 (mean 0.57), improving to a mean kappa of 0.79 using the revised 39-item version.
  > Coding of the intervention descriptions using later versions of the taxonomy yielded better inter-rater reliability than those found using the original version, reaching a mean kappa of 0.79.
- **`C4`** [Abstract (Results)]: The Abstract reports that inter-rater reliability was assessed on 50 published intervention descriptions with kappa = 0.79.
  > Inter-rater reliability, assessed on 50 published intervention descriptions, was good (kappa = 0.79).

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_097163152b56` | `sample_drift` | `HIGH` | sec:methods_2 | max_N=44 | min_analysis_N=28 (-16, -36.4%) | Unexplained sample size drop from 44 (sec:methods_2) to 28 (sec:methods_2): drop of 16 observations (36.4%) with no nearby exclusion/attrition explanation. (`n=44 (sec:methods_2) -> n=28 (sec:methods_2)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
