# Audit Report: Pragmatic approaches to analyzing qualitative data for implementation science: an introduction

## Executive Summary

- **Paper ID:** `10_1186_s43058_021_00174_1_e3bff2a221`
- **Status:** `completed`
- **Authors:** Shoba Ramanadhan, Anna C. Revette, Rebekka M. Lee, Emma‐Louise Aveling
- **Year:** 2021
- **Venue:** Implementation Science Communications
- **Discipline:** Social Sciences
- **DOI:** `10.1186/s43058-021-00174-1`
- **PMCID:** `PMC8243847`
- **Paper Type:** `methodological`
- **Identification Strategy:** Qualitative methodological introduction and framework synthesis (no quantitative hypothesis testing or causal estimation); includes an illustrative case study using modified framework analysis.
- **Generated At:** 2026-12-28 22:11:47 UTC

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

- **`C1`** [sec:sec2; sec:sec3]: Pragmatic qualitative approaches strategically combine elements from established methodologies (e.g., grounded theory, framework analysis, IPA) to achieve methodological fit in time-bounded implementation science studies.
  > By pragmatic approaches, we mean strategic combining and borrowing from established qualitative approaches to meet the needs of a given IS study, often with guidance from an IS framework and with clear research and practice change goals.
- **`C2`** [sec:sec9]: Illustrative case example used modified framework analysis combining deductive EPIS coding and inductive open coding on four focus group discussions (n = 27 recipients) and key informant interviews (n = 15 community leaders).
  > We conducted four focus group discussions with intended capacity-building recipients (n = 27) and key informant interviews with community leaders (n = 15).
- **`C3`** [sec:sec8]: Reporting checklists (SRQR, COREQ) support transparency of pragmatic qualitative analyses but do not by themselves demonstrate rigor.
  > For that reason, researchers should use these checklists with a critical lens as they do not alone demonstrate rigor.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_9d2d31921dc7` | `sample_drift` | `HIGH` | sec:sec9 | max_N=27 | min_analysis_N=15 (-12, -44.4%) | Unexplained sample size drop from 27 (sec:sec9) to 15 (sec:sec9): drop of 12 observations (44.4%) with no nearby exclusion/attrition explanation. (`n = 27 (sec:sec9) -> n = 15 (sec:sec9)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
