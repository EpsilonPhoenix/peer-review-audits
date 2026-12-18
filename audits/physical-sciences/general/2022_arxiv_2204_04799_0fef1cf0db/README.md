# Audit Report: DualPrompt: Complementary Prompting for Rehearsal-free Continual Learning

## Executive Summary

- **Paper ID:** `arxiv_2204_04799_0fef1cf0db`
- **Status:** `in_review`
- **Authors:** Zifeng Wang, Zizhao Zhang, Sayna Ebrahimi, Ruoxi Sun, Han Zhang, Chen-Yu Lee, Xiaoqi Ren, Guolong Su, Vincent Perot, Jennifer Dy, Tomas Pfister
- **Year:** 2022
- **Venue:** Lecture notes in computer science
- **Discipline:** Physical Sciences
- **DOI:** `10.1007/978-3-031-19809-0_36`
- **arXiv ID:** `2204.04799`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Controlled experimental benchmarking of machine-learning methods on sequential class-incremental image-classification tasks (Split CIFAR-100, Split ImageNet-R, and 5-datasets in appendix) using an ImageNet pre-trained ViT-B/16 backbone; metrics are average accuracy and forgetting, varying rehearsal buffer size and prompt design. This is not a causal-identification design (no DiD, IV, RDD, or RCT).
- **Generated At:** 2026-12-18 01:57:10 UTC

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
| In Progress | 2 |
| Total Tickets | 6 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Experiments > Comparison with state-of-the-arts, Table 1 (table_1)] (Tables: table_1): DualPrompt (no rehearsal buffer) outperforms all compared non-rehearsal and rehearsal-based methods on Split CIFAR-100 and Split ImageNet-R under class-incremental learning, including rehearsal methods with a 5000-image buffer.
  > Our proposed method, \method, outperforms all methods consistently, including non-rehearsal based methods and rehearsal-based methods with a large buffer size.
- **`C2`** [Experiments > Comparison with state-of-the-arts (Architecture-based methods), Table 2 (table_2)] (Tables: table_2): On Split CIFAR-100, DualPrompt achieves the best accuracy among compared architecture-based methods and is closest to its backbone upper bound (Diff 4.34 points), with minimal additional parameters (0.55%) and no buffer.
  > \method achieves the best accuracy and its difference to upper-bound is only $4.34%$, with minimal additional parameters and no buffer.
- **`C3`** [Experiments > Exploration of where and how to attach prompts (Prompting function), Table 3 (table_3)] (Tables: table_3): Prefix Tuning (Pre-T) as the prompting function outperforms Prompt Tuning (Pro-T) on both Split CIFAR-100 and Split ImageNet-R in average accuracy and forgetting.
  > In Table \ref{table:prompt_vs_prefix}, we observe that Pre-T version leads to a better performance on both datasets.
- **`C4`** [Experiments > Exploration of where and how to attach prompts (Position of prompts); Appendix > Experimental details and Searching for multi-layered prompts, Table 4 (table_4)] (Tables: table_4): Where prompts are attached matters: searched decoupled, non-overlapping multi-layer positions (G-Prompt at MSA layers 1-2, E-Prompt at MSA layers 3-5) give the best validation performance and are used for all benchmarks.
  > We also extend \gprompt into its multi-layered counterparts and conduct searching experiments and find the best choice to be $\igp = 1, \jgp = 2$ (see Appendix \ref{app:multi_layer}).
- **`C5`** [Experiments > Ablation study]: Both complementary prompt types are needed: G-Prompt alone improves over the frozen-backbone baseline, E-Prompt alone consistently outperforms G-Prompt alone, and G-Prompt plus E-Prompt together further enhances performance by decoupling task-invariant and task-specific knowledge; multi-layered versions help consistently.
  > Thus, when adding \gprompt and \eprompt together to the backbone, it further enhances the overall performance by selectively decoupling the task-invariant knowledge into \gprompt and task-specific knowledge into \eprompt.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 4)

### [HIGH] Appendix search table labels E-Prompt results as G-Prompt results (`tkt_3788423e7342`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The appendix search table is headed with the G-Prompt layer labels, but its bold best row is layers 3 to 5 at 67.12 and the all-layers row (1 to 12) is 67.09. The appendix text assigns exactly those outcomes to the E-Prompt search: it says E-Prompt layers 3 to 5 are best and E-Prompt on all layers is comparable, while G-Prompt layers 1 to 2 are best and using all layers is negative for G-Prompt. Read as labelled, the table therefore says the G-Prompt is best at layers 3 to 5, fully overlapping the E-Prompt range, and nearly tied for best when spread over all layers, which is the opposite of the stated decoupled choice. The two prompt types' labels are swapped in that table, so it cannot support the chosen prompt positions as printed.

**Evidence Anchors:**
- **Location:** Appendix > Searching for multi-layered prompts, search table headings (`table`, file `parsed/paper.md`)
> | $i_g$ | $j_g$ | Avg. Acc |
- **Location:** Appendix > Searching for multi-layered prompts, search table best row (`table`, file `parsed/paper.md`)
> | \bf3 | \bf5 | \bf67.12 |
- **Location:** Appendix > Searching for multi-layered prompts, search table all-layers row (`table`, file `parsed/paper.md`)
> | 1 | 12 | 67.09 |
- **Location:** Appendix > Searching for multi-layered prompts, E-Prompt search results (`appendix`, file `parsed/paper.md`)
> We discover that $\iep = 3, \jep = 5$ yields the best performance in terms of average accuracy. Note that when we attach \eprompt to every MSA layer ($\iep = 1, \jep = 12$), it actually leads to comparable accuracy.
- **Location:** Appendix > Searching for multi-layered prompts, G-Prompt search results (`appendix`, file `parsed/paper.md`)
> We discover that $\igp = 1, \jgp = 2$ leads to best average accuracy. Moreover, simply share all MSA layers results in overall negative effect on the accuracy.

**Math / Logic Trace:**

Max over the printed search-table rows (headed i_g, j_g) is (3,5,67.12); second is (1,12,67.09), a 0.03-point gap. The claimed G-Prompt best (1,2) is absent from those rows, while (3,5) and (1,12) are exactly the values the appendix text attributes to the E-Prompt search. Hence, as labelled, the table's best G-Prompt range would be 3-5 and all-layers G-Prompt would be essentially tied for best, contradicting the text claim that G-Prompt best is 1-2 and that sharing all layers is negative for G-Prompt. The verification script recomputes the maximum and runner-up from the hardcoded rows and prints best_minus_second=0.03, claimed_G_best_1_2_in_rows=False, best_equals_3_5=True.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The appendix search table is headed with the G-Prompt layer labels, but its bold best row is layers 3 to 5 at 67.12 and the all-layers row (1 to 12) is 67.09. The appendix text assigns exactly those outcomes to the E-Prompt search: it says E-Prompt layers 3 to 5 are best and E-Prompt on all layers is comparable, while G-Prompt layers 1 to 2 are best and using all layers is negative for G-Prompt. Read as labelled, the table therefore says the G-Prompt is best at layers 3 to 5, fully overlapping the E-Prompt range, and nearly tied for best when spread over all layers, which is the opposite of the stated decoupled choice. The two prompt types' labels are swapped in that table, so it cannot support the chosen prompt positions as printed.
  - **Anchor (Appendix > Searching for multi-layered prompts, search table headings, `table`, `parsed/paper.md`):**
    > | $i_g$ | $j_g$ | Avg. Acc |
  - **Anchor (Appendix > Searching for multi-layered prompts, search table best row, `table`, `parsed/paper.md`):**
    > | \bf3 | \bf5 | \bf67.12 |
  - **Anchor (Appendix > Searching for multi-layered prompts, search table all-layers row, `table`, `parsed/paper.md`):**
    > | 1 | 12 | 67.09 |
  - **Anchor (Appendix > Searching for multi-layered prompts, E-Prompt search results, `appendix`, `parsed/paper.md`):**
    > We discover that $\iep = 3, \jep = 5$ yields the best performance in terms of average accuracy. Note that when we attach \eprompt to every MSA layer ($\iep = 1, \jep = 12$), it actually leads to comparable accuracy.
  - **Anchor (Appendix > Searching for multi-layered prompts, G-Prompt search results, `appendix`, `parsed/paper.md`):**
    > We discover that $\igp = 1, \jgp = 2$ leads to best average accuracy. Moreover, simply share all MSA layers results in overall negative effect on the accuracy.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the paper and Table 4. The search table is headed $i_g$/$j_g$ (the G-Prompt indices), yet its bold best row is layers 3-5 at 67.12 and the 1-12 all-layers row is 67.09 (recomputed best-minus-second = 0.03; claimed G-Prompt best 1-2 is absent from the rows). The appendix text assigns exactly 3-5 as best and 1-12 as comparable to the E-Prompt search, while assigning 1-2 as best and all-layers as negative to the G-Prompt search. I checked the full appendix search section, experimental details, footnotes/tables and surrounding main text: no correction, footnote or second G-Prompt search table resolves this. As printed, the table therefore labels E-Prompt outcomes as G-Prompt outcomes and cannot support the stated decoupled 1-2 / 3-5 choice.
  - **Anchor (Appendix > Searching for multi-layered prompts, search table headings, `table`, `parsed/paper.md`):**
    > | $i_g$ | $j_g$ | Avg. Acc |
  - **Anchor (Appendix > Searching for multi-layered prompts, search table best row, `table`, `parsed/paper.md`):**
    > | \bf3 | \bf5 | \bf67.12 |
  - **Anchor (Appendix > Searching for multi-layered prompts, search table all-layers row, `table`, `parsed/paper.md`):**
    > | 1 | 12 | 67.09 |
  - **Anchor (Appendix > Searching for multi-layered prompts, E-Prompt search results, `appendix`, `parsed/paper.md`):**
    > We discover that $\iep = 3, \jep = 5$ yields the best performance in terms of average accuracy. Note that when we attach \eprompt to every MSA layer ($\iep = 1, \jep = 12$), it actually leads to comparable accuracy.
  - **Anchor (Appendix > Searching for multi-layered prompts, G-Prompt search results, `appendix`, `parsed/paper.md`):**
    > We discover that $\igp = 1, \jgp = 2$ leads to best average accuracy. Moreover, simply share all MSA layers results in overall negative effect on the accuracy.

### [HIGH] G-versus-E ablation confounds prompt type with length, layer and stored parameter count (`tkt_af7915b512ce`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** On Split ImageNet-R, the G-Prompt-only ablation is a single shared prompt of length 5 at layer 2, whereas the E-Prompt-only ablation is a length-20 prompt kept separately for each of the 10 tasks at layer 5. That is 4 times the length per task and 40 times as many stored prompt rows (200 vs 5) before any sharing difference is considered; the multi-layer versions store 10 G-Prompt rows versus 600 E-Prompt rows. The text nevertheless explains the E-over-G ordering as because the E-Prompt separates task-specific knowledge, explains the combined gain as decoupling, and says multi-layer gains come from adding more prompt parameters, with no length-, layer- or total-size-matched control described. The ablation therefore shows the full system works, but it does not isolate decoupling of task-invariant versus task-specific knowledge as the reason the E-Prompt wins or multi-layer beats single-layer.

**Evidence Anchors:**
- **Location:** Experiments > Ablation study, ablation settings (`text`, file `parsed/paper.md`)
> Note that G-P (\gprompt) and E-P (\eprompt) alone represent the optimal single-layered version for each type of prompts ($\igp=\jgp=2, \iep=\jep=5$), while ML represents the optimal multi-layered version ($\igp=1, \jgp=2, \iep=3, \jep=5$).
- **Location:** Appendix > Experimental details, prompt lengths (`appendix`, file `parsed/paper.md`)
> we set $L_g=5$ and $L_e=20$ for all datasets as well
- **Location:** Experiments > Evaluation benchmarks, Split ImageNet-R construction (`text`, file `parsed/paper.md`)
> dividing the 200 classes randomly into 10 tasks with 20 classes per task
- **Location:** Method section defining the G-Prompt (`text`, file `parsed/paper.md`)
> \gprompt: $\vg \in \mathbb{R}^{L_g \times D}$ with sequence length $L_g$ and embedding dimension $D$, is a shared parameter for all tasks.
- **Location:** Method section defining the E-Prompt (`text`, file `parsed/paper.md`)
> $\mathbf{E} = \{\ve_t\}_{t=1}^{T}$ is a set of task-dependent parameters, where $\ve_t \in \mathbb{R}^{L_e \times D}$ has a sequence length of $L_e$
- **Location:** Experiments > Ablation study, interpretation (`text`, file `parsed/paper.md`)
> Thus, \eprompt alone consistently outperforms \gprompt alone, since \eprompt mitigates forgetting by separating knowledge learned from different tasks.
- **Location:** Experiments > Ablation study, multi-layer interpretation (`text`, file `parsed/paper.md`)
> extending both prompts to its multi-layered counterparts helps consistently in all cases, due to the fact that properly adding more prompt parameters through different layers offers more representation power

**Math / Logic Trace:**

Stored prompt rows = layers x length x (1 shared G-Prompt, or T=10 task-specific E-Prompts). Single-layer: G = 1*5 = 5 rows (3,840 parameters at dimension 768); E = 1*20*10 = 200 rows (153,600 parameters), a 40.0x stored ratio and 4.0x length per task. Multi-layer: G = 2*5 = 10 rows; E = 3*20*10 = 600 rows. Combined stored rows rise from 205 (single) to 610 (multi-layer), a 2.98x ratio. Type, length (5 vs 20), layer (2 vs 5 single; 1-2 vs 3-5 multi-layer), task-specific storage and total parameters all change together, so the stated ordering cannot be attributed specifically to decoupling without a matched control. The script prints these counts and ratios from the hardcoded lengths, task count and dimension 768 stated in the paper.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** On Split ImageNet-R, the G-Prompt-only ablation is a single shared prompt of length 5 at layer 2, whereas the E-Prompt-only ablation is a length-20 prompt kept separately for each of the 10 tasks at layer 5. That is 4 times the length per task and 40 times as many stored prompt rows (200 vs 5) before any sharing difference is considered; the multi-layer versions store 10 G-Prompt rows versus 600 E-Prompt rows. The text nevertheless explains the E-over-G ordering as because the E-Prompt separates task-specific knowledge, explains the combined gain as decoupling, and says multi-layer gains come from adding more prompt parameters, with no length-, layer- or total-size-matched control described. The ablation therefore shows the full system works, but it does not isolate decoupling of task-invariant versus task-specific knowledge as the reason the E-Prompt wins or multi-layer beats single-layer.
  - **Anchor (Experiments > Ablation study, ablation settings, `text`, `parsed/paper.md`):**
    > Note that G-P (\gprompt) and E-P (\eprompt) alone represent the optimal single-layered version for each type of prompts ($\igp=\jgp=2, \iep=\jep=5$), while ML represents the optimal multi-layered version ($\igp=1, \jgp=2, \iep=3, \jep=5$).
  - **Anchor (Appendix > Experimental details, prompt lengths, `appendix`, `parsed/paper.md`):**
    > we set $L_g=5$ and $L_e=20$ for all datasets as well
  - **Anchor (Experiments > Evaluation benchmarks, Split ImageNet-R construction, `text`, `parsed/paper.md`):**
    > dividing the 200 classes randomly into 10 tasks with 20 classes per task
  - **Anchor (Method section defining the G-Prompt, `text`, `parsed/paper.md`):**
    > \gprompt: $\vg \in \mathbb{R}^{L_g \times D}$ with sequence length $L_g$ and embedding dimension $D$, is a shared parameter for all tasks.
  - **Anchor (Method section defining the E-Prompt, `text`, `parsed/paper.md`):**
    > $\mathbf{E} = \{\ve_t\}_{t=1}^{T}$ is a set of task-dependent parameters, where $\ve_t \in \mathbb{R}^{L_e \times D}$ has a sequence length of $L_e$
  - **Anchor (Experiments > Ablation study, interpretation, `text`, `parsed/paper.md`):**
    > Thus, \eprompt alone consistently outperforms \gprompt alone, since \eprompt mitigates forgetting by separating knowledge learned from different tasks.
  - **Anchor (Experiments > Ablation study, multi-layer interpretation, `text`, `parsed/paper.md`):**
    > extending both prompts to its multi-layered counterparts helps consistently in all cases, due to the fact that properly adding more prompt parameters through different layers offers more representation power
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified the counts from the paper's own settings (Lg=5, Le=20, 10 tasks on Split ImageNet-R, G shared vs E task-specific, single-layer G at layer 2 vs E at layer 5): single-layer stored prompt rows are 5 for G vs 200 for E (40.0x stored, 4.0x length per task; 3,840 vs 153,600 parameters at D=768), multi-layer 10 vs 600, and combined stored rows rise 205 to 610 (2.98x) from single to multi-layer. The text causally attributes the E-over-G ordering to separating task-specific knowledge and the combined gain to decoupling, and attributes multi-layer gains to adding more parameters, i.e. capacity itself. I checked the appendix prompt-length grid search and position searches: they optimise the combined model / conditional positions and do not provide a length-, layer- or total-size-matched G-only vs E-only control, so they do not remove the confound. The ablation shows the full designed system works, but as presented it does not isolate decoupling from length, layer and stored-parameter differences.
  - **Anchor (Experiments > Ablation study, ablation settings, `text`, `parsed/paper.md`):**
    > Note that G-P (\gprompt) and E-P (\eprompt) alone represent the optimal single-layered version for each type of prompts ($\igp=\jgp=2, \iep=\jep=5$), while ML represents the optimal multi-layered version ($\igp=1, \jgp=2, \iep=3, \jep=5$).
  - **Anchor (Appendix > Experimental details, prompt lengths, `appendix`, `parsed/paper.md`):**
    > we set $L_g=5$ and $L_e=20$ for all datasets as well
  - **Anchor (Experiments > Evaluation benchmarks, Split ImageNet-R construction, `text`, `parsed/paper.md`):**
    > dividing the 200 classes randomly into 10 tasks with 20 classes per task
  - **Anchor (Method section defining the G-Prompt, `text`, `parsed/paper.md`):**
    > \gprompt: $\vg \in \mathbb{R}^{L_g \times D}$ with sequence length $L_g$ and embedding dimension $D$, is a shared parameter for all tasks.
  - **Anchor (Method section defining the E-Prompt, `text`, `parsed/paper.md`):**
    > $\mathbf{E} = \{\ve_t\}_{t=1}^{T}$ is a set of task-dependent parameters, where $\ve_t \in \mathbb{R}^{L_e \times D}$ has a sequence length of $L_e$
  - **Anchor (Experiments > Ablation study, interpretation, `text`, `parsed/paper.md`):**
    > Thus, \eprompt alone consistently outperforms \gprompt alone, since \eprompt mitigates forgetting by separating knowledge learned from different tasks.
  - **Anchor (Experiments > Ablation study, multi-layer interpretation, `text`, `parsed/paper.md`):**
    > extending both prompts to its multi-layered counterparts helps consistently in all cases, due to the fact that properly adding more prompt parameters through different layers offers more representation power

### [MEDIUM] Appendix overstates closeness to perfect matching: imperfect matching costs 3.84 accuracy points (`tkt_4fab95578581`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Knowing the correct task at test time improves accuracy by 3.84 points (71.97 for perfect matching versus 68.13 for the query method on Split ImageNet-R) and lowers forgetting from 4.68 to 3.95, even though the appendix describes the query method as quite robust and very close to perfect match while it picks the wrong task-specific prompt 44.2% of the time (matching accuracy 55.8%). The 3.84-point cost is larger than the paper's own 1.40-point winning margin over the strongest rehearsal competitor on the same dataset (68.13 versus 66.73) and is 34.9% of the query method's remaining shortfall to the 79.13 upper bound, while a 3%-7% accuracy margin over a competitor in the main text is described as significant. The perfect-match table also gives no variability for these results (unlike the main results table, which reports the identical query accuracy and forgetting with plus-or-minus values) and no breakdown of which wrong prompts are chosen, so the explanations offered for the robustness are not tested by the table. This overstates the appendix robustness conclusion, although it does not overturn the query method's reported lead over the compared baselines, which is based on the query numbers themselves.

**Evidence Anchors:**
- **Location:** Appendix > Relationship between query accuracy and performance (`appendix`)
> Interestingly, although the matching accuracy is not that great, \method is quite robust to it and still achieves an accuracy very close to perfect match.
- **Location:** Appendix perfect-match table on Split ImageNet-R (Table 6) (`table`)
> | \method-Query | 55.8 | 68.13 | 4.68 |
- **Location:** Appendix perfect-match table on Split ImageNet-R (Table 6) (`table`)
> | \method-Perfect Match | 100 | 71.97 | 3.95 |
- **Location:** Appendix > Relationship between query accuracy and performance (`appendix`)
> Second, the query strategy is based on the input feature, thus implicitly taking into account task similarity. Even when mismatching happens, our method tends to choose the \eprompt from one of the most similar tasks.
- **Location:** Experiments > Comparison with state-of-the-arts (`text`)
> \method still beats L2P significantly by a 3%-7% margin on Average accuracy

**Math / Logic Trace:**

Appendix perfect-match table values: query matching accuracy 55.8, accuracy 68.13, forgetting 4.68; perfect matching 100, accuracy 71.97, forgetting 3.95. Step 1: mismatch rate = 100 - 55.8 = 44.2%. Step 2: accuracy cost of imperfect matching = 71.97 - 68.13 = 3.84 points, which is 5.34% of the perfect-match accuracy. Step 3: forgetting cost = 4.68 - 3.95 = 0.73 points, i.e. forgetting is 18.5% higher with query matching than with perfect matching. Step 4: scale comparison using numbers reported elsewhere in the paper for the same dataset: the query method's margin over the strongest rehearsal competitor (DER++ with a 5000-image buffer, 66.73) is 68.13 - 66.73 = 1.40 points, so the perfect-matching gain is 3.84 / 1.40 = 2.74 times that headline margin; and the query method's shortfall to the i.i.d. upper bound (79.13) is 79.13 - 68.13 = 11.00 points, so the perfect-matching gain is 3.84 / 11.00 = 34.9% of the remaining shortfall. Step 5: the same query accuracy and forgetting are reported in the main results table with plus-or-minus values of 0.49 and 0.20 respectively, so the gaps are 7.84 and 3.65 times those reported spreads, yet the perfect-match table reports no plus-or-minus values for either row. Step 6 (logic): the table contains only two aggregate rows, so it cannot by itself establish the stated mechanisms - that the general prompt remains useful under a wrong expert prompt, that wrong choices tend to come from the most similar tasks, or that the forgetting remaining under perfect matching is caused by bias in the final classification head; no confusion breakdown, similarity analysis, or isolating ablation is presented alongside it. Conclusion: a 3.84-point loss on 44.2% mismatches is not negligible on the paper's own scale (where a 3%-7% margin is called significant), so describing the query result as very close to perfect match and quite robust overstates the evidence in this appendix table. The main query-method lead over baselines is unaffected, hence minor impact.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Knowing the correct task at test time improves accuracy by 3.84 points (71.97 for perfect matching versus 68.13 for the query method on Split ImageNet-R) and lowers forgetting from 4.68 to 3.95, even though the appendix describes the query method as quite robust and very close to perfect match while it picks the wrong task-specific prompt 44.2% of the time (matching accuracy 55.8%). The 3.84-point cost is larger than the paper's own 1.40-point winning margin over the strongest rehearsal competitor on the same dataset (68.13 versus 66.73) and is 34.9% of the query method's remaining shortfall to the 79.13 upper bound, while a 3%-7% accuracy margin over a competitor in the main text is described as significant. The perfect-match table also gives no variability for these results (unlike the main results table, which reports the identical query accuracy and forgetting with plus-or-minus values) and no breakdown of which wrong prompts are chosen, so the explanations offered for the robustness are not tested by the table. This overstates the appendix robustness conclusion, although it does not overturn the query method's reported lead over the compared baselines, which is based on the query numbers themselves.
  - **Anchor (Appendix > Relationship between query accuracy and performance, `appendix`):**
    > Interestingly, although the matching accuracy is not that great, \method is quite robust to it and still achieves an accuracy very close to perfect match.
  - **Anchor (Appendix perfect-match table on Split ImageNet-R (Table 6), `table`):**
    > | \method-Query | 55.8 | 68.13 | 4.68 |
  - **Anchor (Appendix perfect-match table on Split ImageNet-R (Table 6), `table`):**
    > | \method-Perfect Match | 100 | 71.97 | 3.95 |
  - **Anchor (Appendix > Relationship between query accuracy and performance, `appendix`):**
    > Second, the query strategy is based on the input feature, thus implicitly taking into account task similarity. Even when mismatching happens, our method tends to choose the \eprompt from one of the most similar tasks.
  - **Anchor (Experiments > Comparison with state-of-the-arts, `text`):**
    > \method still beats L2P significantly by a 3%-7% margin on Average accuracy
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** I independently recomputed the appendix numbers and checked the conclusion, experimental details, 5-datasets appendix, and table footnotes for any qualification that rescues the wording; none was found. Perfect-task knowledge on Split ImageNet-R raises accuracy from 68.13 to 71.97 (a 3.84-point gap) and reduces forgetting from 4.68 to 3.95 (0.73 points, 18.5% higher under query matching), while query matching is correct only 55.8% of the time (44.2% wrong task-specific prompt). The counter-argument that 68.13 is 94.7% of 71.97 was considered, but judged against the paper's own scale the gap is material: it is 2.74 times the 1.40-point margin over DER++ at buffer 5000 (66.73), 34.9% of the 11.00-point shortfall to the 79.13 upper bound, and inside the 3%-7% range the main text calls a significant margin over L2P. The 3.84-point accuracy gap is also 7.84 times the plus-or-minus 0.49 reported for the identical 68.13 query result in the main table, yet the perfect-match table reports no variability for either row and provides no breakdown of wrong choices to support its similar-task or general-prompt explanations. This confirms the minor overstatement in the appendix robustness claim; it does not overturn the query method's reported lead over baselines, which rests on the 68.13 query numbers themselves.
  - **Anchor (Appendix > Relationship between query accuracy and performance, `appendix`):**
    > Interestingly, although the matching accuracy is not that great, \method is quite robust to it and still achieves an accuracy very close to perfect match.
  - **Anchor (Appendix perfect-match table on Split ImageNet-R (Table 6), `table`):**
    > | \method-Query | 55.8 | 68.13 | 4.68 |
  - **Anchor (Appendix perfect-match table on Split ImageNet-R (Table 6), `table`):**
    > | \method-Perfect Match | 100 | 71.97 | 3.95 |
  - **Anchor (Appendix > Relationship between query accuracy and performance, `appendix`):**
    > Second, the query strategy is based on the input feature, thus implicitly taking into account task similarity. Even when mismatching happens, our method tends to choose the \eprompt from one of the most similar tasks.
  - **Anchor (Experiments > Comparison with state-of-the-arts, `text`):**
    > \method still beats L2P significantly by a 3%-7% margin on Average accuracy
  - **Anchor (Experiments > Comparison with state-of-the-arts, Table 1 (table_1), `table`):**
    > | \bf{\method} |  | \bf 86.51\scriptsize{$\pm$0.33} | \bf 5.16\scriptsize{$\pm$0.09} |  | \bf 68.13\scriptsize{$\pm$0.49} | \bf 4.68\scriptsize{$\pm$0.20} |
  - **Anchor (Experiments > Comparison with state-of-the-arts, Table 1 (table_1), buffer 5000 row, `table`):**
    > | DER++ \cite{buzzega2020dark} |  | 83.94\scriptsize{$\pm$0.34} | 14.55\scriptsize{$\pm$0.73} |  | 66.73\scriptsize{$\pm$0.87} | 20.67\scriptsize{$\pm$1.24} |
  - **Verification Command (`analysis`):** `python3 -c "query=68.13; perfect=71.97; print(f'accuracy gap = {perfect-query:.2f} points'); print(f'mismatch rate = {100-55.8:.1f}%'); print(f'forgetting gap = {4.68-3.95:.2f} points'); print(f'accuracy gap / margin over DER++ = {(perfect-query)/(query-66.73):.2f}'); print(f'accuracy gap share of shortfall to upper bound = {(perfect-query)/(79.13-query)*100:.1f}%'); print(f'accuracy gap / reported +- = {(perfect-query)/0.49:.2f}')"` (exit `0` — accuracy gap = 3.84 points; mismatch rate = 44.2%; forgetting gap = 0.73 points; accuracy gap / margin over DER++ = 2.74; accuracy gap share of shortfall to upper bound = 34.9%; accuracy gap / reported +- = 7.84)

### [LOW] Printed inequality and appendix wording reverse the G/E layer order (`tkt_44626c9fb2ef`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The main text says the G-Prompt starting layer is greater than the E-Prompt starting layer, and immediately explains this as the G-Prompt working at shallower layers and the E-Prompt at deeper layers. The settings actually used are G-Prompt layers 1 to 2 and E-Prompt layers 3 to 5, so the G-Prompt starting layer (1) is smaller, not larger, than the E-Prompt starting layer (3); the printed inequality is reversed. The appendix likewise calls the G-Prompt indices for layer 2 the best single-layered E-Prompt setting, even though the main text and appendix identify layer 2 as the best single G-Prompt layer and layer 5 as the best single E-Prompt layer. These reversals do not change the settings used in the benchmarks, but they invert the written justification for placing the two prompt types at different depths.

**Evidence Anchors:**
- **Location:** Experiments > Exploration of where and how to attach prompts, Position of prompts (`text`, file `parsed/paper.md`)
> In particular, $\igp > \iep$, which suggests that \gprompt captures task-invariant knowledge better at shallower layer, while \eprompt captures task-specific knowledge better at deeper layer.
- **Location:** Appendix > Experimental details, chosen prompt layers (`appendix`, file `parsed/paper.md`)
> empirically set $\igp=1, \jgp=2$, $\iep=3, \jep=5$ for all the setting
- **Location:** Appendix > Searching for multi-layered prompts, G-Prompt search setup (`appendix`, file `parsed/paper.md`)
> given that we have $\igp = \jgp = 2$ yields the best performance as a single-layered \eprompt
- **Location:** Appendix > Searching for multi-layered prompts, single-layer E-Prompt choice (`appendix`, file `parsed/paper.md`)
> since $\iep = \jep = 5$ is the best option in the single layer case
- **Location:** Experiments > Exploration of where and how to attach prompts, Position of prompts (`text`, file `parsed/paper.md`)
> placing \gprompt at the 2nd MSA layer leads to the best performance

**Math / Logic Trace:**

Chosen ranges are G = {1,2} and E = {3,4,5}. Therefore igp=1 > iep=3 is False, igp < iep is True, max(G)=2 < min(E)=3 is True, and the overlap is 0 layers, i.e. G is shallower and non-overlapping, opposite to the printed greater-than inequality. Separately, layer 2 is identified for single G-Prompt and layer 5 for single E-Prompt, contradicting the appendix phrase calling igp=jgp=2 the best single-layered E-Prompt. The script prints paper_claim_igp_gt_iep=False, actual_igp_lt_iep=True, max_G_lt_min_E=True and overlap=0.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The main text says the G-Prompt starting layer is greater than the E-Prompt starting layer, and immediately explains this as the G-Prompt working at shallower layers and the E-Prompt at deeper layers. The settings actually used are G-Prompt layers 1 to 2 and E-Prompt layers 3 to 5, so the G-Prompt starting layer (1) is smaller, not larger, than the E-Prompt starting layer (3); the printed inequality is reversed. The appendix likewise calls the G-Prompt indices for layer 2 the best single-layered E-Prompt setting, even though the main text and appendix identify layer 2 as the best single G-Prompt layer and layer 5 as the best single E-Prompt layer. These reversals do not change the settings used in the benchmarks, but they invert the written justification for placing the two prompt types at different depths.
  - **Anchor (Experiments > Exploration of where and how to attach prompts, Position of prompts, `text`, `parsed/paper.md`):**
    > In particular, $\igp > \iep$, which suggests that \gprompt captures task-invariant knowledge better at shallower layer, while \eprompt captures task-specific knowledge better at deeper layer.
  - **Anchor (Appendix > Experimental details, chosen prompt layers, `appendix`, `parsed/paper.md`):**
    > empirically set $\igp=1, \jgp=2$, $\iep=3, \jep=5$ for all the setting
  - **Anchor (Appendix > Searching for multi-layered prompts, G-Prompt search setup, `appendix`, `parsed/paper.md`):**
    > given that we have $\igp = \jgp = 2$ yields the best performance as a single-layered \eprompt
  - **Anchor (Appendix > Searching for multi-layered prompts, single-layer E-Prompt choice, `appendix`, `parsed/paper.md`):**
    > since $\iep = \jep = 5$ is the best option in the single layer case
  - **Anchor (Experiments > Exploration of where and how to attach prompts, Position of prompts, `text`, `parsed/paper.md`):**
    > placing \gprompt at the 2nd MSA layer leads to the best performance
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified: the used settings are igp=1, jgp=2, iep=3, jep=5, so the printed claim igp > iep is False (1 > 3 is false; igp < iep is true, G layers {1,2} and E layers {3,4,5} are non-overlapping with overlap 0). The same sentence correctly describes G as shallower and E as deeper, confirming the inequality direction is reversed, not a different numbering convention (none is given in the method definitions). The appendix also calls igp=jgp=2 the best single-layered E-Prompt, contradicting the main text (G-Prompt at layer 2 best) and the appendix statement that iep=jep=5 is the best single-layer E-Prompt. No footnote or later correction in the checked sections fixes either reversal. Minor as it does not change the benchmark settings, but the written justification is inverted.
  - **Anchor (Experiments > Exploration of where and how to attach prompts, Position of prompts, `text`, `parsed/paper.md`):**
    > In particular, $\igp > \iep$, which suggests that \gprompt captures task-invariant knowledge better at shallower layer, while \eprompt captures task-specific knowledge better at deeper layer.
  - **Anchor (Appendix > Experimental details, chosen prompt layers, `appendix`, `parsed/paper.md`):**
    > empirically set $\igp=1, \jgp=2$, $\iep=3, \jep=5$ for all the setting
  - **Anchor (Appendix > Searching for multi-layered prompts, G-Prompt search setup, `appendix`, `parsed/paper.md`):**
    > given that we have $\igp = \jgp = 2$ yields the best performance as a single-layered \eprompt
  - **Anchor (Appendix > Searching for multi-layered prompts, single-layer E-Prompt choice, `appendix`, `parsed/paper.md`):**
    > since $\iep = \jep = 5$ is the best option in the single layer case
  - **Anchor (Experiments > Exploration of where and how to attach prompts, Position of prompts, `text`, `parsed/paper.md`):**
    > placing \gprompt at the 2nd MSA layer leads to the best performance


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (2)

### [MEDIUM] Closest Split ImageNet-R win cannot be judged reliable because repeat-run information is missing (`tkt_59d3c3bfde1e`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 1 puts DualPrompt at 68.13 plus-or-minus 0.49 on Split ImageNet-R, ahead of DER++ with a 5,000-image buffer at 66.73 plus-or-minus 0.87. That 1.40-point gap is the closest margin behind the claim that DualPrompt beats every compared method, including rehearsal methods with a large buffer. The paper never says how many independent runs were averaged, and never says whether the plus-or-minus values show the spread of the runs or the uncertainty of the average. Recalculating from the printed numbers, the 1.40-point gap would not reach the usual 5 percent cutoff with 3 runs if the plus-or-minus values are run spreads (p = 0.089), but would with 4 runs (p = 0.040); if the values are already uncertainties of the averages, p is about 0.16. So readers cannot tell from the paper whether this closest win is reliable. The much larger Split CIFAR-100 margin over the same baseline stays clear under the same recalculations, so this weakens the headline evidence rather than overturning it.

**Evidence Anchors:**
- **Location:** Experiments > Comparison with state-of-the-arts (`text`, file `parsed/paper.md`)
> Our proposed method, \method, outperforms all methods consistently, including non-rehearsal based methods and rehearsal-based methods with a large buffer size.
- **Location:** Experiments > Comparison with state-of-the-arts, Table 1, DualPrompt row, Split ImageNet-R Average Accuracy (`table`, file `parsed/paper.md`)
> \bf 68.13\scriptsize{$\pm$0.49}
- **Location:** Experiments > Comparison with state-of-the-arts, Table 1, DER++ row with buffer 5000, Split ImageNet-R Average Accuracy (`table`, file `parsed/paper.md`)
> 66.73\scriptsize{$\pm$0.87}
- **Location:** Appendix > Experimental details (`appendix`, file `parsed/paper.md`)
> We train Split CIFAR-100 and 5-datasets for $5$ epochs per task and Split ImageNet-R for $50$ epochs to ensure models converge properly for each task

**Math / Logic Trace:**

1) Table 1 Split ImageNet-R: DualPrompt 68.13 +/- 0.49 (buffer 0) vs DER++ buffer 5000 66.73 +/- 0.87, the strongest rehearsal row on that dataset; margin = 68.13-66.73 = 1.40 points. 2) Full-text search of the paper finds no statement of the number of independent runs averaged and no definition of the +/- values as standard deviation, standard error, or anything else; the Appendix Experimental details paragraph gives learning rate, batch size, epochs, and prompt lengths, but not run count or plus-minus definition. 3) Welch two-sample recalculation treating plus-minus as run standard deviations: n=3 gives t=2.429, df=3.15, p=0.0893; n=4 gives t=2.804, df=4.73, p=0.0402; n=5 gives p=0.0189. Treating plus-minus as standard errors gives z=1.402, p=0.1609. The verdict on the closest margin therefore flips with information the paper does not provide. 4) Contrast check: Split CIFAR-100 margin over the same DER++ row is 86.51-83.94=2.57 points and stays clear even at n=3 as standard deviations (t=9.395, df=4.00, p=0.0007), so the omission weakens rather than overturns the overall claim. Hence impact major (evidence weakened/distorted) not critical.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 1 puts DualPrompt at 68.13 plus-or-minus 0.49 on Split ImageNet-R, ahead of DER++ with a 5,000-image buffer at 66.73 plus-or-minus 0.87. That 1.40-point gap is the closest margin behind the claim that DualPrompt beats every compared method, including rehearsal methods with a large buffer. The paper never says how many independent runs were averaged, and never says whether the plus-or-minus values show the spread of the runs or the uncertainty of the average. Recalculating from the printed numbers, the 1.40-point gap would not reach the usual 5 percent cutoff with 3 runs if the plus-or-minus values are run spreads (p = 0.089), but would with 4 runs (p = 0.040); if the values are already uncertainties of the averages, p is about 0.16. So readers cannot tell from the paper whether this closest win is reliable. The much larger Split CIFAR-100 margin over the same baseline stays clear under the same recalculations, so this weakens the headline evidence rather than overturning it.
  - **Anchor (Experiments > Comparison with state-of-the-arts, `text`, `parsed/paper.md`):**
    > Our proposed method, \method, outperforms all methods consistently, including non-rehearsal based methods and rehearsal-based methods with a large buffer size.
  - **Anchor (Experiments > Comparison with state-of-the-arts, Table 1, DualPrompt row, Split ImageNet-R Average Accuracy, `table`, `parsed/paper.md`):**
    > \bf 68.13\scriptsize{$\pm$0.49}
  - **Anchor (Experiments > Comparison with state-of-the-arts, Table 1, DER++ row with buffer 5000, Split ImageNet-R Average Accuracy, `table`, `parsed/paper.md`):**
    > 66.73\scriptsize{$\pm$0.87}
  - **Anchor (Appendix > Experimental details, `appendix`, `parsed/paper.md`):**
    > We train Split CIFAR-100 and 5-datasets for $5$ epochs per task and Split ImageNet-R for $50$ epochs to ensure models converge properly for each task

### [LOW] Extra-memory caption understates the reported total by more than tenfold (`tkt_857c3ab38669`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The introduction figure caption says the additional parameters needed by DualPrompt amount to only about the bytes of one 224 by 224 RGB image. Table 2 instead reports 1.90 MB of additional parameters for DualPrompt. One uncompressed 224 by 224 RGB image is 224 x 224 x 3 = 150,528 bytes, about 0.15 MB, so the total in Table 2 is about 12.6 times one raw image (13.2 times if MB is read as MiB). Even against a float32 image tensor, which is four times larger, the reported total is about 3.2 times larger. Rebuilding the total from the paper's own design (general prompt length 5 on 2 layers, expert prompt length 20 on 3 layers for each of 10 tasks, width 768, plus 10 task keys) gives 476,160 values, or 1,904,640 float32 bytes = 1.90 MB, matching Table 2. The caption therefore overstates the memory saving; the benchmark rankings themselves are unchanged, so this is a localized minor error.

**Evidence Anchors:**
- **Location:** Introduction, Figure 1 caption (`text`, file `parsed/paper.md`)
> The additional parameters size required by \method is only about the bytes of one $224{\times}224$ RGB image.
- **Location:** Experiments > Comparison with state-of-the-arts, Table 2, DualPrompt row, Additional Parameters MB and % (`table`, file `parsed/paper.md`)
> | \bf{\method} |  | \bf 86.51\scriptsize{$\pm$0.33} | \bf 4.34 | 0 | \bf 1.90 | \bf 0.55% |

**Math / Logic Trace:**

1) Caption claim: additional parameters about the bytes of one 224x224 RGB image. 2) Raw RGB bytes = 224*224*3 = 150,528 bytes = 0.150528 MB decimal. 3) Table 2 total = 1.90 MB. Ratios: 1.90e6/150528 = 12.62; using MiB, 1.90*1048576/150528 = 13.24; against a float32 image tensor (602,112 bytes), 1.90e6/602112 = 3.16. None is about one image. 4) Independent cross-check from design hardcoded in script: 2*5*768 (G-Prompt, 2 layers) + 10*3*20*768 (E-Prompts, 3 layers, 10 tasks) + 10*768 (task keys) = 476,160 parameters; x4 bytes = 1,904,640 bytes = 1.90464 MB, matching Table 2's 1.90 MB and confirming the caption, not Table 2, is the erroneous side. Impact minor: localized caption arithmetic, no effect on accuracy rankings or Diff.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The introduction figure caption says the additional parameters needed by DualPrompt amount to only about the bytes of one 224 by 224 RGB image. Table 2 instead reports 1.90 MB of additional parameters for DualPrompt. One uncompressed 224 by 224 RGB image is 224 x 224 x 3 = 150,528 bytes, about 0.15 MB, so the total in Table 2 is about 12.6 times one raw image (13.2 times if MB is read as MiB). Even against a float32 image tensor, which is four times larger, the reported total is about 3.2 times larger. Rebuilding the total from the paper's own design (general prompt length 5 on 2 layers, expert prompt length 20 on 3 layers for each of 10 tasks, width 768, plus 10 task keys) gives 476,160 values, or 1,904,640 float32 bytes = 1.90 MB, matching Table 2. The caption therefore overstates the memory saving; the benchmark rankings themselves are unchanged, so this is a localized minor error.
  - **Anchor (Introduction, Figure 1 caption, `text`, `parsed/paper.md`):**
    > The additional parameters size required by \method is only about the bytes of one $224{\times}224$ RGB image.
  - **Anchor (Experiments > Comparison with state-of-the-arts, Table 2, DualPrompt row, Additional Parameters MB and %, `table`, `parsed/paper.md`):**
    > | \bf{\method} |  | \bf 86.51\scriptsize{$\pm$0.33} | \bf 4.34 | 0 | \bf 1.90 | \bf 0.55% |


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
