# Audit Report: Progress & Compress: A scalable framework for continual learning

## Executive Summary

- **Paper ID:** `10_48550_arxiv_1805_06370_2ef3da0c66`
- **Status:** `completed`
- **Authors:** Jonathan Schwarz, Jelena Luketina, Wojciech Marian Czarnecki, Agnieszka Grabska‐Barwińska, Yee Whye Teh, Razvan Pascanu, Raia Hadsell
- **Year:** 2018
- **Venue:** International Conference on Machine Learning
- **Discipline:** Physical Sciences
- **DOI:** `10.48550/arxiv.1805.06370`
- **arXiv ID:** `1805.06370`
- **Paper Type:** `methodological`
- **Identification Strategy:** Proposes the Progress & Compress (P&C) continual learning architecture combining a fixed-size active column (with Progressive-Net lateral adaptors) and knowledge base (consolidated via distillation and online EWC), evaluated empirically against Finetuning, LwF, EWC, online EWC, and Progressive Networks on sequential Omniglot, Atari games, and 3D maze navigation.
- **Generated At:** 2026-12-28 21:54:56 UTC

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

- **`C1`** [Section 5; Table 1 (p. 6)] (Tables: table_1): On sequential Atari games, P&C with re-initialized active column achieves 125% to 129% of single-task performance across 1 to 5 previous tasks, outperforming finetuning, EWC, and online EWC.
  > Previous Tasks: 1 2 3 4 5
- **`C2`** [Section 5; Table 2 (p. 8)] (Tables: table_2): On sequential Omniglot (Table 2), P&C achieves 70.32% (±3.3) test accuracy after 1 pass and 82.84% (±1.4) after 5 passes using 659K parameters, compared to EWC (67.32% to 75.96%, 11,100K parameters) and online EWC (69.99% to 79.15%, 446K parameters).
  > P&C (λ = 15.0, γ = 0.99) 70.32 ± 3.3 76.28 ± 1.3 78.65 ± 1.4 80.13 ± 1.0 82.84 ± 1.4 659 K
- **`C3`** [Section 4 (Equations 6-9)] (Tables: table_2): Online EWC replaces the linearly growing per-task Fisher penalty of EWC with a single running Fisher F*_i = γ F*_{i-1} + F_i centered at the previous MAP parameter θ*_{i-1}, reducing parameter memory from O(T) to O(1).
  > F ∗ i = γF ∗ i−1 + Fi

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_1c8b7a3c435e` | `sample_drift` | `HIGH` | sec:and_online_ewc | max_N=10000 | min_analysis_N=500 (-9500, -95.0%) | Unexplained sample size drop from 10000 (sec:and_online_ewc) to 500 (sec:and_online_ewc): drop of 9500 observations (95.0%) with no nearby exclusion/attrition explanation. (`n=10,000 (sec:and_online_ewc) -> n=500 (sec:and_online_ewc)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
