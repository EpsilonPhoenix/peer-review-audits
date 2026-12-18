# Audit Report: Robust fine-tuning of zero-shot models

## Executive Summary

- **Paper ID:** `arxiv_2109_01903_4889b69cbb`
- **Status:** `in_review`
- **Authors:** Mitchell Wortsman, Gabriel Ilharco, Jong Wook Kim, Mike Li, Simon Kornblith, Rebecca Roelofs, Raphael Gontijo-Lopes, Hannaneh Hajishirzi, Ali Farhadi, Hongseok Namkoong, Ludwig Schmidt
- **Year:** 2021
- **Venue:** IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings - IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/cvpr52688.2022.00780`
- **arXiv ID:** `2109.01903`
- **Paper Type:** `methodological`
- **Identification Strategy:** Controlled benchmark model comparison: zero-shot vs standard fine-tuning (end-to-end and linear-classifier) vs WiSE-FT weight-space interpolation between zero-shot and fine-tuned weights, sweeping mixing coefficient alpha (fixed alpha=0.5 and per-dataset/column optimal alpha) and evaluating accuracy on reference and distribution-shifted test sets; no DiD/IV/RCT/RDD causal-identification design
- **Generated At:** 2026-12-18 02:08:42 UTC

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

- **`C1`** [Abstract; Results, 'Main results: ImageNet and associated distribution shifts'; Table 1 (table_1)] (Tables: table_1, table_4, table_5): For CLIP ViT-L/14@336px on ImageNet and its five derived shifts (IN-V2, IN-R, IN-Sketch, ObjectNet, IN-A), end-to-end WiSE-FT at alpha=0.5 raises mean shift accuracy from 68.6% under standard end-to-end fine-tuning to 76.9% (+8.3 pp) while raising ImageNet accuracy from 86.2% to 86.8% (+0.6 pp); it also exceeds the zero-shot PyTorch model (73.4% mean shifts, 76.6% ImageNet) and the Radford et al. fine-tuned linear classifier (71.8% mean shifts).
  > Compared to standard fine-tuning, WiSE-FT provides large accuracy improvements under distribution shift, while preserving high accuracy on the target distribution.
- **`C2`** [Results, 'Robustness on additional distribution shifts'; Appendix Table 9 / parsed table_6] (Tables: table_6): On six further distribution shifts, WiSE-FT at alpha=0.5 improves the shifted-distribution metric over standard fine-tuning by 3.5 pp (WILDS-FMoW worst-region OOD accuracy, 46.0 to 49.5), 6.2 pp (WILDS-iWildCam OOD macro F1, 39.9 to 46.1), 1.7 pp (CIFAR-10.1 top-1, 95.9 to 97.6), 2.1 pp (CIFAR-10.2 top-1, 91.3 to 93.4), 9.0 pp (ImageNet-Vid-Robust pm-0, 86.5 to 95.5), and 23.2 pp (YTBB-Robust pm-0, 66.5 to 89.7), with the WILDS-FMoW reference (ID) accuracy falling by only 0.3 pp (73.3 to 73.0).
  > Concretely, WiSE-FT ($\alpha{=}0.5$) improves performance under distribution shift by 3.5, 6.2, 1.7, 2.1, 9.0 and 23.2 pp relative to the fine-tuned solution while decreasing performance on the reference distribution by at most 0.3 pp (accuracy on the reference distribution often improves).
- **`C3`** [Results, 'Accuracy gains on reference distributions'; Table 2 (table_2)] (Tables: table_2): Beyond robustness, end-to-end WiSE-FT at alpha=0.5 improves reference-distribution accuracy over standard fine-tuning on all seven transfer datasets reported (ImageNet 86.2 to 86.8, CIFAR-10 98.6 to 99.3, CIFAR-100 92.2 to 93.3, Stanford Cars 91.6 to 93.3, Describable Textures 81.9 to 84.6, SUN397 80.7 to 83.2, Food-101 94.4 to 96.1), which the authors summarise as a 4 to 49% reduction in relative error.
  > WiSE-FT reduces relative error by 4 to 49%.
- **`C4`** [Results, 'Beyond CLIP'; Appendix tables table_8 and table_12] (Tables: table_8, table_12): WiSE-FT generalises beyond CLIP to BASIC-L: at alpha=0.5 it improves mean accuracy over the five ImageNet-derived shifts by over 7 pp versus the fine-tuned BASIC-L model (76.3% to 83.4%, +7.1 pp) while improving ImageNet accuracy by 0.4 pp (87.5% to 87.9%); note the zero-shot BASIC-L mean-shift accuracy (84.1%) remains above the alpha=0.5 value.
  > finding that $\alpha{=}0.5$ improves average accuracy on five distribution shifts derived from ImageNet by over 7 pp while improving ImageNet accuracy by 0.4 pp relative to the fine-tuned BASIC-L model
- **`C5`** [Appendix, 'Mixing coefficient'; Table 3 (table_3), see also Tables 4-5 alpha sweeps] (Tables: table_3, table_4, table_5): The recommended fixed mixing coefficient alpha=0.5 is near-optimal on ImageNet and the five derived shifts: choosing the optimal alpha per column improves the combined average (reference plus shifts) by only 0.0 to 0.4 pp over alpha=0.5 across the CLIP ViT-B/16 and ViT-L/14@336 end-to-end and linear-classifier settings in Table 3 (mean-shift gaps are 0.5, 0.1, 0.5 and 0.0 pp).
  > On ImageNet and the five derived distribution shifts, the average performance of the optimal $\alpha$ is $0$ to $0.4$ percentage points better than that of $\alpha{=}0.5$.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [HIGH] Fixed half-and-half mix trades off ImageNet accuracy for ALIGN and JFT models (`tkt_397be961431c`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper recommends a 50/50 mix of the zero-shot and fine-tuned weights when no domain knowledge is available, and concludes that the method improves shifted-distribution accuracy with minimal or no loss on the target distribution. That fixed setting does raise the five-shift average for the non-CLIP models, but for ALIGN ImageNet accuracy falls from 88.2% under standard fine-tuning to 86.3% at a 50/50 mix, and for the JFT-pretrained ViT-H it falls from 85.4% to 82.9%, so the JFT combined reference-plus-shifts average slightly falls too (77.6% to 77.5%) despite a 2.3-point shift gain. BASIC-M also loses 0.6 points on ImageNet at the fixed setting. A larger fine-tuned weight recovers most of the ImageNet loss while keeping most of the shift gain (the paper itself reports JFT at an 80/20 mix as within 0.2 points on ImageNet and +2.2 on shifts), while BASIC-L needs a smaller fine-tuned weight to beat its zero-shot shift average (84.1% zero-shot vs 83.4% at 50/50). The fixed-setting recommendation therefore needs a model-dependent qualification outside CLIP; a good setting exists for each model, but it is not always the recommended half-and-half setting.

**Evidence Anchors:**
- **Location:** Results, main ImageNet results paragraph (`text`, file `parsed/paper.md`)
> Hence, we recommend $\alpha{=}0.5$ when no domain knowledge is available.
- **Location:** Limitations, impact, and conclusion (`text`, file `parsed/paper.md`)
> WiSE-FT can substantially improve performance under distribution shift with minimal or no loss in accuracy on the target distribution compared to standard fine-tuning.
- **Location:** Appendix summary table for additional models, ALIGN block, standard fine-tuning row (`table`, file `parsed/paper.md`)
> | \quad Standard fine-tuning | 88.2 | 80.1 | 88.5 | 69.1 | 61.0 | 76.3 | 75.0 | 81.6 |
- **Location:** Appendix summary table for additional models, ALIGN block, half-and-half row (`table`, file `parsed/paper.md`)
> | \quad WiSE-FT ($\alpha{=}0.5$) | 86.3 | 79.2 | 93.0 | 71.1 | 67.8 | 81.0 | 78.4 | 82.3 |
- **Location:** Appendix summary table for additional models, JFT ViT-H block, standard fine-tuning row (`table`, file `parsed/paper.md`)
> | \quad Standard fine-tuning | 85.4 | 77.6 | 84.9 | 62.8 | 63.1 | 60.8 | 69.8 | 77.6 |
- **Location:** Appendix summary table for additional models, JFT ViT-H block, half-and-half row (`table`, file `parsed/paper.md`)
> | \quad WiSE-FT ($\alpha{=}0.5$) | 82.9 | 75.4 | 89.3 | 63.8 | 65.8 | 66.2 | 72.1 | 77.5 |
- **Location:** Results, Beyond CLIP paragraph, JFT discussion (`text`, file `parsed/paper.md`)
> When $\alpha{=}0.8$, WiSE-FT outperforms the fine-tuned model by 2.2 pp on distribution shifts, while maintaining ImageNet performance within 0.2 pp of the fine-tuned model.
- **Location:** Appendix summary table for additional models, BASIC-L block, zero-shot row (`table`, file `parsed/paper.md`)
> | \quad Zero-shot | 85.6 | 80.5 | 95.7 | 76.2 | 82.3 | 85.7 | 84.1 | 84.8 |
- **Location:** Appendix summary table for additional models, BASIC-L block, half-and-half row (`table`, file `parsed/paper.md`)
> | \quad WiSE-FT ($\alpha{=}0.5$) | 87.9 | 81.6 | 94.5 | 73.6 | 84.1 | 83.2 | 83.4 | 85.7 |

**Math / Logic Trace:**

From the across-models summary table, half-and-half minus standard fine-tuning: ALIGN ImageNet 86.3-88.2=-1.9, shifts 78.4-75.0=+3.4, combined 82.3-81.6=+0.7; JFT ViT-H ImageNet 82.9-85.4=-2.5, shifts 72.1-69.8=+2.3, combined 77.5-77.6=-0.1; BASIC-M ImageNet 85.6-86.2=-0.6, shifts +4.1, combined +1.7; BASIC-L ImageNet +0.4, shifts +7.1, combined +3.8, but shifts 83.4 vs zero-shot 84.1 = -0.7. Single tuned settings from the sweeps: ALIGN at 0.65 mix ImageNet -0.7 vs fine-tuned with shifts +3.0; JFT at 0.80 ImageNet 85.2-85.4=-0.2 with shifts 72.0-69.8=+2.2; BASIC-M at 0.75 ImageNet 0.0 with shifts +2.9; BASIC-L at 0.20 shifts 85.0-84.1=+0.9 above zero-shot. Hence the best setting is model-dependent and the fixed half-and-half setting is not loss-free on ImageNet for ALIGN/JFT.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper recommends a 50/50 mix of the zero-shot and fine-tuned weights when no domain knowledge is available, and concludes that the method improves shifted-distribution accuracy with minimal or no loss on the target distribution. That fixed setting does raise the five-shift average for the non-CLIP models, but for ALIGN ImageNet accuracy falls from 88.2% under standard fine-tuning to 86.3% at a 50/50 mix, and for the JFT-pretrained ViT-H it falls from 85.4% to 82.9%, so the JFT combined reference-plus-shifts average slightly falls too (77.6% to 77.5%) despite a 2.3-point shift gain. BASIC-M also loses 0.6 points on ImageNet at the fixed setting. A larger fine-tuned weight recovers most of the ImageNet loss while keeping most of the shift gain (the paper itself reports JFT at an 80/20 mix as within 0.2 points on ImageNet and +2.2 on shifts), while BASIC-L needs a smaller fine-tuned weight to beat its zero-shot shift average (84.1% zero-shot vs 83.4% at 50/50). The fixed-setting recommendation therefore needs a model-dependent qualification outside CLIP; a good setting exists for each model, but it is not always the recommended half-and-half setting.
  - **Anchor (Results, main ImageNet results paragraph, `text`, `parsed/paper.md`):**
    > Hence, we recommend $\alpha{=}0.5$ when no domain knowledge is available.
  - **Anchor (Limitations, impact, and conclusion, `text`, `parsed/paper.md`):**
    > WiSE-FT can substantially improve performance under distribution shift with minimal or no loss in accuracy on the target distribution compared to standard fine-tuning.
  - **Anchor (Appendix summary table for additional models, ALIGN block, standard fine-tuning row, `table`, `parsed/paper.md`):**
    > | \quad Standard fine-tuning | 88.2 | 80.1 | 88.5 | 69.1 | 61.0 | 76.3 | 75.0 | 81.6 |
  - **Anchor (Appendix summary table for additional models, ALIGN block, half-and-half row, `table`, `parsed/paper.md`):**
    > | \quad WiSE-FT ($\alpha{=}0.5$) | 86.3 | 79.2 | 93.0 | 71.1 | 67.8 | 81.0 | 78.4 | 82.3 |
  - **Anchor (Appendix summary table for additional models, JFT ViT-H block, standard fine-tuning row, `table`, `parsed/paper.md`):**
    > | \quad Standard fine-tuning | 85.4 | 77.6 | 84.9 | 62.8 | 63.1 | 60.8 | 69.8 | 77.6 |
  - **Anchor (Appendix summary table for additional models, JFT ViT-H block, half-and-half row, `table`, `parsed/paper.md`):**
    > | \quad WiSE-FT ($\alpha{=}0.5$) | 82.9 | 75.4 | 89.3 | 63.8 | 65.8 | 66.2 | 72.1 | 77.5 |
  - **Anchor (Results, Beyond CLIP paragraph, JFT discussion, `text`, `parsed/paper.md`):**
    > When $\alpha{=}0.8$, WiSE-FT outperforms the fine-tuned model by 2.2 pp on distribution shifts, while maintaining ImageNet performance within 0.2 pp of the fine-tuned model.
  - **Anchor (Appendix summary table for additional models, BASIC-L block, zero-shot row, `table`, `parsed/paper.md`):**
    > | \quad Zero-shot | 85.6 | 80.5 | 95.7 | 76.2 | 82.3 | 85.7 | 84.1 | 84.8 |
  - **Anchor (Appendix summary table for additional models, BASIC-L block, half-and-half row, `table`, `parsed/paper.md`):**
    > | \quad WiSE-FT ($\alpha{=}0.5$) | 87.9 | 81.6 | 94.5 | 73.6 | 84.1 | 83.2 | 83.4 | 85.7 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed from Table 8 and reproduced the reviewer's standalone script with hardcoded numbers: at alpha=0.5 versus standard fine-tuning, ALIGN ImageNet -1.9 (86.3 vs 88.2) with shifts +3.4, JFT ViT-H ImageNet -2.5 (82.9 vs 85.4) with combined -0.1, and BASIC-M ImageNet -0.6; tuned single settings recover most of the ImageNet loss (ALIGN alpha=0.65 -0.7, JFT alpha=0.80 -0.2 as the paper itself notes, BASIC-M alpha=0.75 0.0), and BASIC-L at alpha=0.5 is 0.7 below its zero-shot shift average. I checked the Beyond CLIP text, Limitations and the appendix sweeps (Tables 9-12): the JFT alpha=0.8 sentence and the Limitations note leaving optimal-alpha search to future work show a model-specific setting can help, but neither retracts or qualifies the general recommendation of alpha=0.5 when no domain knowledge is available or the conclusion of minimal/no target loss, and neither warns that the fixed setting loses 1.9-2.5 points on ImageNet for ALIGN/JFT. The flaw therefore stands as a needed model-dependent qualification outside CLIP, not as a claim that no good alpha exists.
  - **Anchor (Results, main ImageNet results paragraph, `text`, `parsed/paper.md`):**
    > Hence, we recommend $\alpha{=}0.5$ when no domain knowledge is available.
  - **Anchor (Limitations, impact, and conclusion, `text`, `parsed/paper.md`):**
    > WiSE-FT can substantially improve performance under distribution shift with minimal or no loss in accuracy on the target distribution compared to standard fine-tuning.
  - **Anchor (Appendix summary table for additional models, ALIGN block, standard fine-tuning row, `table`, `parsed/paper.md`):**
    > | \quad Standard fine-tuning | 88.2 | 80.1 | 88.5 | 69.1 | 61.0 | 76.3 | 75.0 | 81.6 |
  - **Anchor (Appendix summary table for additional models, ALIGN block, half-and-half row, `table`, `parsed/paper.md`):**
    > | \quad WiSE-FT ($\alpha{=}0.5$) | 86.3 | 79.2 | 93.0 | 71.1 | 67.8 | 81.0 | 78.4 | 82.3 |
  - **Anchor (Appendix summary table for additional models, JFT ViT-H block, standard fine-tuning row, `table`, `parsed/paper.md`):**
    > | \quad Standard fine-tuning | 85.4 | 77.6 | 84.9 | 62.8 | 63.1 | 60.8 | 69.8 | 77.6 |
  - **Anchor (Appendix summary table for additional models, JFT ViT-H block, half-and-half row, `table`, `parsed/paper.md`):**
    > | \quad WiSE-FT ($\alpha{=}0.5$) | 82.9 | 75.4 | 89.3 | 63.8 | 65.8 | 66.2 | 72.1 | 77.5 |
  - **Anchor (Results, Beyond CLIP paragraph, JFT discussion, `text`, `parsed/paper.md`):**
    > When $\alpha{=}0.8$, WiSE-FT outperforms the fine-tuned model by 2.2 pp on distribution shifts, while maintaining ImageNet performance within 0.2 pp of the fine-tuned model.
  - **Anchor (Appendix summary table for additional models, BASIC-L block, zero-shot row, `table`, `parsed/paper.md`):**
    > | \quad Zero-shot | 85.6 | 80.5 | 95.7 | 76.2 | 82.3 | 85.7 | 84.1 | 84.8 |
  - **Anchor (Appendix summary table for additional models, BASIC-L block, half-and-half row, `table`, `parsed/paper.md`):**
    > | \quad WiSE-FT ($\alpha{=}0.5$) | 87.9 | 81.6 | 94.5 | 73.6 | 84.1 | 83.2 | 83.4 | 85.7 |
  - **Anchor (Limitations, impact, and conclusion, `text`, `parsed/paper.md`):**
    > Moreover, although the interpolation parameter setting $\alpha{=}0.5$ provides good overall performance, we leave the question of finding the optimal $\alpha$ for specific target distributions to future work.

### [MEDIUM] Optimal-setting rows combine entries from different settings and their averages disagree between tables (`tkt_47f7fdc7c27a`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the across-models summary table, each entry in an 'optimal setting' row is the best value over the mixing sweep for that column, attained at a different setting for different columns, and the two average columns are themselves best-over-sweep values rather than the averages of the entries shown. For ALIGN the five shift entries in the optimal row average to 78.9%, yet the row reports a shift average of 78.4%, and averaging the row's ImageNet entry with its reported shift average gives 83.4%, not the reported combined average of 82.8% (gaps of 0.2 to 0.8 points occur for every model). The same CLIP optimal row is printed in the independent-model ensembling table with identical component entries but shift and combined averages of 77.6% and 82.3% instead of 77.4% and 81.9%; those ensembling-table averages are the mean of the stitched-together entries and exceed the best averages attainable at any single setting in the CLIP sweep. No single mixed model produces a whole optimal row, so these rows should not be read as the result of one model, and the two tables use inconsistent definitions of the same row's averages.

**Evidence Anchors:**
- **Location:** Appendix summary table for additional models, caption (`table`, file `parsed/paper.md`)
> WiSE-FT accuracy on ImageNet and derived distribution shifts for various models fine-tuned end-to-end. Avg shifts displays the mean performance among the five distribution shifts, while Avg reference, shifts shows the average of ImageNet (reference) and Avg shifts. For optimal $\alpha$, we choose the single mixing coefficient that maximizes the column.
- **Location:** Appendix summary table for additional models, CLIP ViT-L block, optimal-setting row (`table`, file `parsed/paper.md`)
> | \quad WiSE-FT (opt. $\alpha$) | 87.1 | 79.5 | 90.3 | 65.0 | 72.1 | 81.0 | 77.4 | 81.9 |
- **Location:** Appendix summary table for additional models, ALIGN block, optimal-setting row (`table`, file `parsed/paper.md`)
> | \quad WiSE-FT (opt. $\alpha$) | 88.3 | 80.4 | 93.3 | 71.1 | 68.6 | 81.0 | 78.4 | 82.8 |
- **Location:** Appendix ensembling table for independently trained models, caption (`table`, file `parsed/paper.md`)
> Accuracy of various independently trained models ensembled with CLIP on ImageNet and derived distribution shifts. OSE denotes output-space ensembling. Avg shifts displays the mean performance among the five distribution shifts, while Avg reference, shifts shows the average of ImageNet (reference) and Avg shifts.
- **Location:** Appendix ensembling table for independently trained models, CLIP block, optimal-setting row (`table`, file `parsed/paper.md`)
> | \quad WSE (optimal $\alpha$) | 87.1 | 79.5 | 90.3 | 65.0 | 72.1 | 81.0 | 77.6 | 82.3 |

**Math / Logic Trace:**

Recomputing from the printed components: CLIP ViT-B/16 optimal row shift entries average to 63.94 vs reported 63.5 and combined-from-reported 73.05 vs reported 72.3; CLIP ViT-L 77.58 vs 77.4 and 82.25 vs 81.9; ALIGN 78.88 vs 78.4 and 83.35 vs 82.8; JFT 72.84 vs 72.5 and 78.95 vs 78.6; BASIC-M 77.58 vs 77.4 and 81.80 vs 81.4; BASIC-L 85.20 vs 85.0 and 86.45 vs 86.2. The CLIP optimal components are identical in the ensembling table, whose averages differ by +0.2 (shifts) and +0.4 (combined). Over the CLIP end-to-end sweep on a 0.05 grid, the maximum attainable shift average is 77.4 (at a 0.35 mix) and the maximum combined average is 81.9 (at a 0.45 mix), so 77.6/82.3 cannot come from any single setting.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the across-models summary table, each entry in an 'optimal setting' row is the best value over the mixing sweep for that column, attained at a different setting for different columns, and the two average columns are themselves best-over-sweep values rather than the averages of the entries shown. For ALIGN the five shift entries in the optimal row average to 78.9%, yet the row reports a shift average of 78.4%, and averaging the row's ImageNet entry with its reported shift average gives 83.4%, not the reported combined average of 82.8% (gaps of 0.2 to 0.8 points occur for every model). The same CLIP optimal row is printed in the independent-model ensembling table with identical component entries but shift and combined averages of 77.6% and 82.3% instead of 77.4% and 81.9%; those ensembling-table averages are the mean of the stitched-together entries and exceed the best averages attainable at any single setting in the CLIP sweep. No single mixed model produces a whole optimal row, so these rows should not be read as the result of one model, and the two tables use inconsistent definitions of the same row's averages.
  - **Anchor (Appendix summary table for additional models, caption, `table`, `parsed/paper.md`):**
    > WiSE-FT accuracy on ImageNet and derived distribution shifts for various models fine-tuned end-to-end. Avg shifts displays the mean performance among the five distribution shifts, while Avg reference, shifts shows the average of ImageNet (reference) and Avg shifts. For optimal $\alpha$, we choose the single mixing coefficient that maximizes the column.
  - **Anchor (Appendix summary table for additional models, CLIP ViT-L block, optimal-setting row, `table`, `parsed/paper.md`):**
    > | \quad WiSE-FT (opt. $\alpha$) | 87.1 | 79.5 | 90.3 | 65.0 | 72.1 | 81.0 | 77.4 | 81.9 |
  - **Anchor (Appendix summary table for additional models, ALIGN block, optimal-setting row, `table`, `parsed/paper.md`):**
    > | \quad WiSE-FT (opt. $\alpha$) | 88.3 | 80.4 | 93.3 | 71.1 | 68.6 | 81.0 | 78.4 | 82.8 |
  - **Anchor (Appendix ensembling table for independently trained models, caption, `table`, `parsed/paper.md`):**
    > Accuracy of various independently trained models ensembled with CLIP on ImageNet and derived distribution shifts. OSE denotes output-space ensembling. Avg shifts displays the mean performance among the five distribution shifts, while Avg reference, shifts shows the average of ImageNet (reference) and Avg shifts.
  - **Anchor (Appendix ensembling table for independently trained models, CLIP block, optimal-setting row, `table`, `parsed/paper.md`):**
    > | \quad WSE (optimal $\alpha$) | 87.1 | 79.5 | 90.3 | 65.0 | 72.1 | 81.0 | 77.6 | 82.3 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed and reproduced the reviewer's standalone script: every Table 8 optimal row's five shift entries average 0.18-0.48 points above its reported Avg shifts, and (IN+reported Avg shifts)/2 is 0.25-0.75 above the reported combined value, because each column (including the average columns) is maximised at a different alpha. The Table 8 caption does disclose that per-column convention for that table, so that table's gaps alone follow its caption. The remaining undisclosed flaw is the cross-table switch: Table 13 repeats identical CLIP optimal components (87.1, 79.5, 90.3, 65.0, 72.1, 81.0) but reports Avg shifts 77.6 and combined 82.3 instead of 77.4 and 81.9; those Table 13 values are the mean of the stitched components and exceed the best single-alpha averages in the CLIP sweep (max Avg shifts 77.4 at alpha=0.35, max combined 81.9 at alpha=0.45). Table 13's caption gives no per-column-optimal definition and states that Avg shifts displays the mean among the shifts, with no explanation of the different definition. Hence the inconsistent-definition arithmetic flaw stands in this narrowed form.
  - **Anchor (Appendix summary table for additional models, caption, `table`, `parsed/paper.md`):**
    > WiSE-FT accuracy on ImageNet and derived distribution shifts for various models fine-tuned end-to-end. Avg shifts displays the mean performance among the five distribution shifts, while Avg reference, shifts shows the average of ImageNet (reference) and Avg shifts. For optimal $\alpha$, we choose the single mixing coefficient that maximizes the column.
  - **Anchor (Appendix summary table for additional models, CLIP ViT-L block, optimal-setting row, `table`, `parsed/paper.md`):**
    > | \quad WiSE-FT (opt. $\alpha$) | 87.1 | 79.5 | 90.3 | 65.0 | 72.1 | 81.0 | 77.4 | 81.9 |
  - **Anchor (Appendix summary table for additional models, ALIGN block, optimal-setting row, `table`, `parsed/paper.md`):**
    > | \quad WiSE-FT (opt. $\alpha$) | 88.3 | 80.4 | 93.3 | 71.1 | 68.6 | 81.0 | 78.4 | 82.8 |
  - **Anchor (Appendix ensembling table for independently trained models, caption, `table`, `parsed/paper.md`):**
    > Accuracy of various independently trained models ensembled with CLIP on ImageNet and derived distribution shifts. OSE denotes output-space ensembling. Avg shifts displays the mean performance among the five distribution shifts, while Avg reference, shifts shows the average of ImageNet (reference) and Avg shifts.
  - **Anchor (Appendix ensembling table for independently trained models, CLIP block, optimal-setting row, `table`, `parsed/paper.md`):**
    > | \quad WSE (optimal $\alpha$) | 87.1 | 79.5 | 90.3 | 65.0 | 72.1 | 81.0 | 77.6 | 82.3 |
  - **Anchor (Appendix CLIP ViT-L alpha sweep (table_4), alpha=0.35 row with maximum Avg shifts, `table`, `parsed/paper.md`):**
    > | \quad$\alpha{=}0.35$ | 85.7 | 78.7 | 90.1 | \dunderline{1pt}{65.0} | 72.0 | \dunderline{1pt}{81.0} | \dunderline{1pt}{77.4} | 81.6 |
  - **Anchor (Appendix CLIP ViT-L alpha sweep (table_4), alpha=0.45 row with maximum Avg reference+shifts, `table`, `parsed/paper.md`):**
    > | \quad$\alpha{=}0.45$ | 86.6 | 79.4 | 89.6 | 64.9 | 71.6 | 80.6 | 77.2 | \dunderline{1pt}{81.9} |

### [LOW] CoOp comparison statement needs a variant qualification for ImageNet-A (`tkt_10a5196de520`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Appendix text says WiSE-FT beats CoOp on ImageNet and four derived shifts, and the accompanying comparison table lists two WiSE-FT versions trained on 16 examples per class. The end-to-end version does beat CoOp on all five columns. The linear-classifier version beats CoOp on ImageNet, ImageNet-V2, ImageNet-R and ImageNet Sketch, but on ImageNet-A it scores 49.81 against CoOp's 49.93, a shortfall of 0.12 points. The blanket sentence therefore needs to name the end-to-end version (or note the one small exception). This is a localized wording problem in a secondary comparison: the end-to-end result and the paper's main conclusions are unaffected, and the underlying numbers are printed in the table itself.

**Evidence Anchors:**
- **Location:** Appendix, Comparison with alternative methods, CoOp paragraph (`text`, file `parsed/paper.md`)
> Finally, Figure \ref{fig:coop} and Table \ref{tab:coop} demonstrate that WiSE-FT achieves better accuracy than the recently proposed CoOp method \cite{coop} on ImageNet and four derived distribution shifts.
- **Location:** Appendix CoOp comparison table, header row (`table`, file `parsed/paper.md`)
> | {} | ImageNet (IN) | INV2 | IN-R | IN-A | IN Sketch |
- **Location:** Appendix CoOp comparison table, CoOp row (`table`, file `parsed/paper.md`)
> | CoOp \cite{coop} | 71.73 | 64.56 | 75.28 | 49.93 | 47.89 |
- **Location:** Appendix CoOp comparison table, linear-classifier WiSE-FT row (`table`, file `parsed/paper.md`)
> | WiSE-FT (linear classifiere, $\alpha = 0.5$) | 73.02 | 65.19 | 77.63 | 49.81 | 49.09 |
- **Location:** Appendix CoOp comparison table, end-to-end WiSE-FT row (`table`, file `parsed/paper.md`)
> | WiSE-FT (end-to-end, $\alpha = 0.5$) | 72.38 | 65.29 | 78.47 | 51.07 | 49.72 |

**Math / Logic Trace:**

Subtracting CoOp from each WiSE-FT row in the Appendix CoOp table: linear-classifier differences are ImageNet +1.29, ImageNet-V2 +0.63, ImageNet-R +2.35, ImageNet-A -0.12, ImageNet Sketch +1.20 (ahead on 4 of 5 columns); end-to-end differences are +0.65, +0.73, +3.19, +1.14, +1.83 (ahead on 5 of 5). Because the table is printed to two decimal places, rounding cannot change the sign of the ImageNet-A gap: the linear-classifier value lies in [49.805, 49.815) and CoOp's in [49.925, 49.935), so the gap stays between about -0.13 and -0.11. Hence the unqualified statement holds for the end-to-end row but fails for the linear-classifier row on ImageNet-A.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Appendix text says WiSE-FT beats CoOp on ImageNet and four derived shifts, and the accompanying comparison table lists two WiSE-FT versions trained on 16 examples per class. The end-to-end version does beat CoOp on all five columns. The linear-classifier version beats CoOp on ImageNet, ImageNet-V2, ImageNet-R and ImageNet Sketch, but on ImageNet-A it scores 49.81 against CoOp's 49.93, a shortfall of 0.12 points. The blanket sentence therefore needs to name the end-to-end version (or note the one small exception). This is a localized wording problem in a secondary comparison: the end-to-end result and the paper's main conclusions are unaffected, and the underlying numbers are printed in the table itself.
  - **Anchor (Appendix, Comparison with alternative methods, CoOp paragraph, `text`, `parsed/paper.md`):**
    > Finally, Figure \ref{fig:coop} and Table \ref{tab:coop} demonstrate that WiSE-FT achieves better accuracy than the recently proposed CoOp method \cite{coop} on ImageNet and four derived distribution shifts.
  - **Anchor (Appendix CoOp comparison table, header row, `table`, `parsed/paper.md`):**
    > | {} | ImageNet (IN) | INV2 | IN-R | IN-A | IN Sketch |
  - **Anchor (Appendix CoOp comparison table, CoOp row, `table`, `parsed/paper.md`):**
    > | CoOp \cite{coop} | 71.73 | 64.56 | 75.28 | 49.93 | 47.89 |
  - **Anchor (Appendix CoOp comparison table, linear-classifier WiSE-FT row, `table`, `parsed/paper.md`):**
    > | WiSE-FT (linear classifiere, $\alpha = 0.5$) | 73.02 | 65.19 | 77.63 | 49.81 | 49.09 |
  - **Anchor (Appendix CoOp comparison table, end-to-end WiSE-FT row, `table`, `parsed/paper.md`):**
    > | WiSE-FT (end-to-end, $\alpha = 0.5$) | 72.38 | 65.29 | 78.47 | 51.07 | 49.72 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against the Appendix CoOp table and surrounding text. The sentence claims without qualification that WiSE-FT achieves better accuracy than CoOp on ImageNet and four derived shifts, but the accompanying table presents two WiSE-FT variants. The end-to-end variant beats CoOp on all five columns (+0.65, +0.73, +3.19, +1.14, +1.83), whereas the linear-classifier variant beats CoOp on ImageNet (+1.29), ImageNet-V2 (+0.63), ImageNet-R (+2.35) and ImageNet Sketch (+1.20) but trails CoOp on ImageNet-A (49.81 versus 49.93, -0.12). Rounding to two decimal places cannot reverse that gap (it remains roughly -0.13 to -0.11). I checked the surrounding Appendix subsection, its figure and table captions, and all other CoOp mentions in the paper; none limits the sentence to the end-to-end variant or notes the linear-classifier exception. This is therefore a genuine but minor, localized wording flaw: the sentence needs to name the end-to-end variant (or note the one small exception). The underlying numbers are printed in the table, so the main conclusions are unaffected.
  - **Anchor (Appendix, Comparison with alternative methods, CoOp paragraph, `text`, `parsed/paper.md`):**
    > Finally, Figure \ref{fig:coop} and Table \ref{tab:coop} demonstrate that WiSE-FT achieves better accuracy than the recently proposed CoOp method \cite{coop} on ImageNet and four derived distribution shifts.
  - **Anchor (Appendix CoOp comparison table, header row, `table`, `parsed/paper.md`):**
    > | {} | ImageNet (IN) | INV2 | IN-R | IN-A | IN Sketch |
  - **Anchor (Appendix CoOp comparison table, CoOp row, `table`, `parsed/paper.md`):**
    > | CoOp \cite{coop} | 71.73 | 64.56 | 75.28 | 49.93 | 47.89 |
  - **Anchor (Appendix CoOp comparison table, linear-classifier WiSE-FT row, `table`, `parsed/paper.md`):**
    > | WiSE-FT (linear classifiere, $\alpha = 0.5$) | 73.02 | 65.19 | 77.63 | 49.81 | 49.09 |
  - **Anchor (Appendix CoOp comparison table, end-to-end WiSE-FT row, `table`, `parsed/paper.md`):**
    > | WiSE-FT (end-to-end, $\alpha = 0.5$) | 72.38 | 65.29 | 78.47 | 51.07 | 49.72 |


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (2)

### [LOW] Same zero-shot starting point reported with different accuracies in the two appendix sweeps (`tkt_5817a8d7b616`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `code_table_mismatch`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the appendix sweep tables for CLIP ViT-L/14@336px and for CLIP ViT-B/16, both the end-to-end section and the linear-classifier section state that a mixing value of 0 corresponds to the zero-shot model. The pseudocode for WiSE-FT also returns exactly the starting weights when the mixing value is 0, whichever fine-tuning method was used. Yet the two alpha=0 rows in each sweep table are different numbers for the same starting model: for the larger model, ObjectNet is 68.5 in one row and 69.1 in the other and the five-shift average is 73.3 versus 73.4; for the smaller model, ImageNet-V2 is 61.9 versus 62.6, ObjectNet is 53.0 versus 53.8 and the five-shift average is 58.1 versus 58.4. The zero-shot (PyTorch) row in Table 1 matches the linear-classifier alpha=0 row, not the end-to-end row. The paper gives no explanation for evaluating the same starting model twice with different results (for example different prompts or image pre-processing). This does not affect the headline comparison between the fixed mixing value 0.5 and standard fine-tuning, because both of those numbers come from the same end-to-end sweep, but it means gains measured against the zero-shot model differ by up to 0.8 percentage points depending on which starting row a reader uses.

**Evidence Anchors:**
- **Location:** Appendix, Breakdown of CLIP experiments on ImageNet, sweep table for CLIP ViT-L/14@336px, caption (`table`)
> Note that $\alpha{=}0.0$ corresponds to the zero-shot model, while $\alpha=1.0$ corresponds to standard fine-tuning.
- **Location:** Appendix, Breakdown of CLIP experiments on ImageNet, sweep table for CLIP ViT-L/14@336px, end-to-end alpha=0.00 row (`table`)
> | \quad$\alpha{=}0.00$ | 76.6 | 70.5 | 89.0 | 60.9 | 68.5 | 77.6 | 73.3 | 74.9 |
- **Location:** Appendix, Breakdown of CLIP experiments on ImageNet, sweep table for CLIP ViT-L/14@336px, linear-classifier alpha=0.00 row (`table`)
> | \quad$\alpha{=}0.00$ | 76.6 | 70.5 | 89.0 | 60.9 | 69.1 | 77.7 | 73.4 | 75.0 |
- **Location:** Appendix, Breakdown of CLIP experiments on ImageNet, sweep table for CLIP ViT-B/16, caption (`table`)
> Note that $\alpha{=}0.0$ corresponds to the zero-shot model, while $\alpha=1.0$ corresponds to standard fine-tuning.
- **Location:** Appendix, Breakdown of CLIP experiments on ImageNet, sweep table for CLIP ViT-B/16, end-to-end alpha=0.00 row (`table`)
> | \quad$\alpha{=}0.00$ | 68.3 | 61.9 | 77.6 | 48.2 | 53.0 | 49.8 | 58.1 | 63.2 |
- **Location:** Appendix, Breakdown of CLIP experiments on ImageNet, sweep table for CLIP ViT-B/16, linear-classifier alpha=0.00 row (`table`)
> | \quad$\alpha{=}0.00$ | 68.4 | 62.6 | 77.6 | 48.2 | 53.8 | 50.0 | 58.4 | 63.4 |
- **Location:** Results, Main results, Table 1, Zero-shot (PyTorch) row (`table`)
> | \quad Zero-shot (PyTorch) | 76.6 | 70.5 | 89.0 | 60.9 | 69.1 | 77.7 | 73.4 | 75.0 |
- **Location:** Appendix, Pseudocode for WiSE-FT, interpolation expression (`appendix`)
> key: (1-alpha) * theta_0[key] + alpha * theta_1[key]

**Math / Logic Trace:**

At mixing value 0 the pseudocode expression (1-alpha)*theta_0 + alpha*theta_1 reduces to theta_0, the starting weights, for both fine-tuning methods, so the alpha=0 accuracy vector should be the same in both sections of each sweep table. Subtracting the transcribed rows gives, for CLIP ViT-L/14@336px, differences of 0.0 on ImageNet, ImageNet-V2, ImageNet-R and ImageNet-Sketch but +0.6 on ObjectNet, +0.1 on ImageNet-A, +0.1 on the five-shift average and +0.1 on the combined average; for CLIP ViT-B/16 the differences reach +0.7 on ImageNet-V2 and +0.8 on ObjectNet. The Table 1 zero-shot (PyTorch) row is identical to the linear-classifier alpha=0 row. Either the same model was evaluated under two undisclosed settings, or some alpha=0 entries were transcribed from a different evaluation; the paper does not say which.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the appendix sweep tables for CLIP ViT-L/14@336px and for CLIP ViT-B/16, both the end-to-end section and the linear-classifier section state that a mixing value of 0 corresponds to the zero-shot model. The pseudocode for WiSE-FT also returns exactly the starting weights when the mixing value is 0, whichever fine-tuning method was used. Yet the two alpha=0 rows in each sweep table are different numbers for the same starting model: for the larger model, ObjectNet is 68.5 in one row and 69.1 in the other and the five-shift average is 73.3 versus 73.4; for the smaller model, ImageNet-V2 is 61.9 versus 62.6, ObjectNet is 53.0 versus 53.8 and the five-shift average is 58.1 versus 58.4. The zero-shot (PyTorch) row in Table 1 matches the linear-classifier alpha=0 row, not the end-to-end row. The paper gives no explanation for evaluating the same starting model twice with different results (for example different prompts or image pre-processing). This does not affect the headline comparison between the fixed mixing value 0.5 and standard fine-tuning, because both of those numbers come from the same end-to-end sweep, but it means gains measured against the zero-shot model differ by up to 0.8 percentage points depending on which starting row a reader uses.
  - **Anchor (Appendix, Breakdown of CLIP experiments on ImageNet, sweep table for CLIP ViT-L/14@336px, caption, `table`):**
    > Note that $\alpha{=}0.0$ corresponds to the zero-shot model, while $\alpha=1.0$ corresponds to standard fine-tuning.
  - **Anchor (Appendix, Breakdown of CLIP experiments on ImageNet, sweep table for CLIP ViT-L/14@336px, end-to-end alpha=0.00 row, `table`):**
    > | \quad$\alpha{=}0.00$ | 76.6 | 70.5 | 89.0 | 60.9 | 68.5 | 77.6 | 73.3 | 74.9 |
  - **Anchor (Appendix, Breakdown of CLIP experiments on ImageNet, sweep table for CLIP ViT-L/14@336px, linear-classifier alpha=0.00 row, `table`):**
    > | \quad$\alpha{=}0.00$ | 76.6 | 70.5 | 89.0 | 60.9 | 69.1 | 77.7 | 73.4 | 75.0 |
  - **Anchor (Appendix, Breakdown of CLIP experiments on ImageNet, sweep table for CLIP ViT-B/16, caption, `table`):**
    > Note that $\alpha{=}0.0$ corresponds to the zero-shot model, while $\alpha=1.0$ corresponds to standard fine-tuning.
  - **Anchor (Appendix, Breakdown of CLIP experiments on ImageNet, sweep table for CLIP ViT-B/16, end-to-end alpha=0.00 row, `table`):**
    > | \quad$\alpha{=}0.00$ | 68.3 | 61.9 | 77.6 | 48.2 | 53.0 | 49.8 | 58.1 | 63.2 |
  - **Anchor (Appendix, Breakdown of CLIP experiments on ImageNet, sweep table for CLIP ViT-B/16, linear-classifier alpha=0.00 row, `table`):**
    > | \quad$\alpha{=}0.00$ | 68.4 | 62.6 | 77.6 | 48.2 | 53.8 | 50.0 | 58.4 | 63.4 |
  - **Anchor (Results, Main results, Table 1, Zero-shot (PyTorch) row, `table`):**
    > | \quad Zero-shot (PyTorch) | 76.6 | 70.5 | 89.0 | 60.9 | 69.1 | 77.7 | 73.4 | 75.0 |
  - **Anchor (Appendix, Pseudocode for WiSE-FT, interpolation expression, `appendix`):**
    > key: (1-alpha) * theta_0[key] + alpha * theta_1[key]

### [LOW] Main-table optimal row combines best values from different mixing settings, so no single model attains it (`tkt_be48a2e9308b`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 1 presents an 'optimal alpha' row for each fine-tuning method. The caption notes that the best mixing value is chosen column by column, but the entries are still shown as one row labelled with a single optimal value, and the row's own average columns do not equal the averages of the entries displayed in that row. For the end-to-end optimal row, the five displayed shift accuracies average to 77.58, not the reported 77.4, and averaging the displayed ImageNet value with the reported shift average gives 82.25, not the reported 81.9; the linear-classifier optimal row has the same problem (76.02 versus 75.9, and 80.6 versus 80.2). The appendix sweep shows why: the best ImageNet value (87.1) occurs at mixing values 0.60 to 0.70, the best five-shift average (77.4) at 0.35, and the best combined average (81.9) at 0.45, so no single interpolated model achieves the whole row at once. This does not affect the fixed mixing value 0.5 results or the combined-average gaps reported in the mixing-coefficient appendix, which we verified from the sweeps, but a reader who cites the optimal row as one achievable model would overstate simultaneous performance.

**Evidence Anchors:**
- **Location:** Results, Main results, Table 1, caption (`table`)
> For optimal $\alpha$, we choose the single mixing coefficient that maximizes the column.
- **Location:** Results, Main results, Table 1, caption (`table`)
> Avg shifts displays the mean performance among the five distribution shifts, while Avg reference, shifts shows the average of ImageNet (reference) and Avg shifts.
- **Location:** Results, Main results, Table 1, WiSE-FT end-to-end optimal-alpha row (`table`)
> | \quad \quad E2E, optimal $\alpha$ | 87.1 | 79.5 | 90.3 | 65.0 | 72.1 | 81.0 | 77.4 | 81.9 |
- **Location:** Results, Main results, Table 1, WiSE-FT linear-classifier optimal-alpha row (`table`)
> | \quad \quad LC, optimal $\alpha$ | 85.3 | 76.9 | 89.8 | 63.0 | 70.7 | 79.7 | 75.9 | 80.2 |
- **Location:** Appendix, Breakdown of CLIP experiments on ImageNet, sweep table for CLIP ViT-L/14@336px, end-to-end alpha=0.35 row (best five-shift average) (`table`)
> | \quad$\alpha{=}0.35$ | 85.7 | 78.7 | 90.1 | \dunderline{1pt}{65.0} | 72.0 | \dunderline{1pt}{81.0} | \dunderline{1pt}{77.4} | 81.6 |
- **Location:** Appendix, Breakdown of CLIP experiments on ImageNet, sweep table for CLIP ViT-L/14@336px, end-to-end alpha=0.45 row (best combined average) (`table`)
> | \quad$\alpha{=}0.45$ | 86.6 | 79.4 | 89.6 | 64.9 | 71.6 | 80.6 | 77.2 | \dunderline{1pt}{81.9} |
- **Location:** Appendix, Breakdown of CLIP experiments on ImageNet, sweep table for CLIP ViT-L/14@336px, end-to-end alpha=0.60 row (best ImageNet value) (`table`)
> | \quad$\alpha{=}0.60$ | \dunderline{1pt}{87.1} | 79.2 | 88.5 | 64.1 | 70.1 | 78.2 | 76.0 | 81.5 |

**Math / Logic Trace:**

Recomputing the row averages from the displayed Table 1 entries: end-to-end optimal shifts (79.5+90.3+65.0+72.1+81.0)/5 = 77.58, but the row reports 77.4; (87.1+77.4)/2 = 82.25, but the row reports 81.9. Linear-classifier optimal: (76.9+89.8+63.0+70.7+79.7)/5 = 76.02 versus reported 75.9; (85.3+75.9)/2 = 80.6 versus reported 80.2. These gaps (0.12 to 0.40) exceed the at most 0.05 rounding slack seen in every attainable sweep row, because each entry in the optimal rows is the maximum of its own column at a different mixing value. Scanning all 21 end-to-end sweep rows confirms the column maxima occur at mixing values 0.60-0.70 (ImageNet), 0.50 (ImageNet-V2), 0.20-0.30 (ImageNet-R), 0.35-0.40 (ImageNet-Sketch), 0.25-0.30 (ObjectNet), 0.25-0.35 (ImageNet-A), 0.35 (five-shift average) and 0.45 (combined average), with no mixing value attaining all of them.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 1 presents an 'optimal alpha' row for each fine-tuning method. The caption notes that the best mixing value is chosen column by column, but the entries are still shown as one row labelled with a single optimal value, and the row's own average columns do not equal the averages of the entries displayed in that row. For the end-to-end optimal row, the five displayed shift accuracies average to 77.58, not the reported 77.4, and averaging the displayed ImageNet value with the reported shift average gives 82.25, not the reported 81.9; the linear-classifier optimal row has the same problem (76.02 versus 75.9, and 80.6 versus 80.2). The appendix sweep shows why: the best ImageNet value (87.1) occurs at mixing values 0.60 to 0.70, the best five-shift average (77.4) at 0.35, and the best combined average (81.9) at 0.45, so no single interpolated model achieves the whole row at once. This does not affect the fixed mixing value 0.5 results or the combined-average gaps reported in the mixing-coefficient appendix, which we verified from the sweeps, but a reader who cites the optimal row as one achievable model would overstate simultaneous performance.
  - **Anchor (Results, Main results, Table 1, caption, `table`):**
    > For optimal $\alpha$, we choose the single mixing coefficient that maximizes the column.
  - **Anchor (Results, Main results, Table 1, caption, `table`):**
    > Avg shifts displays the mean performance among the five distribution shifts, while Avg reference, shifts shows the average of ImageNet (reference) and Avg shifts.
  - **Anchor (Results, Main results, Table 1, WiSE-FT end-to-end optimal-alpha row, `table`):**
    > | \quad \quad E2E, optimal $\alpha$ | 87.1 | 79.5 | 90.3 | 65.0 | 72.1 | 81.0 | 77.4 | 81.9 |
  - **Anchor (Results, Main results, Table 1, WiSE-FT linear-classifier optimal-alpha row, `table`):**
    > | \quad \quad LC, optimal $\alpha$ | 85.3 | 76.9 | 89.8 | 63.0 | 70.7 | 79.7 | 75.9 | 80.2 |
  - **Anchor (Appendix, Breakdown of CLIP experiments on ImageNet, sweep table for CLIP ViT-L/14@336px, end-to-end alpha=0.35 row (best five-shift average), `table`):**
    > | \quad$\alpha{=}0.35$ | 85.7 | 78.7 | 90.1 | \dunderline{1pt}{65.0} | 72.0 | \dunderline{1pt}{81.0} | \dunderline{1pt}{77.4} | 81.6 |
  - **Anchor (Appendix, Breakdown of CLIP experiments on ImageNet, sweep table for CLIP ViT-L/14@336px, end-to-end alpha=0.45 row (best combined average), `table`):**
    > | \quad$\alpha{=}0.45$ | 86.6 | 79.4 | 89.6 | 64.9 | 71.6 | 80.6 | 77.2 | \dunderline{1pt}{81.9} |
  - **Anchor (Appendix, Breakdown of CLIP experiments on ImageNet, sweep table for CLIP ViT-L/14@336px, end-to-end alpha=0.60 row (best ImageNet value), `table`):**
    > | \quad$\alpha{=}0.60$ | \dunderline{1pt}{87.1} | 79.2 | 88.5 | 64.1 | 70.1 | 78.2 | 76.0 | 81.5 |


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
