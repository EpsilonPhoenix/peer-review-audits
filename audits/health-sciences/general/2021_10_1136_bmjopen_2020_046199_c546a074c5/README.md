# Audit Report: Frontline healthcare workers’ experiences with personal protective equipment during the COVID-19 pandemic in the UK: a rapid qualitative appraisal

## Executive Summary

- **Paper ID:** `10_1136_bmjopen_2020_046199_c546a074c5`
- **Status:** `completed`
- **Authors:** Katarina Hoernke, Nehla Djellouli, Lily Andrews, Sasha Lewis‐Jackson, Louisa Manby, Sam Martin, Samantha Vanderslott, Cecilia Vindrola‐Padros
- **Year:** 2021
- **Venue:** BMJ Open
- **Discipline:** Health Sciences
- **DOI:** `10.1136/bmjopen-2020-046199`
- **PMCID:** `PMC7818840`
- **Paper Type:** `other`
- **Identification Strategy:** Rapid qualitative appraisal triangulating three data sources: semistructured telephone interviews with UK frontline HCWs (n=46), UK government PPE policy review (n=25), and media analysis (39 newspaper articles and 145,000 Twitter posts) using the Framework Method.
- **Generated At:** 2026-12-28 22:16:01 UTC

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
| Deterministic Forensics Flags | 2 |
| Flags by Severity | high: 1, medium: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract & Methods (Section 2.4)] (Tables: t1): The study triangulates three data streams: 46 interviews with frontline HCWs, 25 UK government PPE policies, and media reports (39 newspaper articles and 145,000 tweets).
  > A rapid qualitative appraisal study combining three sources of data: semistructured in-depth telephone interviews with frontline HCWs (n=46), media reports (n=39 newspaper articles and 145 000 social media posts) and government PPE policies (n=25).
- **`C2`** [Results, Table 2] (Tables: t2): Interviewed participants (n=46) were predominantly doctors (28/46, 60.87%) and working in secondary/tertiary care (40/46, 86.96%), with 50% redeployed.
  > A majority were doctors and nurses working in hospital settings and one HCW not working on the frontline (management role) was included for their expertise in infection prevention and control (IPC) services.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_6d3686518799` | `sample_drift` | `HIGH` | sec:abstract | max_N=46 | min_analysis_N=25 (-21, -45.7%) | Unexplained sample size drop from 46 (sec:abstract) to 25 (sec:abstract): drop of 21 observations (45.7%) with no nearby exclusion/attrition explanation. (`n=46 (sec:abstract) -> n=25 (sec:abstract)`) |
| `flg_b507dcc8402e` | `table_math` | `MEDIUM` | table:t2 | expected 100% | 500.00% | Percentage column 'Percentage total (%)' in t2 sums to 500.00% instead of 100% (tolerance ±0.12%). (`Column 'Percentage total (%)' percentages (23 rows)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
