# Audit Report: Learning interpretable models

## Executive Summary

- **Paper ID:** `10_17877_de290r_8863_cfe67675b6`
- **Status:** `completed`
- **Authors:** Stefan Rüping
- **Year:** 2006
- **Venue:** Technische Universität Dortmund Eldorado (Technische Universität Dortmund)
- **Discipline:** Physical Sciences
- **DOI:** `10.17877/de290r-8863`
- **Paper Type:** `methodological`
- **Identification Strategy:** PhD dissertation developing and empirically benchmarking interpretable Support Vector Machine methods (probability calibration, feature/model selection, multi-kernel SVMs, local models) across 18 benchmark datasets
- **Generated At:** 2026-12-28 22:26:43 UTC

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

- **`C1`** [Abstract]: The thesis structures learning interpretable models along three dimensions: understandability, accuracy, and efficiency.
  > Platt Scaling | 0.0891 | 0.2808 | 0.0809 | 0.2520
- **`C2`** [Table 5 (page 68)] (Tables: Table 5): Table 5 compares average linear and RBF MSE and CRE across 11 probability scaling methods on 18 datasets, with Beta Scaling performing markedly worse (linear MSE 0.5352 vs 0.0860–0.0982 for others).
  > Beta Scaling | 0.5352 | 8.3067 | 0.5312 | 6.7117
- **`C3`** [Table 6 (page 68)] (Tables: Table 6): Table 6 reports pairwise win counts among 11 scaling methods across 18 datasets; Beta Scaling loses 0–18 to every other method.
  > Beta Scaling | 0 | - | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
- **`C4`** [Table 59 (page 175)] (Tables: Table 59): Table 59 compares support vector counts between local (SV Local) and global (SV All) models across 18 datasets.
  > business | 65.5 | 92.2 | ++

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
