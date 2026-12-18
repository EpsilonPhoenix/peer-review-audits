# Audit Report: Definitions, methods, and applications in interpretable machine learning

## Executive Summary

- **Paper ID:** `10_1073_pnas_1900654116_5b0dbcdd02`
- **Status:** `completed`
- **Authors:** W. James Murdoch, Chandan Singh, Karl Kumbier, Reza Abbasi-Asl, Bin Yu
- **Year:** 2019
- **Venue:** Proceedings of the National Academy of Sciences
- **Discipline:** Physical Sciences
- **DOI:** `10.1073/pnas.1900654116`
- **PMCID:** `PMC6825274`
- **arXiv ID:** `1901.04592`
- **Paper Type:** `review_survey`
- **Identification Strategy:** None - conceptual/narrative review and framework paper; no causal identification strategy, experiment, or new empirical estimation. Evidence consists of definitions (the PDR framework) and illustrative examples drawn from cited prior studies.
- **Generated At:** 2026-12-18 01:04:38 UTC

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

- **`C1`** [Abstract; Section 1A; Section 3]: Interpretable machine learning is defined as using machine-learning models to extract relevant knowledge about domain relationships in data, and interpretations should be evaluated with the Predictive, Descriptive, Relevant (PDR) framework: predictive accuracy, descriptive accuracy, and relevancy judged relative to a human audience.
  > We aim to address these concerns by defining interpretability in the context of machine learning
and introducing the Predictive, Descriptive, Relevant (PDR) framework for discussing interpretations. The PDR framework provides three overarching desiderata for evaluation: predictive accuracy, descriptive accuracy and relevancy, with relevancy judged relative to a human audience.
- **`C2`** [Section 2A; Section 3; Figure 2]: Model-based and post hoc interpretation methods both aim to increase descriptive accuracy, but only model-based methods (which constrain the model itself) affect predictive accuracy, whereas post hoc methods analyze an already-trained model and leave predictive accuracy unchanged.
  > post hoc and model-based methods aim to increase descriptive
accuracy, but only model-based affects the predictive accuracy.
- **`C3`** [Section 4 (introduction); Section 6B]: When a model-based interpretable model can achieve reasonable predictive accuracy and relevancy, it is preferable to a more complex black-box model interpreted post hoc, because model-based methods have high descriptive accuracy by construction.
  > Whenever
model-based interpretability can achieve reasonable predictive
accuracy and relevancy, by virtue of its high descriptive accuracy it is preferable to fitting a more complex model, and
relying upon post hoc interpretability.
- **`C4`** [Section 1 (Stability); Section 3A.1; Section 4A]: Stability is a prerequisite for trustworthy interpretations: parts of a model that are not stable to appropriate perturbations of the model or data should not be interpreted.
  > Stability can be helpful
in evaluating interpretation methods and is a prerequisite for
trustworthy interpretations. That is, one should not interpret
parts of a model which are not stable to appropriate perturbations to the model and data.
- **`C5`** [Section 6A.1]: Descriptive accuracy is generally very challenging to measure or quantify; the common fall-back of showing individual cherry-picked interpretations that seem reasonable yields evaluations that are limited and unfalsifiable.
  > descriptive accuracy is generally very challenging to measure
or quantify. As a fall-back, researchers often show individual,
cherry-picked, interpretations which seem “reasonable”. These
kinds of evaluations are limited and unfalsifiable.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
