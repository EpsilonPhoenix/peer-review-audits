# Audit Report: Class-incremental learning: survey and performance evaluation on image classification

## Executive Summary

- **Paper ID:** `arxiv_2010_15277_b35c9fb409`
- **Status:** `in_review`
- **Authors:** Marc Masana, Xialei Liu, Bartlomiej Twardowski, Mikel Menta, Andrew D. Bagdanov, Joost van de Weijer
- **Year:** 2020
- **Venue:** IEEE Transactions on Pattern Analysis and Machine Intelligence
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/tpami.2022.3213473`
- **arXiv ID:** `2010.15277`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Controlled comparative experimental benchmark (survey plus re-implementation/evaluation, not observational causal identification): 13 class-incremental methods (plus baselines EWC, MAS, PathInt, RWalk, LwM, DMC, GD, GDumb, LwF, iCaRL, EEIL, BiC, LUCIR, IL2M) trained sequentially from scratch on identical splits/seeds and evaluated by average accuracy after each task (no task-ID at inference). No IV, DiD, RDD or other observational identification strategy is used; method is the experimental intervention. Settings include CIFAR-100 (10/10) and (11/50-5), VGGFace2 (25/40), ImageNet (25/40), (10/100) and (11/500-50), and six fine-grained datasets learned sequentially for large domain shift. Hyperparameters for the stability-plasticity trade-off are chosen per task with the Continual Hyperparameter Framework.
- **Generated At:** 2026-12-18 02:06:42 UTC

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
| Withdrawn (`WITHDRAWN`) | 2 |
| Total Tickets | 7 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Conclusions, bullet 1; Experimental results: On regularization methods; Table tab:regul-methods (CIFAR-100 10/10, ResNet-32 from scratch)] (Tables: tab:regul-methods): Among exemplar-free class-incremental methods, data-regularization methods outperform weight-regularization methods - LwF is best exemplar-free, followed by LwM, ahead of EWC, PathInt, MAS and RWalk - but exemplar-free methods cannot currently compete with exemplar-rehearsal methods and should be compared separately.
  > When comparing exemplar-free methods, LwF obtains the best results (see Table \ref{tab:regul-methods}). Among the other regularization methods, data regularization (LwM) obtains superior results compared to weight regularization (EWC and MAS). Exemplar-free methods can currently not compete with exemplar rehearsal methods, and given the more restrictive setting in which they operate, we advocate comparing them separately.
- **`C2`** [Conclusions, bullet 2; Experimental results: On regularization methods; Table tab:regul-methods and Table tab:more-cifar (CIFAR-100 10/10 and 11/50-5)] (Tables: tab:regul-methods, tab:more-cifar): Adding LwF data-regularization to exemplar rehearsal does not improve results: plain finetuning with exemplars (FT-E) performs better than LwF-E, so exemplars and LwF regularization do not combine straightforwardly.
  > When combining LwF with exemplars, we confirm previous results \cite{belouadah2019il2m} showing that the added regularization does not improve results and the baseline method of finetuning with exemplars performs better (see Table \ref{tab:regul-methods}).
- **`C3`** [Conclusions, bullet 6; Experimental results: On bias-correction; On different starting scenarios; On large-scale scenarios; Tables tab:more-cifar, tab:more-imagenet, tab:more-imagenet-large] (Tables: tab:more-cifar, tab:more-imagenet, tab:more-imagenet-large): Methods that explicitly address task-recency bias obtain better class-IL performance: BiC is state-of-the-art on several experiments (notably ImageNet), IL2M is consistently good on most datasets, iCaRL and EEIL are good on several datasets but sometimes fail to beat FT-E, and LUCIR needs a good starting representation (larger first task or smaller domain shifts) to be state-of-the-art.
  > Methods that explicitly address the task-recency bias obtain better performance for \mbox{class-IL} (see Figs. \ref{fig:cifar100_fixd_plot_cifar100_fixd_lft_plot}, \ref{fig:vggface2}, \ref{fig:multi_plot}, \ref{fig:imagenet_plot}): we found that BiC obtains state-of-the-art on several experiments (notably on ImageNet). IL2M obtains consistent good performance on most datasets.
- **`C4`** [Conclusions, bullets 7-8 (large-domain-shift bullet); Experimental results: On the effect of domain shift (Larger domain shift); Fig. multi_plot] (Tables: tab:datasets): When tasks come from different datasets with large domain shifts, none of the compared class-incremental methods significantly outperform the FT-E baseline - the bias-correction advantage seen elsewhere disappears and large-domain-shift class-IL remains unsolved.
  > Current methods have mainly presented results on datasets with small domain shifts (typically random class orderings from a single dataset). When considering large domain shifts none of the methods significantly outperform the baseline FT-E (see Fig. \ref{fig:multi_plot}).
- **`C5`** [Conclusions, final bullet; Experimental results: On network architectures; Appendix: More on network architectures; Table tab:diff-nets (ImageNet-Subset-100 10/10)] (Tables: tab:diff-nets): Class-IL method rankings are sensitive to network architecture and can change completely across architectures: architectures with skip connections (e.g. ResNet-18, GoogleNet, MobileNet) favour BiC, while architectures without skip connections (AlexNet, VGG-11) favour iCaRL; IL2M is comparatively consistent, neither best nor worst.
  > We are the first to compare \mbox{class-IL} methods on a wide range of network architectures, showing that current \mbox{class-IL} works on a variety of networks. Results show that most are sensitive to architecture and rankings change depending on the network used. It is quite clear that using a network with skip connections favors some methods, while their absence favors others.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 5)

### [HIGH] EWC-E versus LwF-E reversal is not established by the cited VGGFace2 and figure evidence (`tkt_fb4a26ad9b6c`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper concludes that, in several scenarios, the weight-regularization method EWC-E (EWC with stored examples) significantly outperforms the data-regularization method LwF-E (LwF with stored examples). The displays cited for that conclusion do not show it as presented: the CIFAR-100 (10/10) panel shows the opposite at the final task (EWC-E 28.1% versus LwF-E 30.8%), while the VGGFace2 and ImageNet figures do not include LwF-E at all. For VGGFace2 the appendix text compares EWC-E at 70.0% with LwF-E at 43.5%, but the cited appendix table contains no EWC-E result, is captioned for a different split (40 tasks of 25 classes rather than the main text's 25 tasks of 40 classes), and reports accuracy at a nonexistent 'task 40' for a 25-task run. The reversal does hold in the CIFAR-100 (11/50-5) numbers in the More-on-CIFAR table, so the flaw is the broken evidence trail and the unsupported word 'significantly' for VGGFace2/ImageNet, where no spread or test is reported, rather than proof that the reversal never occurs.

**Evidence Anchors:**
- **Location:** Conclusions, EWC-E versus LwF-E bullet (`text`, file `parsed/paper.md`)
> We found that, in several scenarios, weight regularization method EWC-E outperforms data regularization method LwF-E significantly
- **Location:** Experimental results, smaller domain shift (VGGFace2) (`text`, file `parsed/paper.md`)
> We divide the 1,000 classes equally into 25 tasks of 40 classes, store 5,000 exemplars in a fixed memory, and train ResNet-18 from scratch.
- **Location:** Appendix, More on small domain shifts (`appendix`, file `parsed/paper.md`)
> For the experiment in Sec. \ref{sec:domain-shift} on smaller domain shifts, we extend the results shown in Fig. \ref{fig:vggface2} in Table \ref{tab:smalldomain}. Interestingly, in this setting, weight regularization method EWC-E (70.0%) outperforms data regularization method LwF-E (43.5%) by a very large margin.
- **Location:** Appendix, small-domain table caption (`appendix`, file `parsed/paper.md`)
> \tablesmalldomain{Additional results for Fig. \ref{fig:vggface2}. Small domain shifts on VGGFace2 (40/25) on ResNet-18 trained from scratch amd 5,000 exemplar fixed memory.}
- **Location:** Small-domain appendix table, method header (`table`, file `raw/latex/resources.tex`)
> \textbf{Approach} & \textbf{FZ-E} & \textbf{LwF-E} & \textbf{LwM-E} & \textbf{iCaRL} \\
- **Location:** Small-domain appendix table, accuracy row (`table`, file `raw/latex/resources.tex`)
> Accuracy at task 40 & 34.3 & 43.5 & 55.0 & 55.4 \\
- **Location:** More-on-CIFAR table, EWC-E row (`table`, file `raw/latex/resources.tex`)
> EWC-E & $28.1 \pm 2.2$ & $25.4 \pm 2.1$ & $42.9 \pm 1.5$ & $41.7 \pm 1.4$ \\
- **Location:** More-on-CIFAR table, LwF-E row (`table`, file `raw/latex/resources.tex`)
> LwF-E & $30.8 \pm 2.1$ & $27.2 \pm 2.0$ & $36.9 \pm 1.3$ & $34.0 \pm 1.2$ \\

**Math / Logic Trace:**

1) CIFAR-100 final-task EWC-E minus LwF-E from the More-on-CIFAR table: (10/10) fixed 28.1-30.8=-2.7 points and (10/10) growing 25.4-27.2=-1.8 (opposite direction in the main (10/10) setting whose panel is cited), versus (11/50-5) fixed 42.9-36.9=+6.0 and growing 41.7-34.0=+7.7 (reversal holds there). 2) VGGFace2: paper defines (A/B) as A tasks of B classes. Main text and figure caption use (25/40) and LUCIR accuracy 'after 25 tasks'; appendix table caption uses (40/25) and its row is 'Accuracy at task 40'. Under the main-text split there is no task 40 (40>25), so the table as labelled cannot be the final-task row of the described 25-task run, or the main description is wrong. 3) The appendix small-domain table lists only FZ-E, LwF-E, LwM-E and iCaRL; EWC-E is absent, so the text's EWC-E 70.0% versus LwF-E 43.5% comparison (a 26.5-point gap) cannot be read from the table said to extend the figure, and the VGGFace2 figure legend (FT-E, GD, EEIL, LUCIR, Joint, EWC-E, BiC, IL2M) contains no LwF-E. 4) The ImageNet figure legend likewise contains no LwF-E, so EWC-E 28.4% there can only be compared with the text-only LwF-E 19.8%. No standard deviations or tests are reported for the VGGFace2 (5-run) or ImageNet (25/40) values, so 'significantly' is unsupported for those scenarios as presented.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper concludes that, in several scenarios, the weight-regularization method EWC-E (EWC with stored examples) significantly outperforms the data-regularization method LwF-E (LwF with stored examples). The displays cited for that conclusion do not show it as presented: the CIFAR-100 (10/10) panel shows the opposite at the final task (EWC-E 28.1% versus LwF-E 30.8%), while the VGGFace2 and ImageNet figures do not include LwF-E at all. For VGGFace2 the appendix text compares EWC-E at 70.0% with LwF-E at 43.5%, but the cited appendix table contains no EWC-E result, is captioned for a different split (40 tasks of 25 classes rather than the main text's 25 tasks of 40 classes), and reports accuracy at a nonexistent 'task 40' for a 25-task run. The reversal does hold in the CIFAR-100 (11/50-5) numbers in the More-on-CIFAR table, so the flaw is the broken evidence trail and the unsupported word 'significantly' for VGGFace2/ImageNet, where no spread or test is reported, rather than proof that the reversal never occurs.
  - **Anchor (Conclusions, EWC-E versus LwF-E bullet, `text`, `parsed/paper.md`):**
    > We found that, in several scenarios, weight regularization method EWC-E outperforms data regularization method LwF-E significantly
  - **Anchor (Experimental results, smaller domain shift (VGGFace2), `text`, `parsed/paper.md`):**
    > We divide the 1,000 classes equally into 25 tasks of 40 classes, store 5,000 exemplars in a fixed memory, and train ResNet-18 from scratch.
  - **Anchor (Appendix, More on small domain shifts, `appendix`, `parsed/paper.md`):**
    > For the experiment in Sec. \ref{sec:domain-shift} on smaller domain shifts, we extend the results shown in Fig. \ref{fig:vggface2} in Table \ref{tab:smalldomain}. Interestingly, in this setting, weight regularization method EWC-E (70.0%) outperforms data regularization method LwF-E (43.5%) by a very large margin.
  - **Anchor (Appendix, small-domain table caption, `appendix`, `parsed/paper.md`):**
    > \tablesmalldomain{Additional results for Fig. \ref{fig:vggface2}. Small domain shifts on VGGFace2 (40/25) on ResNet-18 trained from scratch amd 5,000 exemplar fixed memory.}
  - **Anchor (Small-domain appendix table, method header, `table`, `raw/latex/resources.tex`):**
    > \textbf{Approach} & \textbf{FZ-E} & \textbf{LwF-E} & \textbf{LwM-E} & \textbf{iCaRL} \\
  - **Anchor (Small-domain appendix table, accuracy row, `table`, `raw/latex/resources.tex`):**
    > Accuracy at task 40 & 34.3 & 43.5 & 55.0 & 55.4 \\
  - **Anchor (More-on-CIFAR table, EWC-E row, `table`, `raw/latex/resources.tex`):**
    > EWC-E & $28.1 \pm 2.2$ & $25.4 \pm 2.1$ & $42.9 \pm 1.5$ & $41.7 \pm 1.4$ \\
  - **Anchor (More-on-CIFAR table, LwF-E row, `table`, `raw/latex/resources.tex`):**
    > LwF-E & $30.8 \pm 2.1$ & $27.2 \pm 2.0$ & $36.9 \pm 1.3$ & $34.0 \pm 1.2$ \\
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently checked the (A/B) definition (A tasks of B classes), the main VGGFace2 text and caption (25 tasks of 40 classes; accuracy after 25 tasks), the appendix small-domain text and table, the More-on-CIFAR table, and the VGGFace2/ImageNet/CIFAR figure PDF legends. The authors' note that they mainly include regularisation methods in later figures when they improve over FT-E explains why LwF-E can be absent from the VGGFace2 and ImageNet figures, but it does not cure the stated VGGFace2 comparison: the appendix table said to extend the figure is captioned (40/25), reports a row labelled 'Accuracy at task 40', and lists only FZ-E, LwF-E, LwM-E and iCaRL with no EWC-E value, so EWC-E 70.0% versus LwF-E 43.5% (recomputed gap 26.5 points) cannot be read as a same-split final-task comparison as presented. Recomputed CIFAR-100 final EWC-E minus LwF-E: (10/10) fixed -2.7 and growing -1.8 points (opposite direction), versus (11/50-5) fixed +6.0 and growing +7.7 points. The ImageNet text gives LwF-E 19.8% against figure EWC-E 28.4% (gap 8.6 points) but no spread or test is reported for these figure settings. The narrow ticket therefore stands: the reversal is supported by the (11/50-5) table numbers, but not established by the VGGFace2/figure evidence trail as cited, and 'significantly' is unsupported for VGGFace2/ImageNet as presented.
  - **Anchor (Conclusions, EWC-E versus LwF-E bullet, `text`, `parsed/paper.md`):**
    > We found that, in several scenarios, weight regularization method EWC-E outperforms data regularization method LwF-E significantly
  - **Anchor (Experimental results, smaller domain shift (VGGFace2), `text`, `parsed/paper.md`):**
    > We divide the 1,000 classes equally into 25 tasks of 40 classes, store 5,000 exemplars in a fixed memory, and train ResNet-18 from scratch.
  - **Anchor (Appendix, More on small domain shifts, `appendix`, `parsed/paper.md`):**
    > For the experiment in Sec. \ref{sec:domain-shift} on smaller domain shifts, we extend the results shown in Fig. \ref{fig:vggface2} in Table \ref{tab:smalldomain}. Interestingly, in this setting, weight regularization method EWC-E (70.0%) outperforms data regularization method LwF-E (43.5%) by a very large margin.
  - **Anchor (Appendix, small-domain table caption, `appendix`, `parsed/paper.md`):**
    > \tablesmalldomain{Additional results for Fig. \ref{fig:vggface2}. Small domain shifts on VGGFace2 (40/25) on ResNet-18 trained from scratch amd 5,000 exemplar fixed memory.}
  - **Anchor (Small-domain appendix table, method header, `table`, `raw/latex/resources.tex`):**
    > \textbf{Approach} & \textbf{FZ-E} & \textbf{LwF-E} & \textbf{LwM-E} & \textbf{iCaRL} \\
  - **Anchor (Small-domain appendix table, accuracy row, `table`, `raw/latex/resources.tex`):**
    > Accuracy at task 40 & 34.3 & 43.5 & 55.0 & 55.4 \\
  - **Anchor (More-on-CIFAR table, EWC-E row, `table`, `raw/latex/resources.tex`):**
    > EWC-E & $28.1 \pm 2.2$ & $25.4 \pm 2.1$ & $42.9 \pm 1.5$ & $41.7 \pm 1.4$ \\
  - **Anchor (More-on-CIFAR table, LwF-E row, `table`, `raw/latex/resources.tex`):**
    > LwF-E & $30.8 \pm 2.1$ & $27.2 \pm 2.0$ & $36.9 \pm 1.3$ & $34.0 \pm 1.2$ \\
  - **Anchor (Experimental scenarios, scenario notation definition, `text`, `parsed/paper.md`):**
    > We denote a dataset with $A$ tasks of $B$ classes each as $(A/B)$.
  - **Anchor (Experimental results, On regularization methods (figure-selection note), `text`, `parsed/paper.md`):**
    > Note that in the remainder of the survey we mainly include results for these methods when they improve over FT-E -- our main baseline.

### [HIGH] BiC is not the final-task leader in either appendix ImageNet table, despite the 'notably on ImageNet' state-of-the-art claim (`tkt_5c75953c1297`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Conclusions say BiC obtains state-of-the-art results on several experiments, notably on ImageNet. The main text supports this with ImageNet (25/40), where BiC ends at 32.4%. But the paper's own appendix ImageNet tables tell a different final-task story: on ImageNet (10/100), BiC ends at 17.3 at the last task, behind IL2M (20.0), GD and EEIL (18.4 each) and LUCIR (18.0) — fifth of seven — after leading until the eighth task. On ImageNet (11/500-50), GD ends at 35.9 and BiC at 35.5, so BiC is second rather than first after leading through the tenth task. Both appendix tables report point values only, with no spread, so these are reversals in the reported final rankings, not significance claims — but the unqualified 'notably on ImageNet' wording needs to be restricted to the (25/40) setting.

**Evidence Anchors:**
- **Location:** Conclusions, bias-correction bullet (`text`, file `parsed/paper.md`)
> \item Methods that explicitly address the task-recency bias obtain better performance for \mbox{class-IL} (see Figs. \ref{fig:cifar100_fixd_plot_cifar100_fixd_lft_plot}, \ref{fig:vggface2}, \ref{fig:multi_plot}, \ref{fig:imagenet_plot}): we found that BiC obtains state-of-the-art on several experiments (notably on ImageNet).
- **Location:** Experimental results, On large-scale scenarios (`text`, file `parsed/paper.md`)
> Fig. \ref{fig:imagenet_plot} shows that BiC and iCaRL achieve the best performance with 32.4% and 30.2% average accuracy after 25 tasks, respectively.
- **Location:** Appendix, More on large-scale scenarios (`text`, file `parsed/paper.md`)
> Some works \cite{hou2019learning, wu2019large} prefer to report in shorter sequences such as ImageNet (10/100) or ImageNet (11/500-50), thus we include the results on these scenarios in Tables \ref{tab:more-imagenet} and \ref{tab:more-imagenet-large} respectively.
- **Location:** Appendix ImageNet (10/100) table (Table tab:more-imagenet), BiC row (`table`, file `raw/latex/resources.tex`)
> BiC   & 78.9 & 35.2 & 32.3 & 29.3 & 26.8 & 24.3 & 21.8 & 20.2 & 19.3 & 17.3 \\
- **Location:** Appendix ImageNet (10/100) table (Table tab:more-imagenet), IL2M row (`table`, file `raw/latex/resources.tex`)
> IL2M  & 78.1 & 30.3 & 25.3 & 23.5 & 22.9 & 21.0 & 20.6 & 20.1 & 20.0 & 20.0 \\
- **Location:** Appendix ImageNet (10/100) table (Table tab:more-imagenet), EEIL row (`table`, file `raw/latex/resources.tex`)
> EEIL  & 78.1 & 27.2 & 25.9 & 23.0 & 21.0 & 20.1 & 18.8 & 18.3 & 18.6 & 18.4 \\
- **Location:** Appendix ImageNet (10/100) table (Table tab:more-imagenet), LUCIR row (`table`, file `raw/latex/resources.tex`)
> LUCIR & 79.4 & 34.4 & 30.0 & 25.7 & 23.0 & 21.7 & 20.5 & 19.3 & 19.0 & 18.0 \\
- **Location:** Appendix ImageNet (11/500-50) table (Table tab:more-imagenet-large), GD row (`table`, file `raw/latex/resources.tex`)
> GD    & 71.6 & 55.0 & 49.3 & 46.7 & 45.1 & 43.2 & 39.7 & 39.0 & 39.4 & 38.8 & 35.9 \\
- **Location:** Appendix ImageNet (11/500-50) table (Table tab:more-imagenet-large), BiC row (`table`, file `raw/latex/resources.tex`)
> BiC   & 71.6 & 66.9 & 62.9 & 59.5 & 55.9 & 51.8 & 48.7 & 45.7 & 42.7 & 39.3 & 35.5 \\

**Math / Logic Trace:**

Final-task point rankings from the appendix tables. ImageNet (10/100), T10: IL2M 20.0 > GD 18.4 = EEIL 18.4 > LUCIR 18.0 > BiC 17.3 > FT-E 15.6 > EWC-E 14.6, so BiC is 5th of 7 and IL2M-BiC = 2.7 points. The BiC-minus-IL2M gap by task is +0.8, +4.9, +7.0, +5.8, +3.9, +3.3, +1.2, +0.1, -0.7, -2.7: BiC led through T8 and then fell behind. ImageNet (11/500-50), T11: GD 35.9 > BiC 35.5 > EEIL 34.9 > EWC-E 34.6 > IL2M 34.1 > FT-E 31.3 > LwF-E 29.3, so GD-BiC = 0.4 points; the BiC-minus-GD gap shrinks from +11.9 at T2 to +0.5 at T10 and -0.4 at T11. Neither appendix table reports any spread or run count, so no significance claim is made here; the reported final-task rankings themselves contradict an unqualified 'state-of-the-art, notably on ImageNet' statement, which is supported only by the separate (25/40) figure values (BiC 32.4, iCaRL 30.2).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Conclusions say BiC obtains state-of-the-art results on several experiments, notably on ImageNet. The main text supports this with ImageNet (25/40), where BiC ends at 32.4%. But the paper's own appendix ImageNet tables tell a different final-task story: on ImageNet (10/100), BiC ends at 17.3 at the last task, behind IL2M (20.0), GD and EEIL (18.4 each) and LUCIR (18.0) — fifth of seven — after leading until the eighth task. On ImageNet (11/500-50), GD ends at 35.9 and BiC at 35.5, so BiC is second rather than first after leading through the tenth task. Both appendix tables report point values only, with no spread, so these are reversals in the reported final rankings, not significance claims — but the unqualified 'notably on ImageNet' wording needs to be restricted to the (25/40) setting.
  - **Anchor (Conclusions, bias-correction bullet, `text`, `parsed/paper.md`):**
    > \item Methods that explicitly address the task-recency bias obtain better performance for \mbox{class-IL} (see Figs. \ref{fig:cifar100_fixd_plot_cifar100_fixd_lft_plot}, \ref{fig:vggface2}, \ref{fig:multi_plot}, \ref{fig:imagenet_plot}): we found that BiC obtains state-of-the-art on several experiments (notably on ImageNet).
  - **Anchor (Experimental results, On large-scale scenarios, `text`, `parsed/paper.md`):**
    > Fig. \ref{fig:imagenet_plot} shows that BiC and iCaRL achieve the best performance with 32.4% and 30.2% average accuracy after 25 tasks, respectively.
  - **Anchor (Appendix, More on large-scale scenarios, `text`, `parsed/paper.md`):**
    > Some works \cite{hou2019learning, wu2019large} prefer to report in shorter sequences such as ImageNet (10/100) or ImageNet (11/500-50), thus we include the results on these scenarios in Tables \ref{tab:more-imagenet} and \ref{tab:more-imagenet-large} respectively.
  - **Anchor (Appendix ImageNet (10/100) table (Table tab:more-imagenet), BiC row, `table`, `raw/latex/resources.tex`):**
    > BiC   & 78.9 & 35.2 & 32.3 & 29.3 & 26.8 & 24.3 & 21.8 & 20.2 & 19.3 & 17.3 \\
  - **Anchor (Appendix ImageNet (10/100) table (Table tab:more-imagenet), IL2M row, `table`, `raw/latex/resources.tex`):**
    > IL2M  & 78.1 & 30.3 & 25.3 & 23.5 & 22.9 & 21.0 & 20.6 & 20.1 & 20.0 & 20.0 \\
  - **Anchor (Appendix ImageNet (10/100) table (Table tab:more-imagenet), EEIL row, `table`, `raw/latex/resources.tex`):**
    > EEIL  & 78.1 & 27.2 & 25.9 & 23.0 & 21.0 & 20.1 & 18.8 & 18.3 & 18.6 & 18.4 \\
  - **Anchor (Appendix ImageNet (10/100) table (Table tab:more-imagenet), LUCIR row, `table`, `raw/latex/resources.tex`):**
    > LUCIR & 79.4 & 34.4 & 30.0 & 25.7 & 23.0 & 21.7 & 20.5 & 19.3 & 19.0 & 18.0 \\
  - **Anchor (Appendix ImageNet (11/500-50) table (Table tab:more-imagenet-large), GD row, `table`, `raw/latex/resources.tex`):**
    > GD    & 71.6 & 55.0 & 49.3 & 46.7 & 45.1 & 43.2 & 39.7 & 39.0 & 39.4 & 38.8 & 35.9 \\
  - **Anchor (Appendix ImageNet (11/500-50) table (Table tab:more-imagenet-large), BiC row, `table`, `raw/latex/resources.tex`):**
    > BiC   & 71.6 & 66.9 & 62.9 & 59.5 & 55.9 & 51.8 & 48.7 & 45.7 & 42.7 & 39.3 & 35.5 \\
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified against the appendix tables. The Conclusions state BiC 'obtains state-of-the-art on several experiments (notably on ImageNet)', supported in the main text only by ImageNet (25/40) where BiC ends at 32.4%. In the paper's two other ImageNet protocols BiC is not the final-task leader: ImageNet (10/100) ends IL2M 20.0 > GD 18.4 = EEIL 18.4 > LUCIR 18.0 > BiC 17.3 (BiC 5th of 7 after leading through T8), and ImageNet (11/500-50) ends GD 35.9 > BiC 35.5 (BiC 2nd after leading through T10). The appendix text merely says the tables are included because some works prefer shorter sequences; nowhere does the paper restrict 'notably on ImageNet' to the (25/40) setting or discuss these final-task reversals. The appendix tables give point values only (no spread/run count), so this is a reported-ranking reversal rather than a significance claim, exactly as the ticket states, but the unqualified dataset-level superlative still overgeneralizes.
  - **Anchor (Conclusions, bias-correction bullet, `text`, `parsed/paper.md`):**
    > \item Methods that explicitly address the task-recency bias obtain better performance for \mbox{class-IL} (see Figs. \ref{fig:cifar100_fixd_plot_cifar100_fixd_lft_plot}, \ref{fig:vggface2}, \ref{fig:multi_plot}, \ref{fig:imagenet_plot}): we found that BiC obtains state-of-the-art on several experiments (notably on ImageNet).
  - **Anchor (Experimental results, On large-scale scenarios, `text`, `parsed/paper.md`):**
    > Fig. \ref{fig:imagenet_plot} shows that BiC and iCaRL achieve the best performance with 32.4% and 30.2% average accuracy after 25 tasks, respectively.
  - **Anchor (Appendix, More on large-scale scenarios, `appendix`, `parsed/paper.md`):**
    > In class-IL it has become more common to report results in large-scale datasets such as ImageNet-1000. Some works \cite{hou2019learning, wu2019large} prefer to report in shorter sequences such as ImageNet (10/100) or ImageNet (11/500-50), thus we include the results on these scenarios in Tables \ref{tab:more-imagenet} and \ref{tab:more-imagenet-large} respectively.
  - **Anchor (Appendix ImageNet (10/100) table (Table tab:more-imagenet), BiC row, `table`, `raw/latex/resources.tex`):**
    > BiC   & 78.9 & 35.2 & 32.3 & 29.3 & 26.8 & 24.3 & 21.8 & 20.2 & 19.3 & 17.3 \\
  - **Anchor (Appendix ImageNet (10/100) table (Table tab:more-imagenet), IL2M row, `table`, `raw/latex/resources.tex`):**
    > IL2M  & 78.1 & 30.3 & 25.3 & 23.5 & 22.9 & 21.0 & 20.6 & 20.1 & 20.0 & 20.0 \\
  - **Anchor (Appendix ImageNet (10/100) table (Table tab:more-imagenet), EEIL row, `table`, `raw/latex/resources.tex`):**
    > EEIL  & 78.1 & 27.2 & 25.9 & 23.0 & 21.0 & 20.1 & 18.8 & 18.3 & 18.6 & 18.4 \\
  - **Anchor (Appendix ImageNet (10/100) table (Table tab:more-imagenet), LUCIR row, `table`, `raw/latex/resources.tex`):**
    > LUCIR & 79.4 & 34.4 & 30.0 & 25.7 & 23.0 & 21.7 & 20.5 & 19.3 & 19.0 & 18.0 \\
  - **Anchor (Appendix ImageNet (10/100) table (Table tab:more-imagenet), GD row, `table`, `raw/latex/resources.tex`):**
    > GD    & 78.1 & 28.2 & 24.7 & 21.8 & 21.6 & 20.0 & 19.2 & 18.6 & 18.4 & 18.4\\
  - **Anchor (Appendix ImageNet (11/500-50) table (Table tab:more-imagenet-large), GD row, `table`, `raw/latex/resources.tex`):**
    > GD    & 71.6 & 55.0 & 49.3 & 46.7 & 45.1 & 43.2 & 39.7 & 39.0 & 39.4 & 38.8 & 35.9 \\
  - **Anchor (Appendix ImageNet (11/500-50) table (Table tab:more-imagenet-large), BiC row, `table`, `raw/latex/resources.tex`):**
    > BiC   & 71.6 & 66.9 & 62.9 & 59.5 & 55.9 & 51.8 & 48.7 & 45.7 & 42.7 & 39.3 & 35.5 \\

### [MEDIUM] External-data gain called 'rather small' despite a large DMC gain (`tkt_8bca22099357`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper says the gain from distilling with an external dataset is rather small, and repeats that conclusion after comparing the starred (external-data) and unstarred versions. That is correct for GD, where adding external data to stored examples changes accuracy by only 0.2 to 1.1 points. It is not correct for DMC, where external data replaces stored examples: DMC improves from 20.6% to 25.9% with a fixed memory (5.3 points, about 26% relative) and from 15.4% to 25.9% with growing memory (10.5 points, about 68% relative). Those DMC differences are many times the reported run-to-run spread. Lumping an addition (GD: external data on top of exemplars) together with a substitution (DMC: external data instead of exemplars) under one 'rather small' verdict misstates how much external data matters for DMC.

**Evidence Anchors:**
- **Location:** Experimental results, On external data (`text`, file `parsed/paper.md`)
> DMC uses external data instead of exemplars and GD uses both external data and exemplars. We found that the gain obtained by distillation from an external dataset to be rather small.
- **Location:** Appendix, More on external data (DMC results) (`appendix`, file `parsed/paper.md`)
> $DMC^*$ obtains an average accuracy of 25.9% on CIFAR-100 (10/10). However, if the auxiliary data is not used, and it uses exemplars instead, performance drops to 20.6%.
- **Location:** Appendix, More on external data (closing sentence) (`appendix`, file `parsed/paper.md`)
> In conclusion, we found that the gain obtained by distillation from an additional dataset is rather small.
- **Location:** More-on-CIFAR table, DMC with external data row (`table`, file `raw/latex/resources.tex`)
> DMC* & $25.9 \pm 1.3$ & $25.9 \pm 1.3$ & - & - \\
- **Location:** More-on-CIFAR table, DMC with exemplars row (`table`, file `raw/latex/resources.tex`)
> DMC & $20.6 \pm 2.8$ & $15.4 \pm 1.5$ & - & - \\
- **Location:** More-on-CIFAR table, GD with external data row (`table`, file `raw/latex/resources.tex`)
> GD* & $44.6 \pm 1.0$ & $41.3 \pm 0.7$ & $44.7 \pm 0.6$ & $43.5 \pm 1.4$ \\
- **Location:** More-on-CIFAR table, GD without external data row (`table`, file `raw/latex/resources.tex`)
> GD & $43.7 \pm 1.6$ & $40.5 \pm 2.0$ & $44.5 \pm 1.4$ & $42.4 \pm 1.5$ \\

**Math / Logic Trace:**

GD (external data added to exemplars): 44.6-43.7=+0.9, 41.3-40.5=+0.8, 44.7-44.5=+0.2, 43.5-42.4=+1.1 points across the four CIFAR-100 columns — genuinely small. DMC (external data substituted for exemplars, per the paper's own description): fixed 25.9-20.6=+5.3 points (+25.7% relative) and growing 25.9-15.4=+10.5 points (+68.2% relative). Using the reported means, standard deviations and n=10 runs per cell, Welch t-tests (treating runs as independent, since per-run paired values are not reported) give t=5.43, p<0.001 for the fixed-memory DMC difference and t=16.7 for the growing-memory difference, versus |t|<=1.70 for every GD difference. A single 'gain ... is rather small' conclusion therefore holds for GD-as-addition but is contradicted by the paper's own DMC-as-substitution numbers; the appendix text itself only quotes the smaller fixed-memory DMC drop (to 20.6%) and never mentions the growing-memory value (15.4%).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper says the gain from distilling with an external dataset is rather small, and repeats that conclusion after comparing the starred (external-data) and unstarred versions. That is correct for GD, where adding external data to stored examples changes accuracy by only 0.2 to 1.1 points. It is not correct for DMC, where external data replaces stored examples: DMC improves from 20.6% to 25.9% with a fixed memory (5.3 points, about 26% relative) and from 15.4% to 25.9% with growing memory (10.5 points, about 68% relative). Those DMC differences are many times the reported run-to-run spread. Lumping an addition (GD: external data on top of exemplars) together with a substitution (DMC: external data instead of exemplars) under one 'rather small' verdict misstates how much external data matters for DMC.
  - **Anchor (Experimental results, On external data, `text`, `parsed/paper.md`):**
    > DMC uses external data instead of exemplars and GD uses both external data and exemplars. We found that the gain obtained by distillation from an external dataset to be rather small.
  - **Anchor (Appendix, More on external data (DMC results), `appendix`, `parsed/paper.md`):**
    > $DMC^*$ obtains an average accuracy of 25.9% on CIFAR-100 (10/10). However, if the auxiliary data is not used, and it uses exemplars instead, performance drops to 20.6%.
  - **Anchor (Appendix, More on external data (closing sentence), `appendix`, `parsed/paper.md`):**
    > In conclusion, we found that the gain obtained by distillation from an additional dataset is rather small.
  - **Anchor (More-on-CIFAR table, DMC with external data row, `table`, `raw/latex/resources.tex`):**
    > DMC* & $25.9 \pm 1.3$ & $25.9 \pm 1.3$ & - & - \\
  - **Anchor (More-on-CIFAR table, DMC with exemplars row, `table`, `raw/latex/resources.tex`):**
    > DMC & $20.6 \pm 2.8$ & $15.4 \pm 1.5$ & - & - \\
  - **Anchor (More-on-CIFAR table, GD with external data row, `table`, `raw/latex/resources.tex`):**
    > GD* & $44.6 \pm 1.0$ & $41.3 \pm 0.7$ & $44.7 \pm 0.6$ & $43.5 \pm 1.4$ \\
  - **Anchor (More-on-CIFAR table, GD without external data row, `table`, `raw/latex/resources.tex`):**
    > GD & $43.7 \pm 1.6$ & $40.5 \pm 2.0$ & $44.5 \pm 1.4$ & $42.4 \pm 1.5$ \\
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Recomputed the starred versus unstarred differences from the More-on-CIFAR table (mean +/- SD, n=10 runs). For GD, where external data is added on top of exemplars, GD* minus GD is only +0.9, +0.8, +0.2 and +1.1 points across the four CIFAR-100 columns (Welch |t| <= 1.70, none significant), so 'rather small' is correct for GD-as-addition. For DMC, where the paper itself says external data is used instead of exemplars, DMC* minus DMC is +5.3 points fixed memory (25.9 +/- 1.3 versus 20.6 +/- 2.8; Welch t=5.43, p about 1.2e-4) and +10.5 points growing memory (25.9 +/- 1.3 versus 15.4 +/- 1.5; t=16.7). The authors do disclose the fixed-memory DMC drop in the appendix text, so the flaw is not concealment; it is the blanket main-text and closing-appendix conclusion that the gain from an external/additional dataset is 'rather small', which lumps the DMC substitution together with the GD addition and never mentions the growing-memory DMC value of 15.4%. No appendix or footnote defence limits the blanket wording to GD. The narrow minor ticket stands.
  - **Anchor (Experimental results, On external data, `text`, `parsed/paper.md`):**
    > DMC uses external data instead of exemplars and GD uses both external data and exemplars. We found that the gain obtained by distillation from an external dataset to be rather small.
  - **Anchor (Appendix, More on external data (DMC results), `appendix`, `parsed/paper.md`):**
    > $DMC^*$ obtains an average accuracy of 25.9% on CIFAR-100 (10/10). However, if the auxiliary data is not used, and it uses exemplars instead, performance drops to 20.6%.
  - **Anchor (Appendix, More on external data (closing sentence), `appendix`, `parsed/paper.md`):**
    > In conclusion, we found that the gain obtained by distillation from an additional dataset is rather small.
  - **Anchor (More-on-CIFAR table, DMC with external data row, `table`, `raw/latex/resources.tex`):**
    > DMC* & $25.9 \pm 1.3$ & $25.9 \pm 1.3$ & - & - \\
  - **Anchor (More-on-CIFAR table, DMC with exemplars row, `table`, `raw/latex/resources.tex`):**
    > DMC & $20.6 \pm 2.8$ & $15.4 \pm 1.5$ & - & - \\
  - **Anchor (More-on-CIFAR table, GD with external data row, `table`, `raw/latex/resources.tex`):**
    > GD* & $44.6 \pm 1.0$ & $41.3 \pm 0.7$ & $44.7 \pm 0.6$ & $43.5 \pm 1.4$ \\
  - **Anchor (More-on-CIFAR table, GD without external data row, `table`, `raw/latex/resources.tex`):**
    > GD & $43.7 \pm 1.6$ & $40.5 \pm 2.0$ & $44.5 \pm 1.4$ & $42.4 \pm 1.5$ \\
  - **Anchor (Metrics section, run count for CIFAR-100 results, `text`, `parsed/paper.md`):**
    > All reported CIFAR-100 results are averages over 10 runs

### [LOW] 'Only exception' to FT-E superiority omits an LwF-E win in the growing-memory setting (`tkt_39e028a57176`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Discussing the regularization-methods table, the paper says plain finetuning with stored examples (FT-E) obtains the best results and that the only exception is LwM-E beating FT-E in some short sequences. The table itself contains another short-sequence exception of the same size: with growing memory after task 2, LwF-E scores 51.0% against FT-E at 49.9% (a 1.1-point win), comparable to the acknowledged LwM-E fixed-memory win after task 5 (52.7% versus 51.7%, a 1.0-point win). The main final-task conclusion is unaffected: after task 10 FT-E beats LwF-E in both memory settings (37.9% versus 30.8% fixed; 34.6% versus 27.2% growing). The flaw is the unqualified 'only exception' wording across task horizons.

**Evidence Anchors:**
- **Location:** Experimental results, On regularization methods (`text`, file `parsed/paper.md`)
> The baseline method FT-E obtains the best results, even better than LwF-E
- **Location:** Experimental results, On regularization methods (exception sentence) (`text`, file `parsed/paper.md`)
> The only exception is LwM-E (originally not proposed with exemplars) that outperforms FT-E in some short sequence cases.
- **Location:** Regularization-methods table, exemplar-method header (`table`, file `raw/latex/resources.tex`)
> & avg. acc. after & FT-E & LwF-E & EWC-E & PathInt-E & MAS-E & RWalk & LwM-E \\
- **Location:** Regularization-methods table, growing memory after task 2 (`table`, file `raw/latex/resources.tex`)
> & task 2  & 49.9 & 51.0 & 47.9 & 45.1 & 45.3 & 44.1 & \textbf{53.7} \\
- **Location:** Regularization-methods table, fixed memory after task 5 (`table`, file `raw/latex/resources.tex`)
> & task 5  & 51.7 & 46.2 & 42.7 & 34.5 & 29.3 & 36.5 & \textbf{52.7} \\
- **Location:** Regularization-methods table, fixed memory after task 10 (`table`, file `raw/latex/resources.tex`)
> & task 10 & \textbf{37.9} & 30.8 & 28.1 & 18.5 & 18.9 & 22.7 & 37.4 \\
- **Location:** Regularization-methods table, growing memory after task 10 (`table`, file `raw/latex/resources.tex`)
> & task 10 & \textbf{34.6} & 27.2 & 25.4 & 17.3 & 15.9 & 20.3 & 32.3 \\

**Math / Logic Trace:**

Column order in the exemplar block is FT-E, LwF-E, EWC-E, PathInt-E, MAS-E, RWalk, LwM-E. Growing memory after task 2 reads FT-E=49.9, LwF-E=51.0, LwM-E=53.7, so LwF-E minus FT-E = +1.1 points — a short-sequence case where adding LwF to exemplars beats plain finetuning with exemplars, contradicting 'only exception is LwM-E'. Scale comparison: the acknowledged exception (fixed memory after task 5) is LwM-E 52.7 minus FT-E 51.7 = +1.0 points, the same magnitude, so the omitted case cannot be dismissed as smaller than the acknowledged one. Final-task check: fixed 37.9-30.8=+7.1 and growing 34.6-27.2=+7.4 in favour of FT-E, so this is a horizon-wording flaw only; the after-task-10 claim (C2) stands.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Discussing the regularization-methods table, the paper says plain finetuning with stored examples (FT-E) obtains the best results and that the only exception is LwM-E beating FT-E in some short sequences. The table itself contains another short-sequence exception of the same size: with growing memory after task 2, LwF-E scores 51.0% against FT-E at 49.9% (a 1.1-point win), comparable to the acknowledged LwM-E fixed-memory win after task 5 (52.7% versus 51.7%, a 1.0-point win). The main final-task conclusion is unaffected: after task 10 FT-E beats LwF-E in both memory settings (37.9% versus 30.8% fixed; 34.6% versus 27.2% growing). The flaw is the unqualified 'only exception' wording across task horizons.
  - **Anchor (Experimental results, On regularization methods, `text`, `parsed/paper.md`):**
    > The baseline method FT-E obtains the best results, even better than LwF-E
  - **Anchor (Experimental results, On regularization methods (exception sentence), `text`, `parsed/paper.md`):**
    > The only exception is LwM-E (originally not proposed with exemplars) that outperforms FT-E in some short sequence cases.
  - **Anchor (Regularization-methods table, exemplar-method header, `table`, `raw/latex/resources.tex`):**
    > & avg. acc. after & FT-E & LwF-E & EWC-E & PathInt-E & MAS-E & RWalk & LwM-E \\
  - **Anchor (Regularization-methods table, growing memory after task 2, `table`, `raw/latex/resources.tex`):**
    > & task 2  & 49.9 & 51.0 & 47.9 & 45.1 & 45.3 & 44.1 & \textbf{53.7} \\
  - **Anchor (Regularization-methods table, fixed memory after task 5, `table`, `raw/latex/resources.tex`):**
    > & task 5  & 51.7 & 46.2 & 42.7 & 34.5 & 29.3 & 36.5 & \textbf{52.7} \\
  - **Anchor (Regularization-methods table, fixed memory after task 10, `table`, `raw/latex/resources.tex`):**
    > & task 10 & \textbf{37.9} & 30.8 & 28.1 & 18.5 & 18.9 & 22.7 & 37.4 \\
  - **Anchor (Regularization-methods table, growing memory after task 10, `table`, `raw/latex/resources.tex`):**
    > & task 10 & \textbf{34.6} & 27.2 & 25.4 & 17.3 & 15.9 & 20.3 & 32.3 \\
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Checked the exemplar-block column order (FT-E, LwF-E, EWC-E, PathInt-E, MAS-E, RWalk, LwM-E) and the full regularisation-methods table, whose stated purpose is to show accuracy after tasks 2, 5 and the final task to illustrate different sequence lengths. With growing memory after task 2, FT-E is 49.9, LwF-E is 51.0 and LwM-E is 53.7, so LwF-E minus FT-E recomputes to +1.1 points: adding LwF to exemplars beats plain finetuning with exemplars at that horizon, contradicting the unqualified 'only exception is LwM-E'. The magnitude matches the acknowledged exception (fixed memory after task 5, LwM-E 52.7 minus FT-E 51.7 = +1.0), and LwM-E being the bold row-best does not cure the sentence, which is about outperforming FT-E. At the final task FT-E still leads LwF-E by +7.1 points (fixed) and +7.4 points (growing), so the main after-task-10 conclusion is unaffected. This is a genuine minor horizon-wording flaw.
  - **Anchor (Experimental results, On regularization methods, `text`, `parsed/paper.md`):**
    > The baseline method FT-E obtains the best results, even better than LwF-E
  - **Anchor (Experimental results, On regularization methods (exception sentence), `text`, `parsed/paper.md`):**
    > The only exception is LwM-E (originally not proposed with exemplars) that outperforms FT-E in some short sequence cases.
  - **Anchor (Regularization-methods table, exemplar-method header, `table`, `raw/latex/resources.tex`):**
    > & avg. acc. after & FT-E & LwF-E & EWC-E & PathInt-E & MAS-E & RWalk & LwM-E \\
  - **Anchor (Regularization-methods table, growing memory after task 2, `table`, `raw/latex/resources.tex`):**
    > & task 2  & 49.9 & 51.0 & 47.9 & 45.1 & 45.3 & 44.1 & \textbf{53.7} \\
  - **Anchor (Regularization-methods table, fixed memory after task 5, `table`, `raw/latex/resources.tex`):**
    > & task 5  & 51.7 & 46.2 & 42.7 & 34.5 & 29.3 & 36.5 & \textbf{52.7} \\
  - **Anchor (Regularization-methods table, fixed memory after task 10, `table`, `raw/latex/resources.tex`):**
    > & task 10 & \textbf{37.9} & 30.8 & 28.1 & 18.5 & 18.9 & 22.7 & 37.4 \\
  - **Anchor (Regularization-methods table, growing memory after task 10, `table`, `raw/latex/resources.tex`):**
    > & task 10 & \textbf{34.6} & 27.2 & 25.4 & 17.3 & 15.9 & 20.3 & 32.3 \\
  - **Anchor (Experimental results, On regularization methods (horizon description), `text`, `parsed/paper.md`):**
    > each method and setting shows average accuracy at the second, fifth and final tasks to illustrate different sequence lengths

### [LOW] Unqualified 'LwF obtains the best results' fails at the shortest horizon shown (`tkt_74c20e4a3fa2`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The conclusions state that among methods that store no examples, LwF obtains the best results. In the regularization-methods table that is true after tasks 5 and 10, but not after task 2, where LwM leads in both settings: 57.8% versus 55.4% in class-incremental learning and 74.2% versus 72.0% when the task identity is known. The broader conclusion that data-based regularization (LwF and LwM) beats weight-based regularization (EWC, PathInt, MAS, RWalk) holds at every horizon shown, by at least 7.9 points at the final task. The flaw is only the missing horizon qualifier on 'best': for a two-task sequence the table's own winner is LwM, not LwF.

**Evidence Anchors:**
- **Location:** Conclusions, first bullet (exemplar-free methods) (`text`, file `parsed/paper.md`)
> When comparing exemplar-free methods, LwF obtains the best results (see Table \ref{tab:regul-methods}).
- **Location:** Experimental results, On regularization methods (horizon description) (`text`, file `parsed/paper.md`)
> each method and setting shows average accuracy at the second, fifth and final tasks to illustrate different sequence lengths
- **Location:** Regularization-methods table, exemplar-free header (`table`, file `raw/latex/resources.tex`)
> & avg. acc. after & FT+ & LwF & EWC & PathInt & MAS & RWalk & LwM \\
- **Location:** Regularization-methods table, task-identity-known after task 2 (`table`, file `raw/latex/resources.tex`)
> & task 2  & 59.8 & 72.0 & 61.5 & 63.8 & 63.4 & 63.4 & \textbf{74.2} \\
- **Location:** Regularization-methods table, exemplar-free class-incremental after task 2 (`table`, file `raw/latex/resources.tex`)
> & task 2  & 38.2 & 55.4 & 39.8 & 41.2 & 39.9 & 40.3 & \textbf{57.8} \\
- **Location:** Regularization-methods table, exemplar-free class-incremental after task 5 (`table`, file `raw/latex/resources.tex`)
> & task 5  & 18.6 & \textbf{41.6} & 21.9 & 23.5 & 22.1 & 22.9 & 37.4 \\
- **Location:** Regularization-methods table, exemplar-free class-incremental after task 10 (`table`, file `raw/latex/resources.tex`)
> & task 10 & 10.1 & \textbf{30.2} & 13.1 & 13.6 & 13.9 & 14.0 & 21.9 \\

**Math / Logic Trace:**

Exemplar-free class-incremental standings from the table: after task 2, LwM=57.8 > LwF=55.4 (margin +2.4 for LwM, and LwM carries the bold 'best' marker); after task 5, LwF=41.6 > LwM=37.4 (+4.2); after task 10, LwF=30.2 > LwM=21.9 (+8.3). The task-identity-known block shows the same task-2 reversal (LwM 74.2 > LwF 72.0). Data-versus-weight check at each horizon: lowest of (LwF, LwM) minus highest weight-regularization value = 55.4-41.2=+14.2 (task 2), 37.4-23.5=+13.9 (task 5), 21.9-14.0=+7.9 (task 10), so the data-over-weight conclusion (C1) is intact at all horizons — only the unqualified 'LwF best' ranking needs the 'after longer sequences' qualifier the table itself supports.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The conclusions state that among methods that store no examples, LwF obtains the best results. In the regularization-methods table that is true after tasks 5 and 10, but not after task 2, where LwM leads in both settings: 57.8% versus 55.4% in class-incremental learning and 74.2% versus 72.0% when the task identity is known. The broader conclusion that data-based regularization (LwF and LwM) beats weight-based regularization (EWC, PathInt, MAS, RWalk) holds at every horizon shown, by at least 7.9 points at the final task. The flaw is only the missing horizon qualifier on 'best': for a two-task sequence the table's own winner is LwM, not LwF.
  - **Anchor (Conclusions, first bullet (exemplar-free methods), `text`, `parsed/paper.md`):**
    > When comparing exemplar-free methods, LwF obtains the best results (see Table \ref{tab:regul-methods}).
  - **Anchor (Experimental results, On regularization methods (horizon description), `text`, `parsed/paper.md`):**
    > each method and setting shows average accuracy at the second, fifth and final tasks to illustrate different sequence lengths
  - **Anchor (Regularization-methods table, exemplar-free header, `table`, `raw/latex/resources.tex`):**
    > & avg. acc. after & FT+ & LwF & EWC & PathInt & MAS & RWalk & LwM \\
  - **Anchor (Regularization-methods table, task-identity-known after task 2, `table`, `raw/latex/resources.tex`):**
    > & task 2  & 59.8 & 72.0 & 61.5 & 63.8 & 63.4 & 63.4 & \textbf{74.2} \\
  - **Anchor (Regularization-methods table, exemplar-free class-incremental after task 2, `table`, `raw/latex/resources.tex`):**
    > & task 2  & 38.2 & 55.4 & 39.8 & 41.2 & 39.9 & 40.3 & \textbf{57.8} \\
  - **Anchor (Regularization-methods table, exemplar-free class-incremental after task 5, `table`, `raw/latex/resources.tex`):**
    > & task 5  & 18.6 & \textbf{41.6} & 21.9 & 23.5 & 22.1 & 22.9 & 37.4 \\
  - **Anchor (Regularization-methods table, exemplar-free class-incremental after task 10, `table`, `raw/latex/resources.tex`):**
    > & task 10 & 10.1 & \textbf{30.2} & 13.1 & 13.6 & 13.9 & 14.0 & 21.9 \\
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Checked the exemplar-free blocks of the regularisation-methods table and the authors' stated horizon purpose (tasks 2, 5 and final illustrate different sequence lengths). In class-incremental learning without exemplars, after task 2 LwM (57.8, bold best) beats LwF (55.4) by +2.4 points, and in the task-identity-known block LwM 74.2 also beats LwF 72.0 at task 2; only after task 5 (LwF 41.6 versus LwM 37.4) and task 10 (30.2 versus 21.9) does LwF lead. No footnote, appendix or conclusion qualifier limits 'LwF obtains the best results' to longer/final sequences. The broader data-versus-weight conclusion does survive at every horizon shown (lowest of LwF/LwM minus highest of EWC/PathInt/MAS/RWalk recomputes to +14.2, +13.9 and +7.9 points at tasks 2, 5 and 10), so this remains the narrow minor flaw the ticket describes: the missing horizon qualifier on 'best'.
  - **Anchor (Conclusions, first bullet (exemplar-free methods), `text`, `parsed/paper.md`):**
    > When comparing exemplar-free methods, LwF obtains the best results (see Table \ref{tab:regul-methods}).
  - **Anchor (Experimental results, On regularization methods (horizon description), `text`, `parsed/paper.md`):**
    > each method and setting shows average accuracy at the second, fifth and final tasks to illustrate different sequence lengths
  - **Anchor (Regularization-methods table, exemplar-free header, `table`, `raw/latex/resources.tex`):**
    > & avg. acc. after & FT+ & LwF & EWC & PathInt & MAS & RWalk & LwM \\
  - **Anchor (Regularization-methods table, task-identity-known after task 2, `table`, `raw/latex/resources.tex`):**
    > & task 2  & 59.8 & 72.0 & 61.5 & 63.8 & 63.4 & 63.4 & \textbf{74.2} \\
  - **Anchor (Regularization-methods table, exemplar-free class-incremental after task 2, `table`, `raw/latex/resources.tex`):**
    > & task 2  & 38.2 & 55.4 & 39.8 & 41.2 & 39.9 & 40.3 & \textbf{57.8} \\
  - **Anchor (Regularization-methods table, exemplar-free class-incremental after task 5, `table`, `raw/latex/resources.tex`):**
    > & task 5  & 18.6 & \textbf{41.6} & 21.9 & 23.5 & 22.1 & 22.9 & 37.4 \\
  - **Anchor (Regularization-methods table, exemplar-free class-incremental after task 10, `table`, `raw/latex/resources.tex`):**
    > & task 10 & 10.1 & \textbf{30.2} & 13.1 & 13.6 & 13.9 & 14.0 & 21.9 \\


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 2)

Preserved for precision auditing, false-positive analysis, and prompt tuning.

<details>
<summary>Expand 2 withdrawn ticket(s)</summary>

### [HIGH] Universal claim that bias-correction methods outperform the baseline is contradicted in the main CIFAR-100 (10/10) setting (`tkt_4c4ef281ca98`)

- **Verdict:** `WITHDRAWN`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Conclusions state without qualification that methods explicitly addressing newest-task bias obtain better performance, and the starting-scenario discussion says this family has overall better performance. In the More-on-CIFAR-100 table for CIFAR-100 (10/10) with fixed memory (mean over 10 runs), iCaRL scores 33.5 +/- 1.7 and LUCIR 36.1 +/- 3.5, both below plain fine-tuning with stored examples (FT-E) at 37.9 +/- 2.1. With growing memory, iCaRL exactly ties FT-E (34.6 versus 34.6) and LUCIR is again below it (31.8 versus 34.6). Three other bias methods (BiC, EEIL and IL2M) do beat FT-E in the fixed-memory setting, so the evidence supports a method-by-method statement, not a blanket advantage for the whole family.

**Evidence Anchors:**
- **Location:** Conclusions, bias-correction bullet (`text`, file `parsed/paper.md`)
> \item Methods that explicitly address the task-recency bias obtain better performance for \mbox{class-IL} (see Figs. \ref{fig:cifar100_fixd_plot_cifar100_fixd_lft_plot}, \ref{fig:vggface2}, \ref{fig:multi_plot}, \ref{fig:imagenet_plot}): we found that BiC obtains state-of-the-art on several experiments (notably on ImageNet).
- **Location:** Experimental results, On different starting scenarios (`text`, file `parsed/paper.md`)
> It is quite clear that the approaches that tackle task-recency bias have an overall better performance than the others.
- **Location:** More-on-CIFAR-100 table (Table tab:more-cifar), FT-E row (`table`, file `raw/latex/resources.tex`)
> FT-E & $37.9 \pm 2.1$ & $34.6 \pm 2.3$ & $39.0 \pm 1.7$ & $37.5 \pm 3.2$ \\
- **Location:** More-on-CIFAR-100 table (Table tab:more-cifar), iCaRL row (`table`, file `raw/latex/resources.tex`)
> iCaRL & $33.5 \pm 1.7$ & $34.6 \pm 1.3$ & $43.4 \pm 4.7$ & $42.4 \pm 5.1$ \\
- **Location:** More-on-CIFAR-100 table (Table tab:more-cifar), LUCIR row (`table`, file `raw/latex/resources.tex`)
> LUCIR & $36.1 \pm 3.5$ & $31.8 \pm 3.5$ & $43.4 \pm 3.0$ & $41.7 \pm 2.9$ \\

**Math / Logic Trace:**

From Table tab:more-cifar, CIFAR-100 (10/10), n=10 runs. Fixed memory, method minus FT-E (37.9 +/- 2.1): iCaRL 33.5-37.9 = -4.4 points (Welch SE 0.85, t = -5.15, p = 0.0001 from the reported means/SDs); LUCIR 36.1-37.9 = -1.8 (SE 1.29, t = -1.39, p = 0.18, a point-estimate deficit); whereas BiC +4.1 (p = 0.001), EEIL +4.0 (p = 0.003) and IL2M +3.9 (p = 0.0003) are above FT-E. Growing memory: iCaRL 34.6-34.6 = 0.0 and LUCIR 31.8-34.6 = -2.8 (SE 1.32, t = -2.11, p = 0.051). Per-seed paired values are not reported, so the Welch tests above are the computable tests from the summaries; the negative/tied point differences alone contradict the unqualified family-level wording, and the Conclusions bullet itself only caveats iCaRL/EEIL failing elsewhere. Hence the claim holds for only 3 of the 5 bias methods in the flagship (10/10) setting.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Conclusions state without qualification that methods explicitly addressing newest-task bias obtain better performance, and the starting-scenario discussion says this family has overall better performance. In the More-on-CIFAR-100 table for CIFAR-100 (10/10) with fixed memory (mean over 10 runs), iCaRL scores 33.5 +/- 1.7 and LUCIR 36.1 +/- 3.5, both below plain fine-tuning with stored examples (FT-E) at 37.9 +/- 2.1. With growing memory, iCaRL exactly ties FT-E (34.6 versus 34.6) and LUCIR is again below it (31.8 versus 34.6). Three other bias methods (BiC, EEIL and IL2M) do beat FT-E in the fixed-memory setting, so the evidence supports a method-by-method statement, not a blanket advantage for the whole family.
  - **Anchor (Conclusions, bias-correction bullet, `text`, `parsed/paper.md`):**
    > \item Methods that explicitly address the task-recency bias obtain better performance for \mbox{class-IL} (see Figs. \ref{fig:cifar100_fixd_plot_cifar100_fixd_lft_plot}, \ref{fig:vggface2}, \ref{fig:multi_plot}, \ref{fig:imagenet_plot}): we found that BiC obtains state-of-the-art on several experiments (notably on ImageNet).
  - **Anchor (Experimental results, On different starting scenarios, `text`, `parsed/paper.md`):**
    > It is quite clear that the approaches that tackle task-recency bias have an overall better performance than the others.
  - **Anchor (More-on-CIFAR-100 table (Table tab:more-cifar), FT-E row, `table`, `raw/latex/resources.tex`):**
    > FT-E & $37.9 \pm 2.1$ & $34.6 \pm 2.3$ & $39.0 \pm 1.7$ & $37.5 \pm 3.2$ \\
  - **Anchor (More-on-CIFAR-100 table (Table tab:more-cifar), iCaRL row, `table`, `raw/latex/resources.tex`):**
    > iCaRL & $33.5 \pm 1.7$ & $34.6 \pm 1.3$ & $43.4 \pm 4.7$ & $42.4 \pm 5.1$ \\
  - **Anchor (More-on-CIFAR-100 table (Table tab:more-cifar), LUCIR row, `table`, `raw/latex/resources.tex`):**
    > LUCIR & $36.1 \pm 3.5$ & $31.8 \pm 3.5$ & $43.4 \pm 3.0$ & $41.7 \pm 2.9$ \\
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** The ticket's table arithmetic is correct (CIFAR-100 10/10 fixed: iCaRL 33.5 and LUCIR 36.1 vs FT-E 37.9; growing: iCaRL ties at 34.6 and LUCIR 31.8 vs 34.6), but it truncates the claim it attacks. The full Conclusions bullet immediately qualifies the generic first sentence: iCaRL and EEIL 'fail to outperform the baseline FT-E on others' and LUCIR 'require[s] a good starting representation' such as a larger first task to be state-of-the-art. That is exactly the table pattern: in the larger-first-task (11/50-5) setting both iCaRL (43.4 fixed / 42.4 growing) and LUCIR (43.4 / 41.7) beat FT-E (39.0 / 37.5). The starting-scenario text likewise says 'overall better performance' and that FT-E is 'similar to the lowest performance of that family', not that every bias-correction method wins in every setting; the five-method family average also exceeds FT-E (fixed 39.1 vs 37.9; growing 36.0 vs 34.6). As extracted in claim C3, the paper's claim is already the qualified, method-by-method statement, so the 'universal claim contradicted' framing is overstated.
  - **Anchor (Conclusions, bias-correction bullet (full bullet including qualifications), `text`, `parsed/paper.md`):**
    > \item Methods that explicitly address the task-recency bias obtain better performance for \mbox{class-IL} (see Figs. \ref{fig:cifar100_fixd_plot_cifar100_fixd_lft_plot}, \ref{fig:vggface2}, \ref{fig:multi_plot}, \ref{fig:imagenet_plot}): we found that BiC obtains state-of-the-art on several experiments (notably on ImageNet). IL2M obtains consistent good performance on most datasets. Also, iCaRL and EEIL obtain good performance on several datasets, but fail to outperform the baseline FT-E on others. Methods like LUCIR require a good starting representation -- for example in the scenario with the larger first task or smaller domain shifts, LUCIR can be state-of-the-art.
  - **Anchor (Experimental results, On different starting scenarios, `text`, `parsed/paper.md`):**
    > It is quite clear that the approaches that tackle task-recency bias have an overall better performance than the others. Furthermore, as already noted \cite{belouadah2019il2m}, FT-E achieves competitive performance similar to the lowest performance of that family.
  - **Anchor (More-on-CIFAR-100 table (Table tab:more-cifar), FT-E row, `table`, `raw/latex/resources.tex`):**
    > FT-E & $37.9 \pm 2.1$ & $34.6 \pm 2.3$ & $39.0 \pm 1.7$ & $37.5 \pm 3.2$ \\
  - **Anchor (More-on-CIFAR-100 table (Table tab:more-cifar), iCaRL row, `table`, `raw/latex/resources.tex`):**
    > iCaRL & $33.5 \pm 1.7$ & $34.6 \pm 1.3$ & $43.4 \pm 4.7$ & $42.4 \pm 5.1$ \\
  - **Anchor (More-on-CIFAR-100 table (Table tab:more-cifar), LUCIR row, `table`, `raw/latex/resources.tex`):**
    > LUCIR & $36.1 \pm 3.5$ & $31.8 \pm 3.5$ & $43.4 \pm 3.0$ & $41.7 \pm 2.9$ \\
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `WITHDRAWN`
  - **Rationale:** Withdrawn because the meta-reviewer supplied the invalidating full Conclusions bullet that my R1 quote had truncated. That full bullet, in the same breath as the generic opening sentence, states that iCaRL and EEIL fail to outperform FT-E on some datasets and that LUCIR needs a good starting representation, for example a larger first task. The starting-scenario passage likewise says overall better performance and that FT-E is similar to the lowest member of the family, not that every listed method wins everywhere. The new calculation below confirms the qualified pattern rather than a universal one: the five-method family mean is above FT-E in all four table columns, and in the larger-first-task (11/50-5) columns both iCaRL and LUCIR are above FT-E, while the conceded (10/10) losses for those two methods are exactly the kind of exception the full bullet describes. My R1 framing of an unqualified universal claim therefore does not stand against the paper's qualified, method-by-method claim.
  - **Anchor (Conclusions, bias-correction bullet (full bullet including qualifications), `text`, `parsed/paper.md`):**
    > \item Methods that explicitly address the task-recency bias obtain better performance for \mbox{class-IL} (see Figs. \ref{fig:cifar100_fixd_plot_cifar100_fixd_lft_plot}, \ref{fig:vggface2}, \ref{fig:multi_plot}, \ref{fig:imagenet_plot}): we found that BiC obtains state-of-the-art on several experiments (notably on ImageNet). IL2M obtains consistent good performance on most datasets. Also, iCaRL and EEIL obtain good performance on several datasets, but fail to outperform the baseline FT-E on others. Methods like LUCIR require a good starting representation -- for example in the scenario with the larger first task or smaller domain shifts, LUCIR can be state-of-the-art.
  - **Anchor (Experimental results, On different starting scenarios, `text`, `parsed/paper.md`):**
    > It is quite clear that the approaches that tackle task-recency bias have an overall better performance than the others. Furthermore, as already noted \cite{belouadah2019il2m}, FT-E achieves competitive performance similar to the lowest performance of that family.
  - **Anchor (More-on-CIFAR-100 table (Table tab:more-cifar), FT-E row, `table`, `raw/latex/resources.tex`):**
    > FT-E & $37.9 \pm 2.1$ & $34.6 \pm 2.3$ & $39.0 \pm 1.7$ & $37.5 \pm 3.2$ \\
  - **Anchor (More-on-CIFAR-100 table (Table tab:more-cifar), iCaRL row, `table`, `raw/latex/resources.tex`):**
    > iCaRL & $33.5 \pm 1.7$ & $34.6 \pm 1.3$ & $43.4 \pm 4.7$ & $42.4 \pm 5.1$ \\
  - **Anchor (More-on-CIFAR-100 table (Table tab:more-cifar), LUCIR row, `table`, `raw/latex/resources.tex`):**
    > LUCIR & $36.1 \pm 3.5$ & $31.8 \pm 3.5$ & $43.4 \pm 3.0$ & $41.7 \pm 2.9$ \\
  - **Verification Command (`analysis`):** `python3 << 'PY'
cols = ["10/10 fixed", "10/10 growing", "11/50-5 fixed", "11/50-5 growing"]
ft = [37.9, 34.6, 39.0, 37.5]
fam = {
    "iCaRL": [33.5, 34.6, 43.4, 42.4],
    "EEIL": [41.9, 38.7, 42.6, 40.8],
    "BiC": [42.0, 36.5, 47.0, 45.1],
    "LUCIR": [36.1, 31.8, 43.4, 41.7],
    "IL2M": [41.8, 38.5, 41.0, 40.0],
}
for j, c in enumerate(cols):
    vals = [fam[k][j] for k in fam]
    mean = sum(vals) / 5
    print(c, "family_mean=", round(mean, 2), "FT-E=", ft[j], "mean_minus_FTE=", round(mean - ft[j], 2))
    print("  iCaRL-FTE=", round(fam["iCaRL"][j] - ft[j], 1), "LUCIR-FTE=", round(fam["LUCIR"][j] - ft[j], 1))
PY` (exit `0` — 10/10 fixed family_mean=39.06 FT-E=37.9 mean_minus_FTE=1.16, iCaRL-FTE=-4.4 LUCIR-FTE=-1.8; 10/10 growing family_mean=36.02 FT-E=34.6 mean_minus_FTE=1.42, iCaRL-FTE=0.0 LUCIR-FTE=-2.8; 11/50-5 fixed family_mean=43.48 FT-E=39.0 mean_minus_FTE=4.48, iCaRL-FTE=4.4 LUCIR-FTE=4.4; 11/50-5 growing family_mean=42.0 FT-E=37.5 mean_minus_FTE=4.5, iCaRL-FTE=4.9 LUCIR-FTE=4.2)

### [MEDIUM] BiC's lead in CIFAR-100 (10/10) fixed memory is a three-way tie within the reported variation (`tkt_7f79e8df28c3`)

- **Verdict:** `WITHDRAWN`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the More-on-CIFAR-100 table for CIFAR-100 (10/10) with fixed memory (mean over 10 runs), BiC ranks first at 42.0 +/- 2.6, but EEIL is 41.9 +/- 3.0 and IL2M is 41.8 +/- 1.8 — gaps of only 0.1 to 0.2 points against standard deviations of 1.8 to 3.0. Tests computed from the reported summaries give p-values around 0.84 to 0.94 for these pairs, and even allowing for the shared-seed pairing with an implausibly high correlation of 0.99 between methods, the differences remain far from significant. This setting therefore supports a joint top group, not a singled-out winner. BiC's clear lead is instead in the larger-first-task (11/50-5) fixed setting (47.0 +/- 1.1, ahead of the next method by 2.5 points or more), so the state-of-the-art wording needs that qualification.

**Evidence Anchors:**
- **Location:** Conclusions, bias-correction bullet (`text`, file `parsed/paper.md`)
> \item Methods that explicitly address the task-recency bias obtain better performance for \mbox{class-IL} (see Figs. \ref{fig:cifar100_fixd_plot_cifar100_fixd_lft_plot}, \ref{fig:vggface2}, \ref{fig:multi_plot}, \ref{fig:imagenet_plot}): we found that BiC obtains state-of-the-art on several experiments (notably on ImageNet).
- **Location:** More-on-CIFAR-100 table (Table tab:more-cifar), BiC row (`table`, file `raw/latex/resources.tex`)
> BiC & $42.0 \pm 2.6$ & $36.5 \pm 3.5$ & $47.0 \pm 1.1$ & $45.1 \pm 1.6$ \\
- **Location:** More-on-CIFAR-100 table (Table tab:more-cifar), EEIL row (`table`, file `raw/latex/resources.tex`)
> EEIL & $41.9 \pm 3.0$ & $38.7 \pm 2.7$ & $42.6 \pm 1.0$ & $40.8 \pm 1.6$ \\
- **Location:** More-on-CIFAR-100 table (Table tab:more-cifar), IL2M row (`table`, file `raw/latex/resources.tex`)
> IL2M & $41.8 \pm 1.8$ & $38.5 \pm 2.2$ & $41.0 \pm 1.6$ & $40.0 \pm 1.5$ \\

**Math / Logic Trace:**

CIFAR-100 (10/10) fixed memory, n=10: BiC 42.0 +/- 2.6, EEIL 41.9 +/- 3.0, IL2M 41.8 +/- 1.8. Pairwise gaps are 0.1 (BiC-EEIL, Welch SE 1.26, t = 0.08, p = 0.94), 0.2 (BiC-IL2M, SE 1.00, t = 0.20, p = 0.84) and 0.1 (EEIL-IL2M, SE 1.11, t = 0.09, p = 0.93). Because the same seeds were used for every method, a paired test would be more powerful, but the bound is decisive: even at a per-seed correlation of r = 0.99, the implied SD of the paired difference is 0.56–1.24 points and the paired t-statistics (9 df) are only 0.25–0.74 (p >= 0.48). No plausible pairing makes a 0.1–0.2 point gap significant given SDs of 1.8–3.0. Contrast (11/50-5) fixed memory, where BiC 47.0 +/- 1.1 leads GD (44.5 +/- 1.4) by 2.5 points (Welch t = 4.44, p = 0.0004) — a genuine lead that should be cited instead of the (10/10) ranking.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the More-on-CIFAR-100 table for CIFAR-100 (10/10) with fixed memory (mean over 10 runs), BiC ranks first at 42.0 +/- 2.6, but EEIL is 41.9 +/- 3.0 and IL2M is 41.8 +/- 1.8 — gaps of only 0.1 to 0.2 points against standard deviations of 1.8 to 3.0. Tests computed from the reported summaries give p-values around 0.84 to 0.94 for these pairs, and even allowing for the shared-seed pairing with an implausibly high correlation of 0.99 between methods, the differences remain far from significant. This setting therefore supports a joint top group, not a singled-out winner. BiC's clear lead is instead in the larger-first-task (11/50-5) fixed setting (47.0 +/- 1.1, ahead of the next method by 2.5 points or more), so the state-of-the-art wording needs that qualification.
  - **Anchor (Conclusions, bias-correction bullet, `text`, `parsed/paper.md`):**
    > \item Methods that explicitly address the task-recency bias obtain better performance for \mbox{class-IL} (see Figs. \ref{fig:cifar100_fixd_plot_cifar100_fixd_lft_plot}, \ref{fig:vggface2}, \ref{fig:multi_plot}, \ref{fig:imagenet_plot}): we found that BiC obtains state-of-the-art on several experiments (notably on ImageNet).
  - **Anchor (More-on-CIFAR-100 table (Table tab:more-cifar), BiC row, `table`, `raw/latex/resources.tex`):**
    > BiC & $42.0 \pm 2.6$ & $36.5 \pm 3.5$ & $47.0 \pm 1.1$ & $45.1 \pm 1.6$ \\
  - **Anchor (More-on-CIFAR-100 table (Table tab:more-cifar), EEIL row, `table`, `raw/latex/resources.tex`):**
    > EEIL & $41.9 \pm 3.0$ & $38.7 \pm 2.7$ & $42.6 \pm 1.0$ & $40.8 \pm 1.6$ \\
  - **Anchor (More-on-CIFAR-100 table (Table tab:more-cifar), IL2M row, `table`, `raw/latex/resources.tex`):**
    > IL2M & $41.8 \pm 1.8$ & $38.5 \pm 2.2$ & $41.0 \pm 1.6$ & $40.0 \pm 1.5$ \\
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** The arithmetic is correct: in CIFAR-100 (10/10) fixed memory BiC 42.0 +/- 2.6, EEIL 41.9 +/- 3.0 and IL2M 41.8 +/- 1.8 differ by only 0.1-0.2 points, far within the reported variation even under an implausibly high shared-seed pairing correlation. But the premise that the paper singles BiC out as the sole winner in this setting misreads the paper: the main text describes this figure as a joint top group ('the methods GD, BiC, EEIL and IL2M achieve the best results'), and the appendix repeats that GD, BiC, EEIL and IL2M achieve the best results with growing memory 'just as it was for a fixed memory'. GD without external data (43.7 +/- 1.6) in fact has a higher point estimate than BiC in this setting, consistent with that group framing rather than a BiC-only lead. The Conclusions' 'state-of-the-art on several experiments' is separately supported where BiC does lead clearly, e.g. CIFAR-100 (11/50-5) fixed memory at 47.0 +/- 1.1 ahead of GD at 44.5 +/- 1.4. The tie therefore confirms the paper's own joint-top-group description for (10/10) fixed memory; it does not refute a sole-winner claim the paper does not make there.
  - **Anchor (Experimental results, On different starting scenarios, `text`, `parsed/paper.md`):**
    > In Fig. \ref{fig:cifar100_fixd_plot_cifar100_fixd_lft_plot} (left), the methods GD, BiC, EEIL and IL2M achieve the best results.
  - **Anchor (Appendix, More on CIFAR-100, `appendix`, `parsed/paper.md`):**
    > In Figure \ref{fig:cifar100_grow_plot_cifar100_grow_lft_plot}, GD, BiC, EEIL and IL2M achieve the best results after learning 10 tasks with a growing memory, just as it was for a fixed memory.
  - **Anchor (More-on-CIFAR-100 table (Table tab:more-cifar), GD row, `table`, `raw/latex/resources.tex`):**
    > GD & $43.7 \pm 1.6$ & $40.5 \pm 2.0$ & $44.5 \pm 1.4$ & $42.4 \pm 1.5$ \\
  - **Anchor (More-on-CIFAR-100 table (Table tab:more-cifar), BiC row, `table`, `raw/latex/resources.tex`):**
    > BiC & $42.0 \pm 2.6$ & $36.5 \pm 3.5$ & $47.0 \pm 1.1$ & $45.1 \pm 1.6$ \\
  - **Anchor (More-on-CIFAR-100 table (Table tab:more-cifar), IL2M row, `table`, `raw/latex/resources.tex`):**
    > IL2M & $41.8 \pm 1.8$ & $38.5 \pm 2.2$ & $41.0 \pm 1.6$ & $40.0 \pm 1.5$ \\
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `WITHDRAWN`
  - **Rationale:** Withdrawn because the meta-reviewer's joint-group quotes invalidate the premise of this ticket. For the CIFAR-100 (10/10) fixed-memory figure the paper itself says GD, BiC, EEIL and IL2M achieve the best results, and the appendix repeats that same four-method group for growing memory just as it was for fixed memory. It does not single BiC out as the sole winner in that setting. The new calculation also shows GD at 43.7 is above BiC at 42.0 in (10/10) fixed memory, consistent with that group wording, while BiC's clear lead at 47.0 in the (11/50-5) fixed setting is an example of the separate several-experiments wording. The conceded 0.1-0.2 point tie among BiC, EEIL and IL2M therefore confirms the paper's own joint description instead of refuting a sole-winner claim the paper does not make there.
  - **Anchor (Experimental results, On different starting scenarios, `text`, `parsed/paper.md`):**
    > In Fig. \ref{fig:cifar100_fixd_plot_cifar100_fixd_lft_plot} (left), the methods GD, BiC, EEIL and IL2M achieve the best results.
  - **Anchor (Appendix, More on CIFAR-100, `appendix`, `parsed/paper.md`):**
    > In Figure \ref{fig:cifar100_grow_plot_cifar100_grow_lft_plot}, GD, BiC, EEIL and IL2M achieve the best results after learning 10 tasks with a growing memory, just as it was for a fixed memory.
  - **Anchor (More-on-CIFAR-100 table (Table tab:more-cifar), GD row, `table`, `raw/latex/resources.tex`):**
    > GD & $43.7 \pm 1.6$ & $40.5 \pm 2.0$ & $44.5 \pm 1.4$ & $42.4 \pm 1.5$ \\
  - **Anchor (More-on-CIFAR-100 table (Table tab:more-cifar), BiC row, `table`, `raw/latex/resources.tex`):**
    > BiC & $42.0 \pm 2.6$ & $36.5 \pm 3.5$ & $47.0 \pm 1.1$ & $45.1 \pm 1.6$ \\
  - **Anchor (More-on-CIFAR-100 table (Table tab:more-cifar), EEIL row, `table`, `raw/latex/resources.tex`):**
    > EEIL & $41.9 \pm 3.0$ & $38.7 \pm 2.7$ & $42.6 \pm 1.0$ & $40.8 \pm 1.6$ \\
  - **Anchor (More-on-CIFAR-100 table (Table tab:more-cifar), IL2M row, `table`, `raw/latex/resources.tex`):**
    > IL2M & $41.8 \pm 1.8$ & $38.5 \pm 2.2$ & $41.0 \pm 1.6$ & $40.0 \pm 1.5$ \\
  - **Verification Command (`analysis`):** `python3 << 'PY'
bic_1010, eeil_1010, il2m_1010, gd_1010 = 42.0, 41.9, 41.8, 43.7
bic_1150, gd_1150, eeil_1150, il2m_1150 = 47.0, 44.5, 42.6, 41.0
print("10/10 fixed GD-BiC=", round(gd_1010 - bic_1010, 1))
print("10/10 fixed BiC-EEIL=", round(bic_1010 - eeil_1010, 1), "BiC-IL2M=", round(bic_1010 - il2m_1010, 1))
print("11/50-5 fixed BiC-GD=", round(bic_1150 - gd_1150, 1), "BiC-EEIL=", round(bic_1150 - eeil_1150, 1), "BiC-IL2M=", round(bic_1150 - il2m_1150, 1))
PY` (exit `0` — 10/10 fixed GD-BiC=1.7, BiC-EEIL=0.1, BiC-IL2M=0.2; 11/50-5 fixed BiC-GD=2.5, BiC-EEIL=4.4, BiC-IL2M=6.0)

</details>
