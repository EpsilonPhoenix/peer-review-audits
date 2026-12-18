# Audit Report: PackNet: Adding Multiple Tasks to a Single Network by Iterative Pruning

## Executive Summary

- **Paper ID:** `arxiv_1711_05769_faf33b4e4a`
- **Status:** `in_review`
- **Authors:** Arun Mallya, Svetlana Lazebnik
- **Year:** 2017
- **Venue:** IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings - IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/cvpr.2018.00810`
- **arXiv ID:** `1711.05769`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Controlled machine-learning benchmark experiments: sequential pruning/retraining and masking (PackNet) compared against Classifier-Only, LwF, Individual Networks and Joint Training baselines, varying task order, pruning ratios and architectures across repeated runs; no econometric identification strategy (no DiD/IV/RDD/RCT in that sense)
- **Generated At:** 2026-12-18 02:45:16 UTC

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
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract and raw/latex/results.tex, Experiments and Results, Table table:results (75%,0.75,0.75 Pruning column vs Individual Networks)] (Tables: table:results, table:dataset_stats): Three fine-grained tasks (CUBS, Stanford Cars, Flowers) can be sequentially packed into a single ImageNet-trained VGG-16 by iterative pruning/retraining with errors close to separately trained Individual Networks, at far smaller total size.
- **`C2`** [raw/latex/approach.tex (Training/Pruning Procedure/Inference) and raw/latex/results.tex, Table table:results and Figure fig:change_with_addition discussion] (Tables: table:results): PackNet avoids catastrophic forgetting on prior tasks (prior-task weights are frozen and task-specific masks are applied at inference) and consistently beats the LwF and Classifier-Only baselines on all fine-grained datasets.
- **`C3`** [raw/latex/results.tex, Table table:results_places and paragraph 'Adding another large-scale dataset task'] (Tables: table:results_places, table:dataset_stats): Adding the large-scale Places365 task to a pruned ImageNet VGG-16 achieves performance close to an individually trained Places365 network, after only 10 epochs, and avoids the large ImageNet degradation seen with joint training.
- **`C4`** [raw/latex/results.tex, Table table:other_results and paragraph 'Extension to other networks'] (Tables: table:other_results): The method generalizes beyond vanilla VGG-16 to VGG-16 with Batch Normalization, ResNet-50 and DenseNet-121, obtaining errors much lower than Classifier-Only and in almost all cases within 1-2 points of one-network-per-task, despite freezing batch-normalization/bias parameters.
- **`C5`** [raw/latex/analysis.tex, Detailed Analysis (Effect of training order) and raw/latex/approach.tex (mask storage overhead)] (Tables: table:results, table:bias_comparison, table:filter_pruning_comparison): Task-addition order and available free parameters materially affect accuracy: delaying a task reduces accuracy (about 3 points on average from first to third addition), and the most challenging/unrelated task should be added first; storage overhead per added task is only the sparsity mask.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [HIGH] Headline results average over all task orderings and hide the spread from ordering (`tkt_5b466efdc7ee`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The main table reports only averages over all six task orderings (18 pruning runs, but only 6 LwF runs and 3 runs for the other baselines), with no spread or per-ordering breakdown for the headline 75% column. The averaging for the 50% sequence is arithmetically correct: the three Cars position errors (16.00, 18.34, 19.91) average to the table's 18.08. But a real sequential use has one fixed order, not the average of all orders. For Cars in that sequence the gap to a separate network is 2.03 points when added first, 4.11 points at the reported average, and 5.94 points when added third. Presenting the permutation average as how close the packed model is therefore overstates what a particular addition order, especially a late or unavoidable one, will deliver.

**Evidence Anchors:**
- **Location:** Experiments and Results, main fine-grained results table (table:results) caption (`table`, file `raw/latex/results.tex`)
> The results in the Pruning columns are averaged over 18 runs with varying order of training of the 3 datasets (6 possible orderings, 3 runs per ordering), and those in the LwF column are over 1 run per ordering.
- **Location:** Detailed Analysis, Effect of training order (`text`, file `raw/latex/analysis.tex`)
> Note that the results reported in Table~\ref{table:results} are averaged over all orderings for a particular dataset.
- **Location:** Detailed Analysis, Effect of training order (`text`, file `raw/latex/analysis.tex`)
> the top-1 error increases from 16.00\% to 18.34\% to 19.91\% for the Stanford Cars dataset as we delay its addition to the network.
- **Location:** Experiments and Results, main fine-grained results table (table:results), Stanford Cars row (`table`, file `raw/latex/results.tex`)
> Stanford Cars & 56.42 & 22.97 & 18.08 & 15.75 & 13.97 \\\hline

**Math / Logic Trace:**

(16.00+18.34+19.91)/3 = 18.0833, which rounds to the table average 18.08 for the 0.50,0.75,0.75 sequence, confirming the table value is a mean over positions. Position spread is 19.91-16.00=3.91 points. Gaps to the Individual Networks error of 13.97 are 16.00-13.97=2.03 (first), 18.08-13.97=4.11 (average), and 19.91-13.97=5.94 (third). Unequal replication in the same caption (Pruning 18 runs, LwF 1 per ordering = 6, Classifier Only and Individual averaged over 3 runs) is reported with no variability in the main table, so the average gaps cannot show that the method beats the baselines consistently for a given ordering.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The main table reports only averages over all six task orderings (18 pruning runs, but only 6 LwF runs and 3 runs for the other baselines), with no spread or per-ordering breakdown for the headline 75% column. The averaging for the 50% sequence is arithmetically correct: the three Cars position errors (16.00, 18.34, 19.91) average to the table's 18.08. But a real sequential use has one fixed order, not the average of all orders. For Cars in that sequence the gap to a separate network is 2.03 points when added first, 4.11 points at the reported average, and 5.94 points when added third. Presenting the permutation average as how close the packed model is therefore overstates what a particular addition order, especially a late or unavoidable one, will deliver.
  - **Anchor (Experiments and Results, main fine-grained results table (table:results) caption, `table`, `raw/latex/results.tex`):**
    > The results in the Pruning columns are averaged over 18 runs with varying order of training of the 3 datasets (6 possible orderings, 3 runs per ordering), and those in the LwF column are over 1 run per ordering.
  - **Anchor (Detailed Analysis, Effect of training order, `text`, `raw/latex/analysis.tex`):**
    > Note that the results reported in Table~\ref{table:results} are averaged over all orderings for a particular dataset.
  - **Anchor (Detailed Analysis, Effect of training order, `text`, `raw/latex/analysis.tex`):**
    > the top-1 error increases from 16.00\% to 18.34\% to 19.91\% for the Stanford Cars dataset as we delay its addition to the network.
  - **Anchor (Experiments and Results, main fine-grained results table (table:results), Stanford Cars row, `table`, `raw/latex/results.tex`):**
    > Stanford Cars & 56.42 & 22.97 & 18.08 & 15.75 & 13.97 \\\hline
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** Overstated and already addressed in the paper as a whole, so it does not sustain a major flaw as stated. Averaging over orderings is explicitly disclosed in the main table caption and text; Detailed Analysis devotes a subsection to the effect of training order, reports the exact Stanford Cars position errors (16.00, 18.34, 19.91) with an error-bar figure based on 6 runs per value, explicitly notes that Table table:results averages over all orderings, and advises adding the hardest task first. The supplementary material also publishes the full per-ordering PackNet and LwF tables (3 runs per ordering, 18 total). The very spread arithmetic in the ticket comes from this disclosed analysis, for the 0.50,0.75,0.75 sequence, so the paper does not hide the spread. The supplement's per-ordering table is for that 0.50 sequence rather than the headline 0.75 column, which is a residual reporting gap, but the ticket provides no 0.75-column per-ordering evidence and mischaracterises an explicitly disclosed average plus a dedicated order-effect analysis as concealment.
  - **Anchor (Experiments and Results, Multiple fine-grained classification tasks paragraph, `text`, `raw/latex/results.tex`):**
    > The Pruning columns of Table~\ref{table:results} report the averages of the top-1 errors obtained with our method across these six orderings, with three independent runs per ordering.
  - **Anchor (Detailed Analysis, Effect of training order, Figure fig:training_order_nobias caption, `text`, `raw/latex/analysis.tex`):**
    > Each displayed value and error bar are obtained from 6 different runs.
  - **Anchor (Detailed Analysis, Effect of training order, `text`, `raw/latex/analysis.tex`):**
    > the top-1 error increases from 16.00\% to 18.34\% to 19.91\% for the Stanford Cars dataset as we delay its addition to the network.
  - **Anchor (Detailed Analysis, Effect of training order, `text`, `raw/latex/analysis.tex`):**
    > Note that the results reported in Table~\ref{table:results} are averaged over all orderings for a particular dataset.
  - **Anchor (Detailed Analysis, Effect of training order, `text`, `raw/latex/analysis.tex`):**
    > These findings suggest that if it is possible to decide the ordering of tasks beforehand, the most challenging or unrelated task should be added first.
  - **Anchor (Supplementary Material, Effect of task ordering on performance, `appendix`, `raw/latex/supplementary.tex`):**
    > Table~\ref{table:pruning_order} shows the errors obtained by adding the datasets in the specified orders.
  - **Anchor (Supplementary Material, Effect of task ordering on performance (scope of per-ordering table), `appendix`, `raw/latex/supplementary.tex`):**
    > The averaged values in the last column correspond to the values under the Pruning: 0.50, 0.75, 0.75 column in Table 2 of the main submission.
  - **Anchor (Supplementary Material, Table table:pruning_order caption, `appendix`, `raw/latex/supplementary.tex`):**
    > Results reported for each ordering are averaged across 3 independent runs, making for a total of 18 runs.
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `DEFENDED`
  - **Rationale:** DEFENDED in narrowed form, with new evidence rather than a repeat of the R1 Cars-by-position arithmetic. I accept the meta-reviewer's correction that the word 'hide' is too broad for the 0.50,0.75,0.75 sequence, which does have a dedicated order figure and a supplementary breakdown. What survives, and is strengthened by the supplementary rows the meta-reviewer cited but R1 never used, is the scope gap for the headline column itself. The prose claim is expressly about the 75% pruned initial network and gives gaps of only 2.38, 1.78 and 1.10 points versus separate networks, yet the order-effect figure caption says it uses an initial 50% ratio, and the supplement explicitly ties its per-ordering table's last column to the Pruning: 0.50, 0.75, 0.75 column, not to 0.75,0.75,0.75. Recomputing all six supplementary ordering columns for every fine-grained dataset (new standalone verification, hardcoded supplement values, no file reads) yields spreads of 3.37 points for CUBS, 3.99 for Stanford Cars and 2.62 for Flowers, and worst-ordering gaps versus Individual Networks of 4.70, 6.01 and 2.74 points respectively, well above the headline 75% average gaps. The same cell-by-cell supplement comparison also finds pruning failing to beat LwF in 3 of 18 dataset-by-ordering cells (CUBS/sfc by 0.35, Cars/fcs by 1.70 and Cars/cfs by 2.17 points), despite the supplement sentence claiming it outperforms LwF 'in all the cases', so a permutation mean cannot by itself establish per-ordering consistency. No minimum, maximum or six-ordering table for the 0.75,0.75,0.75 column appears in the results text, the detailed analysis, or the supplement; a practitioner locked into one unavoidable sequence therefore still cannot tell whether the headline closeness, or consistent superiority to LwF, applies to that sequence. That remaining, precisely scoped reporting flaw for the headline column is major, even though the original wording overstated concealment for the older 0.50 sequence.
  - **Anchor (Experiments and Results, discussion of the main fine-grained results table (table:results), headline 75% claim, `text`, `raw/latex/results.tex`):**
    > When three tasks are added to the 75\% pruned initial network, we achieve errors
  - **Anchor (Experiments and Results, discussion of the main fine-grained results table (table:results), headline 75% gaps, `text`, `raw/latex/results.tex`):**
    > CUBS, Stanford Cars, and Flowers that are only 2.38\%, 1.78\%, and 1.10\% worse than the Individual Networks best case.
  - **Anchor (Detailed Analysis, Effect of training order, Figure fig:training_order_nobias caption (scope: 50% initial pruning), `text`, `raw/latex/analysis.tex`):**
    > We use an initial pruning ratio of 50\% for the ImageNet-trained VGG-16 and a pruning ratio of 75\% after each dataset is added.
  - **Anchor (Detailed Analysis, Effect of training order, Figure fig:training_order_nobias caption (scope of averaged column), `text`, `raw/latex/analysis.tex`):**
    > 0.50, 0.75, 0.75 pruning column of Table~\ref{table:results} reports the average over orderings.
  - **Anchor (Supplementary Material, Effect of task ordering on performance (scope of per-ordering table), `appendix`, `raw/latex/supplementary.tex`):**
    > The averaged values in the last column correspond to the values under the Pruning: 0.50, 0.75, 0.75 column in Table 2 of the main submission.
  - **Anchor (Supplementary Material, Table table:pruning_order, CUBS row (six orderings, 0.50 sequence), `table`, `raw/latex/supplementary.tex`):**
    > (c) CUBS & 27.27 & 25.59 & 27.11 & 25.91 & 24.57 & 23.90 & 25.72 \\\hline
  - **Anchor (Supplementary Material, Table table:pruning_order, Stanford Cars row (six orderings, 0.50 sequence), `table`, `raw/latex/supplementary.tex`):**
    > (s) Stanford Cars & 16.01 & 15.99 & 18.31 & 19.98 & 18.36 & 19.84 & 18.08\\\hline
  - **Anchor (Supplementary Material, Table table:pruning_order, Flowers row (six orderings, 0.50 sequence), `table`, `raw/latex/supplementary.tex`):**
    > (f) Flowers & 9.88 & 11.39 & 8.77 & 8.81 & 11.23 & 10.48 & 10.09 \\\hline
  - **Anchor (Supplementary Material, Table table:lwf_order, CUBS row (per-ordering LwF comparison), `table`, `raw/latex/supplementary.tex`):**
    > (c) CUBS & 26.92 & 29.53 & 27.27 & 31.38 & 34.16 & 33.24 & 30.42 \\\hline
  - **Anchor (Supplementary Material, Table table:lwf_order, Stanford Cars row (per-ordering LwF comparison), `table`, `raw/latex/supplementary.tex`):**
    > (s) Stanford Cars & 28.16 & 27.68 & 22.20 & 18.28 & 23.84 & 17.67 & 22.97 \\\hline
  - **Anchor (Supplementary Material, Effect of task ordering on performance, sentence after Table table:lwf_order, `appendix`, `raw/latex/supplementary.tex`):**
    > Our pruning-based approach outperforms LwF in all the cases.
  - **Verification Command (`analysis`):** `python3 - << 'PY'
orderings = ["sfc", "scf", "fsc", "fcs", "csf", "cfs"]
pruning_50_supplement = {
    "CUBS": [27.27, 25.59, 27.11, 25.91, 24.57, 23.90],
    "Stanford Cars": [16.01, 15.99, 18.31, 19.98, 18.36, 19.84],
    "Flowers": [9.88, 11.39, 8.77, 8.81, 11.23, 10.48],
}
lwf_supplement = {
    "CUBS": [26.92, 29.53, 27.27, 31.38, 34.16, 33.24],
    "Stanford Cars": [28.16, 27.68, 22.20, 18.28, 23.84, 17.67],
    "Flowers": [13.89, 12.05, 19.22, 18.43, 12.08, 15.60],
}
individual = {"CUBS": 22.57, "Stanford Cars": 13.97, "Flowers": 8.65}
table_average_50 = {"CUBS": 25.72, "Stanford Cars": 18.08, "Flowers": 10.09}
headline_75_gap = {"CUBS": 2.38, "Stanford Cars": 1.78, "Flowers": 1.10}
for name, values in pruning_50_supplement.items():
    mean = sum(values) / len(values)
    print(f"{name}: supplement mean={mean:.4f} vs table 0.50 average={table_average_50[name]:.2f}; range={max(values)-min(values):.2f} pp; worst gap vs Individual={max(values)-individual[name]:.2f} pp; headline 75% average gap={headline_75_gap[name]:.2f} pp")
exceptions = []
for name, values in pruning_50_supplement.items():
    for code, p, l in zip(orderings, values, lwf_supplement[name]):
        if p >= l:
            exceptions.append(f"{name}/{code}: pruning {p:.2f} vs LwF {l:.2f} (LwF-pruning={l-p:.2f})")
print(f"LwF per-ordering exceptions (pruning does not beat LwF): {len(exceptions)} of 18 cells")
for e in exceptions:
    print(" -", e)
print("Scope: supplementary per-ordering tables are explicitly for Pruning 0.50, 0.75, 0.75, not the headline 0.75, 0.75, 0.75 column; no 0.75 per-ordering values are hardcoded above because none are reported.")
PY` (exit `0` — CUBS: supplement mean=25.7250 vs table 0.50 average=25.72; range=3.37 pp; worst gap vs Individual=4.70 pp; headline 75% average gap=2.38 pp | Stanford Cars: supplement mean=18.0817 vs table 0.50 average=18.08; range=3.99 pp; worst gap vs Individual=6.01 pp; headline 75% average gap=1.78 pp | Flowers: supplement mean=10.0933 vs table 0.50 average=10.09; range=2.62 pp; worst gap vs Individual=2.74 pp; headline 75% average gap=1.10 pp | LwF per-ordering exceptions (pruning does not beat LwF): 3 of 18 cells - CUBS/sfc: pruning 27.27 vs LwF 26.92 (LwF-pruning=-0.35); Stanford Cars/fcs: pruning 19.98 vs LwF 18.28 (LwF-pruning=-1.70); Stanford Cars/cfs: pruning 19.84 vs LwF 17.67 (LwF-pruning=-2.17))
- **R4 — `meta_reviewer` (muse-ember-1.1-max):** `DEFENDED` → `CONSENSUS_FLAW`
  - **Rationale:** CONSENSUS_FLAW in the narrowed Round-3 form, not the original broad wording. The Round-2 challenge is correct that averaging is disclosed and that the 0.50,0.75,0.75 sequence does not hide order effects: the main-table caption states the Pruning columns are averages over 18 runs (6 orderings x 3), the Detailed Analysis notes Table table:results is averaged over all orderings, and that analysis and the supplement report order effects for the 50% initial-pruning sequence. The conclusively established flaw is the scope gap for the headline column itself. The prose headline claim is expressly for tasks added to the 75% pruned initial network, with average gaps of only 2.38, 1.78 and 1.10 points versus Individual Networks, yet the only per-ordering evidence provided is explicitly scoped to the other column: the order figure caption says it uses an initial 50% ratio and that the 0.50,0.75,0.75 column reports the average over orderings, and the supplement states its per-ordering table's averaged values correspond to the Pruning: 0.50, 0.75, 0.75 column. No minimum, maximum or six-ordering breakdown for the headline 0.75,0.75,0.75 column is reported in the results text, detailed analysis or supplement. The verified standalone recomputation (hardcoded supplement values, no file reads) shows why the omission is material rather than trivial: for the disclosed 0.50 sequence the six-ordering ranges are 3.37 points for CUBS, 3.99 for Stanford Cars and 2.62 for Flowers, with worst-ordering gaps versus Individual Networks of 4.70, 6.01 and 2.74 points, well above the headline 75% average gaps; and cell-by-cell against the supplement LwF table, pruning fails to beat LwF in 3 of 18 dataset-by-ordering cells (CUBS/sfc by 0.35, Cars/fcs by 1.70 and Cars/cfs by 2.17), contradicting the supplement sentence that it outperforms LwF in all cases for that sequence. A permutation mean therefore cannot by itself establish closeness to a separate network, or consistent superiority to LwF, for the single fixed order a practitioner must actually use, and for the headline 75% column the paper provides no values with which to assess that. That precisely scoped, verified reporting flaw for the headline column is established; the originally implied concealment for the 0.50 sequence is not.
  - **Anchor (Experiments and Results, main fine-grained results table (table:results) caption, `table`, `raw/latex/results.tex`):**
    > The results in the Pruning columns are averaged over 18 runs with varying order of training of the 3 datasets (6 possible orderings, 3 runs per ordering), and those in the LwF column are over 1 run per ordering.
  - **Anchor (Experiments and Results, discussion of the main fine-grained results table (table:results), headline 75% claim, `text`, `raw/latex/results.tex`):**
    > When three tasks are added to the 75\% pruned initial network, we achieve errors
  - **Anchor (Experiments and Results, discussion of the main fine-grained results table (table:results), headline 75% gaps, `text`, `raw/latex/results.tex`):**
    > CUBS, Stanford Cars, and Flowers that are only 2.38\%, 1.78\%, and 1.10\% worse than the Individual Networks best case.
  - **Anchor (Detailed Analysis, Effect of training order, Figure fig:training_order_nobias caption (scope: 50% initial pruning), `text`, `raw/latex/analysis.tex`):**
    > We use an initial pruning ratio of 50\% for the ImageNet-trained VGG-16 and a pruning ratio of 75\% after each dataset is added.
  - **Anchor (Detailed Analysis, Effect of training order, Figure fig:training_order_nobias caption (scope of averaged column), `text`, `raw/latex/analysis.tex`):**
    > 0.50, 0.75, 0.75 pruning column of Table~\ref{table:results} reports the average over orderings.
  - **Anchor (Detailed Analysis, Effect of training order, `text`, `raw/latex/analysis.tex`):**
    > Note that the results reported in Table~\ref{table:results} are averaged over all orderings for a particular dataset.
  - **Anchor (Supplementary Material, Effect of task ordering on performance (scope of per-ordering table), `appendix`, `raw/latex/supplementary.tex`):**
    > The averaged values in the last column correspond to the values under the Pruning: 0.50, 0.75, 0.75 column in Table 2 of the main submission.
  - **Anchor (Supplementary Material, Table table:pruning_order, CUBS row (six orderings, 0.50 sequence), `table`, `raw/latex/supplementary.tex`):**
    > (c) CUBS & 27.27 & 25.59 & 27.11 & 25.91 & 24.57 & 23.90 & 25.72
  - **Anchor (Supplementary Material, Table table:pruning_order, Stanford Cars row (six orderings, 0.50 sequence), `table`, `raw/latex/supplementary.tex`):**
    > (s) Stanford Cars & 16.01 & 15.99 & 18.31 & 19.98 & 18.36 & 19.84 & 18.08
  - **Anchor (Supplementary Material, Table table:pruning_order, Flowers row (six orderings, 0.50 sequence), `table`, `raw/latex/supplementary.tex`):**
    > (f) Flowers & 9.88 & 11.39 & 8.77 & 8.81 & 11.23 & 10.48 & 10.09
  - **Anchor (Supplementary Material, Table table:lwf_order, CUBS row (per-ordering LwF comparison), `table`, `raw/latex/supplementary.tex`):**
    > (c) CUBS & 26.92 & 29.53 & 27.27 & 31.38 & 34.16 & 33.24 & 30.42
  - **Anchor (Supplementary Material, Table table:lwf_order, Stanford Cars row (per-ordering LwF comparison), `table`, `raw/latex/supplementary.tex`):**
    > (s) Stanford Cars & 28.16 & 27.68 & 22.20 & 18.28 & 23.84 & 17.67 & 22.97
  - **Anchor (Supplementary Material, Effect of task ordering on performance, sentence after Table table:lwf_order, `appendix`, `raw/latex/supplementary.tex`):**
    > Our pruning-based approach outperforms LwF in all the cases.
  - **Verification Command (`analysis`):** `python3 - << 'PY'
orderings = ["sfc", "scf", "fsc", "fcs", "csf", "cfs"]
pruning_50_supplement = {
    "CUBS": [27.27, 25.59, 27.11, 25.91, 24.57, 23.90],
    "Stanford Cars": [16.01, 15.99, 18.31, 19.98, 18.36, 19.84],
    "Flowers": [9.88, 11.39, 8.77, 8.81, 11.23, 10.48],
}
lwf_supplement = {
    "CUBS": [26.92, 29.53, 27.27, 31.38, 34.16, 33.24],
    "Stanford Cars": [28.16, 27.68, 22.20, 18.28, 23.84, 17.67],
    "Flowers": [13.89, 12.05, 19.22, 18.43, 12.08, 15.60],
}
individual = {"CUBS": 22.57, "Stanford Cars": 13.97, "Flowers": 8.65}
table_average_50 = {"CUBS": 25.72, "Stanford Cars": 18.08, "Flowers": 10.09}
headline_75_gap = {"CUBS": 2.38, "Stanford Cars": 1.78, "Flowers": 1.10}
for name, values in pruning_50_supplement.items():
    mean = sum(values) / len(values)
    print(f"{name}: supplement mean={mean:.4f} vs table 0.50 average={table_average_50[name]:.2f}; range={max(values)-min(values):.2f} pp; worst gap vs Individual={max(values)-individual[name]:.2f} pp; headline 75% average gap={headline_75_gap[name]:.2f} pp")
exceptions = []
for name, values in pruning_50_supplement.items():
    for code, p, l in zip(orderings, values, lwf_supplement[name]):
        if p >= l:
            exceptions.append(f"{name}/{code}: pruning {p:.2f} vs LwF {l:.2f} (LwF-pruning={l-p:.2f})")
print(f"LwF per-ordering exceptions (pruning does not beat LwF): {len(exceptions)} of 18 cells")
for e in exceptions:
    print(" -", e)
print("Scope: supplementary per-ordering tables are explicitly for Pruning 0.50, 0.75, 0.75, not the headline 0.75, 0.75, 0.75 column; no 0.75 per-ordering values are hardcoded above because none are reported.")
PY` (exit `0` — CUBS: supplement mean=25.7250 vs table 0.50 average=25.72; range=3.37 pp; worst gap vs Individual=4.70 pp; headline 75% average gap=2.38 pp | Stanford Cars: supplement mean=18.0817 vs table 0.50 average=18.08; range=3.99 pp; worst gap vs Individual=6.01 pp; headline 75% average gap=1.78 pp | Flowers: supplement mean=10.0933 vs table 0.50 average=10.09; range=2.62 pp; worst gap vs Individual=2.74 pp; headline 75% average gap=1.10 pp | LwF per-ordering exceptions (pruning does not beat LwF): 3 of 18 cells - CUBS/sfc: pruning 27.27 vs LwF 26.92 (LwF-pruning=-0.35); Stanford Cars/fcs: pruning 19.98 vs LwF 18.28 (LwF-pruning=-1.70); Stanford Cars/cfs: pruning 19.84 vs LwF 17.67 (LwF-pruning=-2.17))

### [MEDIUM] 595 MB size uses ideal bit-packed masks, not the stated practical byte storage (`tkt_e77c2bb9a61b`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The table's 595 MB is only 33 MB above the 562 MB classifier-only model, which matches an ideal packed mask: with four tasks, 2 bits per parameter for about 134 million parameters is 33.5 MB. But the paper's own practical-storage note says masks are stored as PyTorch ByteTensors (1 byte each) because arbitrary-precision storage is not supported. Even under the most favourable byte interpretation — one byte per parameter for a combined code — the mask alone is 134 MB and the total is at least 696 MB, at least 101 MB more than the table reports (more if a byte mask is stored per task). The qualitative claim of being much smaller than 2,173 MB of separate networks survives (about 3.1 times smaller rather than 3.65 times), but the exact 595 MB and 'only 33 MB larger' figures describe the idealised packed size, not the storage the paper says is used in practice.

**Evidence Anchors:**
- **Location:** Experiments and Results, main fine-grained results table (table:results), size row (`table`, file `raw/latex/results.tex`)
> \# Models (Size) & 1 (562 MB) & 1 (562 MB) & 1 (595 MB) & 1 (595 MB) & {4 (2,173 MB)}
- **Location:** Experiments and Results, discussion of the main fine-grained results table (table:results) (`text`, file `raw/latex/results.tex`)
> our pruning-based model is much smaller than training separate networks per task (595 MB v/s 2,173 MB), and is only 33 MB larger than the classifier-only baseline.
- **Location:** Approach, Pruning Procedure (mask storage overhead) (`text`, file `raw/latex/approach.tex`)
> Thus, we need at most $\log_2(N)$ bits to encode the mask per parameter, instead of 1 bit per task, per parameter.
- **Location:** Approach, Pruning Procedure (mask storage overhead), footnote on practical mask storage (`text`, file `raw/latex/approach.tex`)
> In practice, we store masks inside a PyTorch ByteTensor (1 byte = 8 bits) due to lack of support for arbitrary-precision storage.
- **Location:** Detailed Analysis, Effect of training order (parameter count for the mask calculation) (`text`, file `raw/latex/analysis.tex`)
> The layers from \texttt{conv1\_1} to \texttt{fc\_7} contain around 134 M parameters.

**Math / Logic Trace:**

Table overhead: 595-562=33 MB. Ideal packed mask for 4 tasks: log2(4)=2 bits per parameter, so 134,000,000 x 2 bits = 33.5 MB, matching the table. Stated practical storage: 1 byte per parameter gives 134,000,000 bytes = 134 MB, so the most favourable practical total is 562+134=696 MB, an undercount of at least 696-595=101 MB. Size ratios: claimed 2173/595=3.65x versus byte-case 2173/696=3.12x.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The table's 595 MB is only 33 MB above the 562 MB classifier-only model, which matches an ideal packed mask: with four tasks, 2 bits per parameter for about 134 million parameters is 33.5 MB. But the paper's own practical-storage note says masks are stored as PyTorch ByteTensors (1 byte each) because arbitrary-precision storage is not supported. Even under the most favourable byte interpretation — one byte per parameter for a combined code — the mask alone is 134 MB and the total is at least 696 MB, at least 101 MB more than the table reports (more if a byte mask is stored per task). The qualitative claim of being much smaller than 2,173 MB of separate networks survives (about 3.1 times smaller rather than 3.65 times), but the exact 595 MB and 'only 33 MB larger' figures describe the idealised packed size, not the storage the paper says is used in practice.
  - **Anchor (Experiments and Results, main fine-grained results table (table:results), size row, `table`, `raw/latex/results.tex`):**
    > \# Models (Size) & 1 (562 MB) & 1 (562 MB) & 1 (595 MB) & 1 (595 MB) & {4 (2,173 MB)}
  - **Anchor (Experiments and Results, discussion of the main fine-grained results table (table:results), `text`, `raw/latex/results.tex`):**
    > our pruning-based model is much smaller than training separate networks per task (595 MB v/s 2,173 MB), and is only 33 MB larger than the classifier-only baseline.
  - **Anchor (Approach, Pruning Procedure (mask storage overhead), `text`, `raw/latex/approach.tex`):**
    > Thus, we need at most $\log_2(N)$ bits to encode the mask per parameter, instead of 1 bit per task, per parameter.
  - **Anchor (Approach, Pruning Procedure (mask storage overhead), footnote on practical mask storage, `text`, `raw/latex/approach.tex`):**
    > In practice, we store masks inside a PyTorch ByteTensor (1 byte = 8 bits) due to lack of support for arbitrary-precision storage.
  - **Anchor (Detailed Analysis, Effect of training order (parameter count for the mask calculation), `text`, `raw/latex/analysis.tex`):**
    > The layers from \texttt{conv1\_1} to \texttt{fc\_7} contain around 134 M parameters.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified. The table overhead 595-562=33 MB matches the ideal packed mask: log2(4)=2 bits per parameter for about 134 million parameters is 33.5 MB, and the text presents 595 MB and 'only 33 MB larger' as the model size. The paper's own footnote states that in practice masks are stored in a PyTorch ByteTensor (1 byte each) because arbitrary-precision storage is not supported. Even on the most favourable byte interpretation (one combined byte code per parameter) the mask is 134 MB, giving at least 562+134=696 MB, an undercount of at least 101 MB versus the table; per-task byte masks would be larger. The qualitative claim of being much smaller than 2,173 MB survives (about 3.1x rather than 3.65x), but the exact 595 MB and 33 MB figures describe the idealised packed size, not the stated practical storage. No discussion, appendix or supplementary note defends the table figure as a practical size.
  - **Anchor (Experiments and Results, main fine-grained results table (table:results), size row, `table`, `raw/latex/results.tex`):**
    > \# Models (Size) & 1 (562 MB) & 1 (562 MB) & 1 (595 MB) & 1 (595 MB) & {4 (2,173 MB)}
  - **Anchor (Experiments and Results, discussion of the main fine-grained results table (table:results), `text`, `raw/latex/results.tex`):**
    > our pruning-based model is much smaller than training separate networks per task (595 MB v/s 2,173 MB), and is only 33 MB larger than the classifier-only baseline.
  - **Anchor (Approach, Pruning Procedure (mask storage overhead), `text`, `raw/latex/approach.tex`):**
    > Thus, we need at most $\log_2(N)$ bits to encode the mask per parameter, instead of 1 bit per task, per parameter.
  - **Anchor (Approach, Pruning Procedure (mask storage overhead), footnote on practical mask storage, `footnote`, `raw/latex/approach.tex`):**
    > In practice, we store masks inside a PyTorch ByteTensor (1 byte = 8 bits) due to lack of support for arbitrary-precision storage.
  - **Anchor (Detailed Analysis, Effect of training order (parameter count for the mask calculation), `text`, `raw/latex/analysis.tex`):**
    > The layers from \texttt{conv1\_1} to \texttt{fc\_7} contain around 134 M parameters.

### [LOW] Main-text reductions versus Classifier Only do not match the main results table (`tkt_832380271388`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The sentence is tied to the 75% pruned network and claims error reductions versus Classifier Only of 11.04, 30.41 and 10.41 for CUBS, Stanford Cars and Flowers (these are percentage-point differences, despite the percent signs). Subtracting the table's 75% pruning column from Classifier Only instead gives 11.81, 40.67 and 10.75 points. The CUBS and Flowers claimed values match the 50% column, and the Cars value matches neither column (the 50% difference is 38.34 points). The mistake understates the gains in the table, so it does not invent superiority over Classifier Only, but the paragraph's improvement numbers are wrong and appear stale relative to the table.

**Evidence Anchors:**
- **Location:** Experiments and Results, discussion of the main fine-grained results table (table:results) (`text`, file `raw/latex/results.tex`)
> When three tasks are added to the 75\% pruned initial network, we achieve errors
- **Location:** Experiments and Results, discussion of the main fine-grained results table (table:results) (`text`, file `raw/latex/results.tex`)
> At the same time, the errors are reduced by 11.04\%, 30.41\%, and 10.41\% compared to the Classifier Only baseline.
- **Location:** Experiments and Results, main fine-grained results table (table:results), CUBS row (`table`, file `raw/latex/results.tex`)
> CUBS & 36.76 & 30.42 & 25.72 & 24.95 & 22.57 \\\hline
- **Location:** Experiments and Results, main fine-grained results table (table:results), Stanford Cars row (`table`, file `raw/latex/results.tex`)
> Stanford Cars & 56.42 & 22.97 & 18.08 & 15.75 & 13.97 \\\hline
- **Location:** Experiments and Results, main fine-grained results table (table:results), Flowers row (`table`, file `raw/latex/results.tex`)
> Flowers & 20.50 & 15.21 & 10.09 & 9.75 & 8.65 \\\hline\hline

**Math / Logic Trace:**

Classifier Only minus Pruning: CUBS 36.76-24.95=11.81 (50% column: 36.76-25.72=11.04, the claimed value); Stanford Cars 56.42-15.75=40.67 (50% column: 56.42-18.08=38.34; claimed 30.41 matches neither, 10.26 points below the 75% table difference); Flowers 20.50-9.75=10.75 (50% column: 20.50-10.09=10.41, the claimed value). No relative-percent interpretation fits all three either, since the claimed CUBS and Flowers values are exactly the 50%-column point differences.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The sentence is tied to the 75% pruned network and claims error reductions versus Classifier Only of 11.04, 30.41 and 10.41 for CUBS, Stanford Cars and Flowers (these are percentage-point differences, despite the percent signs). Subtracting the table's 75% pruning column from Classifier Only instead gives 11.81, 40.67 and 10.75 points. The CUBS and Flowers claimed values match the 50% column, and the Cars value matches neither column (the 50% difference is 38.34 points). The mistake understates the gains in the table, so it does not invent superiority over Classifier Only, but the paragraph's improvement numbers are wrong and appear stale relative to the table.
  - **Anchor (Experiments and Results, discussion of the main fine-grained results table (table:results), `text`, `raw/latex/results.tex`):**
    > When three tasks are added to the 75\% pruned initial network, we achieve errors
  - **Anchor (Experiments and Results, discussion of the main fine-grained results table (table:results), `text`, `raw/latex/results.tex`):**
    > At the same time, the errors are reduced by 11.04\%, 30.41\%, and 10.41\% compared to the Classifier Only baseline.
  - **Anchor (Experiments and Results, main fine-grained results table (table:results), CUBS row, `table`, `raw/latex/results.tex`):**
    > CUBS & 36.76 & 30.42 & 25.72 & 24.95 & 22.57 \\\hline
  - **Anchor (Experiments and Results, main fine-grained results table (table:results), Stanford Cars row, `table`, `raw/latex/results.tex`):**
    > Stanford Cars & 56.42 & 22.97 & 18.08 & 15.75 & 13.97 \\\hline
  - **Anchor (Experiments and Results, main fine-grained results table (table:results), Flowers row, `table`, `raw/latex/results.tex`):**
    > Flowers & 20.50 & 15.21 & 10.09 & 9.75 & 8.65 \\\hline\hline
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against the main results table. The sentence is explicitly tied to the 75% pruned initial network, but Classifier Only minus the table's 75% pruning column is CUBS 36.76-24.95=11.81, Stanford Cars 56.42-15.75=40.67, and Flowers 20.50-9.75=10.75 points, not the claimed 11.04, 30.41 and 10.41. The claimed CUBS and Flowers values match the 50% column instead (36.76-25.72=11.04; 20.50-10.09=10.41), and the Cars value matches neither column (50% difference is 38.34). No footnote, appendix, discussion or supplementary note in the workspace explains or corrects this. The error understates the gains, so it does not invent superiority over Classifier Only, but the paragraph numbers are wrong and appear stale relative to the table.
  - **Anchor (Experiments and Results, discussion of the main fine-grained results table (table:results), `text`, `raw/latex/results.tex`):**
    > When three tasks are added to the 75\% pruned initial network, we achieve errors
  - **Anchor (Experiments and Results, discussion of the main fine-grained results table (table:results), `text`, `raw/latex/results.tex`):**
    > At the same time, the errors are reduced by 11.04\%, 30.41\%, and 10.41\% compared to the Classifier Only baseline.
  - **Anchor (Experiments and Results, main fine-grained results table (table:results), CUBS row, `table`, `raw/latex/results.tex`):**
    > CUBS & 36.76 & 30.42 & 25.72 & 24.95 & 22.57 \\\hline
  - **Anchor (Experiments and Results, main fine-grained results table (table:results), Stanford Cars row, `table`, `raw/latex/results.tex`):**
    > Stanford Cars & 56.42 & 22.97 & 18.08 & 15.75 & 13.97 \\\hline
  - **Anchor (Experiments and Results, main fine-grained results table (table:results), Flowers row, `table`, `raw/latex/results.tex`):**
    > Flowers & 20.50 & 15.21 & 10.09 & 9.75 & 8.65 \\\hline\hline


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (3)

### [MEDIUM] Joint-training comparison for Places365 highlights only ImageNet, where joint training is worse (`tkt_f8cd3056e8ad`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The introduction claims overall superiority to joint training for Places365, and the results text contrasts the methods only on ImageNet, where the jointly trained network is much worse (33.49% top-1 error versus 30.87% for the 75% pruned network). The same table shows the opposite ordering on Places365 itself: the jointly trained network has lower top-1 error than the pruned network (45.98% versus 46.99%) and lower top-5 error (15.59% versus 16.24%), and it is also slightly better than the individual Places365 network on both measures. Averaging the two tasks equally still favours pruning (by about 0.81 points top-1 and 0.34 points top-5), but the paper gives no task weighting, so an unqualified superiority claim is unsupported: on the newly added Places365 task, joint training wins. The close-to-individual Places365 result and the smaller ImageNet loss than joint training remain, so this distorts the comparison rather than overturning the main Places365 numbers.

**Evidence Anchors:**
- **Location:** Introduction, claim of superiority to joint training for Places365 (`text`, file `raw/latex/introduction.tex`)
> We also show that our method is superior to joint training when adding the large-scale Places365
- **Location:** Experiments and Results, Adding another large-scale dataset task paragraph (`text`, file `raw/latex/results.tex`)
> we achieve top-1 error within 0.64\% and top-5 error within 0.10\% of an individually trained network.
- **Location:** Experiments and Results, Adding another large-scale dataset task paragraph (`text`, file `raw/latex/results.tex`)
> By contrast, the jointly trained baseline obtains performance much worse than an individual network for ImageNet (33.49\% v/s 28.42\% top-1 error).
- **Location:** Experiments and Results, Places365 results table (table:results_places), ImageNet row (`table`, file `raw/latex/results.tex`)
> \multirow{2}{*}{ImageNet} & 33.49 & 29.33 & 30.87 & 28.42
- **Location:** Experiments and Results, Places365 results table (table:results_places), Places365 row (`table`, file `raw/latex/results.tex`)
> \multirow{2}{*}{Places365} & 45.98 & 47.44 & 46.99 & 46.35
- **Location:** Experiments and Results, Places365 results table (table:results_places), top-5 row (`table`, file `raw/latex/results.tex`)
> & (15.59) & (16.67) & (16.24) & (16.14)

**Math / Logic Trace:**

Places365 top-1: pruning minus joint = 46.99-45.98 = +1.01 points (joint better); top-5: 16.24-15.59 = +0.65 points (joint better). ImageNet top-1: 30.87-33.49 = -2.62 points (pruning better); top-5: 10.93-12.25 = -1.32 points (pruning better). Equal-weight means: top-1 joint (33.49+45.98)/2 = 39.735 versus pruning (30.87+46.99)/2 = 38.930, a 0.805-point pruning advantage on average; top-5 joint 13.920 versus pruning 13.585, a 0.335-point advantage. The sign therefore depends on the task, and no weighting in the paper turns the Places365-task loss into a win.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The introduction claims overall superiority to joint training for Places365, and the results text contrasts the methods only on ImageNet, where the jointly trained network is much worse (33.49% top-1 error versus 30.87% for the 75% pruned network). The same table shows the opposite ordering on Places365 itself: the jointly trained network has lower top-1 error than the pruned network (45.98% versus 46.99%) and lower top-5 error (15.59% versus 16.24%), and it is also slightly better than the individual Places365 network on both measures. Averaging the two tasks equally still favours pruning (by about 0.81 points top-1 and 0.34 points top-5), but the paper gives no task weighting, so an unqualified superiority claim is unsupported: on the newly added Places365 task, joint training wins. The close-to-individual Places365 result and the smaller ImageNet loss than joint training remain, so this distorts the comparison rather than overturning the main Places365 numbers.
  - **Anchor (Introduction, claim of superiority to joint training for Places365, `text`, `raw/latex/introduction.tex`):**
    > We also show that our method is superior to joint training when adding the large-scale Places365
  - **Anchor (Experiments and Results, Adding another large-scale dataset task paragraph, `text`, `raw/latex/results.tex`):**
    > we achieve top-1 error within 0.64\% and top-5 error within 0.10\% of an individually trained network.
  - **Anchor (Experiments and Results, Adding another large-scale dataset task paragraph, `text`, `raw/latex/results.tex`):**
    > By contrast, the jointly trained baseline obtains performance much worse than an individual network for ImageNet (33.49\% v/s 28.42\% top-1 error).
  - **Anchor (Experiments and Results, Places365 results table (table:results_places), ImageNet row, `table`, `raw/latex/results.tex`):**
    > \multirow{2}{*}{ImageNet} & 33.49 & 29.33 & 30.87 & 28.42
  - **Anchor (Experiments and Results, Places365 results table (table:results_places), Places365 row, `table`, `raw/latex/results.tex`):**
    > \multirow{2}{*}{Places365} & 45.98 & 47.44 & 46.99 & 46.35
  - **Anchor (Experiments and Results, Places365 results table (table:results_places), top-5 row, `table`, `raw/latex/results.tex`):**
    > & (15.59) & (16.67) & (16.24) & (16.14)

### [MEDIUM] Places365 and other-architecture sizes use ideal packed masks, not stated byte storage (`tkt_2dae0f3ecffe`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Places365 table lists one pruned model as 576 MB, only 17 MB above the 559 MB joint model, and the additional-networks table lists pruning sizes of 595 MB for VGG-16-BN, 112 MB for ResNet-50 and 36 MB for DenseNet-121. Those overheads match the ideal encoding the paper describes (1 bit per parameter for two tasks, 2 bits for four tasks), not the practical storage stated in the paper's own note, namely one byte per mask element because arbitrary-precision packing is not supported. Even on the most favourable byte interpretation, one combined byte per parameter, the Places365 model would be at least about 693 MB rather than 576 MB, VGG-16-BN at least about 696 MB rather than 595 MB, ResNet-50 at least about 131 MB rather than 112 MB, and DenseNet-121 at least about 41 MB rather than 36 MB. The packed models would still be much smaller than separate networks, so the qualitative size advantage survives, but the exact sizes in these two tables describe idealised packing rather than the storage the paper says is used in practice.

**Evidence Anchors:**
- **Location:** Experiments and Results, Places365 results table (table:results_places), size row (`table`, file `raw/latex/results.tex`)
> \# Models (Size) & 1 (559 MB) & 1 (576 MB) & 1 (576 MB) & {2 (1,096 MB)}
- **Location:** Experiments and Results, additional-networks table (table:other_results), VGG-16-BN size row (`table`, file `raw/latex/results.tex`)
> Size & 562 MB & 595 MB & 2,173 MB
- **Location:** Experiments and Results, additional-networks table (table:other_results), ResNet-50 size row (`table`, file `raw/latex/results.tex`)
> Size & 107 MB & 112 MB & 389 MB
- **Location:** Experiments and Results, additional-networks table (table:other_results), DenseNet-121 size row (`table`, file `raw/latex/results.tex`)
> Size & 34 MB & 36 MB & 119 MB
- **Location:** Approach, Pruning Procedure (mask storage overhead) (`text`, file `raw/latex/approach.tex`)
> Thus, we need at most $\log_2(N)$ bits to encode the mask per parameter, instead of 1 bit per task, per parameter.
- **Location:** Approach, Pruning Procedure (mask storage overhead) (`text`, file `raw/latex/approach.tex`)
> The overhead for adding one and three tasks to the initial ImageNet-trained VGG-16 network (\texttt{conv1\_1} to \texttt{fc\_7}) of size 537 MB is only $\sim$17 MB and $\sim$34 MB, respectively.
- **Location:** Approach, Pruning Procedure (mask storage overhead) (`text`, file `raw/latex/approach.tex`)
> as a typical parameter is represented using 4 bytes, or 32 bits.
- **Location:** Approach, Pruning Procedure (mask storage overhead), footnote on practical mask storage (`footnote`, file `raw/latex/approach.tex`)
> In practice, we store masks inside a PyTorch ByteTensor (1 byte = 8 bits) due to lack of support for arbitrary-precision storage.
- **Location:** Detailed Analysis, Effect of training order (parameter count for the mask calculation) (`text`, file `raw/latex/analysis.tex`)
> The layers from \texttt{conv1\_1} to \texttt{fc\_7} contain around 134 M parameters.

**Math / Logic Trace:**

VGG-16 trunk is 537 MB (about 134 million parameters at 4 bytes each). Places365: ideal 1-bit mask = 537/32 = 16.78 MB, matching the table overhead 576-559 = 17 MB; byte mask = 537/4 = 134.25 MB, so practical total is at least 559+134.25 = 693.25 MB, an undercount of at least 117.25 MB. For four-task architectures a trunk can be recovered from the published sizes as (individual total - classifier-only size)/3: VGG-16-BN (2173-562)/3 = 537 MB, ResNet-50 (389-107)/3 = 94 MB, DenseNet-121 (119-34)/3 = 28.33 MB. Ideal 2-bit masks are trunk*2/32 (33.56, 5.88 and 1.77 MB, matching the displayed rounded overheads); byte masks are trunk/4 (134.25, 23.50 and 7.08 MB), giving practical totals of at least 696.25, 130.50 and 41.08 MB versus table values 595, 112 and 36 MB.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Places365 table lists one pruned model as 576 MB, only 17 MB above the 559 MB joint model, and the additional-networks table lists pruning sizes of 595 MB for VGG-16-BN, 112 MB for ResNet-50 and 36 MB for DenseNet-121. Those overheads match the ideal encoding the paper describes (1 bit per parameter for two tasks, 2 bits for four tasks), not the practical storage stated in the paper's own note, namely one byte per mask element because arbitrary-precision packing is not supported. Even on the most favourable byte interpretation, one combined byte per parameter, the Places365 model would be at least about 693 MB rather than 576 MB, VGG-16-BN at least about 696 MB rather than 595 MB, ResNet-50 at least about 131 MB rather than 112 MB, and DenseNet-121 at least about 41 MB rather than 36 MB. The packed models would still be much smaller than separate networks, so the qualitative size advantage survives, but the exact sizes in these two tables describe idealised packing rather than the storage the paper says is used in practice.
  - **Anchor (Experiments and Results, Places365 results table (table:results_places), size row, `table`, `raw/latex/results.tex`):**
    > \# Models (Size) & 1 (559 MB) & 1 (576 MB) & 1 (576 MB) & {2 (1,096 MB)}
  - **Anchor (Experiments and Results, additional-networks table (table:other_results), VGG-16-BN size row, `table`, `raw/latex/results.tex`):**
    > Size & 562 MB & 595 MB & 2,173 MB
  - **Anchor (Experiments and Results, additional-networks table (table:other_results), ResNet-50 size row, `table`, `raw/latex/results.tex`):**
    > Size & 107 MB & 112 MB & 389 MB
  - **Anchor (Experiments and Results, additional-networks table (table:other_results), DenseNet-121 size row, `table`, `raw/latex/results.tex`):**
    > Size & 34 MB & 36 MB & 119 MB
  - **Anchor (Approach, Pruning Procedure (mask storage overhead), `text`, `raw/latex/approach.tex`):**
    > Thus, we need at most $\log_2(N)$ bits to encode the mask per parameter, instead of 1 bit per task, per parameter.
  - **Anchor (Approach, Pruning Procedure (mask storage overhead), `text`, `raw/latex/approach.tex`):**
    > The overhead for adding one and three tasks to the initial ImageNet-trained VGG-16 network (\texttt{conv1\_1} to \texttt{fc\_7}) of size 537 MB is only $\sim$17 MB and $\sim$34 MB, respectively.
  - **Anchor (Approach, Pruning Procedure (mask storage overhead), `text`, `raw/latex/approach.tex`):**
    > as a typical parameter is represented using 4 bytes, or 32 bits.
  - **Anchor (Approach, Pruning Procedure (mask storage overhead), footnote on practical mask storage, `footnote`, `raw/latex/approach.tex`):**
    > In practice, we store masks inside a PyTorch ByteTensor (1 byte = 8 bits) due to lack of support for arbitrary-precision storage.
  - **Anchor (Detailed Analysis, Effect of training order (parameter count for the mask calculation), `text`, `raw/latex/analysis.tex`):**
    > The layers from \texttt{conv1\_1} to \texttt{fc\_7} contain around 134 M parameters.

### [LOW] Three of twelve other-architecture results are more than 2 points from separate networks (`tkt_39e58027a18a`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** For the three additional architectures the text says errors are within 1-2% of one network per task in almost all cases. Subtracting the individual-network error from the pruning error for all twelve architecture-by-dataset combinations gives nine cases within 2 points (including two Flowers cases where pruning is better than a separate network) and three cases above 2 points: VGG-16-BN on CUBS is 2.06 points worse, DenseNet-121 on CUBS is 2.12 points worse, and DenseNet-121 on Stanford Cars is 2.40 points worse. The accurate statement is nine of twelve within 2 points, with a largest gap of 2.40 points. Because every gap is still within 2.40 points, this wording error does not overturn the conclusion that the method transfers to these architectures; it only overstates the closeness.

**Evidence Anchors:**
- **Location:** Experiments and Results, Extension to other networks paragraph (`text`, file `raw/latex/results.tex`)
> In almost all cases, we obtain errors within 1-2\% of the best case scenario of one network per task.
- **Location:** Experiments and Results, additional-networks table (table:other_results), VGG-16-BN ImageNet row (`table`, file `raw/latex/results.tex`)
> \multirow{2}{*}{ImageNet} & 26.63 & 27.18 & 26.63
- **Location:** Experiments and Results, additional-networks table (table:other_results), VGG-16-BN CUBS row (`table`, file `raw/latex/results.tex`)
> CUBS & 35.26 & 21.89 & 19.83
- **Location:** Experiments and Results, additional-networks table (table:other_results), VGG-16-BN Stanford Cars row (`table`, file `raw/latex/results.tex`)
> Stanford Cars & 57.21 & 14.57 & 13.29
- **Location:** Experiments and Results, additional-networks table (table:other_results), VGG-16-BN Flowers row (`table`, file `raw/latex/results.tex`)
> Flowers & 21.79 & 7.45 & 6.04
- **Location:** Experiments and Results, additional-networks table (table:other_results), ResNet-50 ImageNet row (`table`, file `raw/latex/results.tex`)
> \multirow{2}{*}{ImageNet} & 23.84 & 24.29 & 23.84
- **Location:** Experiments and Results, additional-networks table (table:other_results), ResNet-50 CUBS row (`table`, file `raw/latex/results.tex`)
> CUBS & 34.83 & 21.13 & 19.56
- **Location:** Experiments and Results, additional-networks table (table:other_results), ResNet-50 Stanford Cars row (`table`, file `raw/latex/results.tex`)
> Stanford Cars & 58.15 & 13.75 & 12.99
- **Location:** Experiments and Results, additional-networks table (table:other_results), ResNet-50 Flowers row (`table`, file `raw/latex/results.tex`)
> Flowers & 18.53 & 7.10 & 8.50
- **Location:** Experiments and Results, additional-networks table (table:other_results), DenseNet-121 ImageNet row (`table`, file `raw/latex/results.tex`)
> \multirow{2}{*}{ImageNet} & 25.56 & 25.60 & 25.56
- **Location:** Experiments and Results, additional-networks table (table:other_results), DenseNet-121 CUBS row (`table`, file `raw/latex/results.tex`)
> CUBS & 28.88 & 21.84 & 19.72
- **Location:** Experiments and Results, additional-networks table (table:other_results), DenseNet-121 Stanford Cars row (`table`, file `raw/latex/results.tex`)
> Stanford Cars & 47.65 & 15.55 & 13.15
- **Location:** Experiments and Results, additional-networks table (table:other_results), DenseNet-121 Flowers row (`table`, file `raw/latex/results.tex`)
> Flowers & 17.12 & 7.71 & 8.02

**Math / Logic Trace:**

Pruning minus individual: VGG-16-BN ImageNet 27.18-26.63=0.55, CUBS 21.89-19.83=2.06, Cars 14.57-13.29=1.28, Flowers 7.45-6.04=1.41; ResNet-50 ImageNet 24.29-23.84=0.45, CUBS 21.13-19.56=1.57, Cars 13.75-12.99=0.76, Flowers 7.10-8.50=-1.40; DenseNet-121 ImageNet 25.60-25.56=0.04, CUBS 21.84-19.72=2.12, Cars 15.55-13.15=2.40, Flowers 7.71-8.02=-0.31. Hence 9 of 12 are at most 2.00 points and 3 exceed that bound.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** For the three additional architectures the text says errors are within 1-2% of one network per task in almost all cases. Subtracting the individual-network error from the pruning error for all twelve architecture-by-dataset combinations gives nine cases within 2 points (including two Flowers cases where pruning is better than a separate network) and three cases above 2 points: VGG-16-BN on CUBS is 2.06 points worse, DenseNet-121 on CUBS is 2.12 points worse, and DenseNet-121 on Stanford Cars is 2.40 points worse. The accurate statement is nine of twelve within 2 points, with a largest gap of 2.40 points. Because every gap is still within 2.40 points, this wording error does not overturn the conclusion that the method transfers to these architectures; it only overstates the closeness.
  - **Anchor (Experiments and Results, Extension to other networks paragraph, `text`, `raw/latex/results.tex`):**
    > In almost all cases, we obtain errors within 1-2\% of the best case scenario of one network per task.
  - **Anchor (Experiments and Results, additional-networks table (table:other_results), VGG-16-BN ImageNet row, `table`, `raw/latex/results.tex`):**
    > \multirow{2}{*}{ImageNet} & 26.63 & 27.18 & 26.63
  - **Anchor (Experiments and Results, additional-networks table (table:other_results), VGG-16-BN CUBS row, `table`, `raw/latex/results.tex`):**
    > CUBS & 35.26 & 21.89 & 19.83
  - **Anchor (Experiments and Results, additional-networks table (table:other_results), VGG-16-BN Stanford Cars row, `table`, `raw/latex/results.tex`):**
    > Stanford Cars & 57.21 & 14.57 & 13.29
  - **Anchor (Experiments and Results, additional-networks table (table:other_results), VGG-16-BN Flowers row, `table`, `raw/latex/results.tex`):**
    > Flowers & 21.79 & 7.45 & 6.04
  - **Anchor (Experiments and Results, additional-networks table (table:other_results), ResNet-50 ImageNet row, `table`, `raw/latex/results.tex`):**
    > \multirow{2}{*}{ImageNet} & 23.84 & 24.29 & 23.84
  - **Anchor (Experiments and Results, additional-networks table (table:other_results), ResNet-50 CUBS row, `table`, `raw/latex/results.tex`):**
    > CUBS & 34.83 & 21.13 & 19.56
  - **Anchor (Experiments and Results, additional-networks table (table:other_results), ResNet-50 Stanford Cars row, `table`, `raw/latex/results.tex`):**
    > Stanford Cars & 58.15 & 13.75 & 12.99
  - **Anchor (Experiments and Results, additional-networks table (table:other_results), ResNet-50 Flowers row, `table`, `raw/latex/results.tex`):**
    > Flowers & 18.53 & 7.10 & 8.50
  - **Anchor (Experiments and Results, additional-networks table (table:other_results), DenseNet-121 ImageNet row, `table`, `raw/latex/results.tex`):**
    > \multirow{2}{*}{ImageNet} & 25.56 & 25.60 & 25.56
  - **Anchor (Experiments and Results, additional-networks table (table:other_results), DenseNet-121 CUBS row, `table`, `raw/latex/results.tex`):**
    > CUBS & 28.88 & 21.84 & 19.72
  - **Anchor (Experiments and Results, additional-networks table (table:other_results), DenseNet-121 Stanford Cars row, `table`, `raw/latex/results.tex`):**
    > Stanford Cars & 47.65 & 15.55 & 13.15
  - **Anchor (Experiments and Results, additional-networks table (table:other_results), DenseNet-121 Flowers row, `table`, `raw/latex/results.tex`):**
    > Flowers & 17.12 & 7.71 & 8.02


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
