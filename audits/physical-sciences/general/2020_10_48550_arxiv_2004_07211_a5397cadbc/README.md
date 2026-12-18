# Audit Report: Dark Experience for General Continual Learning: a Strong, Simple Baseline

## Executive Summary

- **Paper ID:** `10_48550_arxiv_2004_07211_a5397cadbc`
- **Status:** `in_review`
- **Authors:** Pietro Buzzega, Matteo Boschini, Angelo Porrello, Davide Abati, Simone Calderara
- **Year:** 2020
- **Venue:** neural information processing systems
- **Discipline:** Physical Sciences
- **DOI:** `10.48550/arxiv.2004.07211`
- **arXiv ID:** `2004.07211`
- **Paper Type:** `methodological`
- **Identification Strategy:** Controlled algorithmic benchmarking experiments (not DiD/IV/RCT/RDD): DER and DER++ are compared with SGD, JOINT and prior continual-learning methods using SGD training, grid-searched hyperparameters on a 10% validation split, fixed architectures/augmentation, and results averaged over 10 runs in Task-IL, Class-IL and Domain-IL sequential benchmarks plus the new MNIST-360 General Continual Learning setting.
- **Generated At:** 2026-12-18 02:20:31 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 6 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 3 |
| Total Tickets | 9 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 4.2 Experimental Results, Table 2 (main paper)] (Tables: Table 2): DER and DER++ achieve state-of-the-art average final accuracy in almost all standard continual-learning settings, outperforming rehearsal, regularization, distillation and architectural competitors at matched buffer sizes.
  > DER and DER++ achieve state-of-the-art performance in almost all settings.
- **`C2`** [Section 4.3 MNIST-360, Table 3 (main paper)] (Tables: Table 3): On the novel MNIST-360 General Continual Learning protocol (no task boundaries, gradual rotation and sudden class-pair changes), DER and DER++ outperform the GCL-compatible competitors ER, MER, A-GEM-R and GSS at buffer sizes 200, 500 and 1000.
  > we show that DER also qualifies as a state-of-the-art baseline for future studies on this setting.
- **`C3`** [Section 5 Model Analysis, Figure 2(a)-(b)] (Tables: Figure 2): DER and DER++ converge to flatter, more robust minima than ER and FDR, shown by lower sensitivity to Gaussian parameter perturbations and lower total Fisher-information eigenvalues on Sequential CIFAR-10.
  > DER converges to flatter minima.
- **`C4`** [Section 5 Model Analysis, Figure 2(c)-(d)] (Tables: Figure 2): DER and DER++ produce better-calibrated, less overconfident networks than ER and FDR, with lower Expected Calibration Error on Sequential Tiny ImageNet without post-hoc calibration.
  > DER++ achieve a lower ECE than ER and FDR without further application of a posteriori calibration
- **`C5`** [Section 5 Model Analysis, subsection 'On the informativeness of DER's buffer', Figure 2(e)] (Tables: Figure 2): The DER memory buffer is a more informative summary of the full continual-learning problem than ER/FDR buffers: a network retrained from scratch only on the buffer, and one fine-tuned on it, achieve higher test accuracy, especially at small buffer sizes.
  > delivers the highest performance, surpassing ER, and FDR.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 6)

### [HIGH] Flatness evidence is confounded by parameter scaling and by training fit (`tkt_1e1104457b9f`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Figure 2(a) adds the same absolute amount of Gaussian noise to every parameter and reads a smaller loss increase as a flatter minimum. That reading is not intrinsic to the learned function: rescaling weights between layers can leave the network's input-output function unchanged while changing noise sensitivity by a large factor, and a logit-matching objective can systematically change weight scales. Figure 2(b) then treats the trace of the empirical Fisher matrix as a stand-in for Hessian flatness, but that trace is the average squared per-example gradient, which shrinks when a model fits its training data better even if curvature is unchanged. No tabulated Figure 2 values or run-to-run variability are reported, so the two panels do not isolate flatness from scaling and fit.

**Evidence Anchors:**
- **Location:** Section 5, discussion of Figure 2(a) (`text`)
> Firstly, as done in [44, 45], we consider the model at the end of training and add independent Gaussian
- **Location:** Section 5, discussion of Figure 2(a) (`text`)
> FDR reveal higher sensitivity to perturbations than DER and DER++. Furthermore, [6, 19, 20]
- **Location:** Section 5, discussion of Figure 2(b) (`text`)
> larger Hessian eigenvalues. At the end of training on S-CIFAR-10, we compute the empirical Fisher
- **Location:** Section 5, definition of the empirical Fisher matrix for Figure 2(b) (`text`)
> Information Matrix F = P ∇θL ∇θLT /N w.r.t. the whole training set (as an approximation of the
- **Location:** Section 5, interpretation of Figure 2(b) (`text`)
> and especially DER++ produce the lowest eigenvalues, which translates into flatter minima following

**Math / Logic Trace:**

Perturbation counterexample: a one-unit ReLU network with (w1,w2)=(2,3) and the same function with (20,0.3) both compute 6*ReLU(x) for every x. With independent Gaussian noise of the same sigma on each parameter, the expected perturbed squared error is proportional to sigma^2*(w1^2+w2^2)+sigma^4, giving a roughly 30-fold difference for identical functions (script prints 0.081266 versus 2.500578 on x=[1,2], ratio 30.7704). Fisher counterexample: for yhat=theta*x the Hessian is mean(x^2)=2.5 in both cases below, yet the empirical Fisher trace is 0.0000 for a perfect fit and 2.5000 with residuals [1,-1]. Hence a lower trace can reflect smaller residuals (DER and DER++ fit better in Table 2) rather than smaller curvature, and lower perturbation sensitivity need not mean a functionally flatter minimum.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Figure 2(a) adds the same absolute amount of Gaussian noise to every parameter and reads a smaller loss increase as a flatter minimum. That reading is not intrinsic to the learned function: rescaling weights between layers can leave the network's input-output function unchanged while changing noise sensitivity by a large factor, and a logit-matching objective can systematically change weight scales. Figure 2(b) then treats the trace of the empirical Fisher matrix as a stand-in for Hessian flatness, but that trace is the average squared per-example gradient, which shrinks when a model fits its training data better even if curvature is unchanged. No tabulated Figure 2 values or run-to-run variability are reported, so the two panels do not isolate flatness from scaling and fit.
  - **Anchor (Section 5, discussion of Figure 2(a), `text`):**
    > Firstly, as done in [44, 45], we consider the model at the end of training and add independent Gaussian
  - **Anchor (Section 5, discussion of Figure 2(a), `text`):**
    > FDR reveal higher sensitivity to perturbations than DER and DER++. Furthermore, [6, 19, 20]
  - **Anchor (Section 5, discussion of Figure 2(b), `text`):**
    > larger Hessian eigenvalues. At the end of training on S-CIFAR-10, we compute the empirical Fisher
  - **Anchor (Section 5, definition of the empirical Fisher matrix for Figure 2(b), `text`):**
    > Information Matrix F = P ∇θL ∇θLT /N w.r.t. the whole training set (as an approximation of the
  - **Anchor (Section 5, interpretation of Figure 2(b), `text`):**
    > and especially DER++ produce the lowest eigenvalues, which translates into flatter minima following
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed. I independently reproduced both counterexamples: two ReLU parameterizations of the identical function 6*ReLU(x) differ 30.77-fold in expected loss under the same absolute Gaussian perturbation (0.081266 vs 2.500578), and for yhat=theta*x the Hessian is 2.5000 in both cases while the empirical Fisher trace is 0.0000 for a perfect fit versus 2.5000 with residuals [1,-1]. The paper itself defines the Fisher matrix from per-example gradients, so its trace is mean squared gradient and shrinks with better training fit even at unchanged curvature; DER/DER++ also fit/perform better in Table 2. I found no footnote, appendix, or other defence reporting weight-scale/fit controls or tabulated Figure 2 values with variability. Citing standard perturbation/Hessian proxies does not remove these two confounds for the section's claim that DER/DER++ 'produce the lowest eigenvalues, which translates into flatter minima'.
  - **Anchor (Section 5, discussion of Figure 2(a), `text`):**
    > Firstly, as done in [44, 45], we consider the model at the end of training and add independent Gaussian
  - **Anchor (Section 5, discussion of Figure 2(a), `text`):**
    > FDR reveal higher sensitivity to perturbations than DER and DER++. Furthermore, [6, 19, 20]
  - **Anchor (Section 5, discussion of Figure 2(b), `text`):**
    > larger Hessian eigenvalues. At the end of training on S-CIFAR-10, we compute the empirical Fisher
  - **Anchor (Section 5, definition of the empirical Fisher matrix for Figure 2(b), `text`):**
    > Information Matrix F = P ∇θL ∇θLT /N w.r.t. the whole training set (as an approximation of the
  - **Anchor (Section 5, interpretation of Figure 2(b), `text`):**
    > and especially DER++ produce the lowest eigenvalues, which translates into flatter minima following

### [HIGH] MNIST-360 stream recipe reuses some training examples and skips most of them (`tkt_1acb84785325`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Appendix B says each digit's training images are split evenly into six groups and that each image is shown once during training. But the formula it gives for choosing a group in each round, with three rounds, picks groups 0, 1 and 1 for the first digit in a pair and groups 1, 2 and 2 for the second digit when integer division is applied. Group 0 does not exist because the groups are numbered 1 to 6, groups 3 to 6 are never picked, and groups 1 and 2 are picked again and again. So the written recipe contradicts the single-showing promise and the split-into-six design: a reader following it would skip most training images and repeat others, and the stream used for Table 3 cannot be rebuilt from the description as printed.

**Evidence Anchors:**
- **Location:** Section 4.3, guarantee that each example is shown once (`text`)
> once during the overall training; ii) two digits of the same class are never observed under the same
- **Location:** Appendix B.1, split of each digit's images into groups (`text`)
> As every MNIST digit d appears in 2 · R pseudo-tasks, we randomly split its example images evenly
- **Location:** Appendix B.1, group numbering i = 1 to 2R (`text`)
> i where i ∈{1, . . . , 2 · R}. The set of exemplars that are shown in Ψ(d1,d2)
- **Location:** Appendix B.1, group-choice formula for a round (`text`)
> [r/2]+1, where [r/2] is an integer division.
- **Location:** Appendix B.1, three rounds (R = 3) (`text`)
> experiments) at changing rotations. This means that MNIST-360 consists of 9 · R pseudo-tasks,

**Math / Logic Trace:**

R=3 and r=1,2,3. Integer division [r/2] gives 0,1,1. First-digit group indices are therefore [0,1,1]; second-digit indices are [r/2]+1 = [1,2,2]. One digit appears in six rounds/pairings (three as first digit, three as second), giving indices [0,1,1,1,2,2]. Valid groups are 1..6, so index 0 is undefined, groups 3,4,5,6 are unused, group 1 is used three times and group 2 twice. This contradicts the evenly split into six groups and the guarantee that each example is shown once.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Appendix B says each digit's training images are split evenly into six groups and that each image is shown once during training. But the formula it gives for choosing a group in each round, with three rounds, picks groups 0, 1 and 1 for the first digit in a pair and groups 1, 2 and 2 for the second digit when integer division is applied. Group 0 does not exist because the groups are numbered 1 to 6, groups 3 to 6 are never picked, and groups 1 and 2 are picked again and again. So the written recipe contradicts the single-showing promise and the split-into-six design: a reader following it would skip most training images and repeat others, and the stream used for Table 3 cannot be rebuilt from the description as printed.
  - **Anchor (Section 4.3, guarantee that each example is shown once, `text`):**
    > once during the overall training; ii) two digits of the same class are never observed under the same
  - **Anchor (Appendix B.1, split of each digit's images into groups, `text`):**
    > As every MNIST digit d appears in 2 · R pseudo-tasks, we randomly split its example images evenly
  - **Anchor (Appendix B.1, group numbering i = 1 to 2R, `text`):**
    > i where i ∈{1, . . . , 2 · R}. The set of exemplars that are shown in Ψ(d1,d2)
  - **Anchor (Appendix B.1, group-choice formula for a round, `text`):**
    > [r/2]+1, where [r/2] is an integer division.
  - **Anchor (Appendix B.1, three rounds (R = 3), `text`):**
    > experiments) at changing rotations. This means that MNIST-360 consists of 9 · R pseudo-tasks,
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed the Appendix B formula for R=3 and rounds r=1,2,3: integer division [r/2] gives 0,1,1, so the first digit in a pair is assigned groups 0,1,1 and the second digit groups 1,2,2. Across a digit's six appearances this gives 0,1,1,1,2,2, although valid groups are numbered 1 to 6. Groups 3, 4, 5 and 6 are therefore never used, group 1 is reused three times and group 2 twice, contradicting both the even split into six groups and the Section 4.3 guarantee that each example is shown once. I checked Appendix B equations (7)-(8), which reuse the same indices, and the rest of the text for an alternate 0-based explanation; none is given, and no replication code is present in the workspace to rescue the printed recipe. The stream for Table 3 cannot be rebuilt from the description as printed.
  - **Anchor (Section 4.3, guarantee that each example is shown once, `text`):**
    > once during the overall training; ii) two digits of the same class are never observed under the same
  - **Anchor (Appendix B.1, split of each digit's images into groups, `text`):**
    > As every MNIST digit d appears in 2 · R pseudo-tasks, we randomly split its example images evenly
  - **Anchor (Appendix B.1, group numbering i = 1 to 2R, `text`):**
    > i where i ∈{1, . . . , 2 · R}. The set of exemplars that are shown in Ψ(d1,d2)
  - **Anchor (Appendix B.1, group-choice formula for a round, `text`):**
    > [r/2]+1, where [r/2] is an integer division.
  - **Anchor (Appendix B.1, three rounds (R = 3), `text`):**
    > experiments) at changing rotations. This means that MNIST-360 consists of 9 · R pseudo-tasks,

### [HIGH] MNIST-360 competitors use very different batch sizes, so training amounts are not matched (`tkt_aae5c1d18f3d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** For the other benchmarks the paper deliberately fixes batch and buffer-batch sizes to avoid different methods taking different numbers of training steps. For MNIST-360 it instead tunes those sizes separately for every method and buffer size (Table 9). At buffer 200, for example, ER uses a batch size of 1 while DER uses 16, so on the same single-pass stream ER takes about 16 times as many training steps; at buffer 1000, DER++ draws 128 buffer examples per step while ER draws 16. Appendix B also states that the stream batch size is 16 in the experiments, yet 8 of the 15 method-and-buffer settings in Table 9 use a different stream batch size. Table 3 therefore mixes the effect of the learning method with the effect of very different training schedules and amounts of replay, so it cannot by itself isolate why DER and DER++ score higher.

**Evidence Anchors:**
- **Location:** Section 4.1, rationale for fixing batch sizes elsewhere (`text`)
> space, thus avoiding the flaw of a variable number of update steps for different methods.
- **Location:** Appendix G.1, batch sizes tuned for MNIST-360 (`text`)
> Conversely, batch size and minibatch size belong to the hyperparameter search space for experiments
- **Location:** Appendix G.1, MNIST-360 exception (`text`)
> on the novel MNIST-360 dataset. It must be noted that MER does not depend on batch size, as it
- **Location:** Appendix B.1, stated stream batch size (`text`)
> Given batch size B (B = 16 in our experiments),
- **Location:** Table 9, MNIST-360 selected settings for ER at buffers 200 and 500 (`table`)
> lr: 0.2 bs: 1 mbs: 16
- **Location:** Table 9, MNIST-360 selected settings for A-GEM-R (`table`)
> lr: 0.1 bs: 16 mbs: 128
- **Location:** Table 9, MNIST-360 selected setting for DER at buffer 1000 (`table`)
> lr: 0.1 bs: 8

**Math / Logic Trace:**

For a fixed one-pass stream of N examples, training steps are about N/bs and buffer draws are steps x mbs. Hardcoding Table 9 settings (ER 200/500: bs=1,mbs=16; DER 200: bs=16,mbs=64; DER 500: bs=16,mbs=16; ER 1000: bs=4,mbs=16; DER 1000: bs=8,mbs=16; DER++ 1000: bs=16,mbs=128) with N=16000 gives ER 16000 steps vs DER 1000 steps at buffers 200/500 (16x ratio), and at buffer 1000 ER 4000 steps/64000 buffer draws vs DER++ 1000 steps/128000 buffer draws. 8 of 15 settings have bs != 16, contradicting Appendix B's B=16 statement and the matched-steps rationale used elsewhere.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** For the other benchmarks the paper deliberately fixes batch and buffer-batch sizes to avoid different methods taking different numbers of training steps. For MNIST-360 it instead tunes those sizes separately for every method and buffer size (Table 9). At buffer 200, for example, ER uses a batch size of 1 while DER uses 16, so on the same single-pass stream ER takes about 16 times as many training steps; at buffer 1000, DER++ draws 128 buffer examples per step while ER draws 16. Appendix B also states that the stream batch size is 16 in the experiments, yet 8 of the 15 method-and-buffer settings in Table 9 use a different stream batch size. Table 3 therefore mixes the effect of the learning method with the effect of very different training schedules and amounts of replay, so it cannot by itself isolate why DER and DER++ score higher.
  - **Anchor (Section 4.1, rationale for fixing batch sizes elsewhere, `text`):**
    > space, thus avoiding the flaw of a variable number of update steps for different methods.
  - **Anchor (Appendix G.1, batch sizes tuned for MNIST-360, `text`):**
    > Conversely, batch size and minibatch size belong to the hyperparameter search space for experiments
  - **Anchor (Appendix G.1, MNIST-360 exception, `text`):**
    > on the novel MNIST-360 dataset. It must be noted that MER does not depend on batch size, as it
  - **Anchor (Appendix B.1, stated stream batch size, `text`):**
    > Given batch size B (B = 16 in our experiments),
  - **Anchor (Table 9, MNIST-360 selected settings for ER at buffers 200 and 500, `table`):**
    > lr: 0.2 bs: 1 mbs: 16
  - **Anchor (Table 9, MNIST-360 selected settings for A-GEM-R, `table`):**
    > lr: 0.1 bs: 16 mbs: 128
  - **Anchor (Table 9, MNIST-360 selected setting for DER at buffer 1000, `table`):**
    > lr: 0.1 bs: 8
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified Table 9 MNIST-360 settings directly: for example ER uses batch size 1 at buffers 200 and 500 while DER uses 16, and at buffer 1000 DER++ draws 128 buffer examples per step while ER draws 16. On a fixed single-pass stream the number of training steps is about stream length divided by batch size, so these settings imply up to 16-fold differences in update steps and very different amounts of replay per stream example; 8 of the 15 non-MER method-buffer settings do not use batch size 16 at all. Appendix G.1 discloses that batch and buffer-batch sizes were tuned for MNIST-360, but it gives no reason why the variable-step problem the paper itself says it avoids elsewhere does not apply here, and it does not resolve Appendix B's statement that the stream batch size is 16 in the experiments. Shared search grids do not remove the resulting confounding of method with training schedule. The disparity happens to disadvantage DER relative to ER at buffers 200 and 500, but at buffer 1000 and across other competitors the schedules still differ sharply, so Table 3 cannot by itself isolate the method effect.
  - **Anchor (Section 4.1, rationale for fixing batch sizes elsewhere, `text`):**
    > space, thus avoiding the flaw of a variable number of update steps for different methods.
  - **Anchor (Appendix G.1, batch sizes tuned for MNIST-360, `text`):**
    > Conversely, batch size and minibatch size belong to the hyperparameter search space for experiments
  - **Anchor (Appendix G.1, MNIST-360 exception, `text`):**
    > on the novel MNIST-360 dataset. It must be noted that MER does not depend on batch size, as it
  - **Anchor (Appendix B.1, stated stream batch size, `text`):**
    > Given batch size B (B = 16 in our experiments),
  - **Anchor (Table 9, MNIST-360 selected settings for ER at buffers 200 and 500, `table`):**
    > lr: 0.2 bs: 1 mbs: 16
  - **Anchor (Table 9, MNIST-360 selected settings for A-GEM-R, `table`):**
    > lr: 0.1 bs: 16 mbs: 128
  - **Anchor (Table 9, MNIST-360 selected setting for DER at buffer 1000, `table`):**
    > lr: 0.1 bs: 8

### [MEDIUM] Examples-per-second training rates leave out the 50 training passes (`tkt_21a429b46e79`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 5 reports 3.71 examples per second for DER++ and 0.73 for GSS on Sequential CIFAR-10. The protocol trains for 50 epochs per task, so the 45,000 training examples (50,000 minus the 10% validation split) are presented 2,250,000 times, before counting any replayed buffer examples. At the stated rates that would take about 168 hours for DER++ and 856 hours for GSS, far beyond the 18-hour axis of Figure 2(f) and the roughly 2.5-hour DER time stated in Section 4.2. The stated rates instead match unique examples divided by total time (3.37 and 17.12 hours), i.e. the 50 passes were omitted. The relative ordering of methods is preserved, but the absolute speeds and the hardly-viable judgement are wrong by about fiftyfold.

**Evidence Anchors:**
- **Location:** Section 4.1, training protocol (`text`)
> is sufficient. Conversely, we increase the number of epochs to 50 for Sequential CIFAR-10 and
- **Location:** Section 4.1, validation split (`text`)
> set, the latter obtained by sampling 10% of the training set. For the Domain-IL scenario, we make
- **Location:** Section 4.2 footnote on training time (`text`)
> approximately 2.5 hours on Seq. CIFAR-10, MER takes 300 hours – see Sec. 5 for further comparisons).
- **Location:** Figure 2(f) axis label (`text`)
> Time [hours]
- **Location:** Figure 2(f) time axis maximum (`text`)
> 18
- **Location:** Section 5, training-time discussion (`text`)
> of previously seen tasks; iii) GSS is extremely slow (0.73 examples per second on average, while
- **Location:** Section 5, training-time discussion (`text`)
> DER++ processes 3.71 examples per second), making it hardly viable in practical scenarios.

**Math / Logic Trace:**

45,000 unique examples x 50 epochs = 2,250,000 stream presentations. 2,250,000 / 3.71 / 3600 = 168.46 hours for DER++ and 2,250,000 / 0.73 / 3600 = 856.16 hours for GSS, both incompatible with Figure 2(f) (axis maximum 18 hours) and with DER at about 2.5 hours. Dividing only the unique count by the stated rates gives 3.37 hours (DER++) and 17.12 hours (GSS), inside the axis, showing the epoch factor of 50 was dropped; corrected stream throughputs are about 185.5 and 36.5 examples per second. Using the full 50,000 examples instead gives 187.18 and 951.29 hours, so the contradiction does not depend on the validation-split detail.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 5 reports 3.71 examples per second for DER++ and 0.73 for GSS on Sequential CIFAR-10. The protocol trains for 50 epochs per task, so the 45,000 training examples (50,000 minus the 10% validation split) are presented 2,250,000 times, before counting any replayed buffer examples. At the stated rates that would take about 168 hours for DER++ and 856 hours for GSS, far beyond the 18-hour axis of Figure 2(f) and the roughly 2.5-hour DER time stated in Section 4.2. The stated rates instead match unique examples divided by total time (3.37 and 17.12 hours), i.e. the 50 passes were omitted. The relative ordering of methods is preserved, but the absolute speeds and the hardly-viable judgement are wrong by about fiftyfold.
  - **Anchor (Section 4.1, training protocol, `text`):**
    > is sufficient. Conversely, we increase the number of epochs to 50 for Sequential CIFAR-10 and
  - **Anchor (Section 4.1, validation split, `text`):**
    > set, the latter obtained by sampling 10% of the training set. For the Domain-IL scenario, we make
  - **Anchor (Section 4.2 footnote on training time, `text`):**
    > approximately 2.5 hours on Seq. CIFAR-10, MER takes 300 hours – see Sec. 5 for further comparisons).
  - **Anchor (Figure 2(f) axis label, `text`):**
    > Time [hours]
  - **Anchor (Figure 2(f) time axis maximum, `text`):**
    > 18
  - **Anchor (Section 5, training-time discussion, `text`):**
    > of previously seen tasks; iii) GSS is extremely slow (0.73 examples per second on average, while
  - **Anchor (Section 5, training-time discussion, `text`):**
    > DER++ processes 3.71 examples per second), making it hardly viable in practical scenarios.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed by direct arithmetic under either dataset-size assumption. Sequential CIFAR-10 uses 50 epochs per task, so 45,000 post-validation examples (or 50,000 before the split) correspond to 2,250,000 (or 2,500,000) stream presentations before replay. At the stated 3.71 examples/s for DER++ and 0.73 examples/s for GSS that implies 168.46 h (187.18 h on 50,000) and 856.16 h (951.29 h), incompatible with the 18-hour Figure 2(f) axis and the roughly 2.5-hour DER time in Section 4.2. Counting unique examples only gives 3.37 h and 17.12 h after the split, matching the figure scale, showing the 50-pass factor was omitted. I found no appendix/footnote redefining the rate as unique examples per second. Relative ordering is preserved, but the absolute rates and 'hardly viable' judgement are wrong by about fiftyfold.
  - **Anchor (Section 4.1, training protocol, `text`):**
    > is sufficient. Conversely, we increase the number of epochs to 50 for Sequential CIFAR-10 and
  - **Anchor (Section 4.1, validation split, `text`):**
    > set, the latter obtained by sampling 10% of the training set. For the Domain-IL scenario, we make
  - **Anchor (Section 4.2 footnote on training time, `footnote`):**
    > approximately 2.5 hours on Seq. CIFAR-10, MER takes 300 hours – see Sec. 5 for further comparisons).
  - **Anchor (Figure 2(f) axis label, `text`):**
    > Time [hours]
  - **Anchor (Section 5, training-time discussion, `text`):**
    > of previously seen tasks; iii) GSS is extremely slow (0.73 examples per second on average, while
  - **Anchor (Section 5, training-time discussion, `text`):**
    > DER++ processes 3.71 examples per second), making it hardly viable in practical scenarios.

### [MEDIUM] At buffer 1000 on MNIST-360, DER and DER++ are effectively tied with ER (`tkt_f45641cdc077`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 3 reports, at the largest buffer size of 1000, DER at 75.97 plus or minus 2.08 and DER++ at 76.03 plus or minus 1.61, against ER at 75.18 plus or minus 1.50. The gaps are only 0.79 and 0.85 points, well inside the reported spreads, and the three ranges overlap almost completely. Treating the reported spreads as standard deviations over ten runs (the run count stated for the main results; Table 3 itself does not state its run count) gives Welch p-values of about 0.34 and 0.24, and the result is also not significant with three runs. The text's unqualified statement that DER and DER++ outperform other approaches is therefore overstated at buffer 1000, even though the gaps at buffers 200 and 500 (about 4 to 6 points) are much clearer.

**Evidence Anchors:**
- **Location:** Section 4.3, interpretation of Table 3 (`text`)
> outperform other approaches in such a challenging scenario, supporting the effectiveness of the
- **Location:** Table 3, buffer 1000, ER (`table`)
> 75.18±1.50
- **Location:** Table 3, buffer 1000, DER (`table`)
> 75.97±2.08
- **Location:** Table 3, buffer 1000, DER++ (`table`)
> 76.03±1.61
- **Location:** Section 4.2, ten-run protocol for the main results (`text`)
> Results are averaged across ten runs, each one involving a different initialization.

**Math / Logic Trace:**

Buffer-1000 differences: DER-ER = 75.97-75.18 = 0.79; DER++-ER = 76.03-75.18 = 0.85. Mean-plus-minus-spread intervals are ER [73.68,76.68], DER [73.89,78.05], DER++ [74.42,77.64]. Welch tests with n=10 give SE=0.811, t=0.97, p=0.344 for DER vs ER and SE=0.696, t=1.22, p=0.238 for DER++ vs ER; with n=3, p=0.625 and p=0.540. By contrast at buffers 200/500 the same calculation gives p<0.001, so the weakness is localised to buffer 1000.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 3 reports, at the largest buffer size of 1000, DER at 75.97 plus or minus 2.08 and DER++ at 76.03 plus or minus 1.61, against ER at 75.18 plus or minus 1.50. The gaps are only 0.79 and 0.85 points, well inside the reported spreads, and the three ranges overlap almost completely. Treating the reported spreads as standard deviations over ten runs (the run count stated for the main results; Table 3 itself does not state its run count) gives Welch p-values of about 0.34 and 0.24, and the result is also not significant with three runs. The text's unqualified statement that DER and DER++ outperform other approaches is therefore overstated at buffer 1000, even though the gaps at buffers 200 and 500 (about 4 to 6 points) are much clearer.
  - **Anchor (Section 4.3, interpretation of Table 3, `text`):**
    > outperform other approaches in such a challenging scenario, supporting the effectiveness of the
  - **Anchor (Table 3, buffer 1000, ER, `table`):**
    > 75.18±1.50
  - **Anchor (Table 3, buffer 1000, DER, `table`):**
    > 75.97±2.08
  - **Anchor (Table 3, buffer 1000, DER++, `table`):**
    > 76.03±1.61
  - **Anchor (Section 4.2, ten-run protocol for the main results, `text`):**
    > Results are averaged across ten runs, each one involving a different initialization.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified the Table 3 buffer-1000 values in the parsed table: ER 75.18±1.50, DER 75.97±2.08 and DER++ 76.03±1.61. The gaps over ER are only 0.79 and 0.85 points and the mean-plus-minus-spread ranges overlap almost completely. Treating the spreads as standard deviations over the ten runs stated for the main results, an independent Welch calculation gives p about 0.34 for DER versus ER and p about 0.24 for DER++ versus ER; with three runs the values are also far from significant. No paired test, significance claim or buffer-specific qualification appears in Section 4.3, the discussion or the conclusions to defend the unqualified statement that DER and DER++ outperform other approaches at this buffer size. The gaps at buffers 200 and 500 are about 4 to 6 points and are much clearer, so this is a localised minor overstatement at buffer 1000, as the ticket states.
  - **Anchor (Section 4.3, interpretation of Table 3, `text`):**
    > outperform other approaches in such a challenging scenario, supporting the effectiveness of the
  - **Anchor (Table 3, buffer 1000, ER, `table`):**
    > 75.18±1.50
  - **Anchor (Table 3, buffer 1000, DER, `table`):**
    > 75.97±2.08
  - **Anchor (Table 3, buffer 1000, DER++, `table`):**
    > 76.03±1.61
  - **Anchor (Section 4.2, ten-run protocol for the main results, `text`):**
    > Results are averaged across ten runs, each one involving a different initialization.

### [LOW] MER's chosen setting on MNIST-360 was outside its stated search grid (`tkt_257c307aa0e7`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `code_table_mismatch`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 10 lists the search grid for MNIST-360 and gives MER a single possible value for its replay parameter nb, namely 1. Table 9 nevertheless reports nb equal to 3 as the selected setting for MER at all three buffer sizes. A value of 3 cannot have been selected from a grid containing only 1, so at least one of the two tables is wrong and MER's tuning on MNIST-360 cannot be reproduced as described. This looks minor for the ranking itself because MER trails DER and DER++ by several points in Table 3, but it means the reported tuning for a competitor is unreliable.

**Evidence Anchors:**
- **Location:** Table 9, MNIST-360 selected settings for MER (`table`)
> γ: 1 nb: 3
- **Location:** Table 10, MNIST-360 search grid for MER (`table`)
> nb | [1.0] [1.0] [1] |

**Math / Logic Trace:**

Table 10 grid for MER nb on MNIST-360 is [1]. Table 9 selected nb is 3 at buffers 200, 500 and 1000. Membership check: 3 is not in [1], for all three buffers (script prints 3 of 3 outside). Hence selected settings lie outside the stated search space.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 10 lists the search grid for MNIST-360 and gives MER a single possible value for its replay parameter nb, namely 1. Table 9 nevertheless reports nb equal to 3 as the selected setting for MER at all three buffer sizes. A value of 3 cannot have been selected from a grid containing only 1, so at least one of the two tables is wrong and MER's tuning on MNIST-360 cannot be reproduced as described. This looks minor for the ranking itself because MER trails DER and DER++ by several points in Table 3, but it means the reported tuning for a competitor is unreliable.
  - **Anchor (Table 9, MNIST-360 selected settings for MER, `table`):**
    > γ: 1 nb: 3
  - **Anchor (Table 10, MNIST-360 search grid for MER, `table`):**
    > nb | [1.0] [1.0] [1] |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified both printed tables: Table 9 reports MER nb equal to 3 on MNIST-360 at buffers 200, 500 and 1000, while the MNIST-360 grid in Table 10 lists MER nb as [1] only. A selected value of 3 cannot come from a grid containing only 1, at any of the three buffer sizes. Appendix G.1 notes that MER does not depend on batch size, but that does not explain this nb discrepancy, and no footnote or other appendix text reconciles the two tables. At least one table must therefore be wrong and MER tuning on MNIST-360 cannot be reproduced as described. This is minor for the ranking itself because MER trails DER and DER++ by several points in Table 3, but the reported competitor tuning is unreliable.
  - **Anchor (Table 9, MNIST-360 selected settings for MER, `table`):**
    > γ: 1 nb: 3
  - **Anchor (Table 10, MNIST-360 search grid for MER, `table`):**
    > nb | [1.0]
    > [1.0]
    > [1] |


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 3)

Preserved for precision auditing, false-positive analysis, and prompt tuning.

<details>
<summary>Expand 3 withdrawn ticket(s)</summary>

### [HIGH] Buffer-retraining test mixes the saved examples with extra stored teacher outputs (`tkt_eceeb12d36d3`)

- **Verdict:** `WITHDRAWN`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** DER and the ER baseline both fill their buffers by reservoir sampling, so the example-selection procedure is the same. What differs is what is stored with each example: DER keeps the network's logit vector instead of the ground-truth label, and Algorithm 1 stores no label at all. Retraining a network from scratch on a DER buffer must therefore learn from those stored teacher outputs, which encode a model already trained on the full stream, whereas ER retrains from hard labels. The Figure 2(e) gap thus reflects extra teacher information packed into each buffered example, not evidence that DER-selected examples better summarize the underlying distribution, and the text does not specify the retraining loss that would separate these explanations.

**Evidence Anchors:**
- **Location:** Section 3, definition of what DER stores in its buffer (`text`)
> methods [1, 8, 34], we retain the network’s logits z ≜hθt(x), instead of the ground truth labels y.
- **Location:** Algorithm 1, DER buffer update (input and logits, no label) (`text`)
> M ←reservoir(M, (x, z))
- **Location:** Section 3, DER reservoir sampling (`text`)
> sampling strategy, we adopt reservoir sampling [41]: this way, we select |M| random samples from
- **Location:** Appendix F.2, ER buffer strategy used for comparison (`text`)
> worth noting that the ER we compared with was equipped with the reservoir strategy; therefore, it
- **Location:** Section 5, buffer-retraining experiment introducing Figure 2(e) (`text`)
> the training set: we can hence compare how memories produced by DER, ER, and FDR summarize
- **Location:** Section 5, interpretation of Figure 2(e) (`text`)
> delivers the highest performance, surpassing ER, and FDR. This is particularly evident for smaller

**Math / Logic Trace:**

Logic chain: (1) both buffers use reservoir selection, so selection quality is held fixed; (2) DER tuples are (x, z) with a 10-number logit target on Sequential CIFAR-10 (5 tasks x 2 classes), ER tuples are an input plus one hard label; (3) a from-scratch learner trained on the DER buffer can only use the stored logits as targets, i.e. distillation from a teacher trained on all streamed data. The script quantifies the target difference: 40 bytes of float32 logits versus 8 bytes for one int64 label per example (163,840 extra target bytes at buffer 5120). Any retraining advantage is therefore attributable to the stored teacher outputs, not to more informative example selection.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** DER and the ER baseline both fill their buffers by reservoir sampling, so the example-selection procedure is the same. What differs is what is stored with each example: DER keeps the network's logit vector instead of the ground-truth label, and Algorithm 1 stores no label at all. Retraining a network from scratch on a DER buffer must therefore learn from those stored teacher outputs, which encode a model already trained on the full stream, whereas ER retrains from hard labels. The Figure 2(e) gap thus reflects extra teacher information packed into each buffered example, not evidence that DER-selected examples better summarize the underlying distribution, and the text does not specify the retraining loss that would separate these explanations.
  - **Anchor (Section 3, definition of what DER stores in its buffer, `text`):**
    > methods [1, 8, 34], we retain the network’s logits z ≜hθt(x), instead of the ground truth labels y.
  - **Anchor (Algorithm 1, DER buffer update (input and logits, no label), `text`):**
    > M ←reservoir(M, (x, z))
  - **Anchor (Section 3, DER reservoir sampling, `text`):**
    > sampling strategy, we adopt reservoir sampling [41]: this way, we select |M| random samples from
  - **Anchor (Appendix F.2, ER buffer strategy used for comparison, `text`):**
    > worth noting that the ER we compared with was equipped with the reservoir strategy; therefore, it
  - **Anchor (Section 5, buffer-retraining experiment introducing Figure 2(e), `text`):**
    > the training set: we can hence compare how memories produced by DER, ER, and FDR summarize
  - **Anchor (Section 5, interpretation of Figure 2(e), `text`):**
    > delivers the highest performance, surpassing ER, and FDR. This is particularly evident for smaller
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** Overstated and aimed at a claim the authors do not make. The ticket is correct that both methods use reservoir sampling and that DER stores logits rather than labels, and the retraining loss is underspecified. But Section 5 explicitly frames the hypothesis around network responses and the knowledge inherent in the stored buffer, and its operational criterion is a learner trained only on that buffer artifact versus joint training. The stored target is therefore the deliberate intervention being tested, openly described in Section 3, not hidden extra information outside the buffer. Reservoir sameness controls example selection precisely so the stored-response difference can be compared. The ticket reinterprets 'memories produced by DER, ER, and FDR' as 'selected examples alone', which the text does not claim. The byte-count script only quantifies the already-disclosed target difference and does not refute the artifact-level informativeness test as written.
  - **Anchor (Section 5, introduction, `text`):**
    > optimization trajectory, as opposed to ones at task boundaries and ground truth labels.
  - **Anchor (Section 5, buffer informativeness discussion, `text`):**
    > Network responses provide a rich description of the
  - **Anchor (Section 5, buffer informativeness discussion, `text`):**
    > knowledge inherent in its memory buffer: when compared to the one built by ER, the former
  - **Anchor (Section 5, buffer informativeness discussion, `text`):**
    > represents a more informative summary of the overall (full) CL problem. If that were the case, a new
  - **Anchor (Section 5, buffer informativeness discussion, `text`):**
    > learner trained only on the buffer would yield an accuracy that is closer to the one given by jointly
  - **Anchor (Section 5, buffer-retraining experiment introducing Figure 2(e), `text`):**
    > the training set: we can hence compare how memories produced by DER, ER, and FDR summarize
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `WITHDRAWN`
  - **Rationale:** Withdrawn. The invalidating text is the hypothesis framing immediately preceding the experiment: the authors posit that DER's merits result from knowledge inherent in its memory buffer, that network responses describe the data point, and that a learner trained only on the buffer should approach joint training. The stored logits are therefore the openly defined intervention being evaluated at the artifact level (the buffer/memory DER produces), not hidden information outside it, and identical reservoir selection is the control that isolates the stored-target difference by design. My R1 headline re-scoped the claim to 'saved examples alone', which the quoted sentences do not claim; 'memories produced by DER, ER, and FDR' denotes each collected buffer including its stored targets. The unspecified retraining loss is a reproducibility gap, but it does not convert the intended artifact comparison into the alleged confound.
  - **Anchor (Section 5, buffer informativeness discussion, `text`):**
    > Network responses provide a rich description of the
  - **Anchor (Section 5, buffer informativeness discussion, `text`):**
    > we posit that the merits of DER also result from
  - **Anchor (Section 5, buffer informativeness discussion, `text`):**
    > knowledge inherent in its memory buffer: when compared to the one built by ER, the former
  - **Anchor (Section 5, buffer informativeness discussion, `text`):**
    > represents a more informative summary of the overall (full) CL problem. If that were the case, a new
  - **Anchor (Section 5, buffer-retraining experiment introducing Figure 2(e), `text`):**
    > To validate this idea, we train a network from scratch using the memory buffer as
  - **Anchor (Section 5, buffer-retraining experiment introducing Figure 2(e), `text`):**
    > the training set: we can hence compare how memories produced by DER, ER, and FDR summarize

### [MEDIUM] Lower calibration error claim is confounded by much higher accuracy (`tkt_e3b012471098`)

- **Verdict:** `WITHDRAWN`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The calibration panels use Sequential Tiny ImageNet with buffer 500, the setting where Table 2 reports Class-IL accuracy of 19.38 for DER++ versus 9.99 for ER, a 9.39 percentage point gap. Expected Calibration Error averages gaps between confidence and accuracy, so a substantially more accurate model earns a lower ECE mechanically at the same confidence level. The text moves from lower ECE to less overconfident, yet reports no ECE table, no binning details, and no run-to-run variability for Figure 2(c)-(d), so the accuracy-driven part of the ECE gap cannot be separated from genuinely better per-bin calibration.

**Evidence Anchors:**
- **Location:** Figure 2(c) label (`text`)
> (c) Calibration Error [ ↓]
- **Location:** Figure 2(c) setting label (`text`)
> (S-TINYIMG, buffer 500)
- **Location:** Section 5, calibration discussion (`text`)
> Fig. 2(c, d) shows, for TinyImageNet, the value of the Expected Calibration Error (ECE) [31] during
- **Location:** Section 5, calibration discussion (`text`)
> DER++ achieve a lower ECE than ER and FDR without further application of a posteriori calibration
- **Location:** Section 5, interpretation of Figure 2(c)-(d) (`text`)
> Dark Experience are less overconfident and, therefore, easier to interpret. As a final remark, Liu et al.
- **Location:** Table 2, buffer 500 row for DER++ (Sequential Tiny ImageNet Class-IL accuracy 19.38) (`text`)
> DER++ (ours) 72.70±1.36 93.88±0.50 19.38±1.41 51.91±0.68 88.21±0.39 92.77±1.05
- **Location:** Table 2, buffer 500 block, ER Sequential Tiny ImageNet Class-IL accuracy (`text`)
> 9.99±0.29

**Math / Logic Trace:**

In the one-bin mean-confidence case, ECE is |c - accuracy|. For any common mean confidence c at or above both accuracies, the ER-minus-DER++ difference is exactly the accuracy gap: 19.38% minus 9.99% = 9.39 percentage points (0.0939), for c=0.30, 0.50, 0.80 and 1.00 alike, as the script prints. Binned ECE has the same accuracy component bin-by-bin, so the reported ECE ordering alone does not identify better calibration independently of the large accuracy advantage in Table 2.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The calibration panels use Sequential Tiny ImageNet with buffer 500, the setting where Table 2 reports Class-IL accuracy of 19.38 for DER++ versus 9.99 for ER, a 9.39 percentage point gap. Expected Calibration Error averages gaps between confidence and accuracy, so a substantially more accurate model earns a lower ECE mechanically at the same confidence level. The text moves from lower ECE to less overconfident, yet reports no ECE table, no binning details, and no run-to-run variability for Figure 2(c)-(d), so the accuracy-driven part of the ECE gap cannot be separated from genuinely better per-bin calibration.
  - **Anchor (Figure 2(c) label, `text`):**
    > (c) Calibration Error [ ↓]
  - **Anchor (Figure 2(c) setting label, `text`):**
    > (S-TINYIMG, buffer 500)
  - **Anchor (Section 5, calibration discussion, `text`):**
    > Fig. 2(c, d) shows, for TinyImageNet, the value of the Expected Calibration Error (ECE) [31] during
  - **Anchor (Section 5, calibration discussion, `text`):**
    > DER++ achieve a lower ECE than ER and FDR without further application of a posteriori calibration
  - **Anchor (Section 5, interpretation of Figure 2(c)-(d), `text`):**
    > Dark Experience are less overconfident and, therefore, easier to interpret. As a final remark, Liu et al.
  - **Anchor (Table 2, buffer 500 row for DER++ (Sequential Tiny ImageNet Class-IL accuracy 19.38), `text`):**
    > DER++ (ours) 72.70±1.36 93.88±0.50 19.38±1.41 51.91±0.68 88.21±0.39 92.77±1.05
  - **Anchor (Table 2, buffer 500 block, ER Sequential Tiny ImageNet Class-IL accuracy, `text`):**
    > 9.99±0.29
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** Overstated as a major identification flaw. The 19.38 vs 9.99 Class-IL accuracy gap at buffer 500 is real, and the absence of an ECE table/binning details/variability is a reporting weakness, but the ticket's quantitative claim rests on imposing a common mean confidence for both models in a one-bin calculation. That assumption is not in the paper and begs the question: if DER/DER++ assign lower/more appropriate confidence, that per-confidence closeness is calibration itself. Higher accuracy alone does not mechanically guarantee lower binned ECE (e.g. 19% accuracy at 90% confidence gives ECE 0.71). The authors also present both ECE over training and a final reliability diagram, and define calibration as confidence corresponding to accuracy, so accuracy-versus-confidence per bin is the evidence offered, not overall accuracy alone. At most the ticket shows an unquantified contribution cannot be numerically separated from the figure; it does not establish that much of the advantage simply follows from accuracy.
  - **Anchor (Section 5, calibration discussion, `text`):**
    > Fig. 2(c, d) shows, for TinyImageNet, the value of the Expected Calibration Error (ECE) [31] during
  - **Anchor (Section 5, calibration discussion, `text`):**
    > the training and the reliability diagram at the end of it respectively. It can be seen that DER and
  - **Anchor (Section 5, definition of calibration, `text`):**
    > measuring how much the confidence of its predictions corresponds to its accuracy. Ideally, we expect
  - **Anchor (Figure 2(d) reliability diagram label, `text`):**
    > Perfect Calibration
  - **Anchor (Section 5, calibration discussion, `text`):**
    > DER++ achieve a lower ECE than ER and FDR without further application of a posteriori calibration
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `WITHDRAWN`
  - **Rationale:** Withdrawn as a major identification flaw. I re-ran the arithmetic without the R1 common-confidence assumption: at the same Table 2 accuracies (DER++ 19.38%, ER 9.99%, buffer 500), assigning DER++ its matched confidence and ER 0.90 gives ECEs 0.0000 vs 0.8001, while reversing those confidence assignments gives 0.7062 vs 0.0000 (script below). The 9.39pp gap therefore does not by itself produce the ECE ordering; the R1 one-bin script assumed away exactly the per-confidence closeness that is calibration. The paper defines calibration as confidence corresponding to accuracy and presents the reliability diagram at the end of training alongside ECE over training, so Fig. 2(d)'s confidence-versus-accuracy points are direct evidence beyond overall accuracy. The absence of a numeric ECE table, binning details, and variability remains a reporting limitation, but it no longer supports the ticket's claim that much of the advantage simply follows from higher accuracy.
  - **Anchor (Section 5, definition of calibration, `text`):**
    > measuring how much the confidence of its predictions corresponds to its accuracy. Ideally, we expect
  - **Anchor (Section 5, calibration discussion, `text`):**
    > the training and the reliability diagram at the end of it respectively. It can be seen that DER and
  - **Anchor (Figure 2(d) reliability diagram label, `text`):**
    > Perfect Calibration
  - **Anchor (Section 5, calibration discussion, `text`):**
    > DER++ achieve a lower ECE than ER and FDR without further application of a posteriori calibration
  - **Verification Command (`analysis`):** `python3 -c 'acc_d=19.38/100; acc_e=9.99/100; print("acc gap pp", round((acc_d-acc_e)*100,2)); print("common conf 0.50 ECE DER++", round(abs(0.50-acc_d),4), "ER", round(abs(0.50-acc_e),4)); print("matched-conf DER++ ECE", round(abs(acc_d-acc_d),4), "overconfident ER conf0.90 ECE", round(abs(0.90-acc_e),4)); print("overconfident DER++ conf0.90 ECE", round(abs(0.90-acc_d),4), "matched-conf ER ECE", round(abs(acc_e-acc_e),4))'` (exit `0` — Prints acc gap pp 9.39; common conf 0.50 ECE DER++ 0.3062 ER 0.4001; matched-conf DER++ ECE 0.0 overconfident ER conf0.90 ECE 0.8001; overconfident DER++ conf0.90 ECE 0.7062 matched-conf ER ECE 0.0. Same Table 2 accuracies are thus compatible with either ECE ordering once confidence assignment varies.)

### [MEDIUM] Fine-tuning check trains on examples taken from the test set (`tkt_3d7d0151560c`)

- **Verdict:** `WITHDRAWN`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** To simulate new examples from an old distribution, the authors sample labelled examples from the test set, fine-tune the buffer-trained models on them, and then score accuracy on the remainder of that same test set. The test set is therefore used for training before evaluation, so it is no longer an untouched held-out set and the fine-tuning comparison can reflect adaptation to the test pool rather than specialization learned from a fresh stream. A clean version would draw the adaptation examples from the training or validation stream, keeping the test set exclusively for final scoring.

**Evidence Anchors:**
- **Location:** Section 5, fine-tuning experiment on buffer-trained models (`text`)
> available on the stream. We simulate it by sampling 10 samples per class from the test set and then
- **Location:** Section 5, fine-tuning experiment on buffer-trained models (`text`)
> fine-tuning on them with no regularization; Fig. 2 reports the average accuracy on the remainder of
- **Location:** Section 5, fine-tuning experiment on buffer-trained models (`text`)
> the test set of each task: here too, DER’s buffer yields better performance than ER and FDR, thus

**Math / Logic Trace:**

Protocol logic: fine-tuning examples are drawn from the evaluation set (10 per class), the model is then updated on those labelled test examples with no regularization, and performance is measured on the remainder of the same test set. Even though the scored examples are disjoint from the fine-tuning examples, labelled test data influenced the model, breaking the held-out-test separation that the accuracy claim relies on.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** To simulate new examples from an old distribution, the authors sample labelled examples from the test set, fine-tune the buffer-trained models on them, and then score accuracy on the remainder of that same test set. The test set is therefore used for training before evaluation, so it is no longer an untouched held-out set and the fine-tuning comparison can reflect adaptation to the test pool rather than specialization learned from a fresh stream. A clean version would draw the adaptation examples from the training or validation stream, keeping the test set exclusively for final scoring.
  - **Anchor (Section 5, fine-tuning experiment on buffer-trained models, `text`):**
    > available on the stream. We simulate it by sampling 10 samples per class from the test set and then
  - **Anchor (Section 5, fine-tuning experiment on buffer-trained models, `text`):**
    > fine-tuning on them with no regularization; Fig. 2 reports the average accuracy on the remainder of
  - **Anchor (Section 5, fine-tuning experiment on buffer-trained models, `text`):**
    > the test set of each task: here too, DER’s buffer yields better performance than ER and FDR, thus
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** Overstated for the comparative claim. It is true that the adaptation samples are drawn from the test set, and a separate validation/stream pool would be cleaner. However the authors disclose this as a simulation of new examples from an old distribution becoming available, and explicitly score on the remainder of the test set, i.e. examples disjoint from the 10-per-class fine-tuning samples. The scored remainder is therefore held out from fine-tuning, and the same adaptation protocol is applied across ER/FDR/DER buffer-trained models, so no differential leakage into the scored items is shown. Training on a disjoint adaptation split drawn from the same held-out distribution is the intended fresh-stream simulation, not evidence that the relative buffer comparison merely reflects test-pool adaptation. The ticket's 'no longer an untouched held-out set' inference ignores the stated remainder.
  - **Anchor (Section 5, fine-tuning experiment purpose, `text`):**
    > to an already seen task: this would be the case of new examples from an old distribution becoming
  - **Anchor (Section 5, fine-tuning experiment on buffer-trained models, `text`):**
    > available on the stream. We simulate it by sampling 10 samples per class from the test set and then
  - **Anchor (Section 5, fine-tuning experiment on buffer-trained models, `text`):**
    > fine-tuning on them with no regularization; Fig. 2 reports the average accuracy on the remainder of
  - **Anchor (Section 5, fine-tuning experiment on buffer-trained models, `text`):**
    > the test set of each task: here too, DER’s buffer yields better performance than ER and FDR, thus
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `WITHDRAWN`
  - **Rationale:** Withdrawn as a flaw in the comparative claim. The text states the purpose (new examples from an already-seen distribution becoming available on the stream), discloses sampling 10 per class from the test set for fine-tuning, and states that scoring uses the remainder of each task's test set. The scored remainder is therefore disjoint from the labelled adaptation samples, so no scored item was trained on, and the identical adaptation protocol is applied to each buffer-trained model. Functionally this is an adaptation/evaluation split carved from the held-out pool, which is untidy nomenclature for an untouched-test reading but does not create the differential leakage into scored items my ticket alleged. The relative DER-versus-ER/FDR statement is about post-adaptation accuracy on that remainder, which the stated design supports.
  - **Anchor (Section 5, fine-tuning experiment purpose, `text`):**
    > to an already seen task: this would be the case of new examples from an old distribution becoming
  - **Anchor (Section 5, fine-tuning experiment on buffer-trained models, `text`):**
    > available on the stream. We simulate it by sampling 10 samples per class from the test set and then
  - **Anchor (Section 5, fine-tuning experiment on buffer-trained models, `text`):**
    > fine-tuning on them with no regularization; Fig. 2 reports the average accuracy on the remainder of
  - **Anchor (Section 5, fine-tuning experiment on buffer-trained models, `text`):**
    > the test set of each task: here too, DER’s buffer yields better performance than ER and FDR, thus

</details>
