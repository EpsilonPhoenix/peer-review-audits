# Audit Report: ACcurate COnsensus Reporting Document (ACCORD) explanation and elaboration: Guidance and examples to support reporting consensus methods

## Executive Summary

- **Paper ID:** `10_1371_journal_pmed_1004390_7b75ed98ef`
- **Status:** `completed`
- **Authors:** Patrícia Logullo, Esther J van Zuuren, Christopher Winchester, David I Tovey, William T Gattrell, Amy I Price, Niall Harrison, Keith Goldman, Alison Chisholm, Kirsty Walters, Paul Blazey
- **Year:** 2024
- **Venue:** PLoS Medicine
- **Discipline:** Social Sciences
- **DOI:** `10.1371/journal.pmed.1004390`
- **PMCID:** `PMC11198995`
- **Paper Type:** `methodological`
- **Identification Strategy:** Qualitative explanation and elaboration (E&E) reporting guideline unpacking ACCORD checklist items with a glossary (Box 1), overview table of consensus methods (Table 1), and illustrative excerpts from previously published studies.
- **Generated At:** 2026-12-28 22:19:54 UTC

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

- **`C1`** [Abstract; Introduction (sec:sec005)] (Tables: pmed_1004390_t001): ACCORD provides a flexible reporting guideline applicable across all consensus methods used in biomedical research and clinical practice.
  > The ACCORD (ACcurate COnsensus Reporting Document) guideline was developed to support rigorous reporting of consensus methods in biomedical research and clinical practice [1,2].
- **`C2`** [Introduction (sec:sec006); Item Explanations and Examples (sec:sec009)]: The explanation and elaboration document details each ACCORD checklist item with rationale and published examples to support transparent reporting.
  > This explanation and elaboration document unpacks the elements included in the ACCORD checklist items, explaining why they are important and how they can be addressed.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_a5b6bcdb1e27` | `sample_drift` | `HIGH` | sec:sec032 | max_N=77 | min_analysis_N=11 (-66, -85.7%) | Unexplained sample size drop from 77 (sec:sec042) to 11 (sec:sec032): drop of 66 observations (85.7%) with no nearby exclusion/attrition explanation. (`n = 77 (sec:sec042) -> 11 people (sec:sec032)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
