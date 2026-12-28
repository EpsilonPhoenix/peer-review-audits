# Audit Report: Perceptions and experiences of healthcare workers during the COVID-19 pandemic in the UK

## Executive Summary

- **Paper ID:** `10_1136_bmjopen_2020_040503_da09acec04`
- **Status:** `completed`
- **Authors:** Cecilia Vindrola-Padros, Lily Andrews, Anna Dowrick, Nehla Djellouli, Harrison Fillmore, Elysse Bautista Gonzalez, Dena Javadi, Sasha Lewis-Jackson, Louisa Manby, Lucy Mitchinson, Sophie Mulcahy Symmons, Sam Martin, Nina Regenold, Hannah Robinson, Kirsi Sumray, Georgina Singleton, Aron Syversen, Samantha Vanderslott, Ginger Johnson
- **Year:** 2020
- **Venue:** BMJ Open
- **Discipline:** Health Sciences
- **DOI:** `10.1136/bmjopen-2020-040503`
- **PMCID:** `PMC7646318`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Qualitative rapid appraisal combining UK healthcare policy review (n=35 policies), mass/social media analysis (n=101 newspaper articles, n=146,000 posts), and semistructured telephone interviews with front-line staff (n=30) analyzed via framework analysis.
- **Generated At:** 2026-12-28 22:18:08 UTC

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

- **`C1`** [Abstract; Methods; Table 1] (Tables: t1): The rapid appraisal combined 35 UK healthcare policies, 101 newspaper articles, 146,000 social media posts, and 30 in-depth telephone interviews with front-line healthcare workers (13 male, 17 female; 3 nurses, 25 doctors, 2 allied health professionals; 18 senior, 12 junior).
  > The study was designed as a rapid appraisal combining: (1) a review of UK healthcare policies (n=35 policies), (2) mass media and social media analysis of front-line staff experiences and perceptions (n=101 newspaper articles, n=1 46 000 posts) and (3) in-depth (telephone) interviews with front-line staff (n=30 interviews).
- **`C2`** [Abstract; Results; Table 2] (Tables: t2): Limited PPE, lack of routine testing, incorrect PPE sizing, overheating, and lack of training for redeployed staff created anxiety and distress; solidarity, well-being support structures, and feeling valued by society were positive factors.
  > Limited personal protective equipment (PPE) and lack of routine testing created anxiety and distress and had a tangible impact on the workforce. When PPE was available, incorrect size and overheating complicated routine work.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_75d65428e4c2` | `sample_drift` | `HIGH` | sec:s4_3 | max_N=101 | min_analysis_N=10 (-91, -90.1%) | Unexplained sample size drop from 101 (sec:abstract) to 10 (sec:s4_3): drop of 91 observations (90.1%) with no nearby exclusion/attrition explanation. (`n=101 (sec:abstract) -> n=10 (sec:s4_3)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
