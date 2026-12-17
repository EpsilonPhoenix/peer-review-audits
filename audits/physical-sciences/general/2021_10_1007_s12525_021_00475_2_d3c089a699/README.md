# Audit Report: Machine learning and deep learning

## Executive Summary

- **Paper ID:** `10_1007_s12525_021_00475_2_d3c089a699`
- **Status:** `completed`
- **Authors:** Christian Janiesch, Patrick Zschech, Kai Heinrich
- **Year:** 2021
- **Venue:** Electronic Markets
- **Discipline:** Physical Sciences
- **DOI:** `10.1007/s12525-021-00475-2`
- **arXiv ID:** `2104.05314`
- **Paper Type:** `review_survey`
- **Identification Strategy:** None - no empirical identification strategy; narrative conceptual review/tutorial synthesis of cited literature with illustrative examples
- **Generated At:** 2026-12-17 23:03:37 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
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

- **`C1`** [Abstract; Introduction / Conceptual distinction]: For many applications, deep learning models outperform shallow machine learning models and traditional data analysis approaches, especially for large and high-dimensional data such as text, image, video, speech and audio.
  > deep learning models outperform shallow machine learning models and traditional data analysis approaches.
- **`C2`** [Introduction / Conceptual distinction; Table 1 (p. 3); Fig. 1] (Tables: Table 1, Table 2): AI, machine learning, artificial neural networks and deep neural networks are presented as a nested hierarchy (Fig. 1), with machine learning split into supervised, unsupervised and reinforcement learning (Table 1), deep learning defined by deep neural networks with more than one hidden layer, and no exact demarcation between shallow machine learning and deep learning in the literature.
  > summarized in Venn diagram of Fig. 1.
- **`C3`** [Process of analytical model building; Fig. 2; Conclusion] (Tables: Table 2): Automated analytical model building has four aspects - data input, feature extraction, model building and model assessment; shallow machine learning relies on handcrafted feature engineering whereas deep learning automatically learns feature representations and often operates end-to-end on raw input.
  > analytical model building with its four aspects of data input,
- **`C4`** [Introduction / Conceptual distinction]: The deep-learning advantage is qualified: for low-dimensional input, especially with limited training data, shallow machine learning can still produce superior and better-interpretable results than deep neural networks.
  > shallow ML can still produce superior results (Zhang and Ling
- **`C5`** [Challenges for intelligent systems based on machine learning and deep learning; Conclusion]: Implementing machine-learning/deep-learning intelligent systems in electronic markets poses four fundamental challenges: managing the triangle of architecture, hyperparameters and training data; bias and concept drift in data; unpredictability and the need for explainability; and resource limitations, transfer learning and AI-as-a-service risks and opportunities.
  > discussing four fundamental challenges for intelligent systems based on ML and DL in real-world ecosystems.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
