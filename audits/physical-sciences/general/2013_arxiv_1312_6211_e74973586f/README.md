# Audit Report: An Empirical Investigation of Catastrophic Forgetting in Gradient-Based Neural Networks

## Executive Summary

- **Paper ID:** `arxiv_1312_6211_e74973586f`
- **Status:** `completed`
- **Authors:** Ian J. Goodfellow, Mehdi Mirza, Da Xiao, Aaron Courville, Yoshua Bengio
- **Year:** 2013
- **Venue:** arXiv
- **Discipline:** Physical Sciences
- **DOI:** `10.48550/arxiv.1312.6211`
- **arXiv ID:** `1312.6211`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Controlled sequential-task experiments comparing 2 training algorithms (SGD vs. dropout) across 4 activation functions (logistic sigmoid, rectified linear, hard LWTA, maxout) using 25 random hyperparameter search trials per condition on 3 task pairs (input reformatting, similar tasks, dissimilar tasks); evaluated via lower-left Pareto/possibilities frontier of (old task test error, new task test error) and validation-selected optimal model size.
- **Generated At:** 2026-12-28 21:47:03 UTC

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

- **`C1`** [Abstract & Section 'Discussion' (sec:discussion)]: Dropout consistently outperforms standard SGD across all three task pairs and all four activation functions, yielding the best new-task adaptation, old-task retention, and tradeoff curve.
  > We find that it is always best to train using the dropout algorithm--the dropout algorithm is consistently best at adapting to the new task, remembering the old task, and has the best tradeoff curve between these two extremes.
- **`C2`** [Section 'Dropout' (sec:dropout)]: When training a two-layer rectifier network on MNIST with 25 random hyperparameter experiments, dropout yields an optimal validation-selected network with 56.48% more parameters than without dropout.
  > When training with dropout, the best network according to the validation set had 56.48% more parameters than the best network trained without dropout.
- **`C3`** [Section 'Introduction' (sec:introduction) & Section 'Discussion' (sec:discussion)]: Dropout does not always increase optimal model size: on input reformatting and similar tasks it never decreased optimal model size, whereas on dissimilar tasks it reduced optimal model size for most activation functions.
  > On the dissimilar tasks experiment, dropout improved performance but reduced the size of the optimal model for most of the activation functions, and on the other task pairs, it occasionally had no effect on the optimal model size.
- **`C4`** [Section 'Discussion' (sec:discussion)]: Activation function rankings vary substantially across task pairs and tradeoff points; hard LWTA is not generally resistant to catastrophic forgetting and is never the leftmost point on any of the three task pairs.
  > On the similar task pair, LWTA with SGD is the worst of all eight methods we considered, in terms of best performance on the new task, best performance on the old task, and in terms of attaining points close to the origin of the possibilities frontier plot.
- **`C5`** [Section 'Introduction' (sec:introduction) & Section 'Discussion' (sec:discussion)]: When trained with dropout, maxout is the only activation function that consistently appears on the lower-left possibilities frontier across all three task pairs.
  > This is the only method that appears on the lower-left frontier of the performance tradeoff plots for all three task pairs we considered.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
