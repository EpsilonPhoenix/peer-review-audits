# Audit Report: MatConvNet: Convolutional Neural Networks for MATLAB

## Executive Summary

- **Paper ID:** `10_1145_2733373_2807412_b4d9b25e7a`
- **Status:** `completed`
- **Authors:** Andrea Vedaldi, Karel Lenc
- **Year:** 2015
- **Venue:** ACM International Conference on Multimedia (ACM MM)
- **Discipline:** Physical Sciences
- **DOI:** `10.1145/2733373.2807412`
- **arXiv ID:** `1412.4564`
- **Paper Type:** `methodological`
- **Identification Strategy:** Software library manual and benchmark report presenting ImageNet training throughput (images/s) for CPU, GPU, CuDNN, and multi-GPU configurations alongside formal mathematical definitions of CNN layers and backpropagation.
- **Generated At:** 2026-12-28 22:11:24 UTC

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

- **`C1`** [Section 1.4, Table 1.1] (Tables: table_3): MatConvNet achieves ImageNet training throughput up to 264.1 img/s (AlexNet, CuDNN) and 289.7 img/s (VGG-F, CuDNN) on GPU compared to 22.1 and 21.4 img/s on CPU.
  > Table 1.1: ImageNet training speed (images/s).
- **`C2`** [Section 1.4, Table 1.2] (Tables: table_4): Multi-GPU scaling for VGG-VD-16 achieves 20.0, 22.20, 38.18, and 44.8 images/s across 1, 2, 3, and 4 GPUs respectively.
  > Table 1.2: Multiple GPU speed (images/s).
- **`C3`** [Sections 2.3 and 4.1-4.8]: Derivatives of CNN computational blocks (convolution, pooling, normalization, categorical losses, p-distance) are formally derived via tensor backpropagation.
  > This document provides an overview of CNNs and how they are implemented in MatConvNet and gives the technical details of each computational block in the toolbox.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
