# Audit Report: Deep Learning for Case-Based Reasoning Through Prototypes: A Neural Network That Explains Its Predictions

## Executive Summary

- **Paper ID:** `10_1609_aaai_v32i1_11771_91d246200f`
- **Status:** `completed`
- **Authors:** Oscar Li, Hao Liu, Chaofan Chen, Cynthia D Rudin
- **Year:** 2018
- **Venue:** Proceedings of the AAAI Conference on Artificial Intelligence
- **Discipline:** Physical Sciences
- **DOI:** `10.1609/aaai.v32i1.11771`
- **arXiv ID:** `1710.04806`
- **Paper Type:** `methodological`
- **Identification Strategy:** Novel neural architecture (autoencoder + prototype layer trained with cross-entropy, reconstruction, R1, and R2 losses) evaluated via classification accuracy and ablation comparisons across 3 image benchmarks (MNIST, 3D Cars, Fashion-MNIST).
- **Generated At:** 2026-12-28 21:57:58 UTC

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
| Flags by Severity | medium: 2 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 'Case Study 1: Handwritten Digits' -> 3.3 Accuracy]: On MNIST (55k train, 5k val, 10k test), the interpretable prototype network achieves 99.53% training and 99.22% test accuracy after 1,500 epochs, matching non-interpretable ablations (99.24% FC replacement, 99.23% ReLU CNN).
  > After training for 1500 epochs, our model achieved a classification accuracy of 99.53% on the standard MNIST training set and 99.22% on the standard MNIST test set.
- **`C2`** [Section 3.4 Visualization & Tables 1-2] (Tables: table_1, table_2): Multiplying the 15-dimensional prototype distance vector (Table 2) by the learned 15x10 weight matrix (Table 1) yields a predicted probability of 99.99% for class 6 on the illustrated test digit.
  > The predicted probability of class 6 for this specific image is 99.99%.
- **`C3`** [Section 'Case Study 2: Cars' & Table 3] (Tables: table_3): On the 3D Cars dataset (1,859 train, 154 test across 11 azimuth classes), the interpretable model achieves 98.2% train / 93.5% test accuracy versus 99.8% train / 94.2% test accuracy for the non-interpretable baseline.
  > The dataset is split into a training set (169 × 11 = 1859 images) and a test set (14 × 11 = 154 images).
- **`C4`** [Section 'Case Study 3: Fashion MNIST']: On Fashion-MNIST (60k train, 10k test), the same prototype network achieves 89.95% test accuracy, within the 87.6%-92.5% range of comparable standard CNNs.
  > We ran the same model from Case Study 1 on this fashion dataset and achieved a testing accuracy of 89.95%.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_0686b8d02f81` | `table_math` | `MEDIUM` | table:table_3 | expected 100% | 194.00% | Percentage column 'non-interpretable' in table_3 sums to 194.00% instead of 100% (tolerance ±0.10%). (`Column 'non-interpretable' percentages (2 rows)`) |
| `flg_3f76f3a2a155` | `table_math` | `MEDIUM` | table:table_3 | expected 100% | 191.70% | Percentage column 'interpretable' in table_3 sums to 191.70% instead of 100% (tolerance ±0.10%). (`Column 'interpretable' percentages (2 rows)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
