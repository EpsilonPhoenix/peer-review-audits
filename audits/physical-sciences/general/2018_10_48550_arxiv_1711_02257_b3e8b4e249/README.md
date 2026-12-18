# Audit Report: GradNorm: Gradient Normalization for Adaptive Loss Balancing in Deep Multitask Networks

## Executive Summary

- **Paper ID:** `10_48550_arxiv_1711_02257_b3e8b4e249`
- **Status:** `in_review`
- **Authors:** Chen Zhao, Vijay Badrinarayanan, Chen‐Yu Lee, Andrew Rabinovich
- **Year:** 2018
- **Venue:** International Conference on Machine Learning
- **Discipline:** Physical Sciences
- **DOI:** `10.48550/arxiv.1711.02257`
- **arXiv ID:** `1711.02257`
- **Paper Type:** `methodological`
- **Identification Strategy:** No causal identification strategy; controlled computational benchmark experiments comparing GradNorm (varying asymmetry alpha) against equal-weight, uncertainty-weighting (Kendall et al. 2017), GradNorm-static, single-task, and random-weight grid-search baselines, generally under shared architectures, datasets, and reported training protocols, plus a synthetic toy experiment with matched initialization and seed.
- **Generated At:** 2026-12-18 02:43:18 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 5 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 1 |
| Total Tickets | 6 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 5.2, Table 1] (Tables: Table 1, table_2): On NYUv2+seg (VGG SegNet), GradNorm with alpha=1.5 improves all three test tasks over the equal-weights baseline and matches or surpasses the best single-task network per task within statistical noise, as claimed by the authors.
  > improves the performance of all three tasks with respect
- **`C2`** [Section 5.2, Table 2 and Figure 3] (Tables: Table 2, table_3): On the larger augmented NYUv2+kpts dataset (depth, keypoints, normals; alpha=1.5), GradNorm outperforms other multitask methods on both VGG and ResNet backbones and matches or surpasses single-task networks, with improved test depth error despite higher training loss interpreted as reduced overfitting.
  > with the NYUv2+seg runs, GradNorm networks outperform
- **`C3`** [Section 5.3, Figure 4] (Tables: Figure 4): On NYUv2+kpts (VGG SegNet, 15000-step truncated training), GradNorm at alpha=1.5 outperforms 100 randomly weighted static networks searched by grid/random search, and its time-averaged weights Et[wi(t)] are claimed to be essentially the optimal grid-search weights found in one training run.
  > Even after 100 networks trained, grid search still falls short
- **`C4`** [Section 4, Figure 2] (Tables: Figure 2): On synthetic toy multitask regression problems with tasks differing only in loss/output scale, GradNorm (alpha=0.12) improves task-normalized test-time performance over naive equal weighting and is more stable and outperforms uncertainty weighting for both T=2 and T=10 tasks.
  > For both T = 2 and T = 10, GradNorm is more stable
- **`C5`** [Section 7.2, Table 3] (Tables: Table 3, table_4): On the supplementary MTFL facial-landmark dataset at 40x40 and 160x160 resolutions, GradNorm outperforms equal-weight and uncertainty-weighting baselines mainly on gender and smiles classification while at least matching other methods on other tasks, with the authors noting keypoint/failure-rate gains are likely within error bars and glasses/pose collapse to the majority classifier for all methods.
  > classification accuracy on gender and smiles, while at least

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 5)

### [HIGH] Toy comparisons rest on a single matched seed per method, so stability and significant-improvement claims have no run-to-run variability behind them (`tkt_bff504e30e76`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 4 is careful to compare models with the same initialization and the same fixed seed, which is good practice for a paired comparison on that one seed. But Figure 2 shows exactly one training curve per method in each panel, with no repeated runs, no error bars and no variability summary, while the text makes general claims that GradNorm is more stable (for both T=2 and T=10) and significantly improves test-time performance for T=10. With one run per method there are zero degrees of freedom for run-to-run variance: a different seed, initialization or data draw could plausibly move the final 1.5-to-2.5-point margins, and nothing in the toy section rules that out. The single-run weight traces being smooth within a run shows those particular traces did not blow up; it does not establish that the method is more stable in general.

**Evidence Anchors:**
- **Location:** Section 4, toy model setup (`text`, file `parsed/paper.md`)
> ensure valid analysis, we only compare models initialized
- **Location:** Section 4, toy model setup (`text`, file `parsed/paper.md`)
> to the same random values and fed data generated from the
- **Location:** Section 4, toy model setup (`text`, file `parsed/paper.md`)
> same fixed random seed. The asymmetry α is set low to 0.12
- **Location:** Section 4, T=10 toy results (`text`, file `parsed/paper.md`)
> significantly improves test time performance over
- **Location:** Section 4, toy example results (`text`, file `parsed/paper.md`)
> For both T = 2 and T = 10, GradNorm is more stable
- **Location:** Section 4, closing paragraph of the toy example (`text`, file `parsed/paper.md`)
> The traces for each wi(t) during a single GradNorm run are
- **Location:** Section 4, closing paragraph of the toy example (`text`, file `parsed/paper.md`)
> observed to be stable and convergent. In Section 5.3 we will

**Math / Logic Trace:**

Each Figure 2 panel contains one curve per method (equal weighting, GradNorm, uncertainty weighting) from the single matched seed described in Section 4. A between-run (between-seed) sample variance needs at least two runs: with n=1 run per method the variance divisor n-1 is zero and the variance is undefined, so no standard error, confidence interval or stability comparison across runs can be computed from what is reported. The reported final advantages (about 2.0 points over equal weighting and 1.5 points over uncertainty weighting for T=2; about 1.9 and 2.2 points for T=10, at step 24,000) therefore have no measured run-to-run variability to be judged against, yet the text uses the general words stable and significantly.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 4 is careful to compare models with the same initialization and the same fixed seed, which is good practice for a paired comparison on that one seed. But Figure 2 shows exactly one training curve per method in each panel, with no repeated runs, no error bars and no variability summary, while the text makes general claims that GradNorm is more stable (for both T=2 and T=10) and significantly improves test-time performance for T=10. With one run per method there are zero degrees of freedom for run-to-run variance: a different seed, initialization or data draw could plausibly move the final 1.5-to-2.5-point margins, and nothing in the toy section rules that out. The single-run weight traces being smooth within a run shows those particular traces did not blow up; it does not establish that the method is more stable in general.
  - **Anchor (Section 4, toy model setup, `text`, `parsed/paper.md`):**
    > ensure valid analysis, we only compare models initialized
  - **Anchor (Section 4, toy model setup, `text`, `parsed/paper.md`):**
    > to the same random values and fed data generated from the
  - **Anchor (Section 4, toy model setup, `text`, `parsed/paper.md`):**
    > same fixed random seed. The asymmetry α is set low to 0.12
  - **Anchor (Section 4, T=10 toy results, `text`, `parsed/paper.md`):**
    > significantly improves test time performance over
  - **Anchor (Section 4, toy example results, `text`, `parsed/paper.md`):**
    > For both T = 2 and T = 10, GradNorm is more stable
  - **Anchor (Section 4, closing paragraph of the toy example, `text`, `parsed/paper.md`):**
    > The traces for each wi(t) during a single GradNorm run are
  - **Anchor (Section 4, closing paragraph of the toy example, `text`, `parsed/paper.md`):**
    > observed to be stable and convergent. In Section 5.3 we will
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified in full context: I checked Section 4, the Discussion/Conclusion (Section 6), footnotes, Sections 5.1 and 7.1-7.2 supplement, tables and Figure 2; there are no repeated toy runs, error bars, seed replicates or variability summaries anywhere. Section 4 states models are compared only with the same initialization and same fixed seed, and Figure 2 shows one curve per method per panel, while the text makes general claims that GradNorm is more stable for both T=2 and T=10 and significantly improves T=10 test performance. With one run per method there are zero degrees of freedom for between-seed variance, so the roughly 1.5-2.2 point final margins cannot be judged against run-to-run variability. The authors' later phrase 'during a single GradNorm run' qualifies the within-run trace observation but does not supply the missing across-run stability evidence for the preceding general claims. No defense in footnotes, appendix/supplement or replication files (none present) cures this.
  - **Anchor (Section 4, toy model setup, `text`, `parsed/paper.md`):**
    > ensure valid analysis, we only compare models initialized
  - **Anchor (Section 4, toy model setup, `text`, `parsed/paper.md`):**
    > same fixed random seed. The asymmetry α is set low to 0.12
  - **Anchor (Section 4, T=10 toy results, `text`, `parsed/paper.md`):**
    > significantly improves test time performance over
  - **Anchor (Section 4, toy example results, `text`, `parsed/paper.md`):**
    > For both T = 2 and T = 10, GradNorm is more stable
  - **Anchor (Section 4, closing paragraph of the toy example, `text`, `parsed/paper.md`):**
    > The traces for each wi(t) during a single GradNorm run are

### [MEDIUM] MTFL gender and smiles gains described as significant without any reported uncertainty or repeats (`tkt_c173d27afacf`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Section 7.2 the authors conclude that GradNorm significantly improves gender and smiling classification on the MTFL facial-landmark data. Table 3, however, gives only one set of percentages per method, with no repeat-training variability, confidence intervals, or statistical test, and the text gives no per-image predictions needed for a paired test on the same test images. Using the stated 3,000-image test set, the smiling gaps are small enough that standard calculations from the reported percentages do not establish significance for every comparison: at 40x40 the smiling gap versus the Kendall et al. baseline is 1.6 percentage points (independent-proportion p about 0.10), and at 160x160 versus equal weights the worst-case paired calculation from the marginal percentages gives p about 0.056. The gender gaps are larger, so this does not show the method failed; it shows the word significantly is stronger than the reported evidence supports, especially because training-run variability is not reported at all.

**Evidence Anchors:**
- **Location:** Section 7.2, MTFL dataset description (`text`, file `parsed/paper.md`)
> training set of 10k and a test set of 3k
- **Location:** Section 7.2, paragraph interpreting Table 3 (`text`, file `parsed/paper.md`)
> results as showing that GradNorm significantly improves
- **Location:** Section 7.2, paragraph interpreting Table 3 (`text`, file `parsed/paper.md`)
> classification accuracy on gender and smiles, while at least
- **Location:** Table 3, 40x40 Equal Weights row (`table`, file `parsed/paper.md`)
> | Equal Weights | 40x40 | 8.3 | 27.4 | 20.3 | 19.2 | 8.1 | 38.9 |

**Math / Logic Trace:**

Test size n=3000 comes from Section 7.2 (10k training / 3k test). Table 3 percentages are converted to proportions (for example 16.9% = 0.169). For each comparison the trace computes (1) an independent two-proportion z using SE = sqrt(p_g(1-p_g)/n + p_o(1-p_o)/n) and (2) a worst-case paired McNemar bound from the marginals alone, where the discordant fraction is at most p_g+p_o so z_worst = (p_o-p_g)*sqrt(n/(p_g+p_o)); this is the smallest z compatible with the two reported error rates when the unreported pairing of per-image predictions is least favourable. Results: 40x40 gender GradNorm 17.3% vs Equal 20.3% gives p_ind=0.0029, p_worst=0.0074; 40x40 smiles 16.9% vs Kendall 18.5% gives p_ind=0.1044, p_worst=0.1408; 160x160 smiles 15.4% vs Equal 17.4% gives p_ind=0.0364, p_worst=0.0558; 160x160 gender 14.4% vs 18.6% remains small (p_ind about 0.00001, p_worst=0.0001). Thus significance for smiling is not established by the reported marginals alone, no per-image predictions are supplied to compute the actual paired test, and no repeat runs are reported to capture training variability, which is additional to test-set sampling variability. The gender gaps are not overturned by this calculation; the flaw is the unsupported blanket word significantly for gender and smiles together.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 7.2 the authors conclude that GradNorm significantly improves gender and smiling classification on the MTFL facial-landmark data. Table 3, however, gives only one set of percentages per method, with no repeat-training variability, confidence intervals, or statistical test, and the text gives no per-image predictions needed for a paired test on the same test images. Using the stated 3,000-image test set, the smiling gaps are small enough that standard calculations from the reported percentages do not establish significance for every comparison: at 40x40 the smiling gap versus the Kendall et al. baseline is 1.6 percentage points (independent-proportion p about 0.10), and at 160x160 versus equal weights the worst-case paired calculation from the marginal percentages gives p about 0.056. The gender gaps are larger, so this does not show the method failed; it shows the word significantly is stronger than the reported evidence supports, especially because training-run variability is not reported at all.
  - **Anchor (Section 7.2, MTFL dataset description, `text`, `parsed/paper.md`):**
    > training set of 10k and a test set of 3k
  - **Anchor (Section 7.2, paragraph interpreting Table 3, `text`, `parsed/paper.md`):**
    > results as showing that GradNorm significantly improves
  - **Anchor (Section 7.2, paragraph interpreting Table 3, `text`, `parsed/paper.md`):**
    > classification accuracy on gender and smiles, while at least
  - **Anchor (Table 3, 40x40 Equal Weights row, `table`, `parsed/paper.md`):**
    > | Equal Weights | 40x40 | 8.3 | 27.4 | 20.3 | 19.2 | 8.1 | 38.9 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Consensus. I checked Section 7.2, Table 3 (table_4), the Conclusions, and the supplementary material including Section 7.1: no repeat runs, error bars, per-image predictions, or statistical test for the MTFL experiments are reported anywhere. The authors carefully caveat only the keypoint and failure-rate gains as likely within error bars and possibly not a statistically significant gain, then contrast that with saying GradNorm significantly improves gender and smiles classification, so the keypoint caveat does not defend the classification wording; it sharpens the contrast. I reproduced the reviewer's calculation with the stated 3,000-image test set: the gender gaps remain clear even under the worst-case paired bound (40x40 p=0.0074; 160x160 p=0.0001), so gender alone is not overturned, but smiles versus Kendall et al. at 40x40 (16.9% vs 18.5%, a 1.6-point gap) gives p=0.104 under the independent approximation and p=0.141 under the worst-case paired bound, and smiles versus equal weights at 160x160 gives a worst-case paired p=0.056. Without the unreported per-image predictions needed for the actual paired test, and with no training-run repeats at all, the blanket word significantly for gender and smiles together is stronger than the reported evidence supports.
  - **Anchor (Section 7.2, MTFL dataset description, `text`, `parsed/paper.md`):**
    > training set of 10k and a test set of 3k
  - **Anchor (Section 7.2, paragraph interpreting Table 3, `text`, `parsed/paper.md`):**
    > results as showing that GradNorm significantly improves
  - **Anchor (Section 7.2, paragraph interpreting Table 3, `text`, `parsed/paper.md`):**
    > classification accuracy on gender and smiles, while at least
  - **Anchor (Section 7.2, caveat limited to keypoint and failure-rate gains, `text`, `parsed/paper.md`):**
    > failure rate improvements are likely within error bars; a 1%
  - **Anchor (Section 7.2, paragraph contrasting the keypoint caveat with the classification claim, `text`, `parsed/paper.md`):**
    > statistically significant gain. Ultimately, we interpret these
  - **Anchor (Table 3, 40x40 Equal Weights row, `table`, `parsed/paper.md`):**
    > | Equal Weights | 40x40 | 8.3 | 27.4 | 20.3 | 19.2 | 8.1 | 38.9 |

### [MEDIUM] Section 4 leaves out the input distribution, sample sizes, toy training settings and signed 10-task scales needed to rebuild Figure 2, and one panel label conflicts with the text (`tkt_aef599b4351c`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 4 gives the toy network shape, the target-function formula, the matrix-entry distributions, alpha = 0.12 and the matched-seed rule, but it never states the distribution of the inputs, the numbers of training and test examples, the initialization scheme or seed value, or the toy training length and learning-rate settings in the text (the 25,000-step horizon appears only on the figure axes; the general training paragraph in Section 5 is framed around the NYUv2 runs). For the 10-task case it says only that the scales were sampled from a wide normal distribution, with no mean, spread or signs; the figure's diagram lists only magnitudes |sigma_i| = 48, 3, 54, 16, 9, 30, 52, 26, 47, 81, so 2^10 = 1024 sign assignments are consistent with what is shown, while the text orders tasks by smaller sigma_i. There is also an internal labelling conflict: the T=2 right-hand panel's vertical axis in the figure is labelled as training error, while its title, the caption and the text all describe test loss. Together these gaps mean the toy experiment cannot be reconstructed or unambiguously audited from the paper as written, even though the plotted curves themselves are presented as evidence.

**Evidence Anchors:**
- **Location:** Section 4, toy target-function definition (`text`, file `parsed/paper.md`)
> Inputs are dimension 250
- **Location:** Section 4, toy target-function definition (`text`, file `parsed/paper.md`)
> and N(0, 3.5), respectively. Each task therefore shares information in B but also contains task-specific information
- **Location:** Section 4, toy model setup (`text`, file `parsed/paper.md`)
> To train our toy models, we use a 4-layer fully-connected
- **Location:** Section 4, T=10 toy setup (`text`, file `parsed/paper.md`)
> we sample the σi from a wide normal distribution and plot
- **Location:** Section 4, T=10 toy results (`text`, file `parsed/paper.md`)
> for T = 10 the wi(t) grow larger for smaller σi tasks.
- **Location:** Section 4, definition of the toy performance metric (`text`, file `parsed/paper.md`)
> In these toy problems, we measure the task-normalized testtime loss to judge test-time performance, which is the sum
- **Location:** Figure 2 caption (`text`, file `parsed/paper.md`)
> scales are on the left, traces of wi(t) during training in the middle, and task-normalized test loss curves on the right. α = 0.12 for all runs.

**Math / Logic Trace:**

The setup information actually given in Section 4 is: input/output dimensions (250/100), entry distributions for B and eps_i, network depth/width, alpha=0.12, the T=2 scales (1.0, 100.0), and the matched initialization/seed rule (without values). Not given anywhere in Section 4: the input distribution needed to evaluate fi(x)=sigma_i*tanh((B+eps_i)x), training/test sample sizes, the initialization scheme and seed value, and the T=10 sampling distribution's parameters. The magnitudes shown in Figure 2 for T=10 range from 3 to 81 (a factor of 27 in scale, 729 in variance), but signs are not shown, leaving 2^10=1024 possible signed scale vectors; the text's ordering claim by smaller sigma_i therefore cannot be checked against the figure (under the shown magnitudes alone, the smallest signed sigma could be -81). Separately, the T=2 panel axis label (training error) conflicts with the test-loss descriptions in the panel title, caption and text.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 4 gives the toy network shape, the target-function formula, the matrix-entry distributions, alpha = 0.12 and the matched-seed rule, but it never states the distribution of the inputs, the numbers of training and test examples, the initialization scheme or seed value, or the toy training length and learning-rate settings in the text (the 25,000-step horizon appears only on the figure axes; the general training paragraph in Section 5 is framed around the NYUv2 runs). For the 10-task case it says only that the scales were sampled from a wide normal distribution, with no mean, spread or signs; the figure's diagram lists only magnitudes |sigma_i| = 48, 3, 54, 16, 9, 30, 52, 26, 47, 81, so 2^10 = 1024 sign assignments are consistent with what is shown, while the text orders tasks by smaller sigma_i. There is also an internal labelling conflict: the T=2 right-hand panel's vertical axis in the figure is labelled as training error, while its title, the caption and the text all describe test loss. Together these gaps mean the toy experiment cannot be reconstructed or unambiguously audited from the paper as written, even though the plotted curves themselves are presented as evidence.
  - **Anchor (Section 4, toy target-function definition, `text`, `parsed/paper.md`):**
    > Inputs are dimension 250
  - **Anchor (Section 4, toy target-function definition, `text`, `parsed/paper.md`):**
    > and N(0, 3.5), respectively. Each task therefore shares information in B but also contains task-specific information
  - **Anchor (Section 4, toy model setup, `text`, `parsed/paper.md`):**
    > To train our toy models, we use a 4-layer fully-connected
  - **Anchor (Section 4, T=10 toy setup, `text`, `parsed/paper.md`):**
    > we sample the σi from a wide normal distribution and plot
  - **Anchor (Section 4, T=10 toy results, `text`, `parsed/paper.md`):**
    > for T = 10 the wi(t) grow larger for smaller σi tasks.
  - **Anchor (Section 4, definition of the toy performance metric, `text`, `parsed/paper.md`):**
    > In these toy problems, we measure the task-normalized testtime loss to judge test-time performance, which is the sum
  - **Anchor (Figure 2 caption, `text`, `parsed/paper.md`):**
    > scales are on the left, traces of wi(t) during training in the middle, and task-normalized test loss curves on the right. α = 0.12 for all runs.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified by full-text search of Section 4 plus Discussion/Conclusion, footnotes, Section 5.1 general training paragraph, Sections 7.1-7.2 supplement, tables and the Figure 2 images: Section 4 gives dimensions 250/100, B and epsilon entry distributions, a 4-layer 100-wide trunk, alpha=0.12 and a matched-seed rule, but never states the input distribution needed to evaluate fi(x)=sigma_i*tanh((B+epsilon_i)x), train/test sample sizes, the initialization scheme or seed value, or toy training steps/learning-rate settings in the text (25,000 steps appears only on figure axes; Section 5.1 is framed around the NYUv2 runs, even though it mentions a generic weight-update rate). For T=10 the text says only 'wide normal distribution' with no mean/spread/signs, while the figure diagram (fig_p5_5.png) lists only magnitudes |sigma_i|=48,3,54,16,9,30,52,26,47,81, so the exact signed scale vector cannot be recovered and the 'smaller sigma_i' ordering cannot be tied unambiguously to the shown magnitudes. I also verified the labelling conflict in fig_p5_4.png: the T=2 right panel title says Test Performance while its y-axis says Task-Normalized Training Error, conflicting with the caption/text test-loss description (the T=10 panel does say test). No appendix/supplement or replication code supplies the missing ingredients, so exact reconstruction/audit of Figure 2 from the paper as written is not possible.
  - **Anchor (Section 4, toy target-function definition, `text`, `parsed/paper.md`):**
    > Inputs are dimension 250
  - **Anchor (Section 4, toy target-function definition, `text`, `parsed/paper.md`):**
    > and N(0, 3.5), respectively. Each task therefore shares information in B but also contains task-specific information
  - **Anchor (Section 4, toy model setup, `text`, `parsed/paper.md`):**
    > To train our toy models, we use a 4-layer fully-connected
  - **Anchor (Section 4, T=10 toy setup, `text`, `parsed/paper.md`):**
    > we sample the σi from a wide normal distribution and plot
  - **Anchor (Section 4, T=10 toy results, `text`, `parsed/paper.md`):**
    > for T = 10 the wi(t) grow larger for smaller σi tasks.
  - **Anchor (Section 4, definition of the toy performance metric, `text`, `parsed/paper.md`):**
    > In these toy problems, we measure the task-normalized testtime loss to judge test-time performance, which is the sum
  - **Anchor (Figure 2 caption, `text`, `parsed/paper.md`):**
    > scales are on the left, traces of wi(t) during training in the middle, and task-normalized test loss curves on the right. α = 0.12 for all runs.

### [LOW] Table 3 caption says GradNorm is superior in all cases, but five of twelve results are exact ties (`tkt_02d85fa76ff5`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Table 3 caption states that in all cases GradNorm shows superior performance. Counting the table itself at both resolutions, GradNorm is strictly lowest in 7 of the 12 metric-and-resolution combinations and is tied in the other 5: the 40x40 failure rate ties Zhang et al. at 25.0%, and glasses error (8.1%) and pose error (38.9%) are identical for every method at both 40x40 and 160x160. The text explains that glasses and pose always converge to the majority classifier, meaning every method simply gives the majority answer on those two tasks, so those columns show no learned discrimination by any method. The body text partly qualifies the glasses and pose tasks, but the caption claim and the statement that GradNorm outperforms other methods on all tasks apart from those two still omit the 40x40 failure-rate tie, so the every-case superiority wording is contradicted by the paper's own numbers. This is a localized overstatement and does not change the ordering of the gender and smiling percentages.

**Evidence Anchors:**
- **Location:** Table 3 caption (`table`, file `parsed/paper.md`)
> all cases, GradNorm shows superior performance, especially on gender and smiles classification. GradNorm also matches the performance
- **Location:** Table 3, 40x40 Equal Weights row, showing glasses 8.1% and pose 38.9% (`table`, file `parsed/paper.md`)
> | Equal Weights | 40x40 | 8.3 | 27.4 | 20.3 | 19.2 | 8.1 | 38.9 |
- **Location:** Section 7.2, paragraph after Table 3 (`text`, file `parsed/paper.md`)
> both glasses and pose classification always
- **Location:** Section 7.2, paragraph after Table 3 (`text`, file `parsed/paper.md`)
> converge to the majority classifier.

**Math / Logic Trace:**

Hardcode all Table 3 rows for 40x40 (Equal Weights, Zhang et al. 2014, Kendall et al. 2017, GradNorm alpha=0.3) and 160x160 (Equal Weights, Kendall et al. 2017, GradNorm alpha=0.2); lower is better and Zhang et al. has no reported classification values at 40x40. For each of the 6 metrics at each resolution compare GradNorm with the best other reported value: 40x40 gives strictly best for keypoint (8.0 vs 8.2), gender (17.3 vs 20.3) and smiles (16.9 vs 18.5), and ties for failure rate (25.0 vs Zhang 25.0), glasses (8.1 vs 8.1) and pose (38.9 vs 38.9); 160x160 gives strictly best for keypoint, failure rate, gender and smiles, and ties for glasses (8.1) and pose (38.9). Total: 7 strictly best, 5 ties, 0 worse out of 12. Glasses is 8.1% in all 6 method-resolution entries and pose is 38.9% in all 6, consistent with the stated majority-classifier collapse. Therefore superior in all cases is false as written, even though the body text qualifies glasses and pose separately.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Table 3 caption states that in all cases GradNorm shows superior performance. Counting the table itself at both resolutions, GradNorm is strictly lowest in 7 of the 12 metric-and-resolution combinations and is tied in the other 5: the 40x40 failure rate ties Zhang et al. at 25.0%, and glasses error (8.1%) and pose error (38.9%) are identical for every method at both 40x40 and 160x160. The text explains that glasses and pose always converge to the majority classifier, meaning every method simply gives the majority answer on those two tasks, so those columns show no learned discrimination by any method. The body text partly qualifies the glasses and pose tasks, but the caption claim and the statement that GradNorm outperforms other methods on all tasks apart from those two still omit the 40x40 failure-rate tie, so the every-case superiority wording is contradicted by the paper's own numbers. This is a localized overstatement and does not change the ordering of the gender and smiling percentages.
  - **Anchor (Table 3 caption, `table`, `parsed/paper.md`):**
    > all cases, GradNorm shows superior performance, especially on gender and smiles classification. GradNorm also matches the performance
  - **Anchor (Table 3, 40x40 Equal Weights row, showing glasses 8.1% and pose 38.9%, `table`, `parsed/paper.md`):**
    > | Equal Weights | 40x40 | 8.3 | 27.4 | 20.3 | 19.2 | 8.1 | 38.9 |
  - **Anchor (Section 7.2, paragraph after Table 3, `text`, `parsed/paper.md`):**
    > both glasses and pose classification always
  - **Anchor (Section 7.2, paragraph after Table 3, `text`, `parsed/paper.md`):**
    > converge to the majority classifier.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Consensus. The Table 3 caption literally states superior performance in all cases. Recounting Table 3 (lower is better) at both resolutions, GradNorm is strictly lowest in 7 of the 12 metric-by-resolution combinations and tied in the other 5, never worse: the 40x40 failure rate ties Zhang et al. at 25.0%, and glasses error (8.1%) and pose error (38.9%) are identical for every method at both resolutions, consistent with the stated majority-classifier collapse. The body text partly qualifies glasses and pose (outperforms on all tasks save for glasses and pose, and at least matching all other methods), but that qualification does not rescue the caption's all-cases wording, and the body's own exception list omits the 40x40 failure-rate tie. This is a localized minor overstatement; it does not change the ordering of the gender and smiles percentages.
  - **Anchor (Table 3 caption, `table`, `parsed/paper.md`):**
    > all cases, GradNorm shows superior performance, especially on gender and smiles classification. GradNorm also matches the performance
  - **Anchor (Table 3, 40x40 Equal Weights row, showing glasses 8.1% and pose 38.9%, `table`, `parsed/paper.md`):**
    > | Equal Weights | 40x40 | 8.3 | 27.4 | 20.3 | 19.2 | 8.1 | 38.9 |
  - **Anchor (Section 7.2, body text qualifying the Table 3 claim for glasses and pose only, `text`, `parsed/paper.md`):**
    > outperforms other methods on all tasks (save for glasses
  - **Anchor (Section 7.2, paragraph after Table 3, `text`, `parsed/paper.md`):**
    > both glasses and pose classification always
  - **Anchor (Section 7.2, paragraph after Table 3, `text`, `parsed/paper.md`):**
    > converge to the majority classifier.
  - **Anchor (Section 7.2, paragraph interpreting Table 3, `text`, `parsed/paper.md`):**
    > matching all other methods on all other tasks.

### [LOW] The stated equivalence between loss-ratio normalization and variance normalization fails for the randomly initialized network used (`tkt_a759b3309504`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 4 justifies judging the toy models by the sum of per-task loss ratios L_i(t)/L_i(0) by saying this is equivalent, up to a scaling factor, to summing losses normalized by each task's variance sigma_i squared. That equivalence does not hold in general: the initial loss L_i(0) depends on what the randomly initialized network predicts before training, not only on sigma_i. For the stated T=2 scales sigma = 1 and 100, one entirely feasible initial prediction gives L(0)/sigma^2 values of 2.25 and 0.2304 for the two tasks, which differ by a factor of about 9.8, so no single common scaling factor can make the two normalizations the same. The equivalence would need the initial prediction to be exactly zero (with no prediction-target cross term), but the setup uses random initialization. The loss-ratio metric itself is still defined and applied consistently across methods with the same initialization, so this is a localized error in the stated justification rather than something that changes the plotted curves.

**Evidence Anchors:**
- **Location:** Section 4, justification of the task-normalized test loss (`text`, file `parsed/paper.md`)
> the sum of losses normalized by each task’s variance σ2
- **Location:** Section 4, justification of the task-normalized test loss (`text`, file `parsed/paper.md`)
> equivalent (up to a scaling factor) to the sum of loss ratios.
- **Location:** Section 4, T=2 toy setup (`text`, file `parsed/paper.md`)
> For T = 2, we choose the values (σ0, σ1) = (1.0, 100.0)
- **Location:** Section 4, toy model setup (random initialization) (`text`, file `parsed/paper.md`)
> to the same random values and fed data generated from the

**Math / Logic Trace:**

For a task with target sigma*g (g = tanh((B+eps_i)x), so |g| < 1) and initial prediction p0, the initial squared loss is L(0) = (p0 - sigma*g)^2 averaged over the data, hence L(0)/sigma^2 = (p0/sigma - g)^2, which depends on sigma whenever p0 is nonzero. With the feasible values p0 = 2.0 and g = 0.5: sigma=1 gives L(0)=2.25 and L(0)/sigma^2=2.25; sigma=100 gives L(0)=2304 and L(0)/sigma^2=0.2304; the ratio of these two normalized values is 9.77, not 1. A common scaling factor would require the two values to be equal. They are equal for all sigma only if p0 = 0 and the cross term vanishes, which random initialization does not guarantee.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 4 justifies judging the toy models by the sum of per-task loss ratios L_i(t)/L_i(0) by saying this is equivalent, up to a scaling factor, to summing losses normalized by each task's variance sigma_i squared. That equivalence does not hold in general: the initial loss L_i(0) depends on what the randomly initialized network predicts before training, not only on sigma_i. For the stated T=2 scales sigma = 1 and 100, one entirely feasible initial prediction gives L(0)/sigma^2 values of 2.25 and 0.2304 for the two tasks, which differ by a factor of about 9.8, so no single common scaling factor can make the two normalizations the same. The equivalence would need the initial prediction to be exactly zero (with no prediction-target cross term), but the setup uses random initialization. The loss-ratio metric itself is still defined and applied consistently across methods with the same initialization, so this is a localized error in the stated justification rather than something that changes the plotted curves.
  - **Anchor (Section 4, justification of the task-normalized test loss, `text`, `parsed/paper.md`):**
    > the sum of losses normalized by each task’s variance σ2
  - **Anchor (Section 4, justification of the task-normalized test loss, `text`, `parsed/paper.md`):**
    > equivalent (up to a scaling factor) to the sum of loss ratios.
  - **Anchor (Section 4, T=2 toy setup, `text`, `parsed/paper.md`):**
    > For T = 2, we choose the values (σ0, σ1) = (1.0, 100.0)
  - **Anchor (Section 4, toy model setup (random initialization), `text`, `parsed/paper.md`):**
    > to the same random values and fed data generated from the
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified independently and against the footnote defense: equivalence up to one common scaling factor would require Li(0)/sigma_i^2 to be the same across tasks. For target sigma_i*g_i and initial prediction p_i, Li(0)/sigma_i^2 = E[(p_i/sigma_i - g_i)^2], which depends on sigma_i whenever the initial prediction is not identically zero; averaged over random initialization this is A/sigma_i^2 + C with A=E[p_i^2]>0 for a random final layer, so it is not a common constant. The reviewer's feasible counterexample (p0=2.0, g=0.5, sigma=1 vs 100 gives 2.25 vs 0.2304, ratio about 9.8) correctly exposes the missing zero-prediction condition. Footnote 2 only says initializations were stable and Li(0) could be used directly, with a theoretical loss as a fallback if sharply initialization-dependent; it does not establish zero initial predictions or proportionality to sigma_i^2, and the setup explicitly uses random initialization. This is a localized justification error (minor) because the loss-ratio metric itself is still applied consistently under matched initialization.
  - **Anchor (Section 4, justification of the task-normalized test loss, `text`, `parsed/paper.md`):**
    > the sum of losses normalized by each task’s variance σ2
  - **Anchor (Section 4, justification of the task-normalized test loss, `text`, `parsed/paper.md`):**
    > equivalent (up to a scaling factor) to the sum of loss ratios.
  - **Anchor (Section 4, T=2 toy setup, `text`, `parsed/paper.md`):**
    > For T = 2, we choose the values (σ0, σ1) = (1.0, 100.0)
  - **Anchor (Section 4, toy model setup (random initialization), `text`, `parsed/paper.md`):**
    > to the same random values and fed data generated from the
  - **Anchor (Section 3.1 footnote 2 on initial losses, `footnote`, `parsed/paper.md`):**
    > Networks in this paper all had stable initializations and Li(0)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (1)

### [HIGH] Figure 2 shows the competing method ahead for most of training, so the unqualified superiority and deterioration claims do not match the plotted curves (`tkt_658c022118ca`)

- **Verdict:** `DEFENDED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The text says GradNorm outperforms uncertainty weighting for both the 2-task and 10-task toy problems and that uncertainty weighting's training soon deteriorates because its weights grow too large and too quickly. Reading the curves in Figure 2 against their axes shows something narrower: uncertainty weighting has the lower (better) task-normalized error for most of the plotted training, crossing behind GradNorm only late (at about 17,800 of 25,000 steps for T=2 and about 15,300 of 25,000 steps for T=10). Its plotted error falls throughout in both panels (100 down to about 51.5 for T=2 and about 88.5 for T=10 near the end); it never rises. No weight traces for uncertainty weighting are plotted, and no renormalized-uncertainty control is run, so the stated cause (unconstrained weight sum pushing up the global learning rate) is not isolated by the figure. GradNorm is ahead of uncertainty weighting only at the final plotted endpoint (by roughly 1.5 points for T=2 and 2.2 points for T=10 at step 24,000), not as an unqualified throughout-training result.

**Evidence Anchors:**
- **Location:** Section 4, toy example results (`text`, file `parsed/paper.md`)
> For both T = 2 and T = 10, GradNorm is more stable
- **Location:** Section 4, toy example results (`text`, file `parsed/paper.md`)
> and outperforms the uncertainty weighting proposed by
- **Location:** Section 4, discussion of uncertainty weighting (`text`, file `parsed/paper.md`)
> the training soon deteriorates. This issue is largely caused by
- **Location:** Section 4, discussion of uncertainty weighting (`text`, file `parsed/paper.md`)
> without constraint (compared to GradNorm which ensures
- **Location:** Figure 2 caption (`text`, file `parsed/paper.md`)
> scales are on the left, traces of wi(t) during training in the middle, and task-normalized test loss curves on the right. α = 0.12 for all runs.

**Math / Logic Trace:**

Reading the right-hand panels of Figure 2 (lower is better, 0 to 25,000 steps): in the T=2 panel the uncertainty curve is below the GradNorm curve from the start until they cross at about step 17,755, i.e. uncertainty is ahead for about 70% of the steps from step 1,000 onward; in the T=10 panel the crossing is at about step 15,327, i.e. uncertainty is ahead for about 60% of steps from step 1,000 onward. At step 24,000 the readings are about 50.0 (GradNorm) vs 51.5 (uncertainty) vs 52.0 (equal) for T=2, and 86.3 vs 88.5 vs 88.2 for T=10, so GradNorm leads only late. Both uncertainty curves decline monotonically from 100, so there is no plotted deterioration (rise in error) for the claimed mechanism to explain, and the figure contains no uncertainty-weight traces and no experiment that renormalizes uncertainty weights to test the claimed cause.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The text says GradNorm outperforms uncertainty weighting for both the 2-task and 10-task toy problems and that uncertainty weighting's training soon deteriorates because its weights grow too large and too quickly. Reading the curves in Figure 2 against their axes shows something narrower: uncertainty weighting has the lower (better) task-normalized error for most of the plotted training, crossing behind GradNorm only late (at about 17,800 of 25,000 steps for T=2 and about 15,300 of 25,000 steps for T=10). Its plotted error falls throughout in both panels (100 down to about 51.5 for T=2 and about 88.5 for T=10 near the end); it never rises. No weight traces for uncertainty weighting are plotted, and no renormalized-uncertainty control is run, so the stated cause (unconstrained weight sum pushing up the global learning rate) is not isolated by the figure. GradNorm is ahead of uncertainty weighting only at the final plotted endpoint (by roughly 1.5 points for T=2 and 2.2 points for T=10 at step 24,000), not as an unqualified throughout-training result.
  - **Anchor (Section 4, toy example results, `text`, `parsed/paper.md`):**
    > For both T = 2 and T = 10, GradNorm is more stable
  - **Anchor (Section 4, toy example results, `text`, `parsed/paper.md`):**
    > and outperforms the uncertainty weighting proposed by
  - **Anchor (Section 4, discussion of uncertainty weighting, `text`, `parsed/paper.md`):**
    > the training soon deteriorates. This issue is largely caused by
  - **Anchor (Section 4, discussion of uncertainty weighting, `text`, `parsed/paper.md`):**
    > without constraint (compared to GradNorm which ensures
  - **Anchor (Figure 2 caption, `text`, `parsed/paper.md`):**
    > scales are on the left, traces of wi(t) during training in the middle, and task-normalized test loss curves on the right. α = 0.12 for all runs.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** I independently inspected Figure 2 panels (parsed/figures/fig_p5_4.png and fig_p5_7.png): the uncertainty curve is indeed lower for most of training and GradNorm moves ahead only late (roughly after 15k-18k of 25k steps), ending ahead by only about 1.5 points for T=2 and about 2.2 points for T=10, and the uncertainty curves decline/plateau rather than rise. Those readings are correct, but the ticket's conclusion that the superiority and deterioration claims simply do not match the figure is overstated. In the same paragraph the authors explicitly acknowledge that uncertainty weighting trains quickly at the onset before deteriorating, so 'outperforms' in context is a final/end-of-training comparison, not a throughout-training claim the authors never state. 'Deteriorates' after a rapid onset also reasonably describes the plotted plateau/stall in progress (e.g. T=2 uncertainty flattening around 52 while GradNorm continues down), not only an absolute rise. The mechanism is tied to the stated wi(t) ~ 1/Li(t) relationship, which grows as losses drop, so absence of a renormalized control in the figure does not by itself falsify the hedged 'largely caused by' explanation. A narrower wording qualifier (final endpoint only; relative plateau) would be fair, but as a major unqualified-superiority/deterioration mismatch the ticket is overstated and partly already addressed by the onset sentence.
  - **Anchor (Section 4, discussion of uncertainty weighting, `text`, `parsed/paper.md`):**
    > Although such networks train quickly at the onset,
  - **Anchor (Section 4, discussion of uncertainty weighting, `text`, `parsed/paper.md`):**
    > the training soon deteriorates. This issue is largely caused by
  - **Anchor (Section 4, discussion of uncertainty weighting, `text`, `parsed/paper.md`):**
    > which enforces that wi(t) ∼1/Li(t), tends to grow the weights
  - **Anchor (Figure 2 caption, `text`, `parsed/paper.md`):**
    > scales are on the left, traces of wi(t) during training in the middle, and task-normalized test loss curves on the right. α = 0.12 for all runs.
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `DEFENDED`
  - **Rationale:** I defend the ticket only in a narrowed form. The meta-review is right that 'outperforms' can be read, given the onset sentence, as an end-of-training comparison, and that a stall can loosely be called relative deterioration. Two timing facts the challenge does not answer remain. First, taking step 2,500 as the onset - uncertainty weighting is already ahead there by 7.49 points for T=2 and 1.66 points for T=10 - GradNorm does not move ahead until about steps 17,755 and 15,327, which is 15,255 and 12,827 steps later, over half the 25,000-step run; shifting both crossings 2,000 steps earlier still puts them at 63.0% and 53.3% of the horizon, so the loss of the lead is not 'soon' after the onset in either panel. Second, from step 2,500 to step 25,000 the uncertainty error keeps falling (54.81 to 51.51 for T=2; 92.39 to 88.28 for T=10), so its training never gets worse in absolute terms; at most it is overtaken late. The mechanism also remains undisplayed: the text states that the plotted weight traces are from 'a single GradNorm run', and Figure 2 shows no uncertainty-weight trace demonstrating weights growing too large or too quickly. The ticket is therefore defended as a timing-and-evidence mismatch, while conceding that GradNorm does finish ahead at the endpoint.
  - **Anchor (Section 4, discussion of uncertainty weighting, `text`, `parsed/paper.md`):**
    > drops. Although such networks train quickly at the onset,
  - **Anchor (Section 4, discussion of uncertainty weighting, `text`, `parsed/paper.md`):**
    > the training soon deteriorates. This issue is largely caused by
  - **Anchor (Section 4, discussion of uncertainty weighting, `text`, `parsed/paper.md`):**
    > wi(t) too large and too quickly as the loss for each task
  - **Anchor (Section 4, toy example results, `text`, `parsed/paper.md`):**
    > The traces for each wi(t) during a single GradNorm run are
  - **Anchor (Section 4, toy example results, `text`, `parsed/paper.md`):**
    > observed to be stable and convergent. In Section 5.3 we will
  - **Verification Command (`analysis`):** `python3 - <<'PY'
# Standalone check with hardcoded readings digitized from the right-hand panels of Figure 2 (Section 4).
# Onset is taken as step 2500, well after the fast start, where uncertainty weighting is already ahead.
horizon = 25000
onset = 2500
t2 = {"grad_at_onset": 62.30, "unc_at_onset": 54.81, "unc_at_end": 51.51, "crossing": 17755}
t10 = {"grad_at_onset": 94.05, "unc_at_onset": 92.39, "unc_at_end": 88.28, "crossing": 15327}
for label, v in [("T=2", t2), ("T=10", t10)]:
    lead = v["grad_at_onset"] - v["unc_at_onset"]
    delay = v["crossing"] - onset
    earliest = (v["crossing"] - 2000) / horizon
    later_gain = v["unc_at_onset"] - v["unc_at_end"]
    print(f"{label}: uncertainty lead at onset step {onset} = {lead:.2f} points")
    print(f"{label}: GradNorm moves ahead {delay} steps after onset ({delay/horizon:.1%} of the 25000-step horizon later)")
    print(f"{label}: even with crossing read 2000 steps earlier, crossing is at step {v['crossing']-2000} ({earliest:.1%} of horizon)")
    print(f"{label}: uncertainty error still falls by {later_gain:.2f} points from onset to step 25000 (it does not rise)")
PY` (exit `0` — T=2: uncertainty lead at onset step 2500 = 7.49 points; GradNorm moves ahead 15255 steps after onset (61.0% of the 25000-step horizon later); even with crossing read 2000 steps earlier, crossing is at step 15755 (63.0% of horizon); uncertainty error still falls by 3.30 points from onset to step 25000. T=10: uncertainty lead at onset step 2500 = 1.66 points; GradNorm moves ahead 12827 steps after onset (51.3% of the 25000-step horizon later); even with crossing read 2000 steps earlier, crossing is at step 13327 (53.3% of horizon); uncertainty error still falls by 4.11 points from onset to step 25000.)


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
