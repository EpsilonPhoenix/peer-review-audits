# Audit Report: A practical framework for appropriate implementation and review of artificial intelligence (FAIR-AI) in healthcare

## Executive Summary

- **Paper ID:** `10_1038_s41746_025_01900_y_106ea277fa`
- **Status:** `completed`
- **Authors:** Brian J. Wells, Hieu Nguyen, Andrew D. McWilliams, Matt Pallini, Amy Bovi, Andrew Kuzma, Justin Kramer, Shih‐Hsiung Chou, Timothy C. Hetherington, Patricia Corn, Yhenneko J. Taylor, Audrey Cuison, Mary Gagen, McKenzie Isreal, Oğuz Akbilgiç, Katie Barr, Alicia Bowers, Rikki Gaber Caffrey, Michael S. Carroll, Matthew CiRullo, Stephen M. Downs, Natalie Chantelle Hardy, Jason Heuay, Kristina Katzovitz, Eric Steven Kirkendall, Elsie Lindgren, Lindsey Lonergan, E. Graham McKinley, Nicholas M. Pajewski, Laura Sak-Castellano, Erika L. Setliff, Gabe Wright
- **Year:** 2025
- **Venue:** npj Digital Medicine
- **Discipline:** Health Sciences
- **DOI:** `10.1038/s41746-025-01900-y`
- **PMCID:** `PMC12340025`
- **Paper Type:** `methodological`
- **Identification Strategy:** Qualitative framework development combining a narrative literature review, semi-structured stakeholder interviews (N=23 across 5 groups), and a multidisciplinary design workshop (N=33)
- **Generated At:** 2026-12-28 21:52:39 UTC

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
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Results (sec:sec5), Table 2 (tab2), Table 3 (tab3)] (Tables: tab2, tab3): FAIR-AI uses a two-step qualitative risk evaluation: a 10-item low-risk screening checklist (Table 2) followed by an in-depth review (Table 3) for tools that do not pass the screen, yielding low, moderate, or high risk designations.
  > To that end, FAIR-AI incorporates a 2-step process: an initial low-risk screening pathway and a subsequent in-depth review pathway for all solutions that do not pass through the low-risk screen.
- **`C2`** [Methods, Stakeholder needs and priorities—interviews (sec:sec9)]: Semi-structured interviews were conducted from March to April 2024 with 23 stakeholders: executive leadership (N=3), risk/compliance/legal leaders (N=6), data developers (N=4), providers (N=5), and patients (N=5).
  > From March to April 2024, we conducted semi-structured interviews with executive leadership (N = 3), senior risk, compliance, and legal leaders (N = 6), data developers (N = 4), providers (N = 5), and patients (N = 5) from across our health system.
- **`C3`** [Methods, Expert consensus—design workshop (sec:sec10)]: A half-day in-person design workshop convened N=33 participants across legal, regulatory compliance, cyber security, ethics, clinical care, clinical informatics, data science, and research.
  > Workshop participants included individuals with expertise in legal affairs, regulatory compliance, cyber security, ethics, clinical care, clinical informatics, data science, and research (N = 33).
- **`C4`** [Discussion (sec:sec6)]: In the authors' early health-system implementation experience, approximately 50% of reviewed AI solutions have been triaged as low-risk.
  > For example, since the implementation of FAIR-AI within our health system, approximately 50% of the reviewed AI solutions have been triaged as low-risk.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
