# Audit Report: Ego4D: Around the World in 3,000 Hours of Egocentric Video

## Executive Summary

- **Paper ID:** `arxiv_2110_07058_bb4799679d`
- **Status:** `in_review`
- **Authors:** Kristen Grauman, Andrew Westbury, Eugene Byrne, Zachary Chavis, Antonino Furnari, Rohit Girdhar, Jackson Hamburger, Hao Jiang, Miao Liu, Xingyu Liu, Miguel Martin, Tushar Nagarajan, Ilija Radosavovic, Santhosh Kumar Ramakrishnan, Fiona Ryan, Jayant Sharma, Michael Wray, Mengmeng Xu, Eric Zhongcong Xu, Chen Zhao, Siddhant Bansal, Dhruv Batra, Vincent Cartillier, Sean Crane, Tien Do, Morrie Doulaty, Akshay Erapalli, Christoph Feichtenhofer, Adriano Fragomeni, Qichen Fu, Abrham Gebreselasie, Cristina Gonzalez, James Hillis, Xuhua Huang, Yifei Huang, Wenqi Jia, Weslie Khoo, Jachym Kolar, Satwik Kottur, Anurag Kumar, Federico Landini, Chao Li, Yanghao Li, Zhenqiang Li, Karttikeya Mangalam, Raghava Modhugu, Jonathan Munro, Tullie Murrell, Takumi Nishiyasu, Will Price, Paola Ruiz Puentes, Merey Ramazanova, Leda Sari, Kiran Somasundaram, Audrey Southerland, Yusuke Sugano, Ruijie Tao, Minh Vo, Yuchen Wang, Xindi Wu, Takuma Yagi, Ziwei Zhao, Yunyi Zhu, Pablo Arbelaez, David Crandall, Dima Damen, Giovanni Maria Farinella, Christian Fuegen, Bernard Ghanem, Vamsi Krishna Ithapu, C. V. Jawahar, Hanbyul Joo, Kris Kitani, Haizhou Li, Richard Newcombe, Aude Oliva, Hyun Soo Park, James M. Rehg, Yoichi Sato, Jianbo Shi, Mike Zheng Shou, Antonio Torralba, Lorenzo Torresani, Mingfei Yan, Jitendra Malik
- **Year:** 2021
- **Venue:** IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings - IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/cvpr52688.2022.01842`
- **arXiv ID:** `2110.07058`
- **Paper Type:** `methodological`
- **Identification Strategy:** None (no causal identification) — dataset construction and descriptive benchmark baseline evaluation with train/val/test splits
- **Generated At:** 2026-12-18 00:06:58 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 7 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 4 |
| Total Tickets | 11 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Introduction; Related Work — Egocentric video datasets; Ego4D Dataset — Collection strategy and camera wearers] (Tables: Table 1): Ego4D's first release (Ego4D-3K) is an order of magnitude larger than prior largest egocentric datasets: 3,670 hours of video from 931 unique camera wearers across 74 locations and 9 countries, spanning hundreds of scenarios/environments, versus 100 hours for EPIC-KITCHENS and 71 people for Charades-Ego.
  > Ego4D is an order of magnitude larger than today's largest egocentric datasets both in terms of hours of video (\numhours hours vs. 100 in \cite{Damen2020RESCALING}) and unique camera wearers (\numpeople people vs. 71 in \cite{charades-ego})
- **`C2`** [Narrations of Camera Wearer Activity; Appendix — Narrations / Narration analysis] (Tables: Table 1, Table 2): All Ego4D video is narrated before other annotation, with two independent narrations per video; narrations average 13.2 sentences per minute, total 3.85 million sentences, using 1,772 unique verbs and 4,336 unique nouns, forming the basis for taxonomies and benchmark data selection.
  > The narrations are temporally dense: on average we received 13.2 sentences per minute of video, for a total of \numnarrationsentences sentences. In total the narrations describe the Ego4D video using 1,772 unique verbs (activities) and 4,336 unique nouns (objects).
- **`C3`** [Ego4D Benchmark Suite; Appendix — Benchmark Data Splits (Table 3)] (Tables: Table 3): The benchmark suite comprises five benchmarks covering past (Episodic Memory), present (Hands and Objects, Audio-Visual Diarization, Social Interactions) and future (Forecasting), with first-release annotated amounts in Table 3 ranging from 47.7 hours for AVD/Social to 432.9 hours for EM VQ-2D, on top of the narrated full dataset.
  > The five benchmarks tackle the past, present, and future of first-person video. See Figure \ref{fig:benchmarks}. The following sections introduce each task and its annotations. The first dataset release has annotations for \FEB{48-1,000 hours} of data per benchmark, on top of the \numhours hours of data that is narrated.
- **`C4`** [Ego4D Benchmark Suite — Episodic Memory (Annotations); Appendix — Episodic Memory Benchmark (Data Analysis, Baselines, Discussion); Tables 6-13] (Tables: Table 6, Table 7, Table 8, Table 9, Table 11, Table 12, Table 13): Episodic Memory contains roughly 74K queries spanning 800 hours of video across NLQ, visual queries (VQ-2D/VQ-3D) and moment queries, and its baselines localize answers poorly: the best Table 9 VQ2D row reaches Succ 39.8% (val) / 41.6% (test) but tAP 0.12 and stAP 0.04/0.05; Moment Queries average mAP is 6.03% val / 5.68% test (Table 12); NLQ r@1 at IoU=0.3 is about 5-6% (Table 11).
  > In total, we have $\sim$74K total queries spanning $800$ hours of video.
- **`C5`** [Appendix — Forecasting Benchmark (Short-Term Object Interaction Anticipation Results and Discussion); Table 36] (Tables: Table 36): Forecasting short-term object interaction anticipation is very hard for the baseline: FRCNN+SF achieves Overall Top-5 mAP of only 2.07% val / 2.45% test, well above the detector-plus-random-verb/TTC baseline (0.34% / 0.44%), while noun-only mAP is identical for both methods (17.55% val / 20.45% test), so the gain comes from predicted verbs/TTC.
  > The short-term object interaction anticipation results highlight that the proposed task is challenging, with the baseline achieving an overall Top-5 $mAP$ of \FEB{$2.07%$} on the validation set and \FEB{$2.45%$} on the test set.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 7)

### [HIGH] Claim that more past video steadily improves long-term forecasting is contradicted by Table 39 (`tkt_4502ac04b3bf`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The caption of Table 39 and the accompanying discussion say performance increases with more input context, and lower scores are better for this task. The table itself does not show a steady increase: moving from 2 to 4 input clips makes all three scores worse (verb 0.743 to 0.744, noun 0.790 to 0.796, action 0.946 to 0.947), and moving from 2 to 8 clips makes the verb score worse (0.743 to 0.745) even though noun and action improve slightly. No metric improves at both steps, so the stated benefit of simply adding more past video is not supported as written.

**Evidence Anchors:**
- **Location:** Appendix — Forecasting Benchmark, Table 39 caption (`table`, file `parsed/paper.md`)
> Long term anticipation - varying number of input clips. MultiHead decoder used for all models. Performance increases with more input context.
- **Location:** Appendix — Forecasting Benchmark, Table 37 caption (`table`, file `parsed/paper.md`)
> Results of the long-term action anticipation task. Lower is better. See text for discussion.
- **Location:** Appendix — Forecasting Benchmark, Table 39, 2-clip row (`table`, file `parsed/paper.md`)
> | 2 | SlowFast | Transformer | 0.743 | 0.790 | 0.946 |
- **Location:** Appendix — Forecasting Benchmark, Table 39, 4-clip row (`table`, file `parsed/paper.md`)
> | 4 | SlowFast | Transformer | 0.744 | 0.796 | 0.947 |
- **Location:** Appendix — Forecasting Benchmark, Table 39, 8-clip row (`table`, file `parsed/paper.md`)
> | 8 | SlowFast | Transformer | 0.745 | 0.779 | 0.941 |
- **Location:** Appendix — Forecasting Benchmark, Long-Term Action Anticipation discussion of past context (`appendix`, file `parsed/paper.md`)
> Overall, performance increases as more context information is provided to the model

**Math / Logic Trace:**

Lower edit distance is better (Table 37 caption). Table 39 verb: 0.743 (2 clips) -> 0.744 (4) -> 0.745 (8), strictly worsening. Noun: 0.790 -> 0.796 (worse) -> 0.779. Action: 0.946 -> 0.947 (worse) -> 0.941. Hence the 2->4 step worsens all three metrics and no metric improves monotonically, contradicting 'Performance increases with more input context' and 'Overall, performance increases as more context information is provided'.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The caption of Table 39 and the accompanying discussion say performance increases with more input context, and lower scores are better for this task. The table itself does not show a steady increase: moving from 2 to 4 input clips makes all three scores worse (verb 0.743 to 0.744, noun 0.790 to 0.796, action 0.946 to 0.947), and moving from 2 to 8 clips makes the verb score worse (0.743 to 0.745) even though noun and action improve slightly. No metric improves at both steps, so the stated benefit of simply adding more past video is not supported as written.
  - **Anchor (Appendix — Forecasting Benchmark, Table 39 caption, `table`, `parsed/paper.md`):**
    > Long term anticipation - varying number of input clips. MultiHead decoder used for all models. Performance increases with more input context.
  - **Anchor (Appendix — Forecasting Benchmark, Table 37 caption, `table`, `parsed/paper.md`):**
    > Results of the long-term action anticipation task. Lower is better. See text for discussion.
  - **Anchor (Appendix — Forecasting Benchmark, Table 39, 2-clip row, `table`, `parsed/paper.md`):**
    > | 2 | SlowFast | Transformer | 0.743 | 0.790 | 0.946 |
  - **Anchor (Appendix — Forecasting Benchmark, Table 39, 4-clip row, `table`, `parsed/paper.md`):**
    > | 4 | SlowFast | Transformer | 0.744 | 0.796 | 0.947 |
  - **Anchor (Appendix — Forecasting Benchmark, Table 39, 8-clip row, `table`, `parsed/paper.md`):**
    > | 8 | SlowFast | Transformer | 0.745 | 0.779 | 0.941 |
  - **Anchor (Appendix — Forecasting Benchmark, Long-Term Action Anticipation discussion of past context, `appendix`, `parsed/paper.md`):**
    > Overall, performance increases as more context information is provided to the model
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 39, its caption, the Table 37 caption stating lower is better, and the full long-term discussion. Verb worsens monotonically 0.743 to 0.744 to 0.745 as clips go 2 to 4 to 8; the 2-to-4 step worsens all three scores (noun 0.790 to 0.796, action 0.946 to 0.947); no metric improves at both steps. No footnote, appendix caveat, or uncertainty discussion rescues the captions/discussion claim that performance increases with more input context. The benefit as written is contradicted by the table.
  - **Anchor (Appendix — Forecasting Benchmark, Table 39 caption, `table`, `parsed/paper.md`):**
    > Long term anticipation - varying number of input clips. MultiHead decoder used for all models. Performance increases with more input context.
  - **Anchor (Appendix — Forecasting Benchmark, Table 37 caption, `table`, `parsed/paper.md`):**
    > Results of the long-term action anticipation task. Lower is better. See text for discussion.
  - **Anchor (Appendix — Forecasting Benchmark, Table 39, 2-clip row, `table`, `parsed/paper.md`):**
    > | 2 | SlowFast | Transformer | 0.743 | 0.790 | 0.946 |
  - **Anchor (Appendix — Forecasting Benchmark, Table 39, 4-clip row, `table`, `parsed/paper.md`):**
    > | 4 | SlowFast | Transformer | 0.744 | 0.796 | 0.947 |
  - **Anchor (Appendix — Forecasting Benchmark, Table 39, 8-clip row, `table`, `parsed/paper.md`):**
    > | 8 | SlowFast | Transformer | 0.745 | 0.779 | 0.941 |
  - **Anchor (Appendix — Forecasting Benchmark, Long-Term Action Anticipation discussion of past context, `appendix`, `parsed/paper.md`):**
    > Overall, performance increases as more context information is provided to the model

### [HIGH] Main long-term results row matches the 8-clip ablation row, not the stated 2-clip default (`tkt_20e9eac26f96`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `sample_size_drift`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The training details say all long-term baselines sample 2 input clips unless otherwise specified, and no number of clips is specified for the main Table 37 results. Yet the SlowFast plus Transformer plus MultiHead row in Table 37 on validation (0.745, 0.779, 0.941) is identical in all three scores to Table 39's 8-clip row, and differs from Table 39's 2-clip row (0.743, 0.790, 0.946). Either the main transformer result was run with 8 clips, which would confound the transformer-versus-concatenation comparison in Table 37 with different amounts of past video, or the 8-clip ablation row was copied from the main run. As written, the configuration behind the headline long-term comparison cannot be reconciled.

**Evidence Anchors:**
- **Location:** Appendix — Forecasting Benchmark, Long-Term Action Anticipation training details (`appendix`, file `parsed/paper.md`)
> For all baselines, we sample $2$ input clips to capture past context unless otherwise specified.
- **Location:** Appendix — Forecasting Benchmark, Table 37, validation SlowFast Transformer MultiHead row (`table`, file `parsed/paper.md`)
> | SlowFast | Transformer | MultiHead | 0.745 | 0.779 | 0.941 |
- **Location:** Appendix — Forecasting Benchmark, Table 39, 2-clip row (`table`, file `parsed/paper.md`)
> | 2 | SlowFast | Transformer | 0.743 | 0.790 | 0.946 |
- **Location:** Appendix — Forecasting Benchmark, Table 39, 8-clip row (`table`, file `parsed/paper.md`)
> | 8 | SlowFast | Transformer | 0.745 | 0.779 | 0.941 |

**Math / Logic Trace:**

Table 37 validation transformer triple is (0.745, 0.779, 0.941). Table 39 triples are (0.743, 0.790, 0.946) for 2 clips and (0.745, 0.779, 0.941) for 8 clips. Equality holds only for the 8-clip row (differences from the 2-clip row are +0.002, -0.011, -0.005). The stated default is 2 clips and Table 37 specifies no alternative number, so the main row's provenance contradicts the stated setup; the transformer advantage over concatenation in Table 37 may partly reflect extra past context rather than the aggregator alone.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The training details say all long-term baselines sample 2 input clips unless otherwise specified, and no number of clips is specified for the main Table 37 results. Yet the SlowFast plus Transformer plus MultiHead row in Table 37 on validation (0.745, 0.779, 0.941) is identical in all three scores to Table 39's 8-clip row, and differs from Table 39's 2-clip row (0.743, 0.790, 0.946). Either the main transformer result was run with 8 clips, which would confound the transformer-versus-concatenation comparison in Table 37 with different amounts of past video, or the 8-clip ablation row was copied from the main run. As written, the configuration behind the headline long-term comparison cannot be reconciled.
  - **Anchor (Appendix — Forecasting Benchmark, Long-Term Action Anticipation training details, `appendix`, `parsed/paper.md`):**
    > For all baselines, we sample $2$ input clips to capture past context unless otherwise specified.
  - **Anchor (Appendix — Forecasting Benchmark, Table 37, validation SlowFast Transformer MultiHead row, `table`, `parsed/paper.md`):**
    > | SlowFast | Transformer | MultiHead | 0.745 | 0.779 | 0.941 |
  - **Anchor (Appendix — Forecasting Benchmark, Table 39, 2-clip row, `table`, `parsed/paper.md`):**
    > | 2 | SlowFast | Transformer | 0.743 | 0.790 | 0.946 |
  - **Anchor (Appendix — Forecasting Benchmark, Table 39, 8-clip row, `table`, `parsed/paper.md`):**
    > | 8 | SlowFast | Transformer | 0.745 | 0.779 | 0.941 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. Training details state a default of 2 input clips unless otherwise specified, and Table 37 specifies no alternative number. Yet its validation SlowFast/Transformer/MultiHead triple (0.745, 0.779, 0.941) is identical to Table 39's 8-clip row and differs from the 2-clip row (0.743, 0.790, 0.946). I checked the results text and discussion: although one sentence mentions larger context for the transformer aggregator, no number of clips is specified for Table 37, so the provenance cannot be reconciled and the transformer-versus-concatenation comparison may be confounded by unequal past context. No valid defence in text, captions, or appendices.
  - **Anchor (Appendix — Forecasting Benchmark, Long-Term Action Anticipation training details, `appendix`, `parsed/paper.md`):**
    > For all baselines, we sample $2$ input clips to capture past context unless otherwise specified.
  - **Anchor (Appendix — Forecasting Benchmark, Table 37, validation SlowFast Transformer MultiHead row, `table`, `parsed/paper.md`):**
    > | SlowFast | Transformer | MultiHead | 0.745 | 0.779 | 0.941 |
  - **Anchor (Appendix — Forecasting Benchmark, Table 39, 2-clip row, `table`, `parsed/paper.md`):**
    > | 2 | SlowFast | Transformer | 0.743 | 0.790 | 0.946 |
  - **Anchor (Appendix — Forecasting Benchmark, Table 39, 8-clip row, `table`, `parsed/paper.md`):**
    > | 8 | SlowFast | Transformer | 0.745 | 0.779 | 0.941 |

### [HIGH] Random-guess mAP in Tables 30-31 is incompatible with the stated always-positive chance model (`tkt_4a51ab209bd8`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Table 30 the paper explains the random-guess accuracy of about 8% by saying the model always predicts looking-at-me and 92% of test cases are negative, so only about 8% of cases are positive. With about 8% positives, a purely random ranking should score about 8% average precision for the looking-at-me class, not the reported 50.96%. The reported value near 50% matches averaging the positive-class score with the negative-class score, but the paper never states that averaging, and a constant always-positive model would give exactly 50% under that averaging rather than 51.19% / 50.96%. The same pattern appears for talking-to-me on validation (32.44% accuracy but 53.82% mAP). Readers therefore cannot tell whether the baseline mAP values of 78.07% and 55.06% are positive-class scores or averages over both classes, which matters greatly when one class is 92% of the data.

**Evidence Anchors:**
- **Location:** Appendix: Social Interaction Benchmark, LAM results paragraph following Table 30 (`text`, file `parsed/paper.md`)
> The random guess model achieves about 8% accuracy because the negative samples account for 92% of the test split and the model always predicts looking at me.
- **Location:** Table 30 (Results of LAM), Random Guess row (`table`, file `parsed/paper.md`)
> | Random Guess | 8.57 | 51.19 | 7.98 | 50.96 |
- **Location:** Table 31 (Results of TTM), Random Guess row (`table`, file `parsed/paper.md`)
> | Random Guess | 32.44 | 53.82 | 47.41 | 50.16 |
- **Location:** Ego4D Benchmark Suite - Social Interactions, Evaluation metrics and baselines (`text`, file `parsed/paper.md`)
> We use mean average precision (mAP) and Top-1 accuracy to quantify the classification performance for both tasks. Unlike AVD, we measure precision at every frame.

**Math / Logic Trace:**

LAM test: paper states negatives are 92% and the chance model always predicts the positive label, so positive prevalence p = 100-92.02 = 7.98% (exactly the Table 30 test Acc). For random ranking scores, expected average precision for the positive class equals prevalence, 7.98%, but Table 30 reports random mAP 50.96%, a 42.98pp discrepancy (val: 51.19-8.57=42.62pp). Averaging positive- and negative-class AP gives (7.98+92.02)/2 = 50.00% regardless of prevalence, matching the near-50% reported values, but that macro-averaging is never stated for the binary label y; moreover a constant-score always-positive model would yield macro AP exactly 50.00%, not 50.96%/51.19%, so the Acc and mAP in the same row cannot come from the single chance model described. TTM val shows the same gap under the same always-positive reading: 53.82-32.44=21.38pp. Baseline mAPs (78.07% LAM, 55.06% TTM) are therefore not interpretable as positive-class AP as a reader would assume.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 30 the paper explains the random-guess accuracy of about 8% by saying the model always predicts looking-at-me and 92% of test cases are negative, so only about 8% of cases are positive. With about 8% positives, a purely random ranking should score about 8% average precision for the looking-at-me class, not the reported 50.96%. The reported value near 50% matches averaging the positive-class score with the negative-class score, but the paper never states that averaging, and a constant always-positive model would give exactly 50% under that averaging rather than 51.19% / 50.96%. The same pattern appears for talking-to-me on validation (32.44% accuracy but 53.82% mAP). Readers therefore cannot tell whether the baseline mAP values of 78.07% and 55.06% are positive-class scores or averages over both classes, which matters greatly when one class is 92% of the data.
  - **Anchor (Appendix: Social Interaction Benchmark, LAM results paragraph following Table 30, `text`, `parsed/paper.md`):**
    > The random guess model achieves about 8% accuracy because the negative samples account for 92% of the test split and the model always predicts looking at me.
  - **Anchor (Table 30 (Results of LAM), Random Guess row, `table`, `parsed/paper.md`):**
    > | Random Guess | 8.57 | 51.19 | 7.98 | 50.96 |
  - **Anchor (Table 31 (Results of TTM), Random Guess row, `table`, `parsed/paper.md`):**
    > | Random Guess | 32.44 | 53.82 | 47.41 | 50.16 |
  - **Anchor (Ego4D Benchmark Suite - Social Interactions, Evaluation metrics and baselines, `text`, `parsed/paper.md`):**
    > We use mean average precision (mAP) and Top-1 accuracy to quantify the classification performance for both tasks. Unlike AVD, we measure precision at every frame.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified for LAM (Table 30), unconditional on any assumption: the paper defines the chance model as always predicting looking-at-me and states 92% of test cases are negative, so test positive prevalence is 7.98% (exactly the reported Random Guess Acc). A random ranking / constant-score model has expected positive-class AP = prevalence = 7.98%, yet the table reports mAP 50.96% (val: 51.19% vs prevalence 8.57%, gaps of 42.98pp and 42.62pp). The near-50% values are what an undisclosed average of positive- and negative-class AP gives ((7.98+92.02)/2 = 50.00%), but the paper never states macro-averaging for the binary label y - it only says 'mean average precision (mAP)' with no definition of what is averaged - and a constant always-positive model would give exactly 50.00% under macro-averaging, not 51.19%/50.96%. I searched the main text, the Social appendix (including raw appendix-social.tex), and the Discussion for any definition that resolves this and found none. The TTM val gap (53.82% vs 32.44%) holds only under the same always-positive reading, which the paper does not state for TTM, so I do not rely on it; the LAM incompatibility alone, plus the complete absence of an mAP averaging definition for either table, confirms the ticket's core claim that baseline mAPs 78.07% (LAM) and 55.06% (TTM) cannot be interpreted as positive-class AP from the text as written.
  - **Anchor (Appendix: Social Interaction Benchmark, LAM results paragraph following Table 30, `text`, `parsed/paper.md`):**
    > The random guess model achieves about 8% accuracy because the negative samples account for 92% of the test split and the model always predicts looking at me.
  - **Anchor (Table 30 (Results of LAM), Random Guess row, `table`, `parsed/paper.md`):**
    > | Random Guess | 8.57 | 51.19 | 7.98 | 50.96 |
  - **Anchor (Table 31 (Results of TTM), Random Guess row, `table`, `parsed/paper.md`):**
    > | Random Guess | 32.44 | 53.82 | 47.41 | 50.16 |
  - **Anchor (Ego4D Benchmark Suite - Social Interactions, Evaluation metrics and baselines, `text`, `parsed/paper.md`):**
    > We use mean average precision (mAP) and Top-1 accuracy to quantify the classification performance for both tasks. Unlike AVD, we measure precision at every frame.

### [HIGH] LAM accuracy in Table 30 loses to the always-negative majority rule on the test split (`tkt_a4f95b5e0156`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 30 compares the models only with an always-looks-at-me chance rule that scores 7.98% on test. Because the paper states 92% of test cases are negative, the opposite trivial rule - always predicting not-looking-at-me - scores 92.02% on test, above both baseline accuracies of 87.97% (initialised from Gaze360) and 75.38% (randomly initialised). On validation the same majority rule scores 91.43%, only 0.35 points below the best baseline and above the randomly initialised baseline. The accuracy column therefore looks like a large gain over chance only because the weaker trivial rule was chosen; accuracy alone does not show the baselines beat a constant predictor, even though their ranking scores are above chance. Under the same always-positive reading, the Table 31 talking-to-me baseline also falls below the implied majority rule on both splits.

**Evidence Anchors:**
- **Location:** Appendix: Social Interaction Benchmark, LAM results paragraph following Table 30 (`text`, file `parsed/paper.md`)
> The random guess model achieves about 8% accuracy because the negative samples account for 92% of the test split and the model always predicts looking at me.
- **Location:** Table 30 (Results of LAM), Baseline (Gaze360) row (`table`, file `parsed/paper.md`)
> | Baseline (Gaze360) | 91.78 | 79.90 | 87.97 | 78.07 |
- **Location:** Table 30 (Results of LAM), Baseline (Random) row (`table`, file `parsed/paper.md`)
> | Baseline (Random) | 86.45 | 72.11 | 75.38 | 66.07 |
- **Location:** Table 31 (Results of TTM), Baseline row (`table`, file `parsed/paper.md`)
> | Baseline | 64.31 | 56.50 | 49.75 | 55.06 |

**Math / Logic Trace:**

LAM test: always-positive Acc 7.98% implies negatives = 100-7.98 = 92.02%, so always-negative Acc = 92.02%. Differences: Gaze360 87.97-92.02 = -4.05pp; random-init 75.38-92.02 = -16.64pp. LAM val: majority = 100-8.57 = 91.43%; Gaze360 minus majority = 91.78-91.43 = +0.35pp; random-init minus majority = 86.45-91.43 = -4.98pp. TTM (same always-positive convention): val majority 67.56% vs baseline 64.31% (-3.25pp); test majority 52.59% vs baseline 49.75% (-2.84pp). Hence the reported Acc gains over the chosen always-positive comparator reverse against the opposite constant predictor.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 30 compares the models only with an always-looks-at-me chance rule that scores 7.98% on test. Because the paper states 92% of test cases are negative, the opposite trivial rule - always predicting not-looking-at-me - scores 92.02% on test, above both baseline accuracies of 87.97% (initialised from Gaze360) and 75.38% (randomly initialised). On validation the same majority rule scores 91.43%, only 0.35 points below the best baseline and above the randomly initialised baseline. The accuracy column therefore looks like a large gain over chance only because the weaker trivial rule was chosen; accuracy alone does not show the baselines beat a constant predictor, even though their ranking scores are above chance. Under the same always-positive reading, the Table 31 talking-to-me baseline also falls below the implied majority rule on both splits.
  - **Anchor (Appendix: Social Interaction Benchmark, LAM results paragraph following Table 30, `text`, `parsed/paper.md`):**
    > The random guess model achieves about 8% accuracy because the negative samples account for 92% of the test split and the model always predicts looking at me.
  - **Anchor (Table 30 (Results of LAM), Baseline (Gaze360) row, `table`, `parsed/paper.md`):**
    > | Baseline (Gaze360) | 91.78 | 79.90 | 87.97 | 78.07 |
  - **Anchor (Table 30 (Results of LAM), Baseline (Random) row, `table`, `parsed/paper.md`):**
    > | Baseline (Random) | 86.45 | 72.11 | 75.38 | 66.07 |
  - **Anchor (Table 31 (Results of TTM), Baseline row, `table`, `parsed/paper.md`):**
    > | Baseline | 64.31 | 56.50 | 49.75 | 55.06 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified for LAM (Table 30), which is the ticket's title and headline claim: the paper states 92% of test cases are negative and the only chance comparator always predicts the positive label (test Acc 7.98%), so the opposite trivial always-negative rule scores 92.02% on test - above both reported baselines, 87.97% (Gaze360-init, -4.05pp vs majority) and 75.38% (random-init, -16.64pp). On validation the majority rule scores 91.43%, only 0.35pp below the best baseline (91.78%) and above the random-init baseline (86.45%, -4.98pp). The authors disclose the 92% negative rate, which makes this arithmetic derivable, but they never report the majority comparator or note that both test accuracies fall below it; a ranking score above chance does not rescue the accuracy column, whose apparent large gain is measured only against the weaker always-positive rule. The ticket's TTM sentence is explicitly conditional ('under the same always-positive reading'), and the paper never states that convention for TTM, so I confirm the ticket on its unconditional LAM core and do not rely on the conditional TTM extension.
  - **Anchor (Appendix: Social Interaction Benchmark, LAM results paragraph following Table 30, `text`, `parsed/paper.md`):**
    > The random guess model achieves about 8% accuracy because the negative samples account for 92% of the test split and the model always predicts looking at me.
  - **Anchor (Table 30 (Results of LAM), Baseline (Gaze360) row, `table`, `parsed/paper.md`):**
    > | Baseline (Gaze360) | 91.78 | 79.90 | 87.97 | 78.07 |
  - **Anchor (Table 30 (Results of LAM), Baseline (Random) row, `table`, `parsed/paper.md`):**
    > | Baseline (Random) | 86.45 | 72.11 | 75.38 | 66.07 |
  - **Anchor (Table 31 (Results of TTM), Baseline row, `table`, `parsed/paper.md`):**
    > | Baseline | 64.31 | 56.50 | 49.75 | 55.06 |

### [MEDIUM] Ego4D pretraining is described as a great improvement despite tiny score changes in Table 38 (`tkt_81fb526aa81a`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 38's caption and the discussion say Ego4D action-recognition pretraining greatly improves long-term forecasting. In the table itself, adding Ego4D pretraining improves the score by only 0.001 to 0.030 (edit distance, lower is better): the transformer verb score improves by 0.001, a 0.13% change and a single unit in the last reported digit, and the six relative improvements average only about 1.3%. The direction is consistently favourable, but no repeated runs or uncertainty estimates are reported to show changes this small exceed ordinary run-to-run variation, so 'greatly' overstates the evidence.

**Evidence Anchors:**
- **Location:** Appendix — Forecasting Benchmark, Table 38 caption (`table`, file `parsed/paper.md`)
> Long term anticipation - varying pretraining data. MultiHead decoder used for all models. Ego4D action recognition pretraining greatly improves downstream forecasting performance.
- **Location:** Appendix — Forecasting Benchmark, Table 38, Kinetics-400 Concat row (`table`, file `parsed/paper.md`)
> | K400 | SlowFast | Concat | 0.752 | 0.820 | 0.958 |
- **Location:** Appendix — Forecasting Benchmark, Table 38, +Ego4D Concat row (`table`, file `parsed/paper.md`)
> | +Ego4D | SlowFast | Concat | 0.747 | 0.808 | 0.952 |
- **Location:** Appendix — Forecasting Benchmark, Table 38, Kinetics-400 Transformer row (`table`, file `parsed/paper.md`)
> | K400 | SlowFast | Transformer | 0.746 | 0.809 | 0.953 |
- **Location:** Appendix — Forecasting Benchmark, Table 38, +Ego4D Transformer row (`table`, file `parsed/paper.md`)
> | +Ego4D | SlowFast | Transformer | 0.745 | 0.779 | 0.941 |
- **Location:** Appendix — Forecasting Benchmark, Long-Term Action Anticipation discussion of pretraining (`appendix`, file `parsed/paper.md`)
> All models benefit greatly from training on Ego4D data

**Math / Logic Trace:**

Improvements (K400 minus +Ego4D) are: Concat verb 0.005 (0.66%), noun 0.012 (1.46%), action 0.006 (0.63%); Transformer verb 0.001 (0.13%), noun 0.030 (3.71%), action 0.012 (1.26%). Mean relative improvement is about 1.3% and the smallest is one unit in the third decimal place. All six move in the favourable direction, so the flaw is magnitude wording ('greatly'), not direction; without replicate variability the claim of a great improvement is unsupported.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 38's caption and the discussion say Ego4D action-recognition pretraining greatly improves long-term forecasting. In the table itself, adding Ego4D pretraining improves the score by only 0.001 to 0.030 (edit distance, lower is better): the transformer verb score improves by 0.001, a 0.13% change and a single unit in the last reported digit, and the six relative improvements average only about 1.3%. The direction is consistently favourable, but no repeated runs or uncertainty estimates are reported to show changes this small exceed ordinary run-to-run variation, so 'greatly' overstates the evidence.
  - **Anchor (Appendix — Forecasting Benchmark, Table 38 caption, `table`, `parsed/paper.md`):**
    > Long term anticipation - varying pretraining data. MultiHead decoder used for all models. Ego4D action recognition pretraining greatly improves downstream forecasting performance.
  - **Anchor (Appendix — Forecasting Benchmark, Table 38, Kinetics-400 Concat row, `table`, `parsed/paper.md`):**
    > | K400 | SlowFast | Concat | 0.752 | 0.820 | 0.958 |
  - **Anchor (Appendix — Forecasting Benchmark, Table 38, +Ego4D Concat row, `table`, `parsed/paper.md`):**
    > | +Ego4D | SlowFast | Concat | 0.747 | 0.808 | 0.952 |
  - **Anchor (Appendix — Forecasting Benchmark, Table 38, Kinetics-400 Transformer row, `table`, `parsed/paper.md`):**
    > | K400 | SlowFast | Transformer | 0.746 | 0.809 | 0.953 |
  - **Anchor (Appendix — Forecasting Benchmark, Table 38, +Ego4D Transformer row, `table`, `parsed/paper.md`):**
    > | +Ego4D | SlowFast | Transformer | 0.745 | 0.779 | 0.941 |
  - **Anchor (Appendix — Forecasting Benchmark, Long-Term Action Anticipation discussion of pretraining, `appendix`, `parsed/paper.md`):**
    > All models benefit greatly from training on Ego4D data
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed from Table 38 rows. Adding Ego4D pretraining improves all six scores in the favourable direction, but only by 0.001 to 0.030 edit-distance units: relative improvements are 0.66%, 1.46%, 0.63% for Concat and 0.13%, 3.71%, 1.26% for Transformer, averaging about 1.3%, with the Transformer verb gain a single unit in the last reported digit. The paper reports no repeated runs or uncertainty estimates for this stochastic best-of-5 sampled evaluation, and the discussion offers only a domain-gap rationale, not evidence of magnitude. Direction is supported; 'greatly improves' / 'benefit greatly' overstates the size as written. Minor wording flaw, not a reversal of direction.
  - **Anchor (Appendix — Forecasting Benchmark, Table 38 caption, `table`, `parsed/paper.md`):**
    > Long term anticipation - varying pretraining data. MultiHead decoder used for all models. Ego4D action recognition pretraining greatly improves downstream forecasting performance.
  - **Anchor (Appendix — Forecasting Benchmark, Table 38, Kinetics-400 Concat row, `table`, `parsed/paper.md`):**
    > | K400 | SlowFast | Concat | 0.752 | 0.820 | 0.958 |
  - **Anchor (Appendix — Forecasting Benchmark, Table 38, +Ego4D Concat row, `table`, `parsed/paper.md`):**
    > | +Ego4D | SlowFast | Concat | 0.747 | 0.808 | 0.952 |
  - **Anchor (Appendix — Forecasting Benchmark, Table 38, Kinetics-400 Transformer row, `table`, `parsed/paper.md`):**
    > | K400 | SlowFast | Transformer | 0.746 | 0.809 | 0.953 |
  - **Anchor (Appendix — Forecasting Benchmark, Table 38, +Ego4D Transformer row, `table`, `parsed/paper.md`):**
    > | +Ego4D | SlowFast | Transformer | 0.745 | 0.779 | 0.941 |
  - **Anchor (Appendix — Forecasting Benchmark, Long-Term Action Anticipation discussion of pretraining, `appendix`, `parsed/paper.md`):**
    > All models benefit greatly from training on Ego4D data

### [MEDIUM] Printed locomotion scoring formulas cannot produce the reported Table 33 and Table 34 scores (`tkt_71bdd0924100`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The appendix defines the locomotion error with 'argmin' over candidate trajectories, which selects which trajectory is best rather than giving an error distance in metres. The companion success-rate formula is written as 1/K times a single 0-or-1 indicator, with no sum over the K trajectories and no average over examples, even though the next sentence describes counting how many of the K trajectories are close enough. For K=5 that printed formula can never exceed 0.20 in a case, yet Table 34 reports values up to 0.54 on validation and 0.58 on test, and the text reports 0.39 at the 3-metre threshold. The intended metrics are guessable, so the table values may be fine, but a reader implementing the printed definitions cannot reproduce them.

**Evidence Anchors:**
- **Location:** Appendix — Forecasting Benchmark, Future Locomotion evaluation measures (`appendix`, file `parsed/paper.md`)
> {\rm K-MTE} = \underset{\{\mathcal{X}_k\}_{k=1}^K}{\operatorname{argmin}} \frac{1}{\sum_t v_t} \sum_{t} v_t\|\mathbf{x}_t - \widehat{\mathbf{x}}_t\|,
- **Location:** Appendix — Forecasting Benchmark, Future Locomotion evaluation measures (`appendix`, file `parsed/paper.md`)
> {\rm PCT}{\epsilon} = \frac{1}{K}\delta \left(\frac{1}{\sum_t v_t} \sum_{t} v_t\|\mathbf{x}_t - \widehat{\mathbf{x}}_t\| < \epsilon\right),
- **Location:** Appendix — Forecasting Benchmark, Future Locomotion evaluation measures, sentence following the PCT formula (`appendix`, file `parsed/paper.md`)
> measures how many trajectories among $K$ retrieved trajectories are close to the ground truth trajectory
- **Location:** Appendix — Forecasting Benchmark, Table 34, validation row (`table`, file `parsed/paper.md`)
> | Val | \FEB{0.14} | \FEB{0.29} | \FEB{0.39} | \FEB{0.46} | \FEB{0.51} | \FEB{0.54} |
- **Location:** Appendix — Forecasting Benchmark, Table 34, test row (`table`, file `parsed/paper.md`)
> | Test | \FEB{0.16} | \FEB{0.31} | \FEB{0.40} | \FEB{0.47} | \FEB{0.53} | \FEB{0.58} |

**Math / Logic Trace:**

argmin returns the minimising trajectory (or its index), not the minimum value, so K-MTE as printed has the wrong type for a distance in metres. PCT as printed is (1/K) times one indicator, taking only values 0 and 1/K per case (maximum 0.20 for K=5, 0.33 for K=3), with no index k and no summation over trajectories or cases. Table 34 reports 0.39 at 3 m on validation and up to 0.58 on test, impossible under the printed formula for K=5 or K=3; the described 'how many of the K trajectories' quantity requires (1/K) times a sum of K indicators, averaged over cases. The formula also never states which K Table 34 uses.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The appendix defines the locomotion error with 'argmin' over candidate trajectories, which selects which trajectory is best rather than giving an error distance in metres. The companion success-rate formula is written as 1/K times a single 0-or-1 indicator, with no sum over the K trajectories and no average over examples, even though the next sentence describes counting how many of the K trajectories are close enough. For K=5 that printed formula can never exceed 0.20 in a case, yet Table 34 reports values up to 0.54 on validation and 0.58 on test, and the text reports 0.39 at the 3-metre threshold. The intended metrics are guessable, so the table values may be fine, but a reader implementing the printed definitions cannot reproduce them.
  - **Anchor (Appendix — Forecasting Benchmark, Future Locomotion evaluation measures, `appendix`, `parsed/paper.md`):**
    > {\rm K-MTE} = \underset{\{\mathcal{X}_k\}_{k=1}^K}{\operatorname{argmin}} \frac{1}{\sum_t v_t} \sum_{t} v_t\|\mathbf{x}_t - \widehat{\mathbf{x}}_t\|,
  - **Anchor (Appendix — Forecasting Benchmark, Future Locomotion evaluation measures, `appendix`, `parsed/paper.md`):**
    > {\rm PCT}{\epsilon} = \frac{1}{K}\delta \left(\frac{1}{\sum_t v_t} \sum_{t} v_t\|\mathbf{x}_t - \widehat{\mathbf{x}}_t\| < \epsilon\right),
  - **Anchor (Appendix — Forecasting Benchmark, Future Locomotion evaluation measures, sentence following the PCT formula, `appendix`, `parsed/paper.md`):**
    > measures how many trajectories among $K$ retrieved trajectories are close to the ground truth trajectory
  - **Anchor (Appendix — Forecasting Benchmark, Table 34, validation row, `table`, `parsed/paper.md`):**
    > | Val | \FEB{0.14} | \FEB{0.29} | \FEB{0.39} | \FEB{0.46} | \FEB{0.51} | \FEB{0.54} |
  - **Anchor (Appendix — Forecasting Benchmark, Table 34, test row, `table`, `parsed/paper.md`):**
    > | Test | \FEB{0.16} | \FEB{0.31} | \FEB{0.40} | \FEB{0.47} | \FEB{0.53} | \FEB{0.58} |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the full Forecasting appendix and Tables 33-34; no corrected definition appears elsewhere. K-MTE is printed with argmin, which returns the minimising trajectory/index rather than the minimum error value in metres. PCT is printed as (1/K) times a single indicator, with no sum over K trajectories and no average over cases, although the following sentence describes counting how many of the K trajectories are close. As printed its per-case maximum is 1/K (0.20 for the top-5 setup described in the appendix), yet Table 34 reports up to 0.54 validation and 0.58 test and 0.39 at 3m. The intended metrics are guessable and the table values may be correct, but the printed formulas cannot reproduce them. Minor definitional flaw.
  - **Anchor (Appendix — Forecasting Benchmark, Future Locomotion evaluation measures, `appendix`, `parsed/paper.md`):**
    > {\rm K-MTE} = \underset{\{\mathcal{X}_k\}_{k=1}^K}{\operatorname{argmin}} \frac{1}{\sum_t v_t} \sum_{t} v_t\|\mathbf{x}_t - \widehat{\mathbf{x}}_t\|,
  - **Anchor (Appendix — Forecasting Benchmark, Future Locomotion evaluation measures, `appendix`, `parsed/paper.md`):**
    > {\rm PCT}{\epsilon} = \frac{1}{K}\delta \left(\frac{1}{\sum_t v_t} \sum_{t} v_t\|\mathbf{x}_t - \widehat{\mathbf{x}}_t\| < \epsilon\right),
  - **Anchor (Appendix — Forecasting Benchmark, Future Locomotion evaluation measures, sentence following the PCT formula, `appendix`, `parsed/paper.md`):**
    > measures how many trajectories among $K$ retrieved trajectories are close to the ground truth trajectory
  - **Anchor (Appendix — Forecasting Benchmark, Table 34, validation row, `table`, `parsed/paper.md`):**
    > | Val | \FEB{0.14} | \FEB{0.29} | \FEB{0.39} | \FEB{0.46} | \FEB{0.51} | \FEB{0.54} |
  - **Anchor (Appendix — Forecasting Benchmark, Table 34, test row, `table`, `parsed/paper.md`):**
    > | Test | \FEB{0.16} | \FEB{0.31} | \FEB{0.40} | \FEB{0.47} | \FEB{0.53} | \FEB{0.58} |

### [LOW] TTM task is defined frame-level but the baseline is described segment-level with no stated conversion (`tkt_b85c8ef0800e`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The appendix defines both tasks as frame-level predictions and the main text says precision is measured at every frame. The talking-to-me baseline, however, is described as producing one result for each audio segment of up to 1.5 seconds, and segments shorter than 0.15 seconds are skipped in training. The paper does not state how a single segment result is turned into frame-by-frame predictions, or whether short segments are also skipped, broadcast, or scored differently at validation and test time. Table 31 therefore cannot be reproduced unambiguously as the frame-level task defined in the paper.

**Evidence Anchors:**
- **Location:** Appendix: Social Interaction Benchmark, Formal Task Definition (`text`, file `parsed/paper.md`)
> The LAM and TTM tasks are defined as a frame-level prediction $y$, which stands in contrast to audio analysis tasks where labels are often assigned at the level of audio frames or segments.
- **Location:** Appendix: Social Interaction Benchmark, TTM baseline paragraph (`text`, file `parsed/paper.md`)
> each audio segment is paired with an associated face crop. Since the audio segments vary substantially in duration, we break the long utterances into short segments whose maximum duration is limited to 1.5s. If the segment is shorter than 0.15s, we skip it in the training stage.
- **Location:** Appendix: Social Interaction Benchmark, TTM baseline paragraph (`text`, file `parsed/paper.md`)
> to get the TTM result for the visible faces associated with the segment

**Math / Logic Trace:**

Formal definition: output is a binary label y per centre frame t. Baseline description: input/output unit is an audio segment (maximum 1.5s, segments <0.15s skipped in training) paired with a face crop, yielding one TTM result per segment-face pair. No mapping from segment-level outputs to the frame-level evaluation stated in the main text ('measure precision at every frame') is given, and the <0.15s skip is stated only for training. The evaluated sample unit for Table 31 is therefore ambiguous: segment, segment-face pair, or broadcast-to-frames each give different weighting (a 1.5s segment contributes 10x the frames of a 0.15s segment).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The appendix defines both tasks as frame-level predictions and the main text says precision is measured at every frame. The talking-to-me baseline, however, is described as producing one result for each audio segment of up to 1.5 seconds, and segments shorter than 0.15 seconds are skipped in training. The paper does not state how a single segment result is turned into frame-by-frame predictions, or whether short segments are also skipped, broadcast, or scored differently at validation and test time. Table 31 therefore cannot be reproduced unambiguously as the frame-level task defined in the paper.
  - **Anchor (Appendix: Social Interaction Benchmark, Formal Task Definition, `text`, `parsed/paper.md`):**
    > The LAM and TTM tasks are defined as a frame-level prediction $y$, which stands in contrast to audio analysis tasks where labels are often assigned at the level of audio frames or segments.
  - **Anchor (Appendix: Social Interaction Benchmark, TTM baseline paragraph, `text`, `parsed/paper.md`):**
    > each audio segment is paired with an associated face crop. Since the audio segments vary substantially in duration, we break the long utterances into short segments whose maximum duration is limited to 1.5s. If the segment is shorter than 0.15s, we skip it in the training stage.
  - **Anchor (Appendix: Social Interaction Benchmark, TTM baseline paragraph, `text`, `parsed/paper.md`):**
    > to get the TTM result for the visible faces associated with the segment
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified as a minor underspecification: the appendix defines both tasks as frame-level predictions y at a centre frame and the main text says precision is measured at every frame, while the TTM baseline is described per audio segment (utterances broken into segments of at most 1.5s, paired with a face crop, yielding one result 'for the visible faces associated with the segment', with segments shorter than 0.15s skipped only 'in the training stage'). I searched the main text, the full Social appendix in both parsed/paper.md and raw/latex/sections/appendix-social.tex, and the baseline figure caption for any stated conversion (broadcast to all frames in the segment, centre-frame-only, sparse segment scoring, or evaluation-time handling of <0.15s segments) and found none; the caption instead says the head predicts 'the target of this utterance'. Broadcasting is only one of several possible conversions and they weight samples differently (a 1.5s segment spans 10x the frames of a 0.15s segment), so Table 31 cannot be reproduced unambiguously as the frame-level task defined in the paper. Impact is minor, as the ticket states, but the ambiguity is real and undisclosed.
  - **Anchor (Appendix: Social Interaction Benchmark, Formal Task Definition, `text`, `parsed/paper.md`):**
    > The LAM and TTM tasks are defined as a frame-level prediction $y$, which stands in contrast to audio analysis tasks where labels are often assigned at the level of audio frames or segments.
  - **Anchor (Appendix: Social Interaction Benchmark, TTM baseline paragraph, `text`, `parsed/paper.md`):**
    > each audio segment is paired with an associated face crop. Since the audio segments vary substantially in duration, we break the long utterances into short segments whose maximum duration is limited to 1.5s. If the segment is shorter than 0.15s, we skip it in the training stage.
  - **Anchor (Appendix: Social Interaction Benchmark, TTM baseline paragraph, `text`, `parsed/paper.md`):**
    > to get the TTM result for the visible faces associated with the segment
  - **Anchor (Ego4D Benchmark Suite - Social Interactions, Evaluation metrics and baselines, `text`, `parsed/paper.md`):**
    > We use mean average precision (mAP) and Top-1 accuracy to quantify the classification performance for both tasks. Unlike AVD, we measure precision at every frame.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (4)

### [MEDIUM] Diarization error definition gives two incompatible denominators (`tkt_48f73f2ceb5c`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The evaluation text first describes the diarization error rate as a fraction of total time in a clip, then states that all errors are computed as a fraction of the total amount of speech. Those denominators differ: the paper reports average speaking time of 219.81 seconds in a 300-second clip, so the speech fraction is only 73.27%. The reported value of 100% for the Never Talk baseline matches the total-speech denominator, not the total-clip-time wording, leaving the metric definition internally contradictory even though the tabulated values appear to use the standard total-speech denominator.

**Evidence Anchors:**
- **Location:** Appendix: Audio-Visual Diarization Benchmark, Task 3 Diarization, Evaluation (`appendix`)
> DER measures the fraction of total time (in a given clip) that is not attributed correctly to a speaker or to non-speech.
- **Location:** Appendix: Audio-Visual Diarization Benchmark, Task 3 Diarization, Evaluation (`appendix`)
> \srt{All errors are computed as a fraction of the total amount of speech.}
- **Location:** Table 19: AVD Data Statistics (`table`)
> | Speaking time in clip | 219.81 sec |
- **Location:** Table 26: Diarization Baseline Metrics on the test set (`table`)
> | Never Talk | - | - | 100 |

**Math / Logic Trace:**

Each clip is 5 minutes (300 seconds). Table 19 gives average speaking time 219.81 seconds, a speaking fraction of 219.81/300 = 0.7327. If the errors were fractions of total clip time, Never Talk on an average clip would score 73.27% (missed speech divided by clip length, with no false alarms and no wrong-speaker time), and averaging that quantity over clips with a constant 300-second length gives the same 73.27% overall. Tables 26 and 27 instead report Never Talk as exactly 100% on both held-out splits, which is the identity obtained when the denominator is total reference speech time. Hence the first denominator statement and the later total-speech statement cannot both define the same quantities, because speech does not fill the whole clip (219.81 of 300 seconds on average).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The evaluation text first describes the diarization error rate as a fraction of total time in a clip, then states that all errors are computed as a fraction of the total amount of speech. Those denominators differ: the paper reports average speaking time of 219.81 seconds in a 300-second clip, so the speech fraction is only 73.27%. The reported value of 100% for the Never Talk baseline matches the total-speech denominator, not the total-clip-time wording, leaving the metric definition internally contradictory even though the tabulated values appear to use the standard total-speech denominator.
  - **Anchor (Appendix: Audio-Visual Diarization Benchmark, Task 3 Diarization, Evaluation, `appendix`):**
    > DER measures the fraction of total time (in a given clip) that is not attributed correctly to a speaker or to non-speech.
  - **Anchor (Appendix: Audio-Visual Diarization Benchmark, Task 3 Diarization, Evaluation, `appendix`):**
    > \srt{All errors are computed as a fraction of the total amount of speech.}
  - **Anchor (Table 19: AVD Data Statistics, `table`):**
    > | Speaking time in clip | 219.81 sec |
  - **Anchor (Table 26: Diarization Baseline Metrics on the test set, `table`):**
    > | Never Talk | - | - | 100 |

### [LOW] Discussion summary overstates the best diarization and transcription errors (`tkt_7259cbc41ea5`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The discussion describes the joint audio-visual diarization and transcription baselines as having error above 80% and word error above 60%. The tables contradict that blanket summary for the best baselines: the lowest audio-visual diarization error is 73.14% on the test set and 79.30% on the validation set, and the test transcription word error rate is 59.2%, below 60%. The tasks are still clearly difficult, but the summary ignores the strongest Ego4D-trained rows and overstates both errors.

**Evidence Anchors:**
- **Location:** Appendix: Audio-Visual Diarization Benchmark, Discussion (`appendix`)
> This is specifically evident from the performance of the \srt{joint audio and video driven} diarization and transcription baselines (with DER of $>80%$ and WER of $>60%$).
- **Location:** Table 26: Diarization Baseline Metrics on the test set (`table`)
> | TalkNet | yes, only | no | 73.14 |
- **Location:** Table 27: Diarization Baseline Metrics on the validation set (`table`)
> | TalkNet | yes, only | yes | 79.30 |
- **Location:** Table 29: ASR transcription WERs on validation and test data (`table`)
> | Ground Truth | 64.8 | 59.2 |

**Math / Logic Trace:**

Taking the minimum (best) audio-visual DER in Table 26 gives 73.14%, which is 6.86 points below the claimed 80% threshold. Taking the minimum in Table 27 gives 79.30%, also below 80%. Table 29 gives test WER 59.2%, which is 0.8 points below the claimed 60% threshold (validation WER 64.8% is above it). A blanket statement that the baselines have DER above 80% and WER above 60% is therefore false for the best diarization rows on both splits and for test transcription.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The discussion describes the joint audio-visual diarization and transcription baselines as having error above 80% and word error above 60%. The tables contradict that blanket summary for the best baselines: the lowest audio-visual diarization error is 73.14% on the test set and 79.30% on the validation set, and the test transcription word error rate is 59.2%, below 60%. The tasks are still clearly difficult, but the summary ignores the strongest Ego4D-trained rows and overstates both errors.
  - **Anchor (Appendix: Audio-Visual Diarization Benchmark, Discussion, `appendix`):**
    > This is specifically evident from the performance of the \srt{joint audio and video driven} diarization and transcription baselines (with DER of $>80%$ and WER of $>60%$).
  - **Anchor (Table 26: Diarization Baseline Metrics on the test set, `table`):**
    > | TalkNet | yes, only | no | 73.14 |
  - **Anchor (Table 27: Diarization Baseline Metrics on the validation set, `table`):**
    > | TalkNet | yes, only | yes | 79.30 |
  - **Anchor (Table 29: ASR transcription WERs on validation and test data, `table`):**
    > | Ground Truth | 64.8 | 59.2 |

### [LOW] Tracklet grouping formula as written is minimised by grouping nothing (`tkt_228522c6b034`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The long-term tracking section formulates tracklet grouping as minimising the sum of pairwise distances over grouping indicators, subject to symmetry, transitivity, and constraints that only force some pairs to stay apart. As written, assigning zero to every pair satisfies all of those conditions and gives cost zero, which beats any actual grouping because all distances in the paper's own example are positive. The intended problem clearly requires covering tracklets by trajectories, as the greedy algorithm and worked example assume, but that requirement is missing from the stated optimisation, so the formula does not formalise the method that produced the tracking results.

**Evidence Anchors:**
- **Location:** Appendix: Audio-Visual Diarization Benchmark, Long-term Tracking by Trajectory Matching (`appendix`)
> & \min\sum_{m,n}D_{m,n}y_{m,n} \\
- **Location:** Appendix: Audio-Visual Diarization Benchmark, Long-term Tracking by Trajectory Matching (`appendix`)
> \mbox{s.t. } & y_{m,n}=y_{n,m},\forall m,n, \nonumber \\
- **Location:** Appendix: Audio-Visual Diarization Benchmark, Long-term Tracking by Trajectory Matching (`appendix`)
> & y_{m,n}=0, \mbox{if m and n overlap in time or } D_{m,n}>g, \nonumber \\
- **Location:** Appendix: Audio-Visual Diarization Benchmark, greedy tracklet grouping example (`appendix`)
> Using the proposed greedy method, the solution P is \{\{$T_2$,$T_4$\},\{$T_1$,$T_3$\}\}
- **Location:** Appendix: Audio-Visual Diarization Benchmark, greedy tracklet grouping example (`appendix`)
> whose overall cost is 7. Even though the greedy method does not guarantee

**Math / Logic Trace:**

The written objective minimises a sum of D times y, with D defined from squared feature differences (hence nonnegative; the worked example uses positive distances 10, 1, 3 and 4). The listed constraints require symmetry (y equal to its transpose), a transitivity inequality (0 + 0 <= 1 + 0 when all y are zero), zero for overlapping or too-distant pairs (a restriction, not a requirement to group anything), and binary values. Setting every y to zero therefore satisfies every written constraint at cost 0. The paper's intended partitions cost 11 (greedy) and 7 (optimal) in its own example, so the written minimisation prefers grouping nothing, proving a coverage or partition condition is missing from the formulation.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The long-term tracking section formulates tracklet grouping as minimising the sum of pairwise distances over grouping indicators, subject to symmetry, transitivity, and constraints that only force some pairs to stay apart. As written, assigning zero to every pair satisfies all of those conditions and gives cost zero, which beats any actual grouping because all distances in the paper's own example are positive. The intended problem clearly requires covering tracklets by trajectories, as the greedy algorithm and worked example assume, but that requirement is missing from the stated optimisation, so the formula does not formalise the method that produced the tracking results.
  - **Anchor (Appendix: Audio-Visual Diarization Benchmark, Long-term Tracking by Trajectory Matching, `appendix`):**
    > & \min\sum_{m,n}D_{m,n}y_{m,n} \\
  - **Anchor (Appendix: Audio-Visual Diarization Benchmark, Long-term Tracking by Trajectory Matching, `appendix`):**
    > \mbox{s.t. } & y_{m,n}=y_{n,m},\forall m,n, \nonumber \\
  - **Anchor (Appendix: Audio-Visual Diarization Benchmark, Long-term Tracking by Trajectory Matching, `appendix`):**
    > & y_{m,n}=0, \mbox{if m and n overlap in time or } D_{m,n}>g, \nonumber \\
  - **Anchor (Appendix: Audio-Visual Diarization Benchmark, greedy tracklet grouping example, `appendix`):**
    > Using the proposed greedy method, the solution P is \{\{$T_2$,$T_4$\},\{$T_1$,$T_3$\}\}
  - **Anchor (Appendix: Audio-Visual Diarization Benchmark, greedy tracklet grouping example, `appendix`):**
    > whose overall cost is 7. Even though the greedy method does not guarantee

### [LOW] Transcription text promises a segmentation breakdown that Table 29 does not contain (`tkt_b285df56d180`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The transcription paragraph says the results table summarises word error rates depending on the voice-activity segmentation method on both splits. Table 29 contains only one row, for ground-truth (reference) segmentation, with values 64.8% on validation and 59.2% on test. There is therefore no tabulated evidence about how the choice of segmentation method affects transcription, despite the text implying such a comparison is presented. The single ground-truth row itself is labelled consistently with the caption, so this is a text-versus-table mismatch rather than an arithmetic error in the reported values.

**Evidence Anchors:**
- **Location:** Appendix: Audio-Visual Diarization Benchmark, Transcription (`appendix`)
> we summarize the WER results depending on the VAD segmentation method on both validation and test sets
- **Location:** Table 29: ASR transcription WERs on validation and test data (`table`)
> ASR transcription WERs (%) on the validation and test data using the reference speech segmentation.
- **Location:** Table 29: ASR transcription WERs on validation and test data (`table`)
> | Ground Truth | 64.8 | 59.2 |

**Math / Logic Trace:**

The table named in the text has exactly one data row (Ground Truth). A breakdown depending on segmentation method would require at least one row per segmentation method (for example reference versus voice-activity segmentation) per split. With only the reference row present, no segmentation-method comparison can be computed from the table, contradicting the sentence that presents the table as such a breakdown.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The transcription paragraph says the results table summarises word error rates depending on the voice-activity segmentation method on both splits. Table 29 contains only one row, for ground-truth (reference) segmentation, with values 64.8% on validation and 59.2% on test. There is therefore no tabulated evidence about how the choice of segmentation method affects transcription, despite the text implying such a comparison is presented. The single ground-truth row itself is labelled consistently with the caption, so this is a text-versus-table mismatch rather than an arithmetic error in the reported values.
  - **Anchor (Appendix: Audio-Visual Diarization Benchmark, Transcription, `appendix`):**
    > we summarize the WER results depending on the VAD segmentation method on both validation and test sets
  - **Anchor (Table 29: ASR transcription WERs on validation and test data, `table`):**
    > ASR transcription WERs (%) on the validation and test data using the reference speech segmentation.
  - **Anchor (Table 29: ASR transcription WERs on validation and test data, `table`):**
    > | Ground Truth | 64.8 | 59.2 |


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
