# Audit Report: Multi-task Learning Using Uncertainty to Weigh Losses for Scene Geometry and Semantics

## Executive Summary

- **Paper ID:** `10_1109_cvpr_2018_00781_86a8397834`
- **Status:** `in_review`
- **Authors:** Roberto Cipolla, Yarin Gal, Alex Kendall
- **Year:** 2018
- **Venue:** IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings - IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/cvpr.2018.00781`
- **arXiv ID:** `1705.07115`
- **Paper Type:** `methodological`
- **Identification Strategy:** No causal identification strategy; controlled CityScapes benchmark experiments comparing learned homoscedastic-uncertainty loss weighting against single-task models, an unweighted sum of losses, and fixed/grid-searched task weights at Tiny CityScapes validation resolution and at full resolution on the CityScapes test set
- **Generated At:** 2026-12-17 23:22:38 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 3 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 3 |
| Total Tickets | 6 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | medium: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 3.2, Equations (7) and (10); Abstract]: The proposed multi-task loss (Eq. 7 for two regression outputs and Eq. 10 for a combined regression-classification model) learns task weights from homoscedastic task uncertainty, weighting each task loss by its inverse variance with log-variance regulariser terms, rather than using fixed hand-tuned weights.
  > We propose a principled approach to multi-task deep learning
- **`C2`** [Section 5.1 and Table 1 (Tiny CityScapes validation)] (Tables: table_1): On Tiny CityScapes validation (128 x 256, 50,000 iterations), 3-task uncertainty weighting improves all three tasks over single-task models (segmentation IoU 59.4% to 63.4%; instance mean error 4.61 to 3.50 px; inverse-depth mean error 0.640 to 0.522 px) and over the unweighted sum of losses (50.1%, 3.79 px, 0.592) and approximately optimal fixed weights 0.89/0.01/0.10 (62.8%, 3.61 px, 0.549).
  > using our method we improve classification results from 59.4% to 63.4%.
- **`C3`** [Section 2, Figure 2(a)-(b) (Tiny CityScapes, 128 x 256, learning rate 0.01 for the weighting sweep)]: In pairwise Figure 2 experiments on Tiny CityScapes, learned uncertainty weights beat the best fixed grid-searched weights on both tasks jointly: for semantic segmentation plus depth, IoU 62.7% and depth error 0.533 versus best fixed IoU 60.4% and best fixed depth error 0.573 (attained at different fixed weights); for instance plus depth, errors 3.54 px and 0.539 versus best fixed 3.83 px and 0.600 (also at different fixed weights).
  > task uncertainty weights can even perform better compared
- **`C4`** [Section 5.1 and Table 2 (full-resolution CityScapes test)] (Tables: table_2): On the full-resolution CityScapes test set (1024 x 2048), a single multi-task model is reported as the first to cover semantic segmentation, instance segmentation and depth/disparity jointly; it beats the prior joint semantic+instance method of Uhrig et al. (IoU class 78.5 vs 64.3; instance AP 21.6 vs 8.9) and reports disparity mean/RMS error 2.92/5.88 px, but trails single-task specialists on their own tasks (DeepLabV3 IoU class 81.3; Mask R-CNN AP 26.2 and AP 50% 49.9 vs 21.6 and 39.0), with the paper noting comparisons are not entirely fair because many methods use ensembles or different training data.
  > is the first model which completes all three tasks with a single model.
- **`C5`** [Section 5.1, Appendix B, and Figures 6-7]: The task-uncertainty parameters are reported as robust to initialisation, converging to the same minima from initial log-variance values from -2.0 to 5.0 within about 100 iterations while the network needs 30,000+ iterations, and they evolve dynamically during full-resolution training to final variances of 0.075 (semantic segmentation), 3.25 (instance segmentation) and 20.4 (depth), i.e. an effective weighting of 43:0.16:1 for semantic:instance:depth.
  > of 0.075, 3.25 and 20.4, which results in effective weighting

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_22e1dfb505ad` | `table_math` | `MEDIUM` | table:table_1 | expected 100% | 359.40% | Percentage column 'Segmentation' in table_1 sums to 359.40% instead of 100% (tolerance ±0.30%). (`Column 'Segmentation' percentages (6 rows)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [HIGH] Final effective weighting ratio swaps instance and depth variances (`tkt_5e793d7214b0`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Appendix B lists the 500-iteration variances in semantic, instance, depth order and correctly converts 0.60, 62.5 and 13.5 into about 23:0.22:1. It then lists final variances 0.075, 3.25 and 20.4 and says they give 43:0.16:1 for semantic:instance:depth; Section 5.1 repeats this as 43:1:0.16 for semantic:depth:instance. Using the paper's own rule for that paragraph - losses weighted by the inverse uncertainty - the final numbers in the established order give 272:6.28:1, not 43:0.16:1. The claimed ratio is exactly what results if the instance and depth final variances are swapped. So the text cannot be relied on for whether the instance loss ended up weighted about six times the depth loss or about one-sixth of it, a roughly 39-fold difference in that relative weight.

**Evidence Anchors:**
- **Location:** Appendix B, Further Analysis (`appendix`, file `parsed/paper.md`)
> the model estimates task variance of 0.60, 62.5 and 13.5 for
- **Location:** Appendix B, Further Analysis (`appendix`, file `parsed/paper.md`)
> semantic segmentation, instance segmentation and depth re-gression, respectively. Becuase the losses are weighted by
- **Location:** Appendix B, Further Analysis (`appendix`, file `parsed/paper.md`)
> weighting ratio of approximately 23 : 0.22 : 1 between semantics, instance and depth, respectively. At the conclusion of training, the three tasks have uncertainty estimates
- **Location:** Appendix B, Further Analysis (`appendix`, file `parsed/paper.md`)
> of 0.075, 3.25 and 20.4, which results in effective weighting
- **Location:** Appendix B, Further Analysis (`appendix`, file `parsed/paper.md`)
> between the tasks of 43: 0.16 : 1.
- **Location:** Section 5.1, Model Analysis (`text`, file `parsed/paper.md`)
> with the ratio 43 : 1 : 0.16 for semantic segmentation, depth
- **Location:** Section 5.1, Model Analysis (`text`, file `parsed/paper.md`)
> regression and instance segmentation, respectively.

**Math / Logic Trace:**

Inverse-variance weights at 500 iterations: 1/0.60=1.6667, 1/62.5=0.016, 1/13.5=0.07407; normalised by depth this is 22.5:0.216:1, matching the paper's 23:0.22:1 and confirming the paper is using pure inverse variance in this paragraph. Final variances in the same semantic:instance:depth order give weights 1/0.075=13.333, 1/3.25=0.3077, 1/20.4=0.04902; normalised by depth: 13.333/0.04902=272.0 and 0.3077/0.04902=6.277, i.e. 272:6.28:1, not 43:0.16:1. Swapping only the instance and depth variances (instance 20.4, depth 3.25) gives weights 13.333, 0.04902, 0.3077, normalised by depth: 43.33:0.159:1, exactly the claimed ratio. Hence at least one of the variance assignment or the ratio/order is misreported in the text; the two cannot both be correct under the order established in the preceding sentences.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Appendix B lists the 500-iteration variances in semantic, instance, depth order and correctly converts 0.60, 62.5 and 13.5 into about 23:0.22:1. It then lists final variances 0.075, 3.25 and 20.4 and says they give 43:0.16:1 for semantic:instance:depth; Section 5.1 repeats this as 43:1:0.16 for semantic:depth:instance. Using the paper's own rule for that paragraph - losses weighted by the inverse uncertainty - the final numbers in the established order give 272:6.28:1, not 43:0.16:1. The claimed ratio is exactly what results if the instance and depth final variances are swapped. So the text cannot be relied on for whether the instance loss ended up weighted about six times the depth loss or about one-sixth of it, a roughly 39-fold difference in that relative weight.
  - **Anchor (Appendix B, Further Analysis, `appendix`, `parsed/paper.md`):**
    > the model estimates task variance of 0.60, 62.5 and 13.5 for
  - **Anchor (Appendix B, Further Analysis, `appendix`, `parsed/paper.md`):**
    > semantic segmentation, instance segmentation and depth re-gression, respectively. Becuase the losses are weighted by
  - **Anchor (Appendix B, Further Analysis, `appendix`, `parsed/paper.md`):**
    > weighting ratio of approximately 23 : 0.22 : 1 between semantics, instance and depth, respectively. At the conclusion of training, the three tasks have uncertainty estimates
  - **Anchor (Appendix B, Further Analysis, `appendix`, `parsed/paper.md`):**
    > of 0.075, 3.25 and 20.4, which results in effective weighting
  - **Anchor (Appendix B, Further Analysis, `appendix`, `parsed/paper.md`):**
    > between the tasks of 43: 0.16 : 1.
  - **Anchor (Section 5.1, Model Analysis, `text`, `parsed/paper.md`):**
    > with the ratio 43 : 1 : 0.16 for semantic segmentation, depth
  - **Anchor (Section 5.1, Model Analysis, `text`, `parsed/paper.md`):**
    > regression and instance segmentation, respectively.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed with the paragraph's own pure inverse-variance rule: the 500-iteration variances 0.60, 62.5, 13.5 in semantic/instance/depth order give 22.5:0.216:1, matching the paper's 23:0.22:1 and confirming both the order and the arithmetic rule used in Appendix B. The final variances listed next, 0.075, 3.25, 20.4, in that established order give 272.0:6.28:1 (and 544:6.28:1 if Eq. (10)'s 1/2 regression factors are applied), not the claimed 43:0.16:1. Swapping only the instance and depth final variances gives 43.33:0.159:1, exactly the claimed ratio, and Section 5.1 repeats the same ratio as 43:1:0.16 for semantic/depth/instance. No footnote, appendix text, or figure caption in the paper resolves which assignment is correct. At least one of the variance assignment or the ratio/order is therefore misreported, leaving a roughly 39-fold ambiguity in the instance-versus-depth relative weight. The flaw is confirmed on the paper's own numbers.
  - **Anchor (Appendix B, Further Analysis, `appendix`, `parsed/paper.md`):**
    > the model estimates task variance of 0.60, 62.5 and 13.5 for
  - **Anchor (Appendix B, Further Analysis, `appendix`, `parsed/paper.md`):**
    > semantic segmentation, instance segmentation and depth re-gression, respectively. Becuase the losses are weighted by
  - **Anchor (Appendix B, Further Analysis, `appendix`, `parsed/paper.md`):**
    > weighting ratio of approximately 23 : 0.22 : 1 between semantics, instance and depth, respectively. At the conclusion of training, the three tasks have uncertainty estimates
  - **Anchor (Appendix B, Further Analysis, `appendix`, `parsed/paper.md`):**
    > of 0.075, 3.25 and 20.4, which results in effective weighting
  - **Anchor (Appendix B, Further Analysis, `appendix`, `parsed/paper.md`):**
    > between the tasks of 43: 0.16 : 1.
  - **Anchor (Section 5.1, Model Analysis, `text`, `parsed/paper.md`):**
    > with the ratio 43 : 1 : 0.16 for semantic segmentation, depth
  - **Anchor (Section 5.1, Model Analysis, `text`, `parsed/paper.md`):**
    > regression and instance segmentation, respectively.

### [HIGH] Classification term in Equation (10) is uncontrolled and only exact at variance 1 (`tkt_73e6d0f0cedf`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.2 defines the classification probability by scaling the network output by 1/sigma^2 (Equation 8) and writes the exact log-probability (Equation 9). Equation (10) then replaces the exact scaled-softmax loss with unscaled cross-entropy divided by sigma^2 plus log(sigma). The paper acknowledges this uses a simplifying assumption that becomes an equality only when sigma^2 tends to 1, and says it helps empirically. But the reported final semantic variance is 0.075, far from 1, and at that value the replacement is not close to the exact scaled-softmax loss in general: for a simple three-class example it changes both the loss value and the gradient used for training by a large factor. The resulting objective may be a useful heuristic, but the derivation in the paper does not establish it as a principled consequence of the stated classification likelihood, despite the text calling the construction principled and well-founded.

**Evidence Anchors:**
- **Location:** Section 3.2, Multi-task likelihoods (`text`, file `parsed/paper.md`)
> likelihood to squash a scaled version of the model output
- **Location:** Section 3.2, Multi-task likelihoods (`text`, file `parsed/paper.md`)
> which becomes an equality
- **Location:** Section 3.2, Multi-task likelihoods (`text`, file `parsed/paper.md`)
> when σ2 →1. This has the advantage of simplifying the
- **Location:** Section 3.2, Multi-task likelihoods (`text`, file `parsed/paper.md`)
> optimisation objective, as well as empirically improving re-sults.
- **Location:** Section 3.2, Multi-task likelihoods (`text`, file `parsed/paper.md`)
> principled and well-founded way. This loss is smoothly differentiable, and is well formed such that the task weights
- **Location:** Appendix B, Further Analysis (`appendix`, file `parsed/paper.md`)
> of 0.075, 3.25 and 20.4, which results in effective weighting

**Math / Logic Trace:**

Exact scaled-softmax loss for true class c: -log Softmax(f/sigma^2)_c = -f_c/sigma^2 + log sum_j exp(f_j/sigma^2). Equation (10) classification part: CE(f)/sigma^2 + log(sigma), where CE(f) is cross-entropy of the unscaled logits. These coincide at sigma^2=1 (and log sigma=0), the equality case the paper states. Counterexample in the script: logits [0.5,0.2,0.0], true class 0, sigma^2=0.075 (the reported final semantic variance). Exact loss = 0.019399; Equation (10) part = 10.082020; difference = 10.062622. Gradients wrt logits also differ materially: exact [-0.256159,0.239517,0.016642] versus Equation (10) [-7.653166,4.207971,3.445195]. So the approximation error is not a small constant and changes the training signal; no error bound is given, and the learned value is far from the equality point sigma^2=1.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.2 defines the classification probability by scaling the network output by 1/sigma^2 (Equation 8) and writes the exact log-probability (Equation 9). Equation (10) then replaces the exact scaled-softmax loss with unscaled cross-entropy divided by sigma^2 plus log(sigma). The paper acknowledges this uses a simplifying assumption that becomes an equality only when sigma^2 tends to 1, and says it helps empirically. But the reported final semantic variance is 0.075, far from 1, and at that value the replacement is not close to the exact scaled-softmax loss in general: for a simple three-class example it changes both the loss value and the gradient used for training by a large factor. The resulting objective may be a useful heuristic, but the derivation in the paper does not establish it as a principled consequence of the stated classification likelihood, despite the text calling the construction principled and well-founded.
  - **Anchor (Section 3.2, Multi-task likelihoods, `text`, `parsed/paper.md`):**
    > likelihood to squash a scaled version of the model output
  - **Anchor (Section 3.2, Multi-task likelihoods, `text`, `parsed/paper.md`):**
    > which becomes an equality
  - **Anchor (Section 3.2, Multi-task likelihoods, `text`, `parsed/paper.md`):**
    > when σ2 →1. This has the advantage of simplifying the
  - **Anchor (Section 3.2, Multi-task likelihoods, `text`, `parsed/paper.md`):**
    > optimisation objective, as well as empirically improving re-sults.
  - **Anchor (Section 3.2, Multi-task likelihoods, `text`, `parsed/paper.md`):**
    > principled and well-founded way. This loss is smoothly differentiable, and is well formed such that the task weights
  - **Anchor (Appendix B, Further Analysis, `appendix`, `parsed/paper.md`):**
    > of 0.075, 3.25 and 20.4, which results in effective weighting
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** The paper does disclose a simplifying assumption and states equality when sigma^2 tends to 1, but that disclosure does not address the magnitude of the error at the learned value. Independently recomputed for logits [0.5, 0.2, 0.0] with true class 0: at variance 1.0 the exact scaled-softmax loss and the Equation (10) part coincide at 0.853287; at the reported final semantic variance 0.075 the exact loss is 0.019399 versus 10.082020 for Equation (10), a difference of 10.062622, and the logit gradients differ materially (exact approx. [-0.256159, 0.239517, 0.016642] versus Equation (10) [-7.653166, 4.207971, 3.445195]). No discussion, footnote, or appendix bounds this approximation error or explains why the learned variance far from 1 preserves the derivation, while the text calls the construction principled and well-founded. The Equation (10) objective may be a useful heuristic and this does not by itself overturn the empirical tables, but it is not established as a principled consequence of the exact scaled-softmax likelihood in Equations (8)-(9). The narrow derivation flaw is confirmed.
  - **Anchor (Section 3.2, Multi-task likelihoods, `text`, `parsed/paper.md`):**
    > likelihood to squash a scaled version of the model output
  - **Anchor (Section 3.2, Multi-task likelihoods, `text`, `parsed/paper.md`):**
    > which becomes an equality
  - **Anchor (Section 3.2, Multi-task likelihoods, `text`, `parsed/paper.md`):**
    > when σ2 →1. This has the advantage of simplifying the
  - **Anchor (Section 3.2, Multi-task likelihoods, `text`, `parsed/paper.md`):**
    > optimisation objective, as well as empirically improving re-sults.
  - **Anchor (Section 3.2, Multi-task likelihoods, `text`, `parsed/paper.md`):**
    > principled and well-founded way. This loss is smoothly differentiable, and is well formed such that the task weights
  - **Anchor (Appendix B, Further Analysis, `appendix`, `parsed/paper.md`):**
    > of 0.075, 3.25 and 20.4, which results in effective weighting

### [MEDIUM] Regression derivation assumes squared errors, but experiments specify absolute-error losses (`tkt_85e0ed03a356`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Equations (5)-(7) derive the regression weighting from a Gaussian likelihood and define the regression losses as squared distances, ||y - f(x)||^2. Section 4 then specifies different losses for the two regression tasks actually trained: instance vectors are trained with an averaged L1 loss and inverse depth is trained with an L1 loss. The paper does not derive the corresponding Laplace (absolute-error) version or adjust the coefficients. Putting an L1 loss into the Gaussian formula changes the optimum compared with the proper Laplace likelihood (by a factor of two in effective weight in the scalar case, with a different log-term coefficient). The qualitative idea - weight inversely to a learned scale, with a log penalty - survives, so this does not by itself overturn the reported performance tables, but the exact derived coefficients do not follow for the losses specified for the experiments.

**Evidence Anchors:**
- **Location:** Section 3.2, Multi-task likelihoods (`text`, file `parsed/paper.md`)
> each following a Gaussian distribution:
- **Location:** Section 3.2, Multi-task likelihoods (`text`, file `parsed/paper.md`)
> Where we wrote L1(W) = ||y1 −f W(x)||2 for the loss of
- **Location:** Section 3.2, Multi-task likelihoods (`text`, file `parsed/paper.md`)
> for a Gaussian likelihood (or similarly for a Laplace likelihood) with σ the model’s observation noise parameter –
- **Location:** Section 4, Scene Understanding Model (`text`, file `parsed/paper.md`)
> We train this regression with an L1 loss using ground truth
- **Location:** Section 4, Scene Understanding Model (`text`, file `parsed/paper.md`)
> Depth Regression. We train with supervised labels using pixel-wise metric inverse depth using a L1 loss function:

**Math / Logic Trace:**

Gaussian form in Equation (7) for a regression loss L: L/(2 sigma^2) + log(sigma). If L is instead a mean absolute error A, minimising over sigma gives sigma^2=A and effective weight 1/(2A)=1/(2A). Proper Laplace likelihood for scalar errors with scale b has averaged negative log-likelihood A/b + log(2b); minimising over b gives b=A and effective weight 1/A. Ratio = 2 for every A>0, shown numerically in the script for A=0.5, 2.0 and 5.0 (paper-form weights 1.0, 0.25, 0.10 versus Laplace weights 2.0, 0.50, 0.20). The log term also differs: Gaussian form has log(sigma) with sigma^2=A, Laplace form has log(2b) with b=A. Hence the squared-error derivation does not yield the coefficients for the L1 losses specified in Section 4 without an unstated adjustment.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Equations (5)-(7) derive the regression weighting from a Gaussian likelihood and define the regression losses as squared distances, ||y - f(x)||^2. Section 4 then specifies different losses for the two regression tasks actually trained: instance vectors are trained with an averaged L1 loss and inverse depth is trained with an L1 loss. The paper does not derive the corresponding Laplace (absolute-error) version or adjust the coefficients. Putting an L1 loss into the Gaussian formula changes the optimum compared with the proper Laplace likelihood (by a factor of two in effective weight in the scalar case, with a different log-term coefficient). The qualitative idea - weight inversely to a learned scale, with a log penalty - survives, so this does not by itself overturn the reported performance tables, but the exact derived coefficients do not follow for the losses specified for the experiments.
  - **Anchor (Section 3.2, Multi-task likelihoods, `text`, `parsed/paper.md`):**
    > each following a Gaussian distribution:
  - **Anchor (Section 3.2, Multi-task likelihoods, `text`, `parsed/paper.md`):**
    > Where we wrote L1(W) = ||y1 −f W(x)||2 for the loss of
  - **Anchor (Section 3.2, Multi-task likelihoods, `text`, `parsed/paper.md`):**
    > for a Gaussian likelihood (or similarly for a Laplace likelihood) with σ the model’s observation noise parameter –
  - **Anchor (Section 4, Scene Understanding Model, `text`, `parsed/paper.md`):**
    > We train this regression with an L1 loss using ground truth
  - **Anchor (Section 4, Scene Understanding Model, `text`, `parsed/paper.md`):**
    > Depth Regression. We train with supervised labels using pixel-wise metric inverse depth using a L1 loss function:
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Equations (5)-(7) derive the regression term for a Gaussian with squared loss L=||y-f(x)||^2, whereas Section 4 specifies L1 losses for both regression tasks actually trained (instance vectors and inverse depth). The single parenthetical 'similarly for a Laplace likelihood' gives no Laplace formula or adjusted coefficients anywhere in the paper. Independently checked in the scalar averaged-absolute-error case: plugging mean absolute error A into the Gaussian form A/(2 sigma^2)+log sigma gives optimum sigma^2=A and effective weight 1/(2A), while the proper Laplace form A/b+log(2b) gives b=A and weight 1/A, a factor of two for every A>0 (e.g. A=0.5, 2.0, 5.0 give paper weights 1.0, 0.25, 0.10 versus Laplace weights 2.0, 0.50, 0.20), with a different log term. The common factor leaves the two regression tasks' relative weight unchanged and the qualitative inverse-scale idea survives, so impact is minor and the performance tables are not overturned, but the exact derived coefficients do not follow for the L1 losses used in the experiments. The narrow flaw is confirmed.
  - **Anchor (Section 3.2, Multi-task likelihoods, `text`, `parsed/paper.md`):**
    > each following a Gaussian distribution:
  - **Anchor (Section 3.2, Multi-task likelihoods, `text`, `parsed/paper.md`):**
    > Where we wrote L1(W) = ||y1 −f W(x)||2 for the loss of
  - **Anchor (Section 3.2, Multi-task likelihoods, `text`, `parsed/paper.md`):**
    > for a Gaussian likelihood (or similarly for a Laplace likelihood) with σ the model’s observation noise parameter –
  - **Anchor (Section 4, Scene Understanding Model, `text`, `parsed/paper.md`):**
    > We train this regression with an L1 loss using ground truth
  - **Anchor (Section 4, Scene Understanding Model, `text`, `parsed/paper.md`):**
    > Depth Regression. We train with supervised labels using pixel-wise metric inverse depth using a L1 loss function:


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (3)

### [MEDIUM] Figure 2 learning rate contradicts Appendix A.1 for all experiments (`tkt_774a75ec85b9`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Figure 2 says all of its models were trained with a learning rate of 0.01, while Appendix A.1 says that for all experiments the initial learning rate was 2.5 x 10^-3. These cannot both describe the same runs, and the runs are the same: the single-task values and the learned two-task values in Figure 2 (for example 62.7 and 0.533, and 3.54 and 0.539) are exactly the values reused in Table 1. A reader therefore cannot tell which training setting produced the Table 1 and Figure 2 comparisons. This hurts being able to reproduce the work, although it does not by itself change the ranking of the reported scores.

**Evidence Anchors:**
- **Location:** Figure 2 caption (`text`, file `parsed/paper.md`)
> between each task, we observe improved performance for both tasks. All models were trained with a learning rate of 0.01 with the
- **Location:** Figure 2 caption (`text`, file `parsed/paper.md`)
> respective weightings applied to the losses using the loss function in (1). Results are shown using the Tiny CityScapes validation dataset
- **Location:** Table 1, 2-task uncertainty weighting row for segmentation and depth (`table`, file `parsed/paper.md`)
> | 2 task uncertainty weighting | ✓ |  | ✓ | 62.7% | - | 0.533 |
- **Location:** Table 1, 2-task uncertainty weighting row for instance and depth (`table`, file `parsed/paper.md`)
> | 2 task uncertainty weighting |  | ✓ | ✓ | - | 3.54 | 0.539 |
- **Location:** Appendix A.1 Optimisation (`appendix`, file `parsed/paper.md`)
> For all experiments, we use an initial learning rate
- **Location:** Appendix A.1 Optimisation (`appendix`, file `parsed/paper.md`)
> of 2.5 × 10−3 and polynomial learning rate decay (1 −

**Math / Logic Trace:**

Figure 2 caption states a learning rate of 0.01 for all models in Figure 2. Appendix A.1 states an initial learning rate of 2.5 x 10^-3 = 0.0025 for all experiments. 0.01 / 0.0025 = 4.0, so the two statements differ by a factor of four and are not equal. Identity of the shared runs is shown by matching values: Figure 2 learned segmentation+depth 62.7% IoU and 0.533 depth error equals the Table 1 two-task row 62.7% and 0.533, and Figure 2 learned instance+depth 3.54 px and 0.539 equals the Table 1 two-task row 3.54 px and 0.539. At least one of the two protocol statements therefore misdescribes the Table 1 / Figure 2 runs.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Figure 2 says all of its models were trained with a learning rate of 0.01, while Appendix A.1 says that for all experiments the initial learning rate was 2.5 x 10^-3. These cannot both describe the same runs, and the runs are the same: the single-task values and the learned two-task values in Figure 2 (for example 62.7 and 0.533, and 3.54 and 0.539) are exactly the values reused in Table 1. A reader therefore cannot tell which training setting produced the Table 1 and Figure 2 comparisons. This hurts being able to reproduce the work, although it does not by itself change the ranking of the reported scores.
  - **Anchor (Figure 2 caption, `text`, `parsed/paper.md`):**
    > between each task, we observe improved performance for both tasks. All models were trained with a learning rate of 0.01 with the
  - **Anchor (Figure 2 caption, `text`, `parsed/paper.md`):**
    > respective weightings applied to the losses using the loss function in (1). Results are shown using the Tiny CityScapes validation dataset
  - **Anchor (Table 1, 2-task uncertainty weighting row for segmentation and depth, `table`, `parsed/paper.md`):**
    > | 2 task uncertainty weighting | ✓ |  | ✓ | 62.7% | - | 0.533 |
  - **Anchor (Table 1, 2-task uncertainty weighting row for instance and depth, `table`, `parsed/paper.md`):**
    > | 2 task uncertainty weighting |  | ✓ | ✓ | - | 3.54 | 0.539 |
  - **Anchor (Appendix A.1 Optimisation, `appendix`, `parsed/paper.md`):**
    > For all experiments, we use an initial learning rate
  - **Anchor (Appendix A.1 Optimisation, `appendix`, `parsed/paper.md`):**
    > of 2.5 × 10−3 and polynomial learning rate decay (1 −

### [MEDIUM] Significance language for Table 1 comparisons is unsupported by single-run results (`tkt_ee16703adf4a`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 5.1 calls the multi-task results significantly better, and says even the approximately optimal fixed weights perform worse than the proposed method. But Table 1 and Figure 2 each show only one value per model, with no repeat runs, no spread across runs, and no statistical test. Against the approximately optimal fixed weights the margins are small: segmentation is higher by only 0.60 percentage points (62.8% to 63.4%), instance error is lower by 0.11 px (3.61 to 3.50), and depth error is lower by 0.027 px (0.549 to 0.522). Without any measure of run-to-run variation, those small margins over the fixed-weight baseline cannot be established as a reliable or significant superiority, even though the larger gains over single-task models are clear in the reported numbers.

**Evidence Anchors:**
- **Location:** Section 5.1 Model Analysis (`text`, file `parsed/paper.md`)
> significantly better performing results than individual task
- **Location:** Section 5.1 Model Analysis (`text`, file `parsed/paper.md`)
> models. For example, using our method we improve classification results from 59.4% to 63.4%.
- **Location:** Section 5.1 Model Analysis (`text`, file `parsed/paper.md`)
> of tasks as it requires an expensive grid search over parameters. However, even these weights perform worse compared with our proposed method. Figure 2 shows that using
- **Location:** Table 1, Approx. optimal weights row (`table`, file `parsed/paper.md`)
> | Approx. optimal weights | 0.89 | 0.01 | 0.1 | 62.8% | 3.61 | 0.549 |
- **Location:** Table 1, 3-task uncertainty weighting row (`table`, file `parsed/paper.md`)
> | 3 task uncertainty weighting | ✓ | ✓ | ✓ | 63.4% | 3.50 | 0.522 |

**Math / Logic Trace:**

The paper's own Table 1 values give, for the three-task model versus the approximately optimal fixed weights: IoU 63.4 - 62.8 = 0.60 percentage points, i.e. 0.60/62.8 = 0.96% relative; instance error improvement 3.61 - 3.50 = 0.11 px, i.e. 3.05% relative; depth error improvement 0.549 - 0.522 = 0.027 px, i.e. 4.92% relative. Table 1 and Figure 2 report a single point estimate for each configuration, and Section 5.1 and the Table 1 / Figure 2 captions report no repeats, seeds, standard deviations, standard errors, confidence intervals or significance test for these comparisons. A significance claim (and a reliable 'worse/better' ordering over the fixed-weight baseline) cannot be computed from one run per configuration with no measure of variability; the large gaps versus single-task models (IoU +4.0 points, instance 1.11 px lower, depth 0.118 px lower) remain descriptively present, so this weakens rather than overturns the main single-task comparison.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 5.1 calls the multi-task results significantly better, and says even the approximately optimal fixed weights perform worse than the proposed method. But Table 1 and Figure 2 each show only one value per model, with no repeat runs, no spread across runs, and no statistical test. Against the approximately optimal fixed weights the margins are small: segmentation is higher by only 0.60 percentage points (62.8% to 63.4%), instance error is lower by 0.11 px (3.61 to 3.50), and depth error is lower by 0.027 px (0.549 to 0.522). Without any measure of run-to-run variation, those small margins over the fixed-weight baseline cannot be established as a reliable or significant superiority, even though the larger gains over single-task models are clear in the reported numbers.
  - **Anchor (Section 5.1 Model Analysis, `text`, `parsed/paper.md`):**
    > significantly better performing results than individual task
  - **Anchor (Section 5.1 Model Analysis, `text`, `parsed/paper.md`):**
    > models. For example, using our method we improve classification results from 59.4% to 63.4%.
  - **Anchor (Section 5.1 Model Analysis, `text`, `parsed/paper.md`):**
    > of tasks as it requires an expensive grid search over parameters. However, even these weights perform worse compared with our proposed method. Figure 2 shows that using
  - **Anchor (Table 1, Approx. optimal weights row, `table`, `parsed/paper.md`):**
    > | Approx. optimal weights | 0.89 | 0.01 | 0.1 | 62.8% | 3.61 | 0.549 |
  - **Anchor (Table 1, 3-task uncertainty weighting row, `table`, `parsed/paper.md`):**
    > | 3 task uncertainty weighting | ✓ | ✓ | ✓ | 63.4% | 3.50 | 0.522 |

### [LOW] Table 1 caption overstates three-task improvement over all two-task pairs (`tkt_f03f8e08f064`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Table 1 caption says there is an improvement when training on all three tasks compared with all pairs of tasks alone. That is not true for every score: the two-task segmentation-plus-instance model has an instance mean error of 3.42 px, while the three-task model has 3.50 px, so the three-task model is worse on that task by 0.08 px (about 2.3%). The three-task model still beats the single-task models and the fixed-weight baselines, so this is a caption overstatement rather than a reversal of the main result.

**Evidence Anchors:**
- **Location:** Table 1 caption (`text`, file `parsed/paper.md`)
> weighted losses. Additionally, we observe an improvement when training on all three tasks (3 × ✓) using our multi-task loss, compared
- **Location:** Table 1 caption (`text`, file `parsed/paper.md`)
> with all pairs of tasks alone (denoted by 2 × ✓). This shows that our loss function can automatically learn a better performing weighting
- **Location:** Table 1, 2-task uncertainty weighting row for segmentation and instance (`table`, file `parsed/paper.md`)
> | 2 task uncertainty weighting | ✓ | ✓ |  | 61.0% | 3.42 | - |
- **Location:** Table 1, 3-task uncertainty weighting row (`table`, file `parsed/paper.md`)
> | 3 task uncertainty weighting | ✓ | ✓ | ✓ | 63.4% | 3.50 | 0.522 |

**Math / Logic Trace:**

Table 1 caption claims an improvement for all three tasks compared with all pairs. For the segmentation+instance pair, Table 1 reports Instance Mean Error 3.42 px. For the three-task model Table 1 reports 3.50 px. Lower is better, and 3.50 - 3.42 = 0.08 px, which is a worsening of 0.08/3.42 = 2.34%. Hence the universal caption claim has a direct counterexample in the paper's own Table 1. The other pair comparisons do favour the three-task model, and the three-task model still improves over single-task models on all three tasks, so the impact is minor.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Table 1 caption says there is an improvement when training on all three tasks compared with all pairs of tasks alone. That is not true for every score: the two-task segmentation-plus-instance model has an instance mean error of 3.42 px, while the three-task model has 3.50 px, so the three-task model is worse on that task by 0.08 px (about 2.3%). The three-task model still beats the single-task models and the fixed-weight baselines, so this is a caption overstatement rather than a reversal of the main result.
  - **Anchor (Table 1 caption, `text`, `parsed/paper.md`):**
    > weighted losses. Additionally, we observe an improvement when training on all three tasks (3 × ✓) using our multi-task loss, compared
  - **Anchor (Table 1 caption, `text`, `parsed/paper.md`):**
    > with all pairs of tasks alone (denoted by 2 × ✓). This shows that our loss function can automatically learn a better performing weighting
  - **Anchor (Table 1, 2-task uncertainty weighting row for segmentation and instance, `table`, `parsed/paper.md`):**
    > | 2 task uncertainty weighting | ✓ | ✓ |  | 61.0% | 3.42 | - |
  - **Anchor (Table 1, 3-task uncertainty weighting row, `table`, `parsed/paper.md`):**
    > | 3 task uncertainty weighting | ✓ | ✓ | ✓ | 63.4% | 3.50 | 0.522 |


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
