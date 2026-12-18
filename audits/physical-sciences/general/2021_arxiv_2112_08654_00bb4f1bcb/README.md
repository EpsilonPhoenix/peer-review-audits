# Audit Report: Learning to Prompt for Continual Learning

## Executive Summary

- **Paper ID:** `arxiv_2112_08654_00bb4f1bcb`
- **Status:** `in_review`
- **Authors:** Zifeng Wang, Zizhao Zhang, Chen-Yu Lee, Han Zhang, Ruoxi Sun, Xiaoqi Ren, Guolong Su, Vincent Perot, Jennifer Dy, Tomas Pfister
- **Year:** 2021
- **Venue:** IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings - IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/cvpr52688.2022.00024`
- **arXiv ID:** `2112.08654`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Controlled empirical benchmark experiments (no causal identification strategy); sequential training and comparative evaluation of continual-learning methods on Split CIFAR-100, 5-datasets, CORe50, and Gaussian-scheduled CIFAR-100, mainly with a frozen pre-trained ViT-B/16 backbone
- **Generated At:** 2026-12-18 00:46:11 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 4 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 4 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Main results, Results on class-incremental learning; Table 1 (table_1)] (Tables: table_1): On class-incremental benchmarks, L2P without a rehearsal buffer beats regularization-based methods and L2P-R with a rehearsal buffer is the best overall method across buffer sizes.
  > \methodabbr outperforms all comparing methods consistently under different configurations, in terms of both average accuracy and forgetting.
- **`C2`** [Main results, architecture-based comparison; Table 2 (table_2)] (Tables: table_2): On Split CIFAR-100, measured by difference to the regime-specific upper bound, L2P outperforms architecture-based methods SupSup and DualNet by a large margin.
  > We observe that \methodabbr outperforms both methods with (DualNet) or without (SupSup) rehearsal buffer, by a large margin.
- **`C3`** [Main results, Results on domain-incremental learning; Table 3 (table_3)] (Tables: table_3): On domain-incremental CORe50, L2P without a buffer is the best no-buffer method and L2P-R with a 50/class buffer is the best overall, close to the upper bound.
  > \methodabbr remains the best performance compared with other methods.
- **`C4`** [Main results, Results on task-agnostic learning; Table 4 (table_4)] (Tables: table_4): On task-agnostic Gaussian-scheduled CIFAR-100, L2P without a rehearsal buffer beats all compared methods including rehearsal methods with a 50/class buffer, and L2P-R is best overall.
  > Nevertheless, \methodabbr still achieves the best performance even when buffer size is zero, among all methods, including ones have a rehearsal buffer.
- **`C5`** [Effectiveness of core designs; Table 5 (table_5)] (Tables: table_5): Each core L2P design is load-bearing on 5-datasets: removing the prompt pool, the learnable key-value pair, or diversified prompt selection sharply lowers accuracy and raises forgetting.
  > As results show, learnable keys play an important role to decouple the query and prompt learning processes.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 4)

### [HIGH] Subtracting different upper bounds does not make a cross-backbone comparison fair (`tkt_02b4ef16809f`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 2 compares SupSup and DualNet on a ResNet18 (best possible score 80.41) with L2P on a pre-trained ViT-B/16 (best possible score 90.85), and the text says using the gap to each model's own best score makes the comparison fair. It does not: no method is run on the other starting model, so the effect of the method cannot be separated from the effect of the much stronger starting model. L2P's score of 83.83 already beats the ResNet18 ceiling of 80.41. The size of the win also depends on the ruler used: as gaps to the ceiling it looks 5.7 to 7.4 times better, but measured against the small room left at the top of each scale it is only 1.7 to 2.1 times better. The ranking itself stays the same, so this does not overturn who scored highest, but Table 2 alone cannot show that the method, rather than the starting model, caused the large margin. The compared methods also differ in rehearsal-buffer use, with no buffer size listed in Table 2.

**Evidence Anchors:**
- **Location:** Main results, Comparing methods (`text`, file `parsed/paper.md`)
> We compare the relative performance to the corresponding upper-bound performance for fairness.
- **Location:** Main results, architecture-based comparison (`text`, file `parsed/paper.md`)
> Instead of absolute performance in average accuracy, we use difference to upper-bound (Diff) to measure the performance of each method given a specific architecture.
- **Location:** Main results, Comparing methods (`text`, file `parsed/paper.md`)
> SupSup \cite{wortsman2020supermasks} and DualNet \cite{pham2021dualnet} are both based on ResNet18, recommended by their original authors.
- **Location:** Main results, Comparing methods (`text`, file `parsed/paper.md`)
> Our method is based on a pre-trained ViT-B/16
- **Location:** Main results, architecture-based comparison (`text`, file `parsed/paper.md`)
> We observe that \methodabbr outperforms both methods with (DualNet) or without (SupSup) rehearsal buffer, by a large margin.
- **Location:** Table 2 (`table`, file `parsed/paper.md`)
> | Upper-bound | \multirow{3}{*}{ResNet18} | 80.41 | - |
- **Location:** Table 2 (`table`, file `parsed/paper.md`)
> | SupSup \cite{wortsman2020supermasks} |  | 28.34\scriptsize{$\pm$2.45} | 52.07 |
- **Location:** Table 2 (`table`, file `parsed/paper.md`)
> | DualNet \cite{pham2021dualnet} |  | 40.14\scriptsize{$\pm$1.64} | 40.27 |
- **Location:** Table 2 (`table`, file `parsed/paper.md`)
> | Upper-bound | \multirow{2}{*}{ViT-B/16} | 90.85 | - |
- **Location:** Table 2 (`table`, file `parsed/paper.md`)
> | \bf\methodabbr(ours) |  | \bf{83.83\scriptsize{$\pm$0.04}} | \bf 7.02 |

**Math / Logic Trace:**

Table 2 arithmetic itself is correct: 80.41-28.34=52.07, 80.41-40.14=40.27, 90.85-83.83=7.02. The flaw is identification, not subtraction. The design is diagonal: {SupSup, DualNet} x ResNet18 versus L2P x pre-trained ViT-B/16, with no crossed cell (no L2P on ResNet18, no SupSup/DualNet on ViT-B/16), so method effect and backbone/pretraining effect are perfectly confounded. The ViT ceiling exceeds the ResNet18 ceiling by 90.85-80.41=10.44 points, and L2P's absolute 83.83 already exceeds the whole ResNet18 ceiling by 3.42 points, showing the regimes operate on different scales. Subtracting different ceilings only removes the confounding if (ceiling - accuracy) is a comparable unit across backbones, which is assumed, never justified. Margin size is metric-sensitive: Diff ratios are 52.07/7.02=7.42x and 40.27/7.02=5.74x, but ceiling-relative error multiples ((100-acc)/(100-ceiling)) are 3.66x, 3.06x and 1.77x, i.e. only 2.07x and 1.73x relative to L2P. Ordering survives every normalization (absolute gaps 55.49 and 43.69 points), so the flaw weakens the attribution and the reported margin rather than reversing first place; buffer use also differs (DualNet with a buffer, per the text) with no buffer size in Table 2.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 2 compares SupSup and DualNet on a ResNet18 (best possible score 80.41) with L2P on a pre-trained ViT-B/16 (best possible score 90.85), and the text says using the gap to each model's own best score makes the comparison fair. It does not: no method is run on the other starting model, so the effect of the method cannot be separated from the effect of the much stronger starting model. L2P's score of 83.83 already beats the ResNet18 ceiling of 80.41. The size of the win also depends on the ruler used: as gaps to the ceiling it looks 5.7 to 7.4 times better, but measured against the small room left at the top of each scale it is only 1.7 to 2.1 times better. The ranking itself stays the same, so this does not overturn who scored highest, but Table 2 alone cannot show that the method, rather than the starting model, caused the large margin. The compared methods also differ in rehearsal-buffer use, with no buffer size listed in Table 2.
  - **Anchor (Main results, Comparing methods, `text`, `parsed/paper.md`):**
    > We compare the relative performance to the corresponding upper-bound performance for fairness.
  - **Anchor (Main results, architecture-based comparison, `text`, `parsed/paper.md`):**
    > Instead of absolute performance in average accuracy, we use difference to upper-bound (Diff) to measure the performance of each method given a specific architecture.
  - **Anchor (Main results, Comparing methods, `text`, `parsed/paper.md`):**
    > SupSup \cite{wortsman2020supermasks} and DualNet \cite{pham2021dualnet} are both based on ResNet18, recommended by their original authors.
  - **Anchor (Main results, Comparing methods, `text`, `parsed/paper.md`):**
    > Our method is based on a pre-trained ViT-B/16
  - **Anchor (Main results, architecture-based comparison, `text`, `parsed/paper.md`):**
    > We observe that \methodabbr outperforms both methods with (DualNet) or without (SupSup) rehearsal buffer, by a large margin.
  - **Anchor (Table 2, `table`, `parsed/paper.md`):**
    > | Upper-bound | \multirow{3}{*}{ResNet18} | 80.41 | - |
  - **Anchor (Table 2, `table`, `parsed/paper.md`):**
    > | SupSup \cite{wortsman2020supermasks} |  | 28.34\scriptsize{$\pm$2.45} | 52.07 |
  - **Anchor (Table 2, `table`, `parsed/paper.md`):**
    > | DualNet \cite{pham2021dualnet} |  | 40.14\scriptsize{$\pm$1.64} | 40.27 |
  - **Anchor (Table 2, `table`, `parsed/paper.md`):**
    > | Upper-bound | \multirow{2}{*}{ViT-B/16} | 90.85 | - |
  - **Anchor (Table 2, `table`, `parsed/paper.md`):**
    > | \bf\methodabbr(ours) |  | \bf{83.83\scriptsize{$\pm$0.04}} | \bf 7.02 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the main text, Table 2, Limitations and the appendix: Table 2 is a diagonal comparison - SupSup and DualNet on ResNet18 (upper bound 80.41) versus L2P on a pre-trained ViT-B/16 (upper bound 90.85) - with no method run on the other backbone anywhere in the paper and no argument that ceiling-minus-score is a comparable unit across different backbones and pretraining regimes. The subtraction arithmetic is correct (52.07, 40.27 and 7.02) and the ranking survives (absolute gaps 55.49 and 43.69 points; L2P's 83.83 already exceeds the whole ResNet18 ceiling by 3.42), so this weakens the attribution of the 'large margin' and the 'for fairness' claim rather than reversing who scored highest. The Limitations section only says generalizing beyond pre-trained sequence models to other architectures such as ConvNet is future work; it offers no crossed-backbone defense. Buffer use also differs (DualNet with a buffer, SupSup without) with no buffer size shown in Table 2.
  - **Anchor (Main results, Comparing methods, `text`, `parsed/paper.md`):**
    > We compare the relative performance to the corresponding upper-bound performance for fairness.
  - **Anchor (Main results, architecture-based comparison, `text`, `parsed/paper.md`):**
    > Instead of absolute performance in average accuracy, we use difference to upper-bound (Diff) to measure the performance of each method given a specific architecture.
  - **Anchor (Main results, Comparing methods, `text`, `parsed/paper.md`):**
    > SupSup \cite{wortsman2020supermasks} and DualNet \cite{pham2021dualnet} are both based on ResNet18, recommended by their original authors.
  - **Anchor (Main results, Comparing methods, `text`, `parsed/paper.md`):**
    > Our method is based on a pre-trained ViT-B/16
  - **Anchor (Main results, architecture-based comparison, `text`, `parsed/paper.md`):**
    > We observe that \methodabbr outperforms both methods with (DualNet) or without (SupSup) rehearsal buffer, by a large margin.
  - **Anchor (Table 2, `table`, `parsed/paper.md`):**
    > | Upper-bound | \multirow{3}{*}{ResNet18} | 80.41 | - |
  - **Anchor (Table 2, `table`, `parsed/paper.md`):**
    > | SupSup \cite{wortsman2020supermasks} |  | 28.34\scriptsize{$\pm$2.45} | 52.07 |
  - **Anchor (Table 2, `table`, `parsed/paper.md`):**
    > | DualNet \cite{pham2021dualnet} |  | 40.14\scriptsize{$\pm$1.64} | 40.27 |
  - **Anchor (Table 2, `table`, `parsed/paper.md`):**
    > | Upper-bound | \multirow{2}{*}{ViT-B/16} | 90.85 | - |
  - **Anchor (Table 2, `table`, `parsed/paper.md`):**
    > | \bf\methodabbr(ours) |  | \bf{83.83\scriptsize{$\pm$0.04}} | \bf 7.02 |
  - **Anchor (Limitations, `text`, `parsed/paper.md`):**
    > how to generalize our framework to other vision architectures (e.g. ConvNet) could be an appealing research direction.

### [MEDIUM] Table 3 best-overall CORe50 margin is not statistically separable from ER and Co2L on three runs (`tkt_507b1e2530bb`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 3 (CORe50) bolds the buffer-equipped variant at 81.07% ahead of ER at 80.10% and Co2L at 79.75%, and the text says it "remains the best performance compared with other methods". Those top margins rest on only three runs each. In an unequal-variance (Welch) comparison using the reported means and standard deviations, the 95% confidence interval for the lead over ER is about -0.33 to 2.27 points and over Co2L about -0.70 to 3.34 points, so both intervals include zero: on the reported summaries alone the best-overall ranking over the two closest rehearsal rivals is not established. This does not overturn the separate no-buffer claim, whose 2.88-point lead over LwF is well separated; it only weakens the best-overall part.

**Evidence Anchors:**
- **Location:** Main results, Results on domain-incremental learning (Table 3 text) (`text`, file `parsed/paper.md`)
> \methodabbr remains the best performance compared with other methods.
- **Location:** Table 3, L2P-R row, 50/class buffer (`table`, file `parsed/paper.md`)
> 81.07\scriptsize{$\pm$0.13}
- **Location:** Table 3, ER row, 50/class buffer (`table`, file `parsed/paper.md`)
> 80.10\scriptsize{$\pm$0.56}
- **Location:** Table 3, Co2L row, 50/class buffer (`table`, file `parsed/paper.md`)
> 79.75\scriptsize{$\pm$0.84}
- **Location:** Table 3, L2P row, no buffer (`table`, file `parsed/paper.md`)
> 78.33\scriptsize{$\pm$0.06}
- **Location:** Table 3, LwF row, no buffer (`table`, file `parsed/paper.md`)
> 75.45\scriptsize{$\pm$0.40}
- **Location:** Datasets and experimental details, Training details (`text`, file `parsed/paper.md`)
> Main experimental results are averaged over 3 runs, and corresponding standard deviation is reported as well.

**Math / Logic Trace:**

Paper states results are averaged over 3 runs with standard deviation reported, so n1=n2=3. Welch two-sample test on independent runs (run-level/paired data are not reported, so no paired test is possible from the paper): L2P-R 81.07 (SD 0.13) vs ER 80.10 (SD 0.56): diff=0.97, SE=sqrt(0.13^2/3+0.56^2/3)=0.332, t=2.92, Welch df=2.21, p=0.089, 95% CI [-0.33, 2.27]. L2P-R vs Co2L 79.75 (SD 0.84): diff=1.32, SE=0.491, t=2.69, df=2.10, p=0.109, 95% CI [-0.70, 3.34]. Variance ratio ER/L2P-R is about 18.6, so Welch (unequal-variance) is the appropriate default. Contrast showing the ticket is narrow: no-buffer L2P 78.33 (SD 0.06) vs LwF 75.45 (SD 0.40): diff=2.88, SE=0.234, t=12.33, df=2.09, p=0.006, 95% CI [1.92, 3.84], which excludes zero.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 3 (CORe50) bolds the buffer-equipped variant at 81.07% ahead of ER at 80.10% and Co2L at 79.75%, and the text says it "remains the best performance compared with other methods". Those top margins rest on only three runs each. In an unequal-variance (Welch) comparison using the reported means and standard deviations, the 95% confidence interval for the lead over ER is about -0.33 to 2.27 points and over Co2L about -0.70 to 3.34 points, so both intervals include zero: on the reported summaries alone the best-overall ranking over the two closest rehearsal rivals is not established. This does not overturn the separate no-buffer claim, whose 2.88-point lead over LwF is well separated; it only weakens the best-overall part.
  - **Anchor (Main results, Results on domain-incremental learning (Table 3 text), `text`, `parsed/paper.md`):**
    > \methodabbr remains the best performance compared with other methods.
  - **Anchor (Table 3, L2P-R row, 50/class buffer, `table`, `parsed/paper.md`):**
    > 81.07\scriptsize{$\pm$0.13}
  - **Anchor (Table 3, ER row, 50/class buffer, `table`, `parsed/paper.md`):**
    > 80.10\scriptsize{$\pm$0.56}
  - **Anchor (Table 3, Co2L row, 50/class buffer, `table`, `parsed/paper.md`):**
    > 79.75\scriptsize{$\pm$0.84}
  - **Anchor (Table 3, L2P row, no buffer, `table`, `parsed/paper.md`):**
    > 78.33\scriptsize{$\pm$0.06}
  - **Anchor (Table 3, LwF row, no buffer, `table`, `parsed/paper.md`):**
    > 75.45\scriptsize{$\pm$0.40}
  - **Anchor (Datasets and experimental details, Training details, `text`, `parsed/paper.md`):**
    > Main experimental results are averaged over 3 runs, and corresponding standard deviation is reported as well.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed from the reported Table 3 means, standard deviations, and n=3 runs per method: the buffer-equipped variant leads ER by 0.97 points (Welch 95% CI -0.33 to 2.27, p=0.089) and Co2L by 1.32 points (Welch 95% CI -0.70 to 3.34, p=0.109), so both closest-rival intervals include zero and the best-overall ranking is not established on the reported summaries. The result is not merely an artifact of choosing Welch: even under a pooled equal-variance sensitivity check the Co2L interval still includes zero (-0.04 to 2.68, p=0.055), and the paper reports no run-level or paired data that would permit a stronger test. Full-text check found no defense: the Discussion/Limitations/Appendix contain no extra runs or significance test, while the text itself calls the gap significant and the conclusion says the method significantly outperforms prior work including on domain-incremental learning. The descriptive mean ordering and the separate no-buffer lead over LwF (Welch 95% CI 1.92 to 3.84) stand; only the best-overall/significant-gap inference for the 50/class buffer group is weakened, exactly as the ticket states.
  - **Anchor (Main results, Results on domain-incremental learning (Table 3 text), `text`, `parsed/paper.md`):**
    > \methodabbr remains the best performance compared with other methods.
  - **Anchor (Main results, Results on domain-incremental learning (Table 3 text, sentence following the best-performance claim), `text`, `parsed/paper.md`):**
    > thus there is indeed a significant performance gap between our method and others.
  - **Anchor (Conclusion, `text`, `parsed/paper.md`):**
    > The resulting method significantly outperforms previous SOTA on several continual learning problems, including class-incremental and domain-incremental.
  - **Anchor (Table 3, L2P-R row, 50/class buffer, `table`, `parsed/paper.md`):**
    > 81.07\scriptsize{$\pm$0.13}
  - **Anchor (Table 3, ER row, 50/class buffer, `table`, `parsed/paper.md`):**
    > 80.10\scriptsize{$\pm$0.56}
  - **Anchor (Table 3, Co2L row, 50/class buffer, `table`, `parsed/paper.md`):**
    > 79.75\scriptsize{$\pm$0.84}
  - **Anchor (Table 3, L2P row, no buffer, `table`, `parsed/paper.md`):**
    > 78.33\scriptsize{$\pm$0.06}
  - **Anchor (Table 3, LwF row, no buffer, `table`, `parsed/paper.md`):**
    > 75.45\scriptsize{$\pm$0.40}
  - **Anchor (Datasets and experimental details, Training details, `text`, `parsed/paper.md`):**
    > Main experimental results are averaged over 3 runs, and corresponding standard deviation is reported as well.
  - **Verification Command (`analysis`):** `python3 verify_pkt_c5eb78ec09d1.py` (exit `0` — Standalone recomputation (hardcoded Table 3/4 numbers, n=3): L2P-R vs ER diff=0.97 Welch 95%CI=[-0.33, 2.27] p=0.0885; L2P-R vs Co2L diff=1.32 Welch 95%CI=[-0.70, 3.34] p=0.1094; pooled sensitivity for Co2L 95%CI=[-0.04, 2.68] p=0.0547; no-buffer L2P vs LwF diff=2.88 Welch 95%CI=[1.92, 3.84] p=0.0055 (excludes zero).)

### [MEDIUM] Each ablation changes several parts at once, and only on 5-datasets (`tkt_b177f510bacf`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The three ablation rows are presented as removing one design at a time, but each row actually changes more than its label. Removing the prompt pool means using a single prompt trained in sequence, which also removes choosing among prompts and the keys used for choosing. Removing the key-value pair does not just switch keys off: keys become the average of the prompts, which changes how matching works and where the matching loss pushes gradients. Removing diversified selection also removes a training-time prior that uses knowledge of task boundaries, a prior used only in the 5-datasets experiments. All three ablations are shown only on 5-datasets, even though the prompt pool and learnable-key designs are central to the method in every setting. So Table 5 shows that each bundle matters on this one dataset, but it cannot pinpoint which single part deserves the credit, and it does not by itself support the broader claim that each individual design is essential everywhere.

**Evidence Anchors:**
- **Location:** Effectiveness of core designs (`text`, file `parsed/paper.md`)
> Table \ref{table:ablation_5_datasets} (row 1) removes the prompt pool design and uses a single prompt to train sequentially.
- **Location:** Effectiveness of core designs (`text`, file `parsed/paper.md`)
> removes the learnable key associated with prompts and directly uses mean of prompts as keys.
- **Location:** Effectiveness of core designs (`text`, file `parsed/paper.md`)
> removes the diversified prompt selection (only used in 5-dataset experiments)
- **Location:** Instance-wise prompt query (`text`, file `parsed/paper.md`)
> During training of task $t$, we maintain a prompt frequency table
- **Location:** Instance-wise prompt query (`text`, file `parsed/paper.md`)
> Equation \ref{eq:lookup_v2} is only applicable during training; at test time, \eqref{eq:lookup} is used.
- **Location:** Effectiveness of core designs (`text`, file `parsed/paper.md`)
> learnable keys play an important role to decouple the query and prompt learning processes
- **Location:** Table 5 (`table`, file `parsed/paper.md`)
> | \multirow{2}{*}{Ablated components} | 5-datasets |  |
- **Location:** Table 5 (`table`, file `parsed/paper.md`)
> | none | \bf{81.14} | \bf{4.64} |

**Math / Logic Trace:**

Component isolation fails by construction, using the paper's own definitions. Row 1 (81.14 -> 51.96, drop 29.18): a single sequential prompt has no pool, so instance-wise selection among prompts and learnable keys are simultaneously abolished; attributing the whole drop to 'the prompt pool design' bundles at least three components. Row 2 (81.14 -> 58.33, drop 22.81): setting keys to the mean of prompts makes keys a derived function of the values, so the cosine-matching surrogate loss no longer trains separate keys but pulls prompts toward query features, and matching itself changes; the text's conclusion that 'learnable keys ... decouple the query and prompt learning processes' rests on this bundled variant. Row 3 (81.14 -> 62.26, drop 18.88): diversified selection is implemented as a training-time frequency-table prior built from previous tasks, so removing it also removes use of known training-time task boundaries (and by the text it is only used on 5-datasets). Finally, Table 5 covers only 5-datasets, while the pool and key-value mechanisms are core parts of the method in all settings, so single-component necessity beyond this one dataset is not demonstrated by this table. The drops show each bundle matters on 5-datasets; they do not isolate individual components.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The three ablation rows are presented as removing one design at a time, but each row actually changes more than its label. Removing the prompt pool means using a single prompt trained in sequence, which also removes choosing among prompts and the keys used for choosing. Removing the key-value pair does not just switch keys off: keys become the average of the prompts, which changes how matching works and where the matching loss pushes gradients. Removing diversified selection also removes a training-time prior that uses knowledge of task boundaries, a prior used only in the 5-datasets experiments. All three ablations are shown only on 5-datasets, even though the prompt pool and learnable-key designs are central to the method in every setting. So Table 5 shows that each bundle matters on this one dataset, but it cannot pinpoint which single part deserves the credit, and it does not by itself support the broader claim that each individual design is essential everywhere.
  - **Anchor (Effectiveness of core designs, `text`, `parsed/paper.md`):**
    > Table \ref{table:ablation_5_datasets} (row 1) removes the prompt pool design and uses a single prompt to train sequentially.
  - **Anchor (Effectiveness of core designs, `text`, `parsed/paper.md`):**
    > removes the learnable key associated with prompts and directly uses mean of prompts as keys.
  - **Anchor (Effectiveness of core designs, `text`, `parsed/paper.md`):**
    > removes the diversified prompt selection (only used in 5-dataset experiments)
  - **Anchor (Instance-wise prompt query, `text`, `parsed/paper.md`):**
    > During training of task $t$, we maintain a prompt frequency table
  - **Anchor (Instance-wise prompt query, `text`, `parsed/paper.md`):**
    > Equation \ref{eq:lookup_v2} is only applicable during training; at test time, \eqref{eq:lookup} is used.
  - **Anchor (Effectiveness of core designs, `text`, `parsed/paper.md`):**
    > learnable keys play an important role to decouple the query and prompt learning processes
  - **Anchor (Table 5, `table`, `parsed/paper.md`):**
    > | \multirow{2}{*}{Ablated components} | 5-datasets |  |
  - **Anchor (Table 5, `table`, `parsed/paper.md`):**
    > | none | \bf{81.14} | \bf{4.64} |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified against the paper's own definitions. Row 1 replaces the pool with a single sequentially trained prompt, which simultaneously removes choosing among prompts and the learnable keys used for choosing (and reduces the prompts used). Row 2 does not merely switch keys off: keys become the mean of the prompts, tying keys to the prompts so the key-matching loss pushes gradients into the prompts rather than into separate keys, yet the text concludes that learnable keys decouple query and prompt learning. Row 3 removes diversified selection, which is implemented as a training-only, per-task prompt-frequency prior (the diversified equation applies only during training; plain lookup is used at test time) and is used only in the 5-datasets experiments, so removing it also removes that training-time task-boundary information. Table 5 and these component ablations cover only 5-datasets; the hyperparameter figure for pool size, prompt length and selection size is not a component ablation on other datasets. So each bundle matters on 5-datasets, but single parts are not isolated and are not shown to be essential everywhere, even though the text elsewhere calls the key-value design experimentally critical by pointing to this section.
  - **Anchor (Effectiveness of core designs, `text`, `parsed/paper.md`):**
    > Table \ref{table:ablation_5_datasets} (row 1) removes the prompt pool design and uses a single prompt to train sequentially.
  - **Anchor (Effectiveness of core designs, `text`, `parsed/paper.md`):**
    > removes the learnable key associated with prompts and directly uses mean of prompts as keys.
  - **Anchor (Effectiveness of core designs, `text`, `parsed/paper.md`):**
    > removes the diversified prompt selection (only used in 5-dataset experiments)
  - **Anchor (Instance-wise prompt query, `text`, `parsed/paper.md`):**
    > During training of task $t$, we maintain a prompt frequency table
  - **Anchor (Instance-wise prompt query, `text`, `parsed/paper.md`):**
    > Equation \ref{eq:lookup_v2} is only applicable during training; at test time, \eqref{eq:lookup} is used.
  - **Anchor (Effectiveness of core designs, `text`, `parsed/paper.md`):**
    > learnable keys play an important role to decouple the query and prompt learning processes
  - **Anchor (Table 5, `table`, `parsed/paper.md`):**
    > | \multirow{2}{*}{Ablated components} | 5-datasets |  |
  - **Anchor (Table 5, `table`, `parsed/paper.md`):**
    > | none | \bf{81.14} | \bf{4.64} |
  - **Anchor (Instance-wise prompt query, `text`, `parsed/paper.md`):**
    > Note that the design of this key-value strategy decouples the query mechanism learning and prompt learning processes, which has been experimentally shown to be critical (see Section \ref{sec:ablation}).

### [LOW] Ablation table reports no run-to-run variability behind its 'significant drop' claim (`tkt_6c7f13c620be`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 5, the 5-datasets ablation table, reports plain numbers with no plus-or-minus spread and no statement of how many runs were averaged, even though the paper says its main results average 3 runs with the spread reported, and Table 1 does report the spread for the full model on the same dataset (81.14 plus or minus 0.93 accuracy, 4.64 plus or minus 0.52 forgetting). Because the ablated variants' spreads are missing, the text's description of the drop as 'significant' cannot be checked statistically from Table 5 alone: the ablated variants could bounce around more than the full model does. The drops themselves are very large (accuracy falls by about 19 to 29 points), so this reporting gap is unlikely to reverse the direction of the findings; it mainly hides precision and prevents any reader from verifying significance.

**Evidence Anchors:**
- **Location:** Effectiveness of core designs (`text`, file `parsed/paper.md`)
> The performance has a significant drop
- **Location:** Datasets and experimental details (`text`, file `parsed/paper.md`)
> Main experimental results are averaged over 3 runs, and corresponding standard deviation is reported as well.
- **Location:** Table 1 (`table`, file `parsed/paper.md`)
> 81.14 \scriptsize{$\pm$0.93}
- **Location:** Table 1 (`table`, file `parsed/paper.md`)
> 4.64 \scriptsize{$\pm$0.52}
- **Location:** Table 5 (`table`, file `parsed/paper.md`)
> | w/o prompt pool | 51.96 | 26.60 |
- **Location:** Table 5 (`table`, file `parsed/paper.md`)
> | w/o key-value pair | 58.33 | 20.45 |
- **Location:** Table 5 (`table`, file `parsed/paper.md`)
> | w/o diversified selection | 62.26 | 17.84 |
- **Location:** Table 5 (`table`, file `parsed/paper.md`)
> | none | \bf{81.14} | \bf{4.64} |

**Math / Logic Trace:**

From Table 5 alone: full accuracy 81.14 vs 51.96 (drop 29.18), 58.33 (drop 22.81), 62.26 (drop 18.88); forgetting rises by 21.96, 15.81, 13.20 points. Table 1 gives the full model's SDs on the same dataset/setting (0.93 accuracy, 0.52 forgetting), against which the drops are 20.3x-31.4x one SD and the rises 25.4x-42.2x one SD - large if the ablated variants vary similarly. But Table 5 reports no SD and no run count for any ablated row, and no test is reported, so 'significant' is unverifiable as printed and the ablated variants' variability could be larger. Impact is minor because drops of 19-29 points are unlikely to be pure run noise; the omission hides precision rather than creating the effect.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 5, the 5-datasets ablation table, reports plain numbers with no plus-or-minus spread and no statement of how many runs were averaged, even though the paper says its main results average 3 runs with the spread reported, and Table 1 does report the spread for the full model on the same dataset (81.14 plus or minus 0.93 accuracy, 4.64 plus or minus 0.52 forgetting). Because the ablated variants' spreads are missing, the text's description of the drop as 'significant' cannot be checked statistically from Table 5 alone: the ablated variants could bounce around more than the full model does. The drops themselves are very large (accuracy falls by about 19 to 29 points), so this reporting gap is unlikely to reverse the direction of the findings; it mainly hides precision and prevents any reader from verifying significance.
  - **Anchor (Effectiveness of core designs, `text`, `parsed/paper.md`):**
    > The performance has a significant drop
  - **Anchor (Datasets and experimental details, `text`, `parsed/paper.md`):**
    > Main experimental results are averaged over 3 runs, and corresponding standard deviation is reported as well.
  - **Anchor (Table 1, `table`, `parsed/paper.md`):**
    > 81.14 \scriptsize{$\pm$0.93}
  - **Anchor (Table 1, `table`, `parsed/paper.md`):**
    > 4.64 \scriptsize{$\pm$0.52}
  - **Anchor (Table 5, `table`, `parsed/paper.md`):**
    > | w/o prompt pool | 51.96 | 26.60 |
  - **Anchor (Table 5, `table`, `parsed/paper.md`):**
    > | w/o key-value pair | 58.33 | 20.45 |
  - **Anchor (Table 5, `table`, `parsed/paper.md`):**
    > | w/o diversified selection | 62.26 | 17.84 |
  - **Anchor (Table 5, `table`, `parsed/paper.md`):**
    > | none | \bf{81.14} | \bf{4.64} |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified: Table 5 reports plain numbers for every row with no plus-or-minus spread and no run count for the ablated variants in the table, the surrounding text, or the appendix/algorithm details. The paper states main results are averaged over 3 runs with standard deviation reported, and Table 1 does report that spread for the full model on the same dataset (81.14 +/- 0.93 accuracy, 4.64 +/- 0.52 forgetting), but those are not the ablated variants' spreads. The text calls the row-1 drop 'significant'. The drops themselves are very large (accuracy falls 18.88 to 29.18 points; forgetting rises 13.20 to 21.96), so the direction of the findings is unlikely to reverse and the impact is minor, but precision and any statistical significance cannot be checked from Table 5 alone. No footnote or appendix defense supplying the missing variability was found.
  - **Anchor (Effectiveness of core designs, `text`, `parsed/paper.md`):**
    > The performance has a significant drop
  - **Anchor (Datasets and experimental details, `text`, `parsed/paper.md`):**
    > Main experimental results are averaged over 3 runs, and corresponding standard deviation is reported as well.
  - **Anchor (Table 1, `table`, `parsed/paper.md`):**
    > 81.14 \scriptsize{$\pm$0.93}
  - **Anchor (Table 1, `table`, `parsed/paper.md`):**
    > 4.64 \scriptsize{$\pm$0.52}
  - **Anchor (Table 5, `table`, `parsed/paper.md`):**
    > | w/o prompt pool | 51.96 | 26.60 |
  - **Anchor (Table 5, `table`, `parsed/paper.md`):**
    > | w/o key-value pair | 58.33 | 20.45 |
  - **Anchor (Table 5, `table`, `parsed/paper.md`):**
    > | w/o diversified selection | 62.26 | 17.84 |
  - **Anchor (Table 5, `table`, `parsed/paper.md`):**
    > | none | \bf{81.14} | \bf{4.64} |


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
