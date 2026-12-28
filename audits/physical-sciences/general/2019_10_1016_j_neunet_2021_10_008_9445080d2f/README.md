# Audit Report: Interpolation Consistency Training for Semi-supervised Learning

## Executive Summary

- **Paper ID:** `10_1016_j_neunet_2021_10_008_9445080d2f`
- **Status:** `completed`
- **Authors:** Vikas Verma, Kenji Kawaguchi, Alex Lamb, Juho Kannala, Arno Solin, Yoshua Bengio, David López-Paz
- **Year:** 2019
- **Venue:** Neural Networks
- **Discipline:** Physical Sciences
- **DOI:** `10.1016/j.neunet.2021.10.008`
- **arXiv ID:** `1903.03825`
- **Paper Type:** `methodological`
- **Identification Strategy:** Algorithmic proposal (Interpolation Consistency Training, ICT) with theoretical regularization analysis and empirical benchmark evaluations on CIFAR-10, SVHN, and CIFAR-100 using CNN-13 and WRN-28-2 backbones.
- **Generated At:** 2026-12-28 21:56:09 UTC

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

- **`C1`** [Table 1 (page 4)] (Tables: table_2): On CIFAR-10 with CNN-13 (3 trials), ICT achieves 15.48% +/- 0.78% (1000 labeled), 9.26% +/- 0.09% (2000 labeled), and 7.29% +/- 0.02% (4000 labeled) test error, outperforming all compared baselines including MT+Fast SWA (15.58%, 11.02%, 9.05%).
  > Error rates (%) on CIFAR-10 using CNN-13 architecture. We ran three trials for ICT.
- **`C2`** [Table 2 (page 5)] (Tables: table_3): On SVHN with CNN-13, ICT achieves 4.78% +/- 0.68% (250 labeled), 4.23% +/- 0.15% (500 labeled), and 3.89% +/- 0.04% (1000 labeled) test error, competitive with but slightly behind SNTG (4.29%, 3.99%, 3.86%).
  > 4.78 ± 0.68
- **`C3`** [Table 3 (page 5)] (Tables: table_4): On the standardized WRN-28-2 benchmark (Oliver et al., 2018), ICT reduces test error to 7.66% +/- 0.17% on CIFAR-10 (4000 labeled) and 3.53% +/- 0.07% on SVHN (1000 labeled), substantially outperforming VAT-EM (13.13% and 5.35%).
  > 7.66 ± 0.17
- **`C4`** [Table 4 (page 6)] (Tables: table_5): On CIFAR-100, ICT achieves 35.54% +/- 0.26% test error with ReLU activation and 34.99% +/- 0.32% with softplus activation, improving over TempEns (38.65% +/- 0.51%) and Supervised-only (44.56% +/- 0.30%).
  > 34.99 ± 0.32

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
