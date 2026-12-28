# Audit Report: Guidance for Developers of Health Research Reporting Guidelines

## Executive Summary

- **Paper ID:** `10_1371_journal_pmed_1000217_b0001331ad`
- **Status:** `completed`
- **Authors:** David Moher, Kenneth F. KF Schulz, Iveta Simera, Douglas G. Altman
- **Year:** 2010
- **Venue:** PLoS Medicine
- **Discipline:** Social Sciences
- **DOI:** `10.1371/journal.pmed.1000217`
- **PMCID:** `PMC2821895`
- **Paper Type:** `methodological`
- **Identification Strategy:** Expert consensus guidance and synthesis of existing EQUATOR Network survey data and reporting guideline development experience
- **Generated At:** 2026-12-28 21:51:59 UTC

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

- **`C1`** [Introduction (sec:s1), Section 18 (sec:s6g), Table 1] (Tables: pmed_1000217_t001): The paper proposes an 18-step strategy across five phases for developing health research reporting guidelines, including seven core items for updating existing guidelines.
  > We propose 18 steps to occur in five phases, which are outlined in Table 1.
- **`C2`** [Section 3 (sec:s2c), Section 18 (sec:s6g)]: Of 30 respondents to the authors' survey of guideline developers, 47% received funds from a non-profit agency, 17% from the pharmaceutical industry, and 6% from government, and 83% recognized the need to update guidelines.
  > Of the 30 respondents to our survey [24], 47% had received funds from a non-profit agency, 17% from the pharmaceutical industry, and 6% from government.
- **`C3`** [Section 4 (sec:s3a), Section 7.1 (sec:s3d1)]: Most reporting guidelines were developed by an international multidisciplinary group involving a median of 22 people, with recommended meeting sizes up to ~30 participants (e.g., 16 for CONSORT herbal medicines, 32 for CONSORT NPT).
  > Most reporting guidelines have been developed by an international multidisciplinary group involving 22 (median) people [24], although not all may participate in meetings.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_6fbab6edc260` | `sample_drift` | `HIGH` | sec:s3d1 | max_N=109 | min_analysis_N=16 (-93, -85.3%) | Unexplained sample size drop from 109 (sec:s3b) to 16 (sec:s3d1): drop of 93 observations (85.3%) with no nearby exclusion/attrition explanation. (`n = 109 (sec:s3b) -> 16 participants (sec:s3d1)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
