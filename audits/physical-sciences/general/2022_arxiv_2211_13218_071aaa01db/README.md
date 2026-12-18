# Audit Report: CODA-Prompt: COntinual Decomposed Attention-based Prompting for Rehearsal-Free Continual Learning

## Executive Summary

- **Paper ID:** `arxiv_2211_13218_071aaa01db`
- **Status:** `in_review`
- **Authors:** James Seale Smith, Leonid Karlinsky, Vyshnavi Gutta, Paola Cascante-Bonilla, Donghyun Kim, Assaf Arbelle, Rameswar Panda, Rogerio Feris, Zsolt Kira
- **Year:** 2022
- **Venue:** IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings - IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/cvpr52729.2023.01146`
- **arXiv ID:** `2211.13218`
- **Paper Type:** `methodological`
- **Identification Strategy:** Controlled algorithmic benchmark comparison (not a causal DiD/IV/RCT/RDD design): rehearsal-free class-incremental continual learning with a frozen pre-trained ViT-B/16 backbone, prompt parameters trained sequentially task-by-task, hyperparameters chosen on a 20% validation split, and results reported as mean +/- SD over multiple class-order shuffles (typically 5 trials). Primary metrics are final average accuracy A_N and average forgetting F_N across benchmarks (ImageNet-R, CIFAR-100, DomainNet, and a new ImageNet-R dual-shift benchmark) versus DualPrompt/L2P++, LwF.MC, fine-tuning and experience-replay baselines.
- **Generated At:** 2026-12-18 02:02:44 UTC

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
| In Progress | 2 |
| Total Tickets | 5 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Introduction contributions item 2; Experiments section 'CODA-P sets the SOTA on existing benchmarks'; Table 1 (table_1)] (Tables: table_1, table_5): CODA-Prompt (CODA-P) outperforms the prior state-of-the-art DualPrompt on the established ImageNet-R rehearsal-free continual-learning benchmarks by as much as 4.5 percentage points in average final accuracy A_N.
  > Our experiments show that we outperform the current SOTA method DualPrompt on established benchmarks by as much as 4.5% in average final accuracy.
- **`C2`** [Abstract; Experiments section 'CODA-P sets the SOTA for a new dual-shift benchmark'; Appendix 'ImageNet-R Dual-Shift Benchmark'; Table 3 (table_3)] (Tables: table_3): CODA-P outperforms the state of the art by as much as 4.4 percentage points accuracy on a new dual-shift ImageNet-R continual-learning benchmark containing both class-incremental (semantic) and domain-incremental (covariate, image-type) shifts.
  > We also outperform the state of art by as much as 4.4% accuracy on a continual learning benchmark which contains both class-incremental and domain-incremental task shifts, corresponding to many practical settings.
- **`C3`** [Experiments section 'CODA-P sets the SOTA on existing benchmarks' (CIFAR-100 and DomainNet paragraph); Table 2 (table_2) and appendix Table 6 (table_6) for CIFAR-100] (Tables: table_2, table_6): On the additional established benchmarks, CODA-P improves over DualPrompt by +3.2% on 10-task CIFAR-100 and +2.5% on 5-task DomainNet in average accuracy.
  > These tables illustrate a similar story to the ImageNet-R benchmarks, with improvements of +3.2% and +2.5%, respectively.
- **`C4`** [Experiments introductory paragraphs; Experiments 'CODA-P sets the SOTA on existing benchmarks'; Ablations and Additional Analysis (capacity and prompt-length figures, 5-task ImageNet-R, mean over 3 trials); Tables 1, 5 and 6 (table_1, table_5, table_6)] (Tables: table_1, table_5, table_6): CODA-P's gain is not only due to using more learnable parameters: the downsized, parameter-matched variant CODA-P-S still outperforms DualPrompt, while full CODA-P can scale prompting capacity by adding prompt components (unlike prior prompt-pool/length scaling, which saturates).
  > We show that our method outperforms other methods even under this condition, while still retaining the capability to scale if desired.
- **`C5`** [Experiments section 'Ablations and Additional Analysis'; Table 4 (table_4)] (Tables: table_4): In ablations on 10-task ImageNet-R, CODA-P's components matter: removing orthogonality causes a large accuracy drop, removing freezing of past components raises forgetting, and removing attention slightly lowers accuracy.
  > We see larger drops when removing freezing and orthogonality. This indicates that these aspects are crucial to our approach.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [HIGH] CODA-P-S is described as exactly parameter-matched to DualPrompt, but the paper's own parameter tables show different counts (`tkt_71fc643917f6`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper says the downsized CODA-P-S variant was made to exactly match DualPrompt's learnable parameter count, and uses that variant to argue the gains are not just from having more parameters. The appendix parameter tables contradict the word 'exactly': on 5-task ImageNet-R CODA-P-S trains 0.7% of the backbone size versus 0.5% for DualPrompt (40% more trainable parameters, final total 100.7% versus 100.5%), while on 10-task CIFAR-100 it trains 0.6% versus 0.7%. The appendix also describes CODA-P-S as designed to have fewer parameters in the main 10-task ImageNet-R setting, which is again not an exact match. The fairness argument therefore holds, at most, setting-by-setting rather than as a blanket exact match, and in the 5-task setting the smaller variant actually has the larger trainable count.

**Evidence Anchors:**
- **Location:** Experiments, 'CODA-P sets the SOTA on existing benchmarks' paragraph (`text`)
> to exactly match the number of learnable parameters as DualPrompt
- **Location:** Experiments introduction describing CODA-P-S (`text`)
> which uses a smaller number of parameters equal to DualPrompt
- **Location:** Appendix, Additional Results discussion of parameter counts (`appendix`)
> we design CODA-P-S to have fewer parameters than DualPrompt in the 10-task ImageNet-R setting (our main experiment setting)
- **Location:** Appendix 5-task ImageNet-R results table, CODA-P-S row (trainable/final % of backbone) (`table`)
> CODA-P-S | $75.19 \pm 0.47$ | $2.65 \pm 0.15$ | $ 0.7/100.7$ |
- **Location:** Appendix 5-task ImageNet-R results table, DualPrompt row (trainable/final % of backbone) (`table`)
> DualPrompt | $73.05 \pm 0.50$ | $\bm{2.64 \pm 0.17}$ | $ 0.5/100.5$ |
- **Location:** Appendix 10-task CIFAR-100 results table, CODA-P-S row (trainable/final % of backbone) (`table`)
> CODA-P-S | $84.59 \pm 0.87$ | $1.76 \pm 0.28$ | $ 0.6/100.6$ |
- **Location:** Appendix 10-task CIFAR-100 results table, DualPrompt row (trainable/final % of backbone) (`table`)
> DualPrompt | $83.05 \pm 1.16$ | $1.72 \pm 0.40$ | $ 0.7/100.7$ |

**Math / Logic Trace:**

5-task ImageNet-R: 0.7 - 0.5 = +0.20 percentage points of backbone size in trainable parameters; +0.20/0.5 = +40.0% relative, and final totals differ by 100.7 - 100.5 = +0.20 points. 10-task CIFAR-100: 0.6 - 0.7 = -0.10 points (-14.3% relative), final totals differ by -0.10 points. An exact match requires 0.00 difference in both settings; neither qualifies. The appendix statement that CODA-P-S was designed to have fewer parameters in the 10-task ImageNet-R setting further contradicts a universal exact-match description.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper says the downsized CODA-P-S variant was made to exactly match DualPrompt's learnable parameter count, and uses that variant to argue the gains are not just from having more parameters. The appendix parameter tables contradict the word 'exactly': on 5-task ImageNet-R CODA-P-S trains 0.7% of the backbone size versus 0.5% for DualPrompt (40% more trainable parameters, final total 100.7% versus 100.5%), while on 10-task CIFAR-100 it trains 0.6% versus 0.7%. The appendix also describes CODA-P-S as designed to have fewer parameters in the main 10-task ImageNet-R setting, which is again not an exact match. The fairness argument therefore holds, at most, setting-by-setting rather than as a blanket exact match, and in the 5-task setting the smaller variant actually has the larger trainable count.
  - **Anchor (Experiments, 'CODA-P sets the SOTA on existing benchmarks' paragraph, `text`):**
    > to exactly match the number of learnable parameters as DualPrompt
  - **Anchor (Experiments introduction describing CODA-P-S, `text`):**
    > which uses a smaller number of parameters equal to DualPrompt
  - **Anchor (Appendix, Additional Results discussion of parameter counts, `appendix`):**
    > we design CODA-P-S to have fewer parameters than DualPrompt in the 10-task ImageNet-R setting (our main experiment setting)
  - **Anchor (Appendix 5-task ImageNet-R results table, CODA-P-S row (trainable/final % of backbone), `table`):**
    > CODA-P-S | $75.19 \pm 0.47$ | $2.65 \pm 0.15$ | $ 0.7/100.7$ |
  - **Anchor (Appendix 5-task ImageNet-R results table, DualPrompt row (trainable/final % of backbone), `table`):**
    > DualPrompt | $73.05 \pm 0.50$ | $\bm{2.64 \pm 0.17}$ | $ 0.5/100.5$ |
  - **Anchor (Appendix 10-task CIFAR-100 results table, CODA-P-S row (trainable/final % of backbone), `table`):**
    > CODA-P-S | $84.59 \pm 0.87$ | $1.76 \pm 0.28$ | $ 0.6/100.6$ |
  - **Anchor (Appendix 10-task CIFAR-100 results table, DualPrompt row (trainable/final % of backbone), `table`):**
    > DualPrompt | $83.05 \pm 1.16$ | $1.72 \pm 0.40$ | $ 0.7/100.7$ |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Consensus. I checked the quoted passages and both parameter tables in the paper itself. The main text says the downsized CODA-P-S variant uses a smaller number of parameters equal to DualPrompt and was downsized to exactly match DualPrompt's learnable parameter count. The appendix instead says CODA-P-S was designed to have fewer parameters than DualPrompt in the main 10-task ImageNet-R setting, and the reported trainable shares differ in both tabulated settings: 0.7% versus 0.5% of the backbone on 5-task ImageNet-R (a difference of +0.20 points, +40% relative; final totals 100.7% versus 100.5%) and 0.6% versus 0.7% on 10-task CIFAR-100 (a difference of -0.10 points, -14% relative). Rounding the percentages to one decimal cannot rescue the word exactly, because the rounding ranges for 0.5 and 0.7 do not overlap. No footnote or appendix passage reconciles the blanket exact-match claim, so the fairness argument can only be made setting by setting, and on 5-task ImageNet-R the downsized variant actually trains more parameters than DualPrompt.
  - **Anchor (Experiments introduction describing CODA-P-S, `text`):**
    > which uses a smaller number of parameters equal to DualPrompt
  - **Anchor (Experiments, CODA-P sets the SOTA on existing benchmarks paragraph, `text`):**
    > to exactly match the number of learnable parameters as DualPrompt
  - **Anchor (Appendix, Additional Results discussion of parameter counts, `appendix`):**
    > we design CODA-P-S to have fewer parameters than DualPrompt in the 10-task ImageNet-R setting (our main experiment setting)
  - **Anchor (Appendix 5-task ImageNet-R results table, CODA-P-S row (trainable/final % of backbone), `table`):**
    > CODA-P-S | $75.19 \pm 0.47$ | $2.65 \pm 0.15$ | $ 0.7/100.7$ |
  - **Anchor (Appendix 5-task ImageNet-R results table, DualPrompt row (trainable/final % of backbone), `table`):**
    > DualPrompt | $73.05 \pm 0.50$ | $\bm{2.64 \pm 0.17}$ | $ 0.5/100.5$ |
  - **Anchor (Appendix 10-task CIFAR-100 results table, CODA-P-S row (trainable/final % of backbone), `table`):**
    > CODA-P-S | $84.59 \pm 0.87$ | $1.76 \pm 0.28$ | $ 0.6/100.6$ |
  - **Anchor (Appendix 10-task CIFAR-100 results table, DualPrompt row (trainable/final % of backbone), `table`):**
    > DualPrompt | $83.05 \pm 1.16$ | $1.72 \pm 0.40$ | $ 0.7/100.7$ |

### [MEDIUM] Ablation narrative reverses the attention forgetting change and misorders the accuracy drops in Table 4 (`tkt_4061919cabc6`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 4 (10-task ImageNet-R, 5 trials) shows full CODA-P at 75.45% accuracy with 1.64 forgetting; removing attention gives 74.52% and 1.67 forgetting, removing freezing gives 74.60% and 2.29, and removing orthogonality gives 70.66% and 1.74. Two parts of the surrounding text do not match those numbers: removing attention does not reduce forgetting (forgetting rises trivially from 1.64 to 1.67), and the accuracy drop from removing freezing (0.85 points) is actually slightly smaller than the drop from removing attention (0.93 points), contrary to the statement that larger drops occur when removing freezing and orthogonality. Only the orthogonality accuracy drop (4.79 points) is large, while freezing is mainly supported through its forgetting increase (+0.65). On a simple unpaired calculation from the reported means and spreads, the attention and freezing accuracy drops are also only borderline (about p=0.04 and p=0.06 before any allowance for six comparisons), so describing all three components as simply crucial for accuracy overstates what the summary numbers alone establish; per-trial paired differences needed for the matched-seed design are not reported.

**Evidence Anchors:**
- **Location:** Experiments, 'Ablations and Additional Analysis' paragraph (`text`)
> We show that removing attention slightly reduces forgetting degrades performance on average accuracy (the more important metric).
- **Location:** Experiments, 'Ablations and Additional Analysis' paragraph (`text`)
> We see larger drops when removing freezing and orthogonality.
- **Location:** Table 4 ablation results (10-task ImageNet-R), full CODA-P row (`table`)
> CODA-P | $75.45 \pm 0.56$ | $1.64 \pm 0.10$ |
- **Location:** Table 4 ablation results, Ablate Attention row (`table`)
> Ablate Attention | $74.52 \pm 0.65$ | $1.67 \pm 0.13$ |
- **Location:** Table 4 ablation results, Ablate Freezing row (`table`)
> Ablate Freezing | $74.60 \pm 0.64$ | $2.29 \pm 0.10$ |
- **Location:** Table 4 ablation results, Ablate Orthogonality row (`table`)
> Ablate Orthogonality | $70.66 \pm 0.60$ | $1.74 \pm 0.25$ |

**Math / Logic Trace:**

Accuracy drops vs full CODA-P: attention 75.45-74.52=0.93; freezing 75.45-74.60=0.85; orthogonality 75.45-70.66=4.79. Hence freezing's accuracy drop is not larger than attention's. Forgetting changes (ablated minus full): attention 1.67-1.64=+0.03 (a rise, not a reduction); freezing 2.29-1.64=+0.65; orthogonality 1.74-1.64=+0.10. Unpaired Welch calculations from the published mean/SD with n=5 per row give accuracy p=0.042 (attention) and p=0.056 (freezing), versus p=1.18e-06 (orthogonality), and forgetting p=6.92e-06 for freezing; the Bonferroni level for 3 ablations x 2 metrics is 0.05/6=0.0083, which only orthogonality accuracy and freezing forgetting pass. This calculation is flagged in the script as the only test computable from summaries, because matched per-trial differences are not reported.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 4 (10-task ImageNet-R, 5 trials) shows full CODA-P at 75.45% accuracy with 1.64 forgetting; removing attention gives 74.52% and 1.67 forgetting, removing freezing gives 74.60% and 2.29, and removing orthogonality gives 70.66% and 1.74. Two parts of the surrounding text do not match those numbers: removing attention does not reduce forgetting (forgetting rises trivially from 1.64 to 1.67), and the accuracy drop from removing freezing (0.85 points) is actually slightly smaller than the drop from removing attention (0.93 points), contrary to the statement that larger drops occur when removing freezing and orthogonality. Only the orthogonality accuracy drop (4.79 points) is large, while freezing is mainly supported through its forgetting increase (+0.65). On a simple unpaired calculation from the reported means and spreads, the attention and freezing accuracy drops are also only borderline (about p=0.04 and p=0.06 before any allowance for six comparisons), so describing all three components as simply crucial for accuracy overstates what the summary numbers alone establish; per-trial paired differences needed for the matched-seed design are not reported.
  - **Anchor (Experiments, 'Ablations and Additional Analysis' paragraph, `text`):**
    > We show that removing attention slightly reduces forgetting degrades performance on average accuracy (the more important metric).
  - **Anchor (Experiments, 'Ablations and Additional Analysis' paragraph, `text`):**
    > We see larger drops when removing freezing and orthogonality.
  - **Anchor (Table 4 ablation results (10-task ImageNet-R), full CODA-P row, `table`):**
    > CODA-P | $75.45 \pm 0.56$ | $1.64 \pm 0.10$ |
  - **Anchor (Table 4 ablation results, Ablate Attention row, `table`):**
    > Ablate Attention | $74.52 \pm 0.65$ | $1.67 \pm 0.13$ |
  - **Anchor (Table 4 ablation results, Ablate Freezing row, `table`):**
    > Ablate Freezing | $74.60 \pm 0.64$ | $2.29 \pm 0.10$ |
  - **Anchor (Table 4 ablation results, Ablate Orthogonality row, `table`):**
    > Ablate Orthogonality | $70.66 \pm 0.60$ | $1.74 \pm 0.25$ |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Consensus on the core textual mismatch. In Table 4, full CODA-P forgetting is 1.64 and removing attention gives 1.67, which is a rise of +0.03, not the reduction stated in the paragraph, and two-decimal rounding cannot reverse that ordering. The accuracy drops relative to full CODA-P are 0.93 for removing attention, 0.85 for removing freezing, and 4.79 for removing orthogonality, so in the accuracy context of the paragraph freezing does not have a larger drop than attention; freezing's clear effect in the table is instead the +0.65 rise in forgetting. I do not rely on the ticket's unpaired significance calculations: the appendix states that class order and randomized seeds are consistent across methods within a trial, so a paired per-trial comparison would be the appropriate test and those per-trial differences are not reported. The directional and ordering contradictions follow from the reported means alone, and I found no correction elsewhere in the paper.
  - **Anchor (Experiments, Ablations and Additional Analysis paragraph, `text`):**
    > We show that removing attention slightly reduces forgetting degrades performance on average accuracy (the more important metric).
  - **Anchor (Experiments, Ablations and Additional Analysis paragraph, `text`):**
    > We see larger drops when removing freezing and orthogonality.
  - **Anchor (Table 4 ablation results (10-task ImageNet-R), full CODA-P row, `table`):**
    > CODA-P | $75.45 \pm 0.56$ | $1.64 \pm 0.10$ |
  - **Anchor (Table 4 ablation results, Ablate Attention row, `table`):**
    > Ablate Attention | $74.52 \pm 0.65$ | $1.67 \pm 0.13$ |
  - **Anchor (Table 4 ablation results, Ablate Freezing row, `table`):**
    > Ablate Freezing | $74.60 \pm 0.64$ | $2.29 \pm 0.10$ |
  - **Anchor (Table 4 ablation results, Ablate Orthogonality row, `table`):**
    > Ablate Orthogonality | $70.66 \pm 0.60$ | $1.74 \pm 0.25$ |
  - **Anchor (Appendix, Additional Results description of trial runs, `appendix`):**
    > the class order and all randomized seeds, including model initialization, are consistent between different methods

### [MEDIUM] Capacity and prompt-length scaling conclusions rest on 3-trial means with no reported spread (`tkt_7a0690d6d37b`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The two scaling analyses that motivate the paper's capacity claim are presented only as curves: accuracy versus number of prompt components (or pool size) and accuracy versus prompt length, each captioned as the mean over 3 trials with no standard deviation or numeric table. The text nevertheless describes the scaled model as achieving 'significantly higher performance' and states that a rival method 'peaks' at a specific pool size before dropping. With only three runs and no spread shown, small wiggles and peak locations in those curves cannot be judged against run-to-run variation; at the variability scale reported for the same benchmark in the main tables (SD about 0.38-0.50 accuracy points), a 3-trial mean carries a 95% uncertainty half-width of roughly 0.9-1.2 points. This does not show the broad upward capacity trend is wrong, but the stronger wording about significance, peak position, and plateau-versus-drop contrasts is not supported by the information reported for those figures.

**Evidence Anchors:**
- **Location:** Figure caption, accuracy versus prompt components/pool size (`text`)
> Analysis of average accuracy $A_N$ vs prompt components (or pool size) for CODA-P, L2P, and DualPrompt. The setting is 5 task ImageNet-R, and we report the mean over 3 trials.
- **Location:** Figure caption, accuracy versus prompt length (`text`)
> Analysis of average accuracy $A_N$ vs prompt length for CODA-P, L2P, and DualPrompt. The setting is 5 task ImageNet-R, and we report the mean over 3 trials.
- **Location:** Experiments, 'Ablations and Additional Analysis' capacity paragraph (`text`)
> when we increase the number of components, we are able to leverage the scaled parameters for significantly higher performance
- **Location:** Experiments, 'Ablations and Additional Analysis' capacity paragraph (`text`)
> the L2P method peaks with a pool size equal to twice the task sequence length, and then drops in performance

**Math / Logic Trace:**

The figure captions state n=3 means with no spread, unlike the main tables which report mean +/- SD over 5 trials. Using the SDs reported for 5-task ImageNet-R in the main results (CODA-P 0.38, DualPrompt 0.50) purely as a scale reference, SE = SD/sqrt(3) is 0.22 and 0.29 points, and the 95% t half-width with 2 degrees of freedom (t=4.303) is 0.94 and 1.24 points respectively. Sub-point features such as an exact peak pool size or a flat-versus-rising segment therefore cannot be resolved from a 3-trial mean curve that reports no variability of its own, and no significance test is reported for the word 'significantly'.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The two scaling analyses that motivate the paper's capacity claim are presented only as curves: accuracy versus number of prompt components (or pool size) and accuracy versus prompt length, each captioned as the mean over 3 trials with no standard deviation or numeric table. The text nevertheless describes the scaled model as achieving 'significantly higher performance' and states that a rival method 'peaks' at a specific pool size before dropping. With only three runs and no spread shown, small wiggles and peak locations in those curves cannot be judged against run-to-run variation; at the variability scale reported for the same benchmark in the main tables (SD about 0.38-0.50 accuracy points), a 3-trial mean carries a 95% uncertainty half-width of roughly 0.9-1.2 points. This does not show the broad upward capacity trend is wrong, but the stronger wording about significance, peak position, and plateau-versus-drop contrasts is not supported by the information reported for those figures.
  - **Anchor (Figure caption, accuracy versus prompt components/pool size, `text`):**
    > Analysis of average accuracy $A_N$ vs prompt components (or pool size) for CODA-P, L2P, and DualPrompt. The setting is 5 task ImageNet-R, and we report the mean over 3 trials.
  - **Anchor (Figure caption, accuracy versus prompt length, `text`):**
    > Analysis of average accuracy $A_N$ vs prompt length for CODA-P, L2P, and DualPrompt. The setting is 5 task ImageNet-R, and we report the mean over 3 trials.
  - **Anchor (Experiments, 'Ablations and Additional Analysis' capacity paragraph, `text`):**
    > when we increase the number of components, we are able to leverage the scaled parameters for significantly higher performance
  - **Anchor (Experiments, 'Ablations and Additional Analysis' capacity paragraph, `text`):**
    > the L2P method peaks with a pool size equal to twice the task sequence length, and then drops in performance
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** Challenged as overstated. I inspected both scaling figures and their captions, and I agree they show no error bars and report only means over 3 trials, as the captions disclose. However, the ticket does not show that the conclusions drawn are wrong or within noise: in the pool-size figure CODA-P rises by roughly 4-5 accuracy points across the sweep and sits roughly 5-6 points above the DualPrompt marker at the chosen size, and L2P falls by roughly 2 points from its early plateau to the largest pool, all larger than the 0.94 to 1.24 point half-widths the ticket itself computes from a borrowed scale. The word significantly in this paragraph reads as a description of that large plotted gap rather than a reported significance test, and the only sub-noise detail is the near-tie between L2P pool sizes 5 and 10, which affects the exact peak label but not the stated pattern. The ticket also borrows standard deviations from different tuned configurations in the main tables and does not account for the consistent-seed pairing across methods stated in the appendix. Absence of spread in these exploratory sweep figures is a reporting limitation, but as framed the ticket overstates it into unsupported conclusions, so I challenge it.
  - **Anchor (Figure caption, accuracy versus prompt components/pool size, `text`):**
    > Analysis of average accuracy $A_N$ vs prompt components (or pool size) for CODA-P, L2P, and DualPrompt. The setting is 5 task ImageNet-R, and we report the mean over 3 trials.
  - **Anchor (Figure caption, accuracy versus prompt length, `text`):**
    > Analysis of average accuracy $A_N$ vs prompt length for CODA-P, L2P, and DualPrompt. The setting is 5 task ImageNet-R, and we report the mean over 3 trials.
  - **Anchor (Experiments, Ablations and Additional Analysis capacity paragraph, `text`):**
    > when we increase the number of components, we are able to leverage the scaled parameters for significantly higher performance
  - **Anchor (Experiments, Ablations and Additional Analysis capacity paragraph, `text`):**
    > finding that our method is closer to upper bound performance than it is to DualPrompt in average accuracy
  - **Anchor (Experiments, Ablations and Additional Analysis capacity paragraph, `text`):**
    > the L2P method peaks with a pool size equal to twice the task sequence length, and then drops in performance
  - **Anchor (Appendix, Additional Results description of trial runs, `appendix`):**
    > the class order and all randomized seeds, including model initialization, are consistent between different methods
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `DEFENDED`
  - **Rationale:** Defended in narrowed form. I accept the meta-reviewer's reading that the broad multi-point rise across the component sweep exceeds the borrowed-scale uncertainty, so the ticket no longer rests on that rise or on the word 'significantly' alone. Two specific statements nevertheless remain unsupported on the reported information, and neither is answered by the large-rise point. First, the prompt-length analysis is a flatness or equivalence assertion: the text says its purpose is to emphasize that accuracy saturates with prompt length, calls the returns saturated in the introduction, and the appendix says longer prompts have little effect, yet the whole plotted variation is only about a point while even the smallest standard deviations reported for this same benchmark give a roughly one-point 95% half-width for a 3-trial mean, so flatness within a sub-point margin cannot be certified from what is shown. Second, the exact L2P peak pool size is a near-tie between adjacent settings, which the meta-review itself flags as sub-noise. The appendix pairing sentence covers consistency between different methods, but no per-trial differences, difference standard deviation, or correlation is reported anywhere, and pairing across prompt lengths within one method is not stated; the new verification shows that resolving a half-point gap with three paired trials would require a correlation of at least 0.93, far above anything documented. The ticket therefore stands only as a minor reporting limitation for the saturation, little-effect, and exact-peak statements, not as a claim that the broad capacity trend is false.
  - **Anchor (Figure caption, accuracy versus prompt length, `text`):**
    > Analysis of average accuracy $A_N$ vs prompt length for CODA-P, L2P, and DualPrompt. The setting is 5 task ImageNet-R, and we report the mean over 3 trials.
  - **Anchor (Experiments, Ablations and Additional Analysis, prompt-length paragraph (new anchor not in R1), `text`):**
    > Finally, we show average accuracy versus prompt length in Figure \ref{fig:len} using the same setting as above. The purpose of this experiment is to emphasize that accuracy saturates with prompt length, thus motivating the need to expand in our introduced component dimension.
  - **Anchor (Introduction, motivation for component dimension (new anchor not in R1), `text`):**
    > we show in our experiments (Section \ref{section:exp_ablations_analysis}) that increasing the prompt length has saturated returns
  - **Anchor (Appendix, Additional Implementation Details, hyperparameter sweep summary (new anchor not in R1), `appendix`):**
    > As shown in \AppA{}, we see that increasing the prompt length has little effect on our method, whereas increasing the prompt component size has strong returns all the way up to 200 components.
  - **Anchor (Experiments, Ablations and Additional Analysis capacity paragraph, `text`):**
    > the L2P method peaks with a pool size equal to twice the task sequence length, and then drops in performance
  - **Anchor (Appendix, Additional Results description of trial runs (new anchor not in R1), `appendix`):**
    > the class order and all randomized seeds, including model initialization, are consistent between different methods
  - **Verification Command (`analysis`):** `python3 << 'PY'
import math
# Hardcoded scale references only: 5-task ImageNet-R A_N SDs reported in Table 1
# (Deep L2P++ 0.37, CODA-P 0.38, CODA-P-S 0.47, DualPrompt 0.50, L2P++ 0.58,
# LwF.MC 0.59, FT++ 0.87). The sweep captions report mean over 3 trials, no spread.
n = 3
tcrit = 4.302652729749275  # t(0.975, df=2)
sds = {"Deep L2P++": 0.37, "CODA-P": 0.38, "CODA-P-S": 0.47, "DualPrompt": 0.50, "L2P++": 0.58, "LwF.MC": 0.59, "FT++": 0.87}
for k, sd in sds.items():
    print(f"{k}: single-mean 95% half-width (n=3) = {tcrit*sd/math.sqrt(n):.2f} points (SD {sd})")
sd1, sd2 = 0.38, 0.50
for rho in (0.0, 0.5, 0.9):
    sd_diff = math.sqrt(sd1**2 + sd2**2 - 2*rho*sd1*sd2)
    print(f"paired CODA-P vs DualPrompt rho={rho}: SD_diff={sd_diff:.2f}, 95% half-width={tcrit*sd_diff/math.sqrt(n):.2f} points")
for delta in (0.5, 1.0):
    max_sd = delta*math.sqrt(n)/tcrit
    rho_req = (sd1**2 + sd2**2 - max_sd**2)/(2*sd1*sd2)
    print(f"to resolve a {delta:.1f}-point gap at n=3 paired would need rho >= {rho_req:.2f} (rho is not reported)")
print("Prompt-length plotted variation is about 1 point end-to-end (visual read), inside these half-widths.")
PY` (exit `0` — Ran the standalone calculation: single-mean 95% half-widths at n=3 range from 0.92 points (SD 0.37) to 2.16 points (SD 0.87), with CODA-P 0.94 and DualPrompt 1.24. Paired CODA-P vs DualPrompt half-widths are 1.56 points at rho=0, 1.12 at rho=0.5, and 0.57 at rho=0.9; resolving a 0.5-point gap would need rho >= 0.93 and a 1.0-point gap rho >= 0.61, neither reported. The prompt-length figure varies by only about a point end-to-end, inside these half-widths, so saturation/little-effect and the exact near-tie peak cannot be certified on the reported information.)
- **R4 — `meta_reviewer` (muse-ember-1.1-max):** `DEFENDED` → `CONSENSUS_FLAW`
  - **Rationale:** Consensus is warranted only in the narrowed form defended in Round 3, and I accept the Round 2 counter on the broad trend: the component sweep rises by roughly 4-5 accuracy points, well above the borrowed-scale uncertainty, so neither that rise nor the word 'significantly' is impugned. The remaining specific statements are nevertheless conclusively unsupported on the information reported. I inspected both figures: each caption states a mean over 3 trials, neither figure shows error bars, and no numeric sweep table is provided. The prompt-length experiment is presented as a saturation/flatness claim ('accuracy saturates with prompt length', 'saturated returns', 'little effect'), yet the plotted lines vary by only about one point end-to-end, even at the smallest standard deviation reported for this same 5-task benchmark (0.37 points) giving a 0.92-point 95% half-width for a 3-trial mean (CODA-P 0.94, DualPrompt 1.24 points). Flatness within a sub-point margin therefore cannot be certified from what is shown. The exact L2P peak at twice the task-sequence length is likewise a near-tie between adjacent pool sizes, a sub-noise detail the Round 2 challenge itself conceded. The appendix statement that seeds are consistent between different methods supplies no per-trial difference standard deviation or correlation, and does not state pairing across prompt lengths within a method; the verified calculation shows resolving a half-point gap with three paired trials would require a correlation of at least 0.93. Because both rounds now agree on these facts (no spread reported, broad rise conceded, near-tie conceded), this is a minor reporting flaw for the saturation, little-effect and exact-peak statements only, not a claim that the broad capacity trend is false.
  - **Anchor (Figure caption, accuracy versus prompt components/pool size, `text`):**
    > Analysis of average accuracy $A_N$ vs prompt components (or pool size) for CODA-P, L2P, and DualPrompt. The setting is 5 task ImageNet-R, and we report the mean over 3 trials.
  - **Anchor (Figure caption, accuracy versus prompt length, `text`):**
    > Analysis of average accuracy $A_N$ vs prompt length for CODA-P, L2P, and DualPrompt. The setting is 5 task ImageNet-R, and we report the mean over 3 trials.
  - **Anchor (Experiments, Ablations and Additional Analysis, prompt-length paragraph, `text`):**
    > Finally, we show average accuracy versus prompt length in Figure \ref{fig:len} using the same setting as above. The purpose of this experiment is to emphasize that accuracy saturates with prompt length, thus motivating the need to expand in our introduced component dimension.
  - **Anchor (Introduction, motivation for component dimension, `text`):**
    > we show in our experiments (Section \ref{section:exp_ablations_analysis}) that increasing the prompt length has saturated returns
  - **Anchor (Appendix, Additional Implementation Details, hyperparameter sweep summary, `appendix`):**
    > As shown in \AppA{}, we see that increasing the prompt length has little effect on our method, whereas increasing the prompt component size has strong returns all the way up to 200 components.
  - **Anchor (Experiments, Ablations and Additional Analysis capacity paragraph, `text`):**
    > the L2P method peaks with a pool size equal to twice the task sequence length, and then drops in performance
  - **Anchor (Experiments, Ablations and Additional Analysis capacity paragraph, `text`):**
    > when we increase the number of components, we are able to leverage the scaled parameters for significantly higher performance
  - **Anchor (Appendix, Additional Results description of trial runs, `appendix`):**
    > the class order and all randomized seeds, including model initialization, are consistent between different methods
  - **Verification Command (`analysis`):** `python3 << 'PY'
import math
# Hardcoded scale references only: 5-task ImageNet-R A_N SDs reported in Table 1
# (Deep L2P++ 0.37, CODA-P 0.38, CODA-P-S 0.47, DualPrompt 0.50, L2P++ 0.58,
# LwF.MC 0.59, FT++ 0.87). The sweep captions report mean over 3 trials, no spread.
n = 3
tcrit = 4.302652729749275  # t(0.975, df=2)
sds = {"Deep L2P++": 0.37, "CODA-P": 0.38, "CODA-P-S": 0.47, "DualPrompt": 0.50, "L2P++": 0.58, "LwF.MC": 0.59, "FT++": 0.87}
for k, sd in sds.items():
    print(f"{k}: single-mean 95% half-width (n=3) = {tcrit*sd/math.sqrt(n):.2f} points (SD {sd})")
sd1, sd2 = 0.38, 0.50
for rho in (0.0, 0.5, 0.9):
    sd_diff = math.sqrt(sd1**2 + sd2**2 - 2*rho*sd1*sd2)
    print(f"paired CODA-P vs DualPrompt rho={rho}: SD_diff={sd_diff:.2f}, 95% half-width={tcrit*sd_diff/math.sqrt(n):.2f} points")
for delta in (0.5, 1.0):
    max_sd = delta*math.sqrt(n)/tcrit
    rho_req = (sd1**2 + sd2**2 - max_sd**2)/(2*sd1*sd2)
    print(f"to resolve a {delta:.1f}-point gap at n=3 paired would need rho >= {rho_req:.2f} (rho is not reported)")
print("Prompt-length plotted variation is about 1 point end-to-end (visual read), inside these half-widths.")
PY` (exit `0` — Ran the standalone calculation: single-mean 95% half-widths at n=3 range from 0.92 points (SD 0.37) to 2.16 points (SD 0.87), with CODA-P 0.94 and DualPrompt 1.24. Paired CODA-P vs DualPrompt half-widths are 1.56 points at rho=0, 1.12 at rho=0.5, and 0.57 at rho=0.9; resolving a 0.5-point gap would need rho >= 0.93 and a 1.0-point gap rho >= 0.61, neither reported. The prompt-length figure varies by only about a point end-to-end, inside these half-widths, so saturation/little-effect and the exact near-tie peak cannot be certified on the reported information.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (2)

### [LOW] Dual-shift section cites the wrong standard-benchmark gain (`tkt_7ad730351d9b`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The dual-shift section says that, compared with the similar 5-task ImageNet-R test where the method improves the prior best result by 4.5 points, the new dual-shift test shows a 4.4-point improvement. In the paper's own ImageNet-R table, the 5-task improvement over DualPrompt is 76.51 minus 73.05, or 3.46 points. The 4.5-point figure is the 20-task improvement (72.37 minus 67.87). The dual-shift improvement itself, 71.35 minus 66.98 = 4.37 points, is correctly rounded to 4.4, so the main dual-shift number stands; only the comparison sentence misstates the comparable 5-task gain and therefore the implied similarity between the two gains.

**Evidence Anchors:**
- **Location:** Experiments, section on the new dual-shift benchmark (`text`, file `parsed/paper.md`)
> Compared to 5-task ImageNet-R where our method improves SOTA by 4.5% average accuracy, we see a 4.4% improvement on this 5-task benchmark with similar forgetting margins.
- **Location:** Table 1, ImageNet-R results, DualPrompt row (5-task, 10-task and 20-task columns) (`table`, file `parsed/paper.md`)
> | DualPrompt | $73.05 \pm 0.50$ | $\bm{2.64 \pm 0.17}$ | $71.32 \pm 0.62$ | $1.71 \pm 0.24$ | $67.87 \pm 1.39$ | $1.07 \pm 0.14$ |
- **Location:** Table 1, ImageNet-R results, CODA-P row (5-task, 10-task and 20-task columns) (`table`, file `parsed/paper.md`)
> | CODA-P | $\bm{76.51 \pm 0.38}$ | $2.99 \pm 0.19$ | $\bm{75.45 \pm 0.56}$ | $\bm{1.64 \pm 0.10}$ | $\bm{72.37 \pm 1.19}$ | $\bm{0.96 \pm 0.15}$ |
- **Location:** Table 3, dual-shift ImageNet-R results, CODA-P row (`table`, file `parsed/paper.md`)
> | CODA-P | $\bm{71.35 \pm 0.08}$ | $2.56 \pm 0.26$ |

**Math / Logic Trace:**

5-task ImageNet-R gain from Table 1: 76.51 - 73.05 = 3.46, not 4.5. 20-task gain: 72.37 - 67.87 = 4.50, which is where the 4.5 figure comes from. Dual-shift gain from Table 3: 71.35 - 66.98 = 4.37, correctly reported as 4.4 after rounding. Hence dual-shift gain minus comparable 5-task gain = 4.37 - 3.46 = 0.91 points, not roughly 4.4 - 4.5 = -0.1 as the sentence implies.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The dual-shift section says that, compared with the similar 5-task ImageNet-R test where the method improves the prior best result by 4.5 points, the new dual-shift test shows a 4.4-point improvement. In the paper's own ImageNet-R table, the 5-task improvement over DualPrompt is 76.51 minus 73.05, or 3.46 points. The 4.5-point figure is the 20-task improvement (72.37 minus 67.87). The dual-shift improvement itself, 71.35 minus 66.98 = 4.37 points, is correctly rounded to 4.4, so the main dual-shift number stands; only the comparison sentence misstates the comparable 5-task gain and therefore the implied similarity between the two gains.
  - **Anchor (Experiments, section on the new dual-shift benchmark, `text`, `parsed/paper.md`):**
    > Compared to 5-task ImageNet-R where our method improves SOTA by 4.5% average accuracy, we see a 4.4% improvement on this 5-task benchmark with similar forgetting margins.
  - **Anchor (Table 1, ImageNet-R results, DualPrompt row (5-task, 10-task and 20-task columns), `table`, `parsed/paper.md`):**
    > | DualPrompt | $73.05 \pm 0.50$ | $\bm{2.64 \pm 0.17}$ | $71.32 \pm 0.62$ | $1.71 \pm 0.24$ | $67.87 \pm 1.39$ | $1.07 \pm 0.14$ |
  - **Anchor (Table 1, ImageNet-R results, CODA-P row (5-task, 10-task and 20-task columns), `table`, `parsed/paper.md`):**
    > | CODA-P | $\bm{76.51 \pm 0.38}$ | $2.99 \pm 0.19$ | $\bm{75.45 \pm 0.56}$ | $\bm{1.64 \pm 0.10}$ | $\bm{72.37 \pm 1.19}$ | $\bm{0.96 \pm 0.15}$ |
  - **Anchor (Table 3, dual-shift ImageNet-R results, CODA-P row, `table`, `parsed/paper.md`):**
    > | CODA-P | $\bm{71.35 \pm 0.08}$ | $2.56 \pm 0.26$ |

### [LOW] DomainNet heading overstates the overall win (`tkt_ccb4b9235c73`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The section heading presents the method as setting the state of the art on existing benchmarks, and the text reports a 2.5-point gain over DualPrompt on DomainNet. That gain is correct: 73.24 minus 70.73 is 2.51 points over 3 trials. However, in the same DomainNet panel LwF.MC scores 74.78, which is 1.54 points above the new method's 73.24, so the new method is not the overall winner on that benchmark. The following sentence does acknowledge that LwF beats prompting there, which limits the problem to the broad heading rather than a hidden result.

**Evidence Anchors:**
- **Location:** Experiments section heading covering the existing benchmarks (`text`, file `parsed/paper.md`)
> ### CODA-P sets the SOTA on existing benchmarks
- **Location:** Experiments, paragraph on the CIFAR-100 and DomainNet results (`text`, file `parsed/paper.md`)
> These tables illustrate a similar story to the ImageNet-R benchmarks, with improvements of +3.2% and +2.5%, respectively.
- **Location:** Experiments, paragraph on the CIFAR-100 and DomainNet results, sentence after the reported gains (`text`, file `parsed/paper.md`)
> We do note that, surprisingly, LwF \cite{li2016learning} slightly outperforms prompting on this benchmark.

**Math / Logic Trace:**

DomainNet panel values (3 trials): CODA-P 73.24, DualPrompt 70.73, LwF.MC 74.78. CODA-P minus DualPrompt = 73.24 - 70.73 = 2.51, matching the reported +2.5. LwF.MC minus CODA-P = 74.78 - 73.24 = 1.54, so LwF.MC, not CODA-P, has the highest DomainNet score among the compared methods. The gain over DualPrompt is therefore accurate, but an unqualified state-of-the-art heading does not hold for DomainNet.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The section heading presents the method as setting the state of the art on existing benchmarks, and the text reports a 2.5-point gain over DualPrompt on DomainNet. That gain is correct: 73.24 minus 70.73 is 2.51 points over 3 trials. However, in the same DomainNet panel LwF.MC scores 74.78, which is 1.54 points above the new method's 73.24, so the new method is not the overall winner on that benchmark. The following sentence does acknowledge that LwF beats prompting there, which limits the problem to the broad heading rather than a hidden result.
  - **Anchor (Experiments section heading covering the existing benchmarks, `text`, `parsed/paper.md`):**
    > ### CODA-P sets the SOTA on existing benchmarks
  - **Anchor (Experiments, paragraph on the CIFAR-100 and DomainNet results, `text`, `parsed/paper.md`):**
    > These tables illustrate a similar story to the ImageNet-R benchmarks, with improvements of +3.2% and +2.5%, respectively.
  - **Anchor (Experiments, paragraph on the CIFAR-100 and DomainNet results, sentence after the reported gains, `text`, `parsed/paper.md`):**
    > We do note that, surprisingly, LwF \cite{li2016learning} slightly outperforms prompting on this benchmark.


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
