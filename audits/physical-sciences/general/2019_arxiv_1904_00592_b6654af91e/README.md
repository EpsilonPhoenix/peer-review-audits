# Audit Report: ResUNet-a: a deep learning framework for semantic segmentation of remotely sensed data

## Executive Summary

- **Paper ID:** `arxiv_1904_00592_b6654af91e`
- **Status:** `in_review`
- **Authors:** Foivos I. Diakogiannis, François Waldner, Peter Caccetta, Chen Wu
- **Year:** 2019
- **Venue:** ISPRS Journal of Photogrammetry and Remote Sensing
- **Discipline:** Physical Sciences
- **DOI:** `10.1016/j.isprsjprs.2020.01.013`
- **arXiv ID:** `1904.00592`
- **Paper Type:** `methodological`
- **Identification Strategy:** Supervised deep-learning benchmark evaluation on the ISPRS Potsdam dataset (FoVx1 and FoVx4 patch versions) with fixed-hyperparameter ablation experiments; no causal identification strategy
- **Generated At:** 2026-12-18 01:04:11 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 8 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 3 |
| Total Tickets | 11 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Results and discussion: Comparison with other modeling frameworks; Table 5 (table_5)] (Tables: table_5, table_4): Best model ResUNet-a d7v2 cmtsk trained on FoVx1 achieves state-of-the-art Potsdam performance: average F1 92.9% over the five non-background classes and overall accuracy 91.5%, ranking 1st among the compared models in all classes.
  > Results show state-of-the-art performance with an average F1 score of 92.9% over all classes for our best model.
- **`C2`** [Performance evaluation of the proposed loss function (section on loss-function comparison, Fig. Dice_vs_TnmtD)]: The proposed Tanimoto loss with complement converges faster and to a higher MCC than the standard Dice loss for an identical model and hyperparameters on FoVx4: MCC 85.99 versus 80.72 at the same number of epochs.
  > the Tanimoto loss with complement achieves for the same number of epochs an $\mathrm{MCC} = 85.99$, while the Dice loss stagnates at $\mathrm{MCC}= 80.72$.
- **`C3`** [Architecture ablation study (FoVx1, fixed hyperparameters, Fig. Ablation_fig1 and PSP middle evaluation figure)]: Architecture ablation speeds convergence substantially: the baseline ResUNet needs approximately 120 epochs to reach the performance level that ResUNet-a cmtsk reaches at about epoch 40, with gains attributed incrementally to atrous convolutions, PSPPooling, and conditioned multitasking.
  > The baseline ResUNet requires approximately 120 epochs to achieve the same performance level that ResUNet-a - cmtsk achieves in epoch $\sim 40$.
- **`C4`** [Results and discussion: Performance of ResUNet-a on the FoV-times-4 dataset; Table 4 (table_4)] (Tables: table_4): Conditioned multitasking improves final FoVx4 segmentation over the single-task model, especially for Building, LowVeg and Tree (d6 Avg F1 91.6 to d6 cmtsk 91.9; LowVeg 86.4 to 87.4, Tree 85.8 to 88.1), while d7v1 mtsk and d7v1 cmtsk are nearly tied on Avg F1 (both 92.1).
  > The \resuneta d6 cmtsk model provides a significant performance boost over the single task \resuneta d6 model, for the classes ``Bulding'', ``LowVeg'' and ``Tree''.
- **`C5`** [Comparison with other modeling frameworks (note on averaging); Table 6 (table_6) confusion matrix for ResUNet-a cmtsk d7v2 FoVx1] (Tables: table_6, table_5): For the best FoVx1 model, the confusion matrix over test tiles (masks without boundaries) gives OA 91.5% and high per-class F1 for the five foreground classes, but Clutter/Background is poorly recovered (48.85% recall, F1 59.90) and is excluded from the reported average F1 while included in OA.
  > Note that the average F1-score was calculated using all classes except the ``Background'' class. The overall accuracy, for \resuneta, was calculated including the ``Background'' category.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 8)

### [HIGH] Conditioned multitasking final-gain claim is selectively supported in Table 4 (`tkt_e3ba103148f8`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 4 does not support calling conditioned multitasking a significant final improvement. On the FoV-times-4 data, d6 cmtsk improves Building, LowVeg and Tree over d6 by 0.5, 1.0 and 2.3 F1 points, but it loses 1.3 points on ImSurface and 0.5 on Car; reported average F1 rises only from 91.6 to 91.9 and overall accuracy is unchanged at 90.1. In the direct conditioned-versus-simple comparison, d7v1 cmtsk and d7v1 mtsk tie at 92.1 average F1 (overall accuracy 90.7 versus 90.6), with per-class changes between -0.2 and +0.2. No repeated runs or uncertainty are reported for these single table values, so the word significant is unsupported and the broader conclusion that conditioned multitasking improves final segmentation overstates a tie.

**Evidence Anchors:**
- **Location:** Results and discussion: Performance of ResUNet-a on the FoV-times-4 dataset (`text`)
> The \resuneta d6 cmtsk model provides a significant performance boost over the single task \resuneta d6 model, for the classes ``Bulding'', ``LowVeg'' and ``Tree''.
- **Location:** Table 4 (`table`)
> | \resuneta d6 | (FoV$\times$4) | 92.7 | 97.1 | 86.4 | 85.8 | 95.8 | 91.6 | 90.1 |
- **Location:** Table 4 (`table`)
> | \resuneta d6 cmtsk | (FoV$\times$4) | 91.4 | {\bf 97.6} | 87.4 | 88.1 | 95.3 | 91.9 | 90.1 |
- **Location:** Table 4 (`table`)
> | \resuneta d7v1 mtsk | (FoV$\times$4) | 92.9 | 97.2 | 86.8 | 87.4 | 96.0 | 92.1 | 90.6 |
- **Location:** Table 4 (`table`)
> | \resuneta d7v1 cmtsk | (FoV$\times$4) | 92.9 | 97.2 | 87.0 | 87.5 | 95.8 | 92.1 | 90.7 |
- **Location:** Conclusions (`text`)
> We show experimentally that the conditioned multitasking improves the performance of the inferred semantic segmentation classes.

**Math / Logic Trace:**

From Table 4 FoV-times-4 rows: d6 cmtsk minus d6 per class = ImSurface -1.3, Building +0.5, LowVeg +1.0, Tree +2.3, Car -0.5; reported average F1 change = 91.9-91.6 = +0.3 and reported overall accuracy change = 90.1-90.1 = 0.0. The three classes named in the text are the positive classes, while the other two classes decline and are not mentioned. For the direct conditioned-versus-simple test, d7v1 cmtsk minus d7v1 mtsk per class = 0.0, 0.0, +0.2, +0.1, -0.2; reported average F1 change = 92.1-92.1 = 0.0 and overall accuracy change = +0.1. Recomputing averages from the rounded per-class entries gives 91.56 for d6 and 91.96 for d6 cmtsk, a +0.40 difference consistent within rounding with the reported +0.3, so the issue is not Table 4 average arithmetic. Each cell is a single reported value with no repeats, standard error or test, so differences of 0.0 to 0.5 points, and a tie in the direct comparison, cannot support the word significant or a general final-performance improvement claim.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 4 does not support calling conditioned multitasking a significant final improvement. On the FoV-times-4 data, d6 cmtsk improves Building, LowVeg and Tree over d6 by 0.5, 1.0 and 2.3 F1 points, but it loses 1.3 points on ImSurface and 0.5 on Car; reported average F1 rises only from 91.6 to 91.9 and overall accuracy is unchanged at 90.1. In the direct conditioned-versus-simple comparison, d7v1 cmtsk and d7v1 mtsk tie at 92.1 average F1 (overall accuracy 90.7 versus 90.6), with per-class changes between -0.2 and +0.2. No repeated runs or uncertainty are reported for these single table values, so the word significant is unsupported and the broader conclusion that conditioned multitasking improves final segmentation overstates a tie.
  - **Anchor (Results and discussion: Performance of ResUNet-a on the FoV-times-4 dataset, `text`):**
    > The \resuneta d6 cmtsk model provides a significant performance boost over the single task \resuneta d6 model, for the classes ``Bulding'', ``LowVeg'' and ``Tree''.
  - **Anchor (Table 4, `table`):**
    > | \resuneta d6 | (FoV$\times$4) | 92.7 | 97.1 | 86.4 | 85.8 | 95.8 | 91.6 | 90.1 |
  - **Anchor (Table 4, `table`):**
    > | \resuneta d6 cmtsk | (FoV$\times$4) | 91.4 | {\bf 97.6} | 87.4 | 88.1 | 95.3 | 91.9 | 90.1 |
  - **Anchor (Table 4, `table`):**
    > | \resuneta d7v1 mtsk | (FoV$\times$4) | 92.9 | 97.2 | 86.8 | 87.4 | 96.0 | 92.1 | 90.6 |
  - **Anchor (Table 4, `table`):**
    > | \resuneta d7v1 cmtsk | (FoV$\times$4) | 92.9 | 97.2 | 87.0 | 87.5 | 95.8 | 92.1 | 90.7 |
  - **Anchor (Conclusions, `text`):**
    > We show experimentally that the conditioned multitasking improves the performance of the inferred semantic segmentation classes.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed from Table 4: d6 cmtsk minus single-task d6 is Building +0.5, LowVeg +1.0 and Tree +2.3 F1 points, but ImSurface -1.3 and Car -0.5, with reported Avg F1 only 91.6 to 91.9 and OA unchanged at 90.1. The direct final comparison of conditioned versus simple multitasking, d7v1 cmtsk versus d7v1 mtsk, ties at Avg F1 92.1 with per-class changes between -0.2 and +0.2. The authors' own caveat that FoV-times-4 differences are marginal corroborates, rather than cures, the problem: it does not address the selective d6 presentation, the unqualified conclusion that conditioned multitasking improves performance, or the absence of repeat runs/uncertainty for these single Table 4 values. The word 'significant' is therefore unsupported for a general final-performance gain, although the three named d6 classes do move in the stated direction.
  - **Anchor (Results and discussion: Performance of ResUNet-a on the FoV-times-4 dataset, `text`):**
    > The \resuneta d6 cmtsk model provides a significant performance boost over the single task \resuneta d6 model, for the classes ``Bulding'', ``LowVeg'' and ``Tree''.
  - **Anchor (Table 4, `table`):**
    > | \resuneta d6 | (FoV$\times$4) | 92.7 | 97.1 | 86.4 | 85.8 | 95.8 | 91.6 | 90.1 |
  - **Anchor (Table 4, `table`):**
    > | \resuneta d6 cmtsk | (FoV$\times$4) | 91.4 | {\bf 97.6} | 87.4 | 88.1 | 95.3 | 91.9 | 90.1 |
  - **Anchor (Table 4, `table`):**
    > | \resuneta d7v1 mtsk | (FoV$\times$4) | 92.9 | 97.2 | 86.8 | 87.4 | 96.0 | 92.1 | 90.6 |
  - **Anchor (Table 4, `table`):**
    > | \resuneta d7v1 cmtsk | (FoV$\times$4) | 92.9 | 97.2 | 87.0 | 87.5 | 95.8 | 92.1 | 90.7 |
  - **Anchor (Conclusions, `text`):**
    > We show experimentally that the conditioned multitasking improves the performance of the inferred semantic segmentation classes.
  - **Anchor (Results and discussion: Performance of ResUNet-a on the FoV-times-4 dataset, `text`):**
    > (Table \ref{resuneta_between_comparison}, although differences are marginal for the FoV$\times$4 dataset, and vary between classes).

### [HIGH] 120-to-40 epoch ablation confounds module effects with added parameters and does not measure final quality (`tkt_fd2c8bb30499`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The ablation headline compares about 120 epochs for the baseline with about 40 epochs for the full model in a convergence plot, before learning-rate reduction and final tuning. The paper itself says adding the pyramid pooling module and conditioned multitasking increases the parameter count, so one epoch of a fuller model is not the same amount of work as one epoch of the baseline and module identity is confounded with model size for those steps. The performance level at which the epoch counts cross is not given numerically, the intermediate epoch count behind almost doubles is not tabulated, and the text notes training instability for the pooling step while showing one curve per model with no repeats or variability. The curves can show that this run reached a plotted level in fewer epochs, but they do not isolate how much each named module caused, establish faster wall-clock training per unit of work, or show better final accuracy.

**Evidence Anchors:**
- **Location:** Architecture ablation study (`text`)
> The baseline ResUNet requires approximately 120 epochs to achieve the same performance level that ResUNet-a - cmtsk achieves in epoch $\sim 40$.
- **Location:** Architecture ablation study (`text`)
> The mere change from simple (ResUNet) to atrous convolutions (model ResUNet+ Atrous) almost doubles the convergence rate.
- **Location:** Architecture ablation study (`text`)
> we are not interested in the final performance (after learning rate reduction and finetuning) which is a very time consuming operation
- **Location:** Architecture ablation study (`text`)
> Clearly, each module addition: (a) increases the complexity of the model since it increases the total number of parameters and (b) it improves the convergence performance.
- **Location:** Architecture ablation study (`text`)
> The inclusion of the PSP module (both middle and end) provides additional learning capacity, however, it also comes with training instability.

**Math / Logic Trace:**

Epoch ratio from the stated counts is 120/40 = 3.0, i.e. 80 fewer epochs. That ratio is in epochs, not in work or time: the text states the baseline-to-atrous step keeps parameters identical (that one step is size-controlled), but then states each module addition increases total parameters, so later steps change both the named module and model size/compute per epoch. No parameter counts, per-epoch cost, wall-clock time, numeric crossing level of the plotted score, tabulated intermediate epoch for almost doubles, repeats or variability are given in the ablation text, and the experiment explicitly excludes final performance after learning-rate reduction. The same paragraph notes training instability for the pooling step, making a single-curve crossing point an unstable basis for attributing incremental gains to each module. Therefore the supported statement is only that, in the plotted run, the full model reached an unspecified plotted level at about episode 40 versus about 120 for baseline; the stronger incremental module attribution and any implied threefold practical speed-up are not identified by this design.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The ablation headline compares about 120 epochs for the baseline with about 40 epochs for the full model in a convergence plot, before learning-rate reduction and final tuning. The paper itself says adding the pyramid pooling module and conditioned multitasking increases the parameter count, so one epoch of a fuller model is not the same amount of work as one epoch of the baseline and module identity is confounded with model size for those steps. The performance level at which the epoch counts cross is not given numerically, the intermediate epoch count behind almost doubles is not tabulated, and the text notes training instability for the pooling step while showing one curve per model with no repeats or variability. The curves can show that this run reached a plotted level in fewer epochs, but they do not isolate how much each named module caused, establish faster wall-clock training per unit of work, or show better final accuracy.
  - **Anchor (Architecture ablation study, `text`):**
    > The baseline ResUNet requires approximately 120 epochs to achieve the same performance level that ResUNet-a - cmtsk achieves in epoch $\sim 40$.
  - **Anchor (Architecture ablation study, `text`):**
    > The mere change from simple (ResUNet) to atrous convolutions (model ResUNet+ Atrous) almost doubles the convergence rate.
  - **Anchor (Architecture ablation study, `text`):**
    > we are not interested in the final performance (after learning rate reduction and finetuning) which is a very time consuming operation
  - **Anchor (Architecture ablation study, `text`):**
    > Clearly, each module addition: (a) increases the complexity of the model since it increases the total number of parameters and (b) it improves the convergence performance.
  - **Anchor (Architecture ablation study, `text`):**
    > The inclusion of the PSP module (both middle and end) provides additional learning capacity, however, it also comes with training instability.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** The stated counts give 120/40 = 3.0 in epochs, i.e. 80 fewer epochs, but the full-paper check shows this does not identify incremental module effects or a work/wall-clock speedup. The baseline-to-atrous step is parameter-identical and is the controlled sub-step, yet the next step adds PSPPooling at both middle and end together and the authors state each module addition increases total parameters while their metric explicitly allows a model with greater parameters to be preferred if it converges faster in epochs. No ablation-specific parameter counts, per-epoch cost, wall-clock time, numeric crossing MCC level, or tabulated intermediate epoch for 'almost doubles' is given; the PSP step is noted to bring training instability while only single curves are shown with no repeats or variability; and the ablation explicitly excludes final performance after learning-rate reduction/finetuning even though faster convergence is used to infer likely highest overall score. Disclosure of these limits narrows the supported claim to the plotted runs reaching an unspecified level in fewer epochs, so the ticket's core identification objection stands.
  - **Anchor (Architecture ablation study, `text`):**
    > The baseline ResUNet requires approximately 120 epochs to achieve the same performance level that ResUNet-a - cmtsk achieves in epoch $\sim 40$.
  - **Anchor (Architecture ablation study, `text`):**
    > The mere change from simple (ResUNet) to atrous convolutions (model ResUNet+ Atrous) almost doubles the convergence rate.
  - **Anchor (Architecture ablation study, `text`):**
    > we are not interested in the final performance (after learning rate reduction and finetuning) which is a very time consuming operation
  - **Anchor (Architecture ablation study, `text`):**
    > Clearly, each module addition: (a) increases the complexity of the model since it increases the total number of parameters and (b) it improves the convergence performance.
  - **Anchor (Architecture ablation study, `text`):**
    > The inclusion of the PSP module (both middle and end) provides additional learning capacity, however, it also comes with training instability.
  - **Anchor (Architecture ablation study, `text`):**
    > Our metric for understanding the performance gains of the various models tested is the model complexity and training convergence: if model A has greater (or equal) number of parameters than model B, and model A converges faster to optimality than model B, then it is most likely that will also achieve the highest overall score.
  - **Anchor (Architecture ablation study, `text`):**
    > It should be clear that the only difference between the models ResUNet and ResUNet + Atrous is that the latter has different dilation rates than the former, i.e. they have identical number of parameters.

### [HIGH] Straight-line gradient claim for the complemented Tanimoto loss is mathematically false (`tkt_0144ed18198e`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The authors say that after adding the complement term, every starting point moves in a straight line to the correct (1,0) target. Recomputing their own formula at prediction (0.20, 0.20) gives a direction 2.58 degrees away from the direct line to (1,0), with a non-zero cross product. The direct-line property holds on the special line x+y=1, and in some symmetric examples, but not for every starting point as claimed.

**Evidence Anchors:**
- **Location:** Loss function section, Experimental comparison with other Dice loss functions (`text`)
> For the case of the loss functions $D_2$, $D_3$ and their complements, the gradient flow lines pass through the ground truth point, but these are not straight lines. Their forms with complement, $\tilde{D}_2,\tilde{D}_3$, have gradient lines flowing straight towards the ground truth irrespective of the (random) initialization point.
- **Location:** Loss function section, Experimental comparison with other Dice loss functions (`text`)
> \textcolor{black}{In summary, the Tanimoto loss with complement has gradient flow lines that are straight lines (geodesics, i.e. they follow the shortest path) pointing to the ground truth from any random initialization point, and the second order derivative has extremum on the location of the ground truth.
- **Location:** Loss function section, Introducing the Tanimoto loss with complement (`text`)
> \tilde{T}(p_i,l_i) = \frac{T(p_i,l_i) + T(\mathbf{1}-p_i, \mathbf{1}-l_i)}{2}.

**Math / Logic Trace:**

For l=(1,0), T(p,l)=x/(x^2+y^2-x+1). The complemented coefficient is the average of T(p,l) and T(1-p,1-l). A curved-free path to the target requires the coefficient gradient (the negative loss gradient) to be parallel to (1-x,-y) at every point, equivalently gradient_x*(-y)-gradient_y*(1-x)=0 everywhere. At p=(1/5,1/5), exact rational arithmetic gives gradient=(1242825/1325192, -185475/662596) = (0.9378452329, -0.2799217019); the direction to the target is (0.8,-0.2); the cross product is 48195/1325192 = 0.0363683149, not zero, and the angle from the direct line is 2.582713 degrees. At (0.2,0.8), which lies on x+y=1, the cross product is exactly 0, identifying the special line rather than a universal property.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The authors say that after adding the complement term, every starting point moves in a straight line to the correct (1,0) target. Recomputing their own formula at prediction (0.20, 0.20) gives a direction 2.58 degrees away from the direct line to (1,0), with a non-zero cross product. The direct-line property holds on the special line x+y=1, and in some symmetric examples, but not for every starting point as claimed.
  - **Anchor (Loss function section, Experimental comparison with other Dice loss functions, `text`):**
    > For the case of the loss functions $D_2$, $D_3$ and their complements, the gradient flow lines pass through the ground truth point, but these are not straight lines. Their forms with complement, $\tilde{D}_2,\tilde{D}_3$, have gradient lines flowing straight towards the ground truth irrespective of the (random) initialization point.
  - **Anchor (Loss function section, Experimental comparison with other Dice loss functions, `text`):**
    > \textcolor{black}{In summary, the Tanimoto loss with complement has gradient flow lines that are straight lines (geodesics, i.e. they follow the shortest path) pointing to the ground truth from any random initialization point, and the second order derivative has extremum on the location of the ground truth.
  - **Anchor (Loss function section, Introducing the Tanimoto loss with complement, `text`):**
    > \tilde{T}(p_i,l_i) = \frac{T(p_i,l_i) + T(\mathbf{1}-p_i, \mathbf{1}-l_i)}{2}.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. For l=(1,0) and the complemented Tanimoto coefficient defined in the paper, exact rational arithmetic and a finite-difference check at p=(0.20,0.20) in the plotted [0,1]^2 square give gradient (0.9378452329,-0.2799217019), while the direct direction to (1,0) is (0.8,-0.2). The cross product is 0.0363683149 (angle 2.582713 degrees), not zero, so the initial flow direction is not along the straight segment to the ground truth. The zero-cross-product cases lie on the special line x+y=1, but the paper claims straight flow from every point in the square / any random initialization point, with no simplex or approximate qualification in the text, footnotes, or appendix. The universal straight-line claim is therefore false.
  - **Anchor (Loss function section, Experimental comparison with other Dice loss functions, `text`):**
    > For the case of the loss functions $D_2$, $D_3$ and their complements, the gradient flow lines pass through the ground truth point, but these are not straight lines. Their forms with complement, $\tilde{D}_2,\tilde{D}_3$, have gradient lines flowing straight towards the ground truth irrespective of the (random) initialization point.
  - **Anchor (Loss function section, Experimental comparison with other Dice loss functions, `text`):**
    > \textcolor{black}{In summary, the Tanimoto loss with complement has gradient flow lines that are straight lines (geodesics, i.e. they follow the shortest path) pointing to the ground truth from any random initialization point, and the second order derivative has extremum on the location of the ground truth.
  - **Anchor (Loss function section, Introducing the Tanimoto loss with complement, `text`):**
    > \tilde{T}(p_i,l_i) = \frac{T(p_i,l_i) + T(\mathbf{1}-p_i, \mathbf{1}-l_i)}{2}.

### [HIGH] Laplacian extremum is not at the ground truth for the binary target (`tkt_77758b10cdcd`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper also says the second-derivative measure reaches its extreme value at the correct (1,0) target. For that target the measure equals 4.00 at (1,0) but rises to 4.62 at a nearby point inside the plotted square, (0.8625, 0.1375). So the ground truth is not the extreme point there. The claimed location works in the special symmetric example centred at (0.5,0.5), but not in general.

**Evidence Anchors:**
- **Location:** Loss function section, Experimental comparison with other Dice loss functions (`text`)
> It is clear that the extremum of the Laplacian operator is closer to the ground truth values only for the cases where we consider the loss functions with complement. Interestingly, the Laplacian of the Tanimoto functional form ($D_3$) has extremum values closer to the ground truth point in comparison with the $D_2$ functional form.}
- **Location:** Loss function section, Experimental comparison with other Dice loss functions (`text`)
> \textcolor{black}{In summary, the Tanimoto loss with complement has gradient flow lines that are straight lines (geodesics, i.e. they follow the shortest path) pointing to the ground truth from any random initialization point, and the second order derivative has extremum on the location of the ground truth.

**Math / Logic Trace:**

Using the paper's T and complemented average for l=(1,0), the Laplacian of the loss (1 minus the complemented coefficient) is exactly 4 at (1,0). At the interior point (69/80,11/80)=(0.8625,0.1375) in the same unit square it is 4.623954, larger by 0.623954. Therefore (1,0) is not a maximum in the square. For the coefficient itself the values are negated (-4 versus -4.623954), so (1,0) is not a minimum either; reversing the sign convention does not rescue the extremum-location claim. The (0.5,0.5) continuous example is a symmetric special case and does not establish the general binary-target claim.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper also says the second-derivative measure reaches its extreme value at the correct (1,0) target. For that target the measure equals 4.00 at (1,0) but rises to 4.62 at a nearby point inside the plotted square, (0.8625, 0.1375). So the ground truth is not the extreme point there. The claimed location works in the special symmetric example centred at (0.5,0.5), but not in general.
  - **Anchor (Loss function section, Experimental comparison with other Dice loss functions, `text`):**
    > It is clear that the extremum of the Laplacian operator is closer to the ground truth values only for the cases where we consider the loss functions with complement. Interestingly, the Laplacian of the Tanimoto functional form ($D_3$) has extremum values closer to the ground truth point in comparison with the $D_2$ functional form.}
  - **Anchor (Loss function section, Experimental comparison with other Dice loss functions, `text`):**
    > \textcolor{black}{In summary, the Tanimoto loss with complement has gradient flow lines that are straight lines (geodesics, i.e. they follow the shortest path) pointing to the ground truth from any random initialization point, and the second order derivative has extremum on the location of the ground truth.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. For the binary target l=(1,0), the Laplacian of the complemented-Tanimoto loss (1 minus the complemented coefficient) is 4.000000 at (1,0) but 4.623954 at the interior point (0.8625,0.1375), confirmed by finite differences; it is also already above 4 at (0.99,0.01), arbitrarily close to (1,0), so (1,0) is not even a local maximum in the square. Reversing the sign convention for the coefficient (-4.000000 versus -4.623954) likewise makes (1,0) neither a minimum nor an extremum. The symmetric (0.5,0.5) example does not rescue the general binary-target statement that the second-derivative extremum is on the ground-truth location.
  - **Anchor (Loss function section, Experimental comparison with other Dice loss functions, `text`):**
    > It is clear that the extremum of the Laplacian operator is closer to the ground truth values only for the cases where we consider the loss functions with complement. Interestingly, the Laplacian of the Tanimoto functional form ($D_3$) has extremum values closer to the ground truth point in comparison with the $D_2$ functional form.}
  - **Anchor (Loss function section, Experimental comparison with other Dice loss functions, `text`):**
    > \textcolor{black}{In summary, the Tanimoto loss with complement has gradient flow lines that are straight lines (geodesics, i.e. they follow the shortest path) pointing to the ground truth from any random initialization point, and the second order derivative has extremum on the location of the ground truth.

### [HIGH] Single run per loss cannot support the claim that the MCC difference is significant (`tkt_895bf5379fda`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The comparison behind MCC 85.99 versus 80.72 uses three models in total, one for each loss, and reports no repeated runs, seeds, spread, or statistical test. Training uses random augmentation that changes every iteration, and no shared starting weights or seed are reported. The 5.27-point gap therefore describes those particular runs; it cannot by itself show that the difference is statistically significant or will recur.

**Evidence Anchors:**
- **Location:** Performance evaluation of the proposed loss function (`text`)
> In order to demonstrate the performance difference between the Dice loss as defined in \cite{journals/tmi/CrumCH06} and the Tanimoto loss, and the Tanimoto with complement (Eq. \ref{Tanimoto_wth_dual}) we train three identical models with the same set of hyper-parameters.
- **Location:** Performance evaluation of the proposed loss function (`text`)
> The difference in performance is significant: the Tanimoto loss with complement achieves for the same number of epochs an $\mathrm{MCC} = 85.99$, while the Dice loss stagnates at $\mathrm{MCC}= 80.72$.
- **Location:** Data augmentation subsection of Methods (`text`)
> in each iteration, the algorithm never sees the exact same set of images (i.e. the batch of images is always different).

**Math / Logic Trace:**

The reported values give 85.99-80.72=5.27 points (6.53 percent relative to 80.72). The described experiment trains three identical models, i.e. one run for each of the three losses, and reports no replicate runs from which a standard error could be estimated. With n=1 in each of the two compared arms, a two-sample comparison has n1+n2-2=0 degrees of freedom, so no significance test or confidence interval is defined from the described replicates. Random augmentation is explicitly different each iteration, and no common seed or initialisation is stated, so run-to-run randomness is not separated from the loss effect.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The comparison behind MCC 85.99 versus 80.72 uses three models in total, one for each loss, and reports no repeated runs, seeds, spread, or statistical test. Training uses random augmentation that changes every iteration, and no shared starting weights or seed are reported. The 5.27-point gap therefore describes those particular runs; it cannot by itself show that the difference is statistically significant or will recur.
  - **Anchor (Performance evaluation of the proposed loss function, `text`):**
    > In order to demonstrate the performance difference between the Dice loss as defined in \cite{journals/tmi/CrumCH06} and the Tanimoto loss, and the Tanimoto with complement (Eq. \ref{Tanimoto_wth_dual}) we train three identical models with the same set of hyper-parameters.
  - **Anchor (Performance evaluation of the proposed loss function, `text`):**
    > The difference in performance is significant: the Tanimoto loss with complement achieves for the same number of epochs an $\mathrm{MCC} = 85.99$, while the Dice loss stagnates at $\mathrm{MCC}= 80.72$.
  - **Anchor (Data augmentation subsection of Methods, `text`):**
    > in each iteration, the algorithm never sees the exact same set of images (i.e. the batch of images is always different).
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified from the described design. The numbers differ by 85.99-80.72=5.27 MCC points (6.53% relative), but the text describes three identical models in total, i.e. one run per loss, and a full-text search of the methods, training appendix and footnotes finds no replicate runs, shared seed/initialisation, spread estimate, or significance test. With n=1 in each compared arm a two-sample comparison has 0 degrees of freedom, so no standard error or confidence interval is defined from the described replicates. Random augmentation changes every iteration, so run-to-run randomness is confounded with the loss effect; even reading 'significant' as 'large', reliability across reruns is unsupported. The fixed-hyperparameter framing describes these particular runs only.
  - **Anchor (Performance evaluation of the proposed loss function, `text`):**
    > In order to demonstrate the performance difference between the Dice loss as defined in \cite{journals/tmi/CrumCH06} and the Tanimoto loss, and the Tanimoto with complement (Eq. \ref{Tanimoto_wth_dual}) we train three identical models with the same set of hyper-parameters.
  - **Anchor (Performance evaluation of the proposed loss function, `text`):**
    > The difference in performance is significant: the Tanimoto loss with complement achieves for the same number of epochs an $\mathrm{MCC} = 85.99$, while the Dice loss stagnates at $\mathrm{MCC}= 80.72$.
  - **Anchor (Data augmentation subsection of Methods, `text`):**
    > in each iteration, the algorithm never sees the exact same set of images (i.e. the batch of images is always different).

### [HIGH] Extension of the FoVx4 loss result to FoVx1 rests on a false premise about overfitting (`tkt_8c1524069911`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The loss comparison was run only on the smaller FoVx4 data. The authors then say the result persists on the larger FoVx1 data because a loss function supposedly cannot cause overfitting. That premise is wrong: the loss can change how strongly a model fits noise, and no FoVx1 loss-by-loss comparison is reported. The FoVx1 extension is therefore asserted rather than demonstrated.

**Evidence Anchors:**
- **Location:** Performance evaluation of the proposed loss function (`text`)
> \textcolor{black}{In this experiment we used the FoV$\times$4 dataset, in order to complete it shorter time. As the loss function cannot be responsible for overfitting (only the model capacity can lead to such behavior) our results persist also with the larger FoV$\times$1 dataset}.
- **Location:** Data and preprocessing section (`text`)
> The FoV$\times$4 dataset is approximately $\sim$50GB, with $\sim$10k of pairs of images, masks. The FoV$\times$1 has volume size of $\sim$250GB, and $\sim$40k pairs of images, masks.

**Math / Logic Trace:**

The categorical premise is false by a minimal counterexample with the model, data and capacity held fixed. For one constant parameter fitted to targets [0,0,0,10] when the true value is 0, squared loss gives the mean 2.5 and squared test error 6.25, whereas absolute loss gives the median 0 and squared test error 0. Only the loss changes, yet the fit to the outlier noise and generalisation change. A loss therefore can affect overfitting behaviour. Separately, the paper describes FoVx4 as about 10k image/mask pairs and FoVx1 as about 40k pairs at different resolution, and reports no FoVx1 Dice-versus-Tanimoto run, so persistence on FoVx1 does not follow from the stated premise.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The loss comparison was run only on the smaller FoVx4 data. The authors then say the result persists on the larger FoVx1 data because a loss function supposedly cannot cause overfitting. That premise is wrong: the loss can change how strongly a model fits noise, and no FoVx1 loss-by-loss comparison is reported. The FoVx1 extension is therefore asserted rather than demonstrated.
  - **Anchor (Performance evaluation of the proposed loss function, `text`):**
    > \textcolor{black}{In this experiment we used the FoV$\times$4 dataset, in order to complete it shorter time. As the loss function cannot be responsible for overfitting (only the model capacity can lead to such behavior) our results persist also with the larger FoV$\times$1 dataset}.
  - **Anchor (Data and preprocessing section, `text`):**
    > The FoV$\times$4 dataset is approximately $\sim$50GB, with $\sim$10k of pairs of images, masks. The FoV$\times$1 has volume size of $\sim$250GB, and $\sim$40k pairs of images, masks.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. The loss comparison was run only on FoVx4 (about 10k image/mask pairs) and the text explicitly extends it to FoVx1 (about 40k pairs, different resolution) on the premise that a loss function cannot be responsible for overfitting. That categorical premise is false with model, data and capacity held fixed: fitting one constant to targets [0,0,0,10] when the true value is 0, squared loss gives 2.5 (squared test error 6.25) whereas absolute loss gives 0 (squared test error 0), so the loss alone changes fitting of noise and generalisation. No FoVx1 Dice-versus-Tanimoto comparison is reported anywhere in the paper, so persistence on FoVx1 is asserted, not demonstrated.
  - **Anchor (Performance evaluation of the proposed loss function, `text`):**
    > \textcolor{black}{In this experiment we used the FoV$\times$4 dataset, in order to complete it shorter time. As the loss function cannot be responsible for overfitting (only the model capacity can lead to such behavior) our results persist also with the larger FoV$\times$1 dataset}.
  - **Anchor (Data and preprocessing section, `text`):**
    > The FoV$\times$4 dataset is approximately $\sim$50GB, with $\sim$10k of pairs of images, masks. The FoV$\times$1 has volume size of $\sim$250GB, and $\sim$40k pairs of images, masks.

### [MEDIUM] Architecture text says varied dilation is used in each block, but Table 1 lists most blocks with only dilation 1 (`tkt_81b47874bd4b`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `code_table_mismatch`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Architecture text says multiple parallel convolutions with different dilation rates are employed within each residual building block. Table 1 lists 11 such blocks for the d6 model: only layers 2, 4, 6 and 8 have multiple dilation rates, while layers 10 and 12 and every decoder block (16, 19, 22, 25 and 28) list only dilation rate 1. Most blocks, including the whole decoder, therefore do not use varied spacing as described. This misstates where the spaced convolutions actually act and complicates exact replication, although it does not by itself overturn the Table 4 scores.

**Evidence Anchors:**
- **Location:** Architecture (`text`)
> with different dilation rates are employed within each residual building block
- **Location:** Table 1 (`table`)
> | 2 | ResBlock-a(f=32, k=3, d=\{1,3,15,31\}, s=1) |
- **Location:** Table 1 (`table`)
> | 10 | ResBlock-a(f=512, k=3, d=1, s=1) |
- **Location:** Table 1 (`table`)
> | 16 | ResBlock-a(f=512, k=3, d=1, s=1) |
- **Location:** Table 1 (`table`)
> | 28 | ResBlock-a(f=32, k=3, d=1, s=1) |

**Math / Logic Trace:**

Counting the ResBlock-a dilation sets listed in Table 1 for d6: layers 2 and 4 use (1,3,15,31), layers 6 and 8 use (1,3,15), and layers 10, 12, 16, 19, 22, 25 and 28 use only (1,). That is 4 of 11 blocks with multiple dilation rates and 7 of 11 blocks, including all decoder blocks, with a single dilation rate of 1. This contradicts the statement that different dilation rates are employed within each residual building block. The count is a direct text-versus-table mismatch; it affects the description of where atrous convolutions contribute in the ablation, but the reported Table 4 values themselves are not recomputed here.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Architecture text says multiple parallel convolutions with different dilation rates are employed within each residual building block. Table 1 lists 11 such blocks for the d6 model: only layers 2, 4, 6 and 8 have multiple dilation rates, while layers 10 and 12 and every decoder block (16, 19, 22, 25 and 28) list only dilation rate 1. Most blocks, including the whole decoder, therefore do not use varied spacing as described. This misstates where the spaced convolutions actually act and complicates exact replication, although it does not by itself overturn the Table 4 scores.
  - **Anchor (Architecture, `text`):**
    > with different dilation rates are employed within each residual building block
  - **Anchor (Table 1, `table`):**
    > | 2 | ResBlock-a(f=32, k=3, d=\{1,3,15,31\}, s=1) |
  - **Anchor (Table 1, `table`):**
    > | 10 | ResBlock-a(f=512, k=3, d=1, s=1) |
  - **Anchor (Table 1, `table`):**
    > | 16 | ResBlock-a(f=512, k=3, d=1, s=1) |
  - **Anchor (Table 1, `table`):**
    > | 28 | ResBlock-a(f=32, k=3, d=1, s=1) |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Counting Table 1 for d6 confirms 11 ResBlock-a entries: only layers 2, 4, 6 and 8 list multiple dilation rates, while layers 10, 12, 16, 19, 22, 25 and 28 list only d=1, including every decoder block. The hedged 'as many as/up to' wording elsewhere describes a maximum number of parallel branches and does not reconcile the unhedged statement that different dilation rates are employed within each residual building block with those seven single-rate entries. Table 1 itself still specifies the implemented d6 listing, so this is a minor text-versus-table/replication-description mismatch rather than a refutation of the Table 4 scores.
  - **Anchor (Architecture, `text`):**
    > with different dilation rates are employed within each residual building block
  - **Anchor (Table 1, `table`):**
    > | 2 | ResBlock-a(f=32, k=3, d=\{1,3,15,31\}, s=1) |
  - **Anchor (Table 1, `table`):**
    > | 10 | ResBlock-a(f=512, k=3, d=1, s=1) |
  - **Anchor (Table 1, `table`):**
    > | 16 | ResBlock-a(f=512, k=3, d=1, s=1) |
  - **Anchor (Table 1, `table`):**
    > | 28 | ResBlock-a(f=32, k=3, d=1, s=1) |
  - **Anchor (Architecture, `text`):**
    > In each residual block (Fig. \ref{subfig:resuneta_bblock}), we used as many as three in parallel atrous convolutions in addition to the standard set of two convolutions of the residual network architecture, \ie there were up to four parallel branches of sets of two stacked convolutional layers.

### [LOW] The three Dice formulas are not numerically equivalent (`tkt_ff05cf28a264`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper calls its three formulas numerically equivalent apart from sharing a 0-to-1 range. They do not give the same value. For a hard binary prediction (1,0) against target (1,1), the first two formulas give 2/3 but the third, later named Tanimoto, gives 1/2. For a soft prediction (0.5,0.5) against target (1,0), the three values are 1/2, 2/3 and 1/2. Sharing a range is not numerical equivalence. The later labels are still explicit, so this is a localised definitional error.

**Evidence Anchors:**
- **Location:** Loss function section, Introducing the Tanimoto loss with complement (`text`)
> These three definitions are numerically equivalent, in the sense that they map the vectors $(p_i,l_i)$ to the continuous domain $[0,1]$, i.e. $D(p_i,l_i):\Re^2 \to [0,1]$.
- **Location:** Loss function section, Introducing the Tanimoto loss with complement (`text`)
> D_1(\mathbf{p},\mathbf{l}) &= \frac{2\sum_i p_i l_i}{\sum_i p_i + \sum_i l_i} \numberthis \\
- **Location:** Loss function section, Introducing the Tanimoto loss with complement (`text`)
> D_3(\mathbf{p},\mathbf{l}) &= \frac{\sum_i p_i l_i}{\sum_i (p_i^2 + l_i^2) - \sum_i (p_i l_i)} \numberthis \\

**Math / Logic Trace:**

Direct substitution into the paper's D1, D2 and D3 formulas: for binary p=(1,0), l=(1,1), D1=2/(1+2)=2/3, D2=2/(1+2)=2/3, but D3=1/(1+2-1)=1/2. For soft p=(1/2,1/2), l=(1,0), D1=1/(3/2)=1/2, D2=1/(3/2)=2/3, and D3=(1/2)/(1)=1/2. Hence the three formulas are not numerically equal even for binary inputs; at most they share a codomain on valid probability inputs.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper calls its three formulas numerically equivalent apart from sharing a 0-to-1 range. They do not give the same value. For a hard binary prediction (1,0) against target (1,1), the first two formulas give 2/3 but the third, later named Tanimoto, gives 1/2. For a soft prediction (0.5,0.5) against target (1,0), the three values are 1/2, 2/3 and 1/2. Sharing a range is not numerical equivalence. The later labels are still explicit, so this is a localised definitional error.
  - **Anchor (Loss function section, Introducing the Tanimoto loss with complement, `text`):**
    > These three definitions are numerically equivalent, in the sense that they map the vectors $(p_i,l_i)$ to the continuous domain $[0,1]$, i.e. $D(p_i,l_i):\Re^2 \to [0,1]$.
  - **Anchor (Loss function section, Introducing the Tanimoto loss with complement, `text`):**
    > D_1(\mathbf{p},\mathbf{l}) &= \frac{2\sum_i p_i l_i}{\sum_i p_i + \sum_i l_i} \numberthis \\
  - **Anchor (Loss function section, Introducing the Tanimoto loss with complement, `text`):**
    > D_3(\mathbf{p},\mathbf{l}) &= \frac{\sum_i p_i l_i}{\sum_i (p_i^2 + l_i^2) - \sum_i (p_i l_i)} \numberthis \\
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified by direct substitution into the paper's D1, D2 and D3 formulas: for p=(1,0), l=(1,1) the values are 2/3, 2/3 and 1/2, and for p=(0.5,0.5), l=(1,0) they are 1/2, 2/3 and 1/2. The qualifier 'in the sense that they map to [0,1]' only asserts a common codomain, not numerical equality, so calling the three definitions numerically equivalent remains mathematically incorrect terminology. The following sentence that gradients behave differently does not rescue the equality wording, although the explicit later labels (Dice=D1, Tanimoto=D3) limit downstream harm, consistent with a minor, localised flaw.
  - **Anchor (Loss function section, Introducing the Tanimoto loss with complement, `text`):**
    > These three definitions are numerically equivalent, in the sense that they map the vectors $(p_i,l_i)$ to the continuous domain $[0,1]$, i.e. $D(p_i,l_i):\Re^2 \to [0,1]$.
  - **Anchor (Loss function section, Introducing the Tanimoto loss with complement, `text`):**
    > D_1(\mathbf{p},\mathbf{l}) &= \frac{2\sum_i p_i l_i}{\sum_i p_i + \sum_i l_i} \numberthis \\
  - **Anchor (Loss function section, Introducing the Tanimoto loss with complement, `text`):**
    > D_3(\mathbf{p},\mathbf{l}) &= \frac{\sum_i p_i l_i}{\sum_i (p_i^2 + l_i^2) - \sum_i (p_i l_i)} \numberthis \\


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (3)

### [HIGH] Headline class average excludes the weakest class (`tkt_c61749decc85`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `undisclosed_exclusion`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The abstract says the best model averages 92.9% over all classes, but the paper's own notes say that average leaves out the Background class. In the confusion matrix for that same best model, Background scores only 59.90 for F1 with 48.85% recall, far below the five reported foreground classes. Averaging all six classes gives 87.40%, not 92.9% - a 5.50-point difference. The exclusion is noted later in the paper and the five-class comparison with other models is still first on the printed numbers, so this does not by itself overturn the five-class ranking, but the abstract's 'over all classes' headline is wrong and hides the model's weakest class.

**Evidence Anchors:**
- **Location:** Abstract (`text`)
> Results show state-of-the-art performance with an average F1 score of 92.9% over all classes for our best model.
- **Location:** Results and discussion: Comparison with other modeling frameworks (`text`)
> Note that the average F1-score was calculated using all classes except the ``Background'' class.
- **Location:** Table 6: Potsdam summary confusion matrix for the best model (`table`)
> | F1 | 0.9347 | 0.9722 | 0.8816 | 0.8917 | 0.9635 | 0.5990 |

**Math / Logic Trace:**

Table 5 foreground values for the best model are 93.5, 97.2, 88.2, 89.2 and 96.4; their mean is 464.5/5 = 92.90. Table 6 gives Background (Clutter/Background) F1 = 0.5990, i.e. 59.90, and recall 0.4885. Including that sixth class gives (464.5 + 59.90)/6 = 87.40. Using the more precise Table 6 foreground F1 values gives 92.8740 over five classes and 87.3783 over six classes. So 92.9 is a five-class average, not an all-class average, and it is inflated by about 5.5 points relative to the all-class mean the abstract describes.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The abstract says the best model averages 92.9% over all classes, but the paper's own notes say that average leaves out the Background class. In the confusion matrix for that same best model, Background scores only 59.90 for F1 with 48.85% recall, far below the five reported foreground classes. Averaging all six classes gives 87.40%, not 92.9% - a 5.50-point difference. The exclusion is noted later in the paper and the five-class comparison with other models is still first on the printed numbers, so this does not by itself overturn the five-class ranking, but the abstract's 'over all classes' headline is wrong and hides the model's weakest class.
  - **Anchor (Abstract, `text`):**
    > Results show state-of-the-art performance with an average F1 score of 92.9% over all classes for our best model.
  - **Anchor (Results and discussion: Comparison with other modeling frameworks, `text`):**
    > Note that the average F1-score was calculated using all classes except the ``Background'' class.
  - **Anchor (Table 6: Potsdam summary confusion matrix for the best model, `table`):**
    > | F1 | 0.9347 | 0.9722 | 0.8816 | 0.8917 | 0.9635 | 0.5990 |

### [MEDIUM] A lead of at most 0.4 points is described as a clear improvement (`tkt_86072457f177`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** On the printed Table 5 numbers the best ResUNet-a model is first, but only just: it beats the next-best external model by 0.2 points on impervious surface, building and car, by 0.4 points on low vegetation and tree, and by 0.4 points on both average F1 and overall accuracy. The paper itself stresses that most differences are marginal, yet it also says the model ranks first 'thus clearly demonstrating the improvement' and that it 'demonstrates a clear improvement over the state of the art'. The tables report single final scores with no repeat-run spread for these final models, so the word 'clear' overstates what these few-tenths-of-a-point gaps establish. The arithmetic ranking is correct; the strength of the conclusion drawn from it is not supported.

**Evidence Anchors:**
- **Location:** Results and discussion: Comparison with other modeling frameworks (`text`)
> \resuneta d6 performs very well in accordance with other state of the art modeling frameworks, and it ranks overall 3rd (average F1). It should be stressed that for the majority of the results, the performance differences are marginal.
- **Location:** Results and discussion: Comparison with other modeling frameworks (`text`)
> rank 1st among the representative sample of competing models, in all classes, thus clearly demonstrating the improvement over the state of the art. In Table \ref{ConfMatrix_ALL} we provide the confusion matrix, over all test tiles, for this particular model.
- **Location:** Conclusions (`text`)
> demonstrates a clear improvement over the state of the art.
- **Location:** Table 5: Potsdam comparison with other authors, CASIA2 row (`table`)
> | CASIA2 \citep{liu2018semantic} | 93.3 | 97.0 | [87.7] | [88.4] | 96.2 | 92.5 | 91.1 |
- **Location:** Table 5: Potsdam comparison with other authors, best-model row (`table`)
> | \resuneta d7v2 cmtsk (FoV$\times$1) | 93.5 | 97.2 | 88.2 | 89.2 | 96.4 | 92.9 | 91.5 |

**Math / Logic Trace:**

Next-best external values in Table 5 are: impervious surface CASIA2 93.3 (margin 93.5-93.3=0.20), building 97.0 from RIT_4/CASIA2 (97.2-97.0=0.20), low vegetation DPN_MFFL 87.8 (88.2-87.8=0.40), tree DST_5 88.8 (89.2-88.8=0.40), car CASIA2 96.2 (96.4-96.2=0.20), average F1 CASIA2 92.5 (92.9-92.5=0.40) and overall accuracy CASIA2 91.1 (91.5-91.1=0.40). Every margin is at most 0.40 points, consistent with the paper's own 'marginal' remark and inconsistent with presenting the gap as clear, especially with no repeat-run uncertainty reported alongside the final Table 4/Table 5 scores.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** On the printed Table 5 numbers the best ResUNet-a model is first, but only just: it beats the next-best external model by 0.2 points on impervious surface, building and car, by 0.4 points on low vegetation and tree, and by 0.4 points on both average F1 and overall accuracy. The paper itself stresses that most differences are marginal, yet it also says the model ranks first 'thus clearly demonstrating the improvement' and that it 'demonstrates a clear improvement over the state of the art'. The tables report single final scores with no repeat-run spread for these final models, so the word 'clear' overstates what these few-tenths-of-a-point gaps establish. The arithmetic ranking is correct; the strength of the conclusion drawn from it is not supported.
  - **Anchor (Results and discussion: Comparison with other modeling frameworks, `text`):**
    > \resuneta d6 performs very well in accordance with other state of the art modeling frameworks, and it ranks overall 3rd (average F1). It should be stressed that for the majority of the results, the performance differences are marginal.
  - **Anchor (Results and discussion: Comparison with other modeling frameworks, `text`):**
    > rank 1st among the representative sample of competing models, in all classes, thus clearly demonstrating the improvement over the state of the art. In Table \ref{ConfMatrix_ALL} we provide the confusion matrix, over all test tiles, for this particular model.
  - **Anchor (Conclusions, `text`):**
    > demonstrates a clear improvement over the state of the art.
  - **Anchor (Table 5: Potsdam comparison with other authors, CASIA2 row, `table`):**
    > | CASIA2 \citep{liu2018semantic} | 93.3 | 97.0 | [87.7] | [88.4] | 96.2 | 92.5 | 91.1 |
  - **Anchor (Table 5: Potsdam comparison with other authors, best-model row, `table`):**
    > | \resuneta d7v2 cmtsk (FoV$\times$1) | 93.5 | 97.2 | 88.2 | 89.2 | 96.4 | 92.9 | 91.5 |

### [LOW] Printed overall-accuracy formula cannot give a percentage (`tkt_48c75e27087b`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Accuracy assessment section prints overall accuracy as (TP+TN)/(FP+FN), leaving the correct counts out of the denominator. That expression can be far above 100% and is undefined for a perfect classifier, whereas overall accuracy must be (TP+TN)/(TP+TN+FP+FN). This appears to be a formula typo rather than a calculation error in the results: the reported 91.5% for the best model matches the confusion matrix (a prevalence-weighted recall of about 91.45%), so the tables themselves are not changed by this mistake. It is a localized maths error in the definition of a headline metric.

**Evidence Anchors:**
- **Location:** Accuracy assessment (`text`)
> \mathrm{OA} &= \frac{TP+TN}{FP+FN}\\
- **Location:** Table 6 caption: Potsdam summary confusion matrix (`table`)
> The overall accuracy achieved is \bf{91.5%}

**Math / Logic Trace:**

Take a simple hardcoded example TP=80, TN=10, FP=5, FN=5. The printed denominator omits TP+TN, giving (80+10)/(5+5)=9.0000, i.e. 900.0%, which is impossible for a proportion. The correct denominator TP+TN+FP+FN gives (80+10)/100=0.9000, i.e. 90.0%. For a perfect classifier FP+FN=0, the printed form divides by zero instead of giving 1.0000.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Accuracy assessment section prints overall accuracy as (TP+TN)/(FP+FN), leaving the correct counts out of the denominator. That expression can be far above 100% and is undefined for a perfect classifier, whereas overall accuracy must be (TP+TN)/(TP+TN+FP+FN). This appears to be a formula typo rather than a calculation error in the results: the reported 91.5% for the best model matches the confusion matrix (a prevalence-weighted recall of about 91.45%), so the tables themselves are not changed by this mistake. It is a localized maths error in the definition of a headline metric.
  - **Anchor (Accuracy assessment, `text`):**
    > \mathrm{OA} &= \frac{TP+TN}{FP+FN}\\
  - **Anchor (Table 6 caption: Potsdam summary confusion matrix, `table`):**
    > The overall accuracy achieved is \bf{91.5%}


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
