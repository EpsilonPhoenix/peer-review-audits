# Audit Report: An Optimization Approach to Learning Falling Rule Lists

## Executive Summary

- **Paper ID:** `10_48550_arxiv_1710_02572_5af8ee501e`
- **Status:** `completed`
- **Authors:** Chaofan Chen, Cynthia D Rudin
- **Year:** 2018
- **Venue:** International Conference on Artificial Intelligence and Statistics
- **Discipline:** Physical Sciences
- **DOI:** `10.48550/arxiv.1710.02572`
- **arXiv ID:** `1710.02572`
- **Paper Type:** `methodological`
- **Identification Strategy:** Optimization and branch-and-bound Monte Carlo search algorithms for learning monotonic falling rule lists (FRL) and softly falling rule lists (softFRL), evaluated empirically on the bank-full dataset (N=45,211) and compared against Bayesian FRL.
- **Generated At:** 2026-12-28 22:26:30 UTC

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

- **`C1`** [Abstract; Introduction; Table 1 (page 2)] (Tables: table_1): The proposed optimization approach learns falling rule lists whose outcome probabilities decrease monotonically down the list, illustrated on the bank-full dataset in Table 1 (0.65 -> 0.28 -> 0.25 -> 0.23 -> 0.14 -> 0.13 -> 0.07; N=45,211).
  > We propose an optimization approach to learning falling rule lists and “softly” falling rule lists, along with Monte-Carlo search algorithms that use bounds on the optimal solution to prune the search space.
- **`C2`** [Appendix / Tables 2-22 (pages 37-49)] (Tables: table_2, table_3, table_4, table_5, table_19, table_20, table_21, table_22): Tables 2-22 report learned FRL and softFRL models across varying misclassification weights (w=1,3,5,7), regularization parameters (C), and comparisons against Bayesian FRL (6000 iterations).
  > Table 1 shows a falling rule list we learned from the bank-full

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
