# Audit Report: Large Language Models are not Fair Evaluators

## Executive Summary

- **Paper ID:** `10_18653_v1_2024_acl_long_511_79eacec40b`
- **Status:** `completed`
- **Authors:** Peiyi Wang, Lei Li, Liang Chen, Zefan Cai, Dawei Zhu, Binghuai Lin, Yunbo Cao, Lingpeng Kong, Qi Liu, Tianyu Liu, Zhifang Sui
- **Year:** 2024
- **Venue:** Proceedings of the conference - Association for Computational Linguistics. Meeting
- **Discipline:** Physical Sciences
- **DOI:** `10.18653/v1/2024.acl-long.511`
- **arXiv ID:** `2305.17926`
- **Paper Type:** `methodological`
- **Identification Strategy:** Experimental within-item order-swap manipulation: each question-response pair is evaluated with the two candidate responses in both Assistant 1/Assistant 2 positions by GPT-4 and ChatGPT; methods without Balanced Position Calibration randomize order and average 100 runs; Multiple Evidence Calibration samples k=3 generations at temperature 1 (temperature 0 for deterministic single-generation methods); accuracy/kappa are measured against author majority-vote human annotations on the 80 Vicuna Benchmark questions.
- **Generated At:** 2026-12-17 22:58:12 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 5 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 5 |
| Deterministic Forensics Flags | 3 |
| Flags by Severity | medium: 3 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 2.2 Revealing the Positional Bias; Table 2 (parsed table_2); Figure 2] (Tables: Table 2): GPT-4 and ChatGPT as evaluators exhibit severe positional bias/sensitivity: merely swapping the order of the two candidate responses frequently reverses the judgment and changes a model's win rate, with ChatGPT strongly favouring the second position and GPT-4 favouring the first; conflicts are more likely when the underlying score gap is small.
  > that GPT-4 exhibited conflict rates of 46.3% and
- **`C2`** [Introduction; Section 4.3 Main Results; Table 4 (parsed table_3)] (Tables: Table 4): Combining Multiple Evidence Calibration (evidence before scores, k=3) with Balanced Position Calibration (evaluating in both positions and averaging) improves alignment with human majority-vote annotations over the vanilla conclusion-first evaluator for both GPT-4 and ChatGPT on the 80 annotated Vicuna items.
  > accuracy is improved by 14.3%, and the kappa
- **`C3`** [Section 4.3 Main Results point 4; Table 4 (parsed table_3)] (Tables: Table 4): At equal sampling/API budget, balancing positions in both orders (MEC k=3 + BPC k=3, six scores total) outperforms simply drawing six evidence samples in a single position (MEC k=6), indicating the gain is from position balancing rather than only from more samples.
  > “MEC (k = 3) + BPC (k = 3)” outperforms “MEC (k = 6)”, demonstrating that LLMs
- **`C4`** [Section 3.3 Human-in-the-Loop Calibration; Section 4.3 Main Results point 5; Table 4 (parsed table_3)] (Tables: Table 4): Human-in-the-Loop Calibration, sending only the top-beta=20% most BPDE-uncertain/biased examples for human assistance, raises alignment to about or above the average individual human annotator while reducing human annotation cost versus annotating all 80 items.
  > comparable Human Average accuracy, while reducing the annotation cost from $30 to $18.3, a 39%
- **`C5`** [Section 5.3 Generalization on the Pairwise Comparison Evaluation Template; Table 5 (parsed table_4)] (Tables: Table 5): The calibration methods generalize beyond the SCORING template to the direct COMPARING template (ChatGPT evaluator), and MEC alone substantially reduces the position conflict rate relative to vanilla in both templates.
  > methods are applicable to both of these templates,

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_49fa0e818147` | `table_math` | `MEDIUM` | table:table_4 | expected 100% | 321.60% | Percentage column 'ACC.' in table_4 sums to 321.60% instead of 100% (tolerance ±0.30%). (`Column 'ACC.' percentages (6 rows)`) |
| `flg_6c8948e75389` | `table_math` | `MEDIUM` | table:table_3 | expected 100% | 987.70% | Percentage column 'ACCURACY' in table_3 sums to 987.70% instead of 100% (tolerance ±0.80%). (`Column 'ACCURACY' percentages (16 rows)`) |
| `flg_8cd03b3293c8` | `table_math` | `MEDIUM` | table:table_4 | expected 100% | 210.00% | Percentage column 'C.R' in table_4 sums to 210.00% instead of 100% (tolerance ±0.20%). (`Column 'C.R' percentages (4 rows)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 5)

### [HIGH] Equal-budget MEC+BPC advantage over MEC(k=6) is within one to three items out of 80 (`tkt_69c227f2ac85`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** At the same stated cost, balancing positions beats drawing six samples in one position by only 1.6 percentage points for GPT-4 (62.5% versus 60.9%) and 3.1 points for ChatGPT (58.7% versus 55.6%) in Table 4. On 80 items those margins equal about 1.3 and 2.5 items. The text presents this comparison as demonstrating the positional-balancing effect, but no confidence interval, paired comparison, or count of items where the methods disagree is reported. Even with the integer item counts closest to the reported percentages and assuming every disagreeing item favours the balanced method, the best possible paired-test p-values are 0.50 and 0.25, so the reported aggregates cannot support a demonstrated difference at conventional levels. Repeating runs on the same 80 items does not increase the number of items. The consistent positive direction in both evaluators is suggestive, not demonstrative.

**Evidence Anchors:**
- **Location:** Section 4.3 Main Results (`text`, file `parsed/paper.md`)
> “MEC (k = 3) + BPC (k = 3)” outperforms “MEC (k = 6)”, demonstrating that LLMs
- **Location:** Table 4 (`table`, file `parsed/paper.md`)
> | GPT-4 | MEC (k = 6) | 60.9% | 0.33 | $6.38 |
- **Location:** Table 4 (`table`, file `parsed/paper.md`)
> | GPT-4 | MEC (k = 3) + BPC (k = 3) | 62.5% | 0.37 | $6.38 |
- **Location:** Table 4 (`table`, file `parsed/paper.md`)
> | ChatGPT | MEC (k = 6) | 55.6% | 0.27 | $0.34 |
- **Location:** Table 4 (`table`, file `parsed/paper.md`)
> | ChatGPT | MEC (k = 3) + BPC (k = 3) | 58.7% | 0.31 | $0.34 |
- **Location:** Section 4.2 Experimental Setup and Metric (`text`, file `parsed/paper.md`)
> calculate the average results of 100 runs to ensure

**Math / Logic Trace:**

GPT-4 margin: 62.5-60.9 = 1.6 points = 1.6*80/100 = 1.28 items. ChatGPT margin: 58.7-55.6 = 3.1 points = 2.48 items. Because the single-position percentage is a 100-run average, exact per-item discordant counts cannot be recovered from the aggregates; using the nearest integer correct-counts and the pairing most favourable to the balanced method (all discordant items in its favour, net d), the exact two-sided McNemar p-values are 2*0.5^d: GPT-4 d at most 2 gives p >= 0.50, ChatGPT d at most 3 gives p >= 0.25. Neither reaches 0.05 under any pairing consistent with the rounded marginals.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** At the same stated cost, balancing positions beats drawing six samples in one position by only 1.6 percentage points for GPT-4 (62.5% versus 60.9%) and 3.1 points for ChatGPT (58.7% versus 55.6%) in Table 4. On 80 items those margins equal about 1.3 and 2.5 items. The text presents this comparison as demonstrating the positional-balancing effect, but no confidence interval, paired comparison, or count of items where the methods disagree is reported. Even with the integer item counts closest to the reported percentages and assuming every disagreeing item favours the balanced method, the best possible paired-test p-values are 0.50 and 0.25, so the reported aggregates cannot support a demonstrated difference at conventional levels. Repeating runs on the same 80 items does not increase the number of items. The consistent positive direction in both evaluators is suggestive, not demonstrative.
  - **Anchor (Section 4.3 Main Results, `text`, `parsed/paper.md`):**
    > “MEC (k = 3) + BPC (k = 3)” outperforms “MEC (k = 6)”, demonstrating that LLMs
  - **Anchor (Table 4, `table`, `parsed/paper.md`):**
    > | GPT-4 | MEC (k = 6) | 60.9% | 0.33 | $6.38 |
  - **Anchor (Table 4, `table`, `parsed/paper.md`):**
    > | GPT-4 | MEC (k = 3) + BPC (k = 3) | 62.5% | 0.37 | $6.38 |
  - **Anchor (Table 4, `table`, `parsed/paper.md`):**
    > | ChatGPT | MEC (k = 6) | 55.6% | 0.27 | $0.34 |
  - **Anchor (Table 4, `table`, `parsed/paper.md`):**
    > | ChatGPT | MEC (k = 3) + BPC (k = 3) | 58.7% | 0.31 | $0.34 |
  - **Anchor (Section 4.2 Experimental Setup and Metric, `text`, `parsed/paper.md`):**
    > calculate the average results of 100 runs to ensure
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed the equal-cost margins in Table 4: GPT-4 62.5% versus 60.9% is 1.6 percentage points (1.28 items out of 80) and ChatGPT 58.7% versus 55.6% is 3.1 points (2.48 items). A full-text check found no confidence interval, paired comparison, or count of items on which the methods disagree anywhere in the paper. Even using the integer item counts closest to the reported percentages and the pairing most favourable to the balanced method (every disagreeing item in its favour, net gains of at most 2 and 3 items), the best possible exact two-sided paired p-values are 0.50 and 0.25, so the aggregates cannot demonstrate the difference at conventional levels; averaging 100 runs on the same 80 items does not add items. The paper's word 'demonstrating' for this comparison is therefore overstated: the consistent positive direction in both evaluators is suggestive, not demonstrative.
  - **Anchor (Section 4.3 Main Results, `text`, `parsed/paper.md`):**
    > “MEC (k = 3) + BPC (k = 3)” outperforms “MEC (k = 6)”, demonstrating that LLMs
  - **Anchor (Table 4, `table`, `parsed/paper.md`):**
    > | GPT-4 | MEC (k = 6) | 60.9% | 0.33 | $6.38 |
  - **Anchor (Table 4, `table`, `parsed/paper.md`):**
    > | GPT-4 | MEC (k = 3) + BPC (k = 3) | 62.5% | 0.37 | $6.38 |
  - **Anchor (Table 4, `table`, `parsed/paper.md`):**
    > | ChatGPT | MEC (k = 6) | 55.6% | 0.27 | $0.34 |
  - **Anchor (Table 4, `table`, `parsed/paper.md`):**
    > | ChatGPT | MEC (k = 3) + BPC (k = 3) | 58.7% | 0.31 | $0.34 |
  - **Anchor (Section 4.2 Experimental Setup and Metric, `text`, `parsed/paper.md`):**
    > calculate the average results of 100 runs to ensure

### [HIGH] HITLC and Human Average accuracies are scored against majority labels that include the predictors (`tkt_fd3910dad9fd`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The final human labels are the majority vote of three annotators on all 80 items, and every method is scored against that majority. In human-in-the-loop calibration, annotators supply the majority label on the selected 20% of items and that label becomes the system output on those items, so those 16 items, worth 20% of the score, are correct by construction rather than by held-out prediction. The reported gains over the automatic method, 11.3 points for GPT-4 and 12.6 points for ChatGPT, are smaller than this forced-correct block. The Human Average benchmark has the parallel problem that each annotator is scored against a majority including their own vote: on any item with a strict majority, at least two of the three annotators must agree with that majority by definition. The human-assisted accuracies in Table 4 and the statement that they match or beat the Human Average are therefore not held-out comparisons. This does not by itself invalidate the separate Figure 5 comparison of which items are selected, where competing selectors receive the same human replacement.

**Evidence Anchors:**
- **Location:** Section 4.1 Human Annotation (`text`, file `parsed/paper.md`)
> minutes. The final result is based on the majority
- **Location:** Section 4.1 Human Annotation (`text`, file `parsed/paper.md`)
> opinion among three annotators.
- **Location:** Section 3.3 Human-in-the-Loop Calibration (`text`, file `parsed/paper.md`)
> integrate the human annotations based on the majority opinion as described in Section 4.1.
- **Location:** Section 4.2 Experimental Setup and Metric (`text`, file `parsed/paper.md`)
> majority of human annotation results to measure
- **Location:** Section 4.3 Main Results (`text`, file `parsed/paper.md`)
> comparable Human Average accuracy, while reducing the annotation cost from $30 to $18.3, a 39%
- **Location:** Table 4 (`table`, file `parsed/paper.md`)
> | Human Average | - | 71.7% | 0.54 | $30.0 |
- **Location:** Table 4 (`table`, file `parsed/paper.md`)
> | GPT-4 | MEC (k = 3) + BPC (k = 3) + HITLC (β = 20%) | 73.8% | 0.56 | $23.1 |
- **Location:** Table 4 (`table`, file `parsed/paper.md`)
> | ChatGPT | MEC (k = 3) + BPC (k = 3) + HITLC (β = 20%) | 71.3% | 0.52 | $18.3 |

**Math / Logic Trace:**

Selected items: 20% of 80 = 16 items replaced by the same majority label used for scoring, guaranteeing 16 correct answers (20 points) on that block. Observed gains: GPT-4 (73.8-62.5)*80/100 = 9.04 items and ChatGPT (71.3-58.7)*80/100 = 10.08 items, both below 16, so forced replacement alone can account for the full gain magnitude. For a single annotator scored against a strict majority of three that includes their vote, the majority bloc has size 2 or 3, so at least 2 of 3 annotators agree by construction (a 66.7% floor on strict-majority items); the paper does not state how items with no majority would be handled.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The final human labels are the majority vote of three annotators on all 80 items, and every method is scored against that majority. In human-in-the-loop calibration, annotators supply the majority label on the selected 20% of items and that label becomes the system output on those items, so those 16 items, worth 20% of the score, are correct by construction rather than by held-out prediction. The reported gains over the automatic method, 11.3 points for GPT-4 and 12.6 points for ChatGPT, are smaller than this forced-correct block. The Human Average benchmark has the parallel problem that each annotator is scored against a majority including their own vote: on any item with a strict majority, at least two of the three annotators must agree with that majority by definition. The human-assisted accuracies in Table 4 and the statement that they match or beat the Human Average are therefore not held-out comparisons. This does not by itself invalidate the separate Figure 5 comparison of which items are selected, where competing selectors receive the same human replacement.
  - **Anchor (Section 4.1 Human Annotation, `text`, `parsed/paper.md`):**
    > minutes. The final result is based on the majority
  - **Anchor (Section 4.1 Human Annotation, `text`, `parsed/paper.md`):**
    > opinion among three annotators.
  - **Anchor (Section 3.3 Human-in-the-Loop Calibration, `text`, `parsed/paper.md`):**
    > integrate the human annotations based on the majority opinion as described in Section 4.1.
  - **Anchor (Section 4.2 Experimental Setup and Metric, `text`, `parsed/paper.md`):**
    > majority of human annotation results to measure
  - **Anchor (Section 4.3 Main Results, `text`, `parsed/paper.md`):**
    > comparable Human Average accuracy, while reducing the annotation cost from $30 to $18.3, a 39%
  - **Anchor (Table 4, `table`, `parsed/paper.md`):**
    > | Human Average | - | 71.7% | 0.54 | $30.0 |
  - **Anchor (Table 4, `table`, `parsed/paper.md`):**
    > | GPT-4 | MEC (k = 3) + BPC (k = 3) + HITLC (β = 20%) | 73.8% | 0.56 | $23.1 |
  - **Anchor (Table 4, `table`, `parsed/paper.md`):**
    > | ChatGPT | MEC (k = 3) + BPC (k = 3) + HITLC (β = 20%) | 71.3% | 0.52 | $18.3 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified the chain in the text: final human labels are the majority of three annotators (Section 4.1), human-in-the-loop calibration integrates that same majority opinion on selected examples (Section 3.3), and every method is scored against that final majority (Section 4.2). The selected 20% of 80 items (16 items, worth 20 points) are therefore correct by construction, which exceeds the observed gains over the automatic method (GPT-4 11.3 points = 9.04 items; ChatGPT 12.6 points = 10.08 items). The Human Average has the parallel defect that each annotator is scored against a majority including their own vote (at least 2 of 3 annotators agree with a strict majority by definition). No held-out split is described anywhere, so the Table 4 human-assisted accuracies and the 'comparable Human Average' statement are not held-out comparisons; as the ticket notes, the separate Figure 5 comparison of selectors, where each receives the same human replacement, is not by itself invalidated.
  - **Anchor (Section 4.1 Human Annotation, `text`, `parsed/paper.md`):**
    > minutes. The final result is based on the majority
  - **Anchor (Section 4.1 Human Annotation, `text`, `parsed/paper.md`):**
    > opinion among three annotators.
  - **Anchor (Section 3.3 Human-in-the-Loop Calibration, `text`, `parsed/paper.md`):**
    > integrate the human annotations based on the majority opinion as described in Section 4.1.
  - **Anchor (Section 4.2 Experimental Setup and Metric, `text`, `parsed/paper.md`):**
    > majority of human annotation results to measure
  - **Anchor (Section 4.3 Main Results, `text`, `parsed/paper.md`):**
    > comparable Human Average accuracy, while reducing the annotation cost from $30 to $18.3, a 39%
  - **Anchor (Table 4, `table`, `parsed/paper.md`):**
    > | Human Average | - | 71.7% | 0.54 | $30.0 |
  - **Anchor (Table 4, `table`, `parsed/paper.md`):**
    > | GPT-4 | MEC (k = 3) + BPC (k = 3) + HITLC (β = 20%) | 73.8% | 0.56 | $23.1 |
  - **Anchor (Table 4, `table`, `parsed/paper.md`):**
    > | ChatGPT | MEC (k = 3) + BPC (k = 3) + HITLC (β = 20%) | 71.3% | 0.52 | $18.3 |

### [LOW] Accuracy gains reported as percents are percentage-point differences (`tkt_e10549ca44fc`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper describes the GPT-4 change from 52.7% to 62.5% and the ChatGPT change from 44.4% to 58.7% as gains of 9.8% and 14.3%. Those numbers are differences between percentages, i.e. 9.8 and 14.3 percentage points; the relative increases are 18.6% and 32.2%. The same labelling is used for the 5.8-point template gap described as nearly 6% accuracy. The direction of the results is unchanged, but the headline magnitude is misstated.

**Evidence Anchors:**
- **Location:** Introduction (`text`, file `parsed/paper.md`)
> Our MEC and BPC enhance the evaluation alignment of GPT-4 and ChatGPT by 9.8%
- **Location:** Section 4.3 Main Results (`text`, file `parsed/paper.md`)
> accuracy is improved by 14.3%, and the kappa
- **Location:** Table 4 (`table`, file `parsed/paper.md`)
> | GPT-4 | VANILLA | 52.7% | 0.24 | $2.00 |
- **Location:** Table 4 (`table`, file `parsed/paper.md`)
> | GPT-4 | MEC (k = 3) + BPC (k = 3) | 62.5% | 0.37 | $6.38 |
- **Location:** Table 4 (`table`, file `parsed/paper.md`)
> | ChatGPT | VANILLA | 44.4% | 0.06 | $0.10 |
- **Location:** Table 4 (`table`, file `parsed/paper.md`)
> | ChatGPT | MEC (k = 3) + BPC (k = 3) | 58.7% | 0.31 | $0.34 |
- **Location:** Section 5.3 (`text`, file `parsed/paper.md`)
> performance gap (nearly 6% accuracy) between

**Math / Logic Trace:**

GPT-4: 62.5 - 52.7 = 9.8 percentage points; relative increase = 9.8 / 52.7 * 100 = 18.6%. ChatGPT: 58.7 - 44.4 = 14.3 percentage points; relative increase = 14.3 / 44.4 * 100 = 32.2%. Template gap: 50.2 - 44.4 = 5.8 percentage points; relative increase = 5.8 / 44.4 * 100 = 13.1%.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper describes the GPT-4 change from 52.7% to 62.5% and the ChatGPT change from 44.4% to 58.7% as gains of 9.8% and 14.3%. Those numbers are differences between percentages, i.e. 9.8 and 14.3 percentage points; the relative increases are 18.6% and 32.2%. The same labelling is used for the 5.8-point template gap described as nearly 6% accuracy. The direction of the results is unchanged, but the headline magnitude is misstated.
  - **Anchor (Introduction, `text`, `parsed/paper.md`):**
    > Our MEC and BPC enhance the evaluation alignment of GPT-4 and ChatGPT by 9.8%
  - **Anchor (Section 4.3 Main Results, `text`, `parsed/paper.md`):**
    > accuracy is improved by 14.3%, and the kappa
  - **Anchor (Table 4, `table`, `parsed/paper.md`):**
    > | GPT-4 | VANILLA | 52.7% | 0.24 | $2.00 |
  - **Anchor (Table 4, `table`, `parsed/paper.md`):**
    > | GPT-4 | MEC (k = 3) + BPC (k = 3) | 62.5% | 0.37 | $6.38 |
  - **Anchor (Table 4, `table`, `parsed/paper.md`):**
    > | ChatGPT | VANILLA | 44.4% | 0.06 | $0.10 |
  - **Anchor (Table 4, `table`, `parsed/paper.md`):**
    > | ChatGPT | MEC (k = 3) + BPC (k = 3) | 58.7% | 0.31 | $0.34 |
  - **Anchor (Section 5.3, `text`, `parsed/paper.md`):**
    > performance gap (nearly 6% accuracy) between
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified from Table 4: GPT-4 rises 52.7% to 62.5% (9.8 percentage points; 18.6% relatively) and ChatGPT rises 44.4% to 58.7% (14.3 percentage points; 32.2% relatively), and the template gap is 50.2-44.4=5.8 percentage points. The paper labels these differences as percents in the Introduction, Section 4.3 and Section 5.3, and no passage redefines them as percentage points. The direction of the results is unchanged, so this is a minor magnitude-labelling flaw.
  - **Anchor (Introduction, `text`, `parsed/paper.md`):**
    > Our MEC and BPC enhance the evaluation alignment of GPT-4 and ChatGPT by 9.8%
  - **Anchor (Section 4.3 Main Results, `text`, `parsed/paper.md`):**
    > accuracy is improved by 14.3%, and the kappa
  - **Anchor (Table 4, `table`, `parsed/paper.md`):**
    > | GPT-4 | VANILLA | 52.7% | 0.24 | $2.00 |
  - **Anchor (Table 4, `table`, `parsed/paper.md`):**
    > | GPT-4 | MEC (k = 3) + BPC (k = 3) | 62.5% | 0.37 | $6.38 |
  - **Anchor (Table 4, `table`, `parsed/paper.md`):**
    > | ChatGPT | VANILLA | 44.4% | 0.06 | $0.10 |
  - **Anchor (Table 4, `table`, `parsed/paper.md`):**
    > | ChatGPT | MEC (k = 3) + BPC (k = 3) | 58.7% | 0.31 | $0.34 |
  - **Anchor (Section 5.3, `text`, `parsed/paper.md`):**
    > performance gap (nearly 6% accuracy) between

### [LOW] COMPARING MEC+BPC accuracy of 60.3% cannot arise from 80 items as described (`tkt_64d4e3b42f45`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `grim_failure`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 5 reports 60.3% accuracy for the COMPARING template with MEC+BPC on the 80-item benchmark. With one final correct-or-incorrect decision per item, attainable accuracies are counts out of 80, in steps of 1.25%; the values nearest 60.3% are 60.00% (48/80) and 61.25% (49/80), so 60.3% cannot result from rounding a count out of 80 to one decimal place. The stated averaging of 100 runs applies to methods without balanced position calibration, so a repeated-run average or excluded items would be an undisclosed change of procedure, and a typographical error is the other possibility. Either way the printed number is not reproducible from the stated design, although replacing it with the nearest attainable value would not overturn the improvement over the 50.2% vanilla COMPARING result.

**Evidence Anchors:**
- **Location:** Table 5 (`table`, file `parsed/paper.md`)
> | COMPARING | MEC + BPC | 60.3% | 0.35 | N/A |
- **Location:** Section 4.1 Human Annotation (`text`, file `parsed/paper.md`)
> GPT and Vicuna-13B independently in all 80 Vicuna Benchmark questions.
- **Location:** Section 4.2 Experimental Setup and Metric (`text`, file `parsed/paper.md`)
> methods that do not utilize BPC, we randomize the
- **Location:** Section 4.2 Experimental Setup and Metric (`text`, file `parsed/paper.md`)
> calculate the average results of 100 runs to ensure
- **Location:** Section 3.2 Balanced Position Calibration (`text`, file `parsed/paper.md`)
> and we regard the response with the higher average

**Math / Logic Trace:**

For n=80 the attainable percentages are k*100/80 for integer k. Values that round to 60.3% at one decimal lie in [60.25, 60.35), which contains no multiple of 1.25. Nearest attainable values: 48/80 = 60.00% (0.30 points away) and 49/80 = 61.25% (0.95 points away), both far outside the 0.05-point rounding tolerance.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 5 reports 60.3% accuracy for the COMPARING template with MEC+BPC on the 80-item benchmark. With one final correct-or-incorrect decision per item, attainable accuracies are counts out of 80, in steps of 1.25%; the values nearest 60.3% are 60.00% (48/80) and 61.25% (49/80), so 60.3% cannot result from rounding a count out of 80 to one decimal place. The stated averaging of 100 runs applies to methods without balanced position calibration, so a repeated-run average or excluded items would be an undisclosed change of procedure, and a typographical error is the other possibility. Either way the printed number is not reproducible from the stated design, although replacing it with the nearest attainable value would not overturn the improvement over the 50.2% vanilla COMPARING result.
  - **Anchor (Table 5, `table`, `parsed/paper.md`):**
    > | COMPARING | MEC + BPC | 60.3% | 0.35 | N/A |
  - **Anchor (Section 4.1 Human Annotation, `text`, `parsed/paper.md`):**
    > GPT and Vicuna-13B independently in all 80 Vicuna Benchmark questions.
  - **Anchor (Section 4.2 Experimental Setup and Metric, `text`, `parsed/paper.md`):**
    > methods that do not utilize BPC, we randomize the
  - **Anchor (Section 4.2 Experimental Setup and Metric, `text`, `parsed/paper.md`):**
    > calculate the average results of 100 runs to ensure
  - **Anchor (Section 3.2 Balanced Position Calibration, `text`, `parsed/paper.md`):**
    > and we regard the response with the higher average
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Checked the full text, tables and footnote: the benchmark has 80 items, a balanced-position method produces one final higher-average-score decision per item, and the stated averaging of 100 runs is explicitly for methods that do not use balanced position calibration. Counts out of 80 step by 1.25 percentage points, so the nearest attainable values to the reported 60.3% are 60.00% (48/80) and 61.25% (49/80); no multiple of 1.25 rounds to 60.3% at one decimal. No passage discloses excluded items or repeated-run averaging for this method, so as described the printed number is irreproducible (typographical error or undisclosed procedure), though the nearest attainable value would not overturn the improvement over vanilla. Minor as ticketed.
  - **Anchor (Table 5, `table`, `parsed/paper.md`):**
    > | COMPARING | MEC + BPC | 60.3% | 0.35 | N/A |
  - **Anchor (Section 4.1 Human Annotation, `text`, `parsed/paper.md`):**
    > GPT and Vicuna-13B independently in all 80 Vicuna Benchmark questions.
  - **Anchor (Section 4.2 Experimental Setup and Metric, `text`, `parsed/paper.md`):**
    > methods that do not utilize BPC, we randomize the
  - **Anchor (Section 4.2 Experimental Setup and Metric, `text`, `parsed/paper.md`):**
    > calculate the average results of 100 runs to ensure
  - **Anchor (Section 3.2 Balanced Position Calibration, `text`, `parsed/paper.md`):**
    > and we regard the response with the higher average

### [LOW] GPT-4 HITLC cost in Table 4 does not follow from the stated wage, time and 20% majority protocol (`tkt_5af3072875fa`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The cost footnote assumes $7.5 per hour and three minutes per item, i.e. $0.375 per annotator per item and $30 per annotator for all 80 items. Human-in-the-loop calibration at 20% therefore covers 16 items, and taking a majority of three annotators costs 16 x 3 x $0.375 = $18.00 in human labour. Adding the Table 4 automatic cost for GPT-4 ($6.38) gives $24.38, not the reported $23.1, a difference of $1.28. The same formula for ChatGPT gives $18.34, matching the reported $18.3 after rounding to one decimal place, so the discrepancy is specific to the GPT-4 row and is unexplained. It understates the GPT-4 human-assisted total cost by about 5%, while leaving the ChatGPT cost-saving statement unaffected.

**Evidence Anchors:**
- **Location:** Footnote to Section 4.3 (`footnote`, file `parsed/paper.md`)
> near $7.5, which can be found at https://www.worker.
- **Location:** Footnote to Section 4.3 (`footnote`, file `parsed/paper.md`)
> gov/. On average, annotating an example takes 3 minutes,
- **Location:** Footnote to Section 4.3 (`footnote`, file `parsed/paper.md`)
> in total. Consequently, the cost per annotator amounts to $30.
- **Location:** Section 3.3 Human-in-the-Loop Calibration (`text`, file `parsed/paper.md`)
> integrate the human annotations based on the majority opinion as described in Section 4.1.
- **Location:** Table 4 (`table`, file `parsed/paper.md`)
> | GPT-4 | MEC (k = 3) + BPC (k = 3) | 62.5% | 0.37 | $6.38 |
- **Location:** Table 4 (`table`, file `parsed/paper.md`)
> | GPT-4 | MEC (k = 3) + BPC (k = 3) + HITLC (β = 20%) | 73.8% | 0.56 | $23.1 |
- **Location:** Table 4 (`table`, file `parsed/paper.md`)
> | ChatGPT | MEC (k = 3) + BPC (k = 3) + HITLC (β = 20%) | 71.3% | 0.52 | $18.3 |

**Math / Logic Trace:**

Per-item annotator cost = 7.5 * 3/60 = $0.375. Full annotator cost = 80 * 0.375 = $30.00, as stated. HITLC human cost = 0.20*80 * 3 * 0.375 = $18.00. GPT-4 predicted total = 18.00 + 6.38 = $24.38 versus reported $23.1 (difference $1.28). ChatGPT predicted total = 18.00 + 0.34 = $18.34 versus reported $18.3 (difference $0.04, consistent with rounding).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The cost footnote assumes $7.5 per hour and three minutes per item, i.e. $0.375 per annotator per item and $30 per annotator for all 80 items. Human-in-the-loop calibration at 20% therefore covers 16 items, and taking a majority of three annotators costs 16 x 3 x $0.375 = $18.00 in human labour. Adding the Table 4 automatic cost for GPT-4 ($6.38) gives $24.38, not the reported $23.1, a difference of $1.28. The same formula for ChatGPT gives $18.34, matching the reported $18.3 after rounding to one decimal place, so the discrepancy is specific to the GPT-4 row and is unexplained. It understates the GPT-4 human-assisted total cost by about 5%, while leaving the ChatGPT cost-saving statement unaffected.
  - **Anchor (Footnote to Section 4.3, `footnote`, `parsed/paper.md`):**
    > near $7.5, which can be found at https://www.worker.
  - **Anchor (Footnote to Section 4.3, `footnote`, `parsed/paper.md`):**
    > gov/. On average, annotating an example takes 3 minutes,
  - **Anchor (Footnote to Section 4.3, `footnote`, `parsed/paper.md`):**
    > in total. Consequently, the cost per annotator amounts to $30.
  - **Anchor (Section 3.3 Human-in-the-Loop Calibration, `text`, `parsed/paper.md`):**
    > integrate the human annotations based on the majority opinion as described in Section 4.1.
  - **Anchor (Table 4, `table`, `parsed/paper.md`):**
    > | GPT-4 | MEC (k = 3) + BPC (k = 3) | 62.5% | 0.37 | $6.38 |
  - **Anchor (Table 4, `table`, `parsed/paper.md`):**
    > | GPT-4 | MEC (k = 3) + BPC (k = 3) + HITLC (β = 20%) | 73.8% | 0.56 | $23.1 |
  - **Anchor (Table 4, `table`, `parsed/paper.md`):**
    > | ChatGPT | MEC (k = 3) + BPC (k = 3) + HITLC (β = 20%) | 71.3% | 0.52 | $18.3 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Recomputed from the paper's own footnote and protocol: $7.5/hour for 3 minutes is $0.375 per annotator-item ($30 for 80 items, as stated); 20% human assistance with three-annotator majority is 16 x 3 x $0.375 = $18.00. Adding the Table 4 automatic cost predicts $24.38 for GPT-4 (reported $23.1, difference $1.28) but $18.34 for ChatGPT (reported $18.3, consistent with rounding). No alternative wage, time, annotator count or API-cost assumption for the GPT-4 row appears in the text or footnote, so this is a genuine unexplained arithmetic inconsistency, minor in impact and specific to the GPT-4 row.
  - **Anchor (Footnote to Section 4.3, `footnote`, `parsed/paper.md`):**
    > near $7.5, which can be found at https://www.worker.
  - **Anchor (Footnote to Section 4.3, `footnote`, `parsed/paper.md`):**
    > gov/. On average, annotating an example takes 3 minutes,
  - **Anchor (Footnote to Section 4.3, `footnote`, `parsed/paper.md`):**
    > in total. Consequently, the cost per annotator amounts to $30.
  - **Anchor (Section 3.3 Human-in-the-Loop Calibration, `text`, `parsed/paper.md`):**
    > integrate the human annotations based on the majority opinion as described in Section 4.1.
  - **Anchor (Table 4, `table`, `parsed/paper.md`):**
    > | GPT-4 | MEC (k = 3) + BPC (k = 3) | 62.5% | 0.37 | $6.38 |
  - **Anchor (Table 4, `table`, `parsed/paper.md`):**
    > | GPT-4 | MEC (k = 3) + BPC (k = 3) + HITLC (β = 20%) | 73.8% | 0.56 | $23.1 |
  - **Anchor (Table 4, `table`, `parsed/paper.md`):**
    > | ChatGPT | MEC (k = 3) + BPC (k = 3) + HITLC (β = 20%) | 71.3% | 0.52 | $18.3 |


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
