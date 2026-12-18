# Audit Report: ChatEval: Towards Better LLM-based Evaluators through Multi-Agent Debate

## Executive Summary

- **Paper ID:** `10_48550_arxiv_2308_07201_ad459b9cdb`
- **Status:** `completed`
- **Authors:** Chi-Min Chan, Weize Chen, Yusheng Su, Jianxuan Yu, Wei Xue, Shanghang Zhang, Jie Fu, Zhiyuan Liu
- **Year:** 2024
- **Venue:** International Conference on Learning Representations
- **Discipline:** Physical Sciences
- **DOI:** `10.48550/arxiv.2308.07201`
- **arXiv ID:** `2308.07201`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Controlled benchmark experiments comparing single-agent vs multi-agent LLM evaluator configurations against fixed human annotations (no observational causal identification strategy); temperature 0 with position calibration, homogeneous GPT-4/ChatGPT groups, default 2 agents / 2 discussion turns one-by-one
- **Generated At:** 2026-12-17 23:36:19 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 5 total (5 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 5 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 5 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 3.4 Results for Open-Ended Question Answers; Table 1] (Tables: Table 1): On FairEval open-ended QA, ChatEval multi-agent debate improves accuracy over single-agent with the same backbone: ChatGPT 53.8% to 60.0% (+6.2 points, Kappa 0.27 to 0.33) and GPT-4 61.3% to 63.8% (+2.5 points, Kappa 0.36 to 0.40), surpassing FairEval MEC+BPC best results (ChatGPT 58.7%/0.31, GPT-4 62.5%/0.37).
  > method improves the accuracy by 6.2% for ChatGPT and 2.5% for GPT-4; (2) ChatEval surpasses
- **`C2`** [Section 3.5 Results for Dialogue Response Generation; Table 2] (Tables: Table 2): On Topical-Chat dialogue generation, GPT-4 ChatEval multi-agent improves over G-EVAL-4 on average turn-level correlation: Spearman 0.588 to 0.684 (+0.096) and Kendall-Tau 0.575 to 0.632 (+0.057); versus GPT-4 single-agent, average Spearman 0.658 to 0.684 and Kendall-Tau 0.611 to 0.632. For ChatGPT the multi-agent change is much smaller and mixed by dimension (average Spearman 0.544 to 0.552, Kendall-Tau 0.503 to 0.510, with naturalness and coherence declines).
  > Tau correlation by 0.096 (16.3%) and 0.057 (10.0%) respectively. Additionally, compared with the
- **`C3`** [Section 4.1 The Importance of Diverse Role Prompts; Table 3] (Tables: Table 3): On FairEval with ChatGPT (one-by-one, 2 agents, 2 discussion turns), multi-agent with diverse role prompts reaches 60% accuracy / 0.33 Kappa versus 53.8% / 0.25 with the same role prompt for all agents and 53.8% / 0.27 single-agent, so diverse personas are claimed necessary for ChatEval to improve over single-agent.
  > ChatEval with the same role prompt design underperforms that with diverse role prompt design and
- **`C4`** [Section 4.2 The Study of Communication Strategies; Table 4] (Tables: Table 4): On FairEval with ChatGPT, 3 agents and 2 discussion turns with diverse role prompts, one-by-one communication (60% Acc, 0.33 Kap) outperforms simultaneous-talk (55%, 0.28) and simultaneous-talk-with-summarizer (55%, 0.27), although the latter two still exceed the single-agent result reported elsewhere (53.8%, 0.27).
  > we can find that the one-by-one communication strategy is more effective than other strategies for ChatGPT setting.
- **`C5`** [Section 4.3 The Impact of Role Numbers and Discussion Turns; Figure 3] (Tables: Figure 3): On FairEval with ChatGPT using one-by-one communication, accuracy and Kappa rise with role number to a peak accuracy of 62.5% at 3 and 4 roles before declining at 5 roles (Kappa still rising from 3 to 4), while increasing discussion turns shows no significant upward trend (Figure 3a-b, 2 discussion turns for role-number curve and 2 roles for turn curve).
  > This pattern reaches an apex with an Acc. of 62.5% at role numbers 3 and 4 before declining at role number 5.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 5)

### [HIGH] Average-only amplification claim masks dimension-level declines and a negligible ChatGPT gain on Topical-Chat (`tkt_8386ab99c324`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Section 3.5 the paper says that, compared with a single agent, ChatEval amplifies performance for both ChatGPT and GPT-4. Table 2 shows a more mixed picture. For ChatGPT, the multi-agent version is worse than the single-agent version on Naturalness (recomputed differences: Spearman -0.033, Kendall-Tau -0.025) and on Coherence (-0.027, -0.028), and its average gain is only +0.008 / +0.007. That average gain comes entirely from Engagingness: excluding that one dimension, the remaining average change is negative (-0.011 / -0.009). For GPT-4, Groundedness falls on both measures (-0.052 / -0.050), and excluding Naturalness leaves essentially no average gain (+0.002 / -0.002). The paper reports no confidence interval or statistical test for these correlation differences, and a paired test cannot be reconstructed from the published averages alone, so a blanket amplification claim is presented as established when the table itself shows dimension-level reversals and negligible, single-dimension-driven average changes.

**Evidence Anchors:**
- **Location:** Section 3.5, Results for Dialogue Response Generation (`text`)
> ChatEval amplifies the performance both for ChatGPT and GPT-4
- **Location:** Section 3.5, Results for Dialogue Response Generation (`text`)
> calculating the turn-level Spearman and Kendall-Tau correlation in correspondence with human judgments on four aspects (naturalness, coherence, engagingness and groundedness)
- **Location:** Table 2, ChatGPT single-agent and multi-agent rows (`table`)
> ChatGPT(SA)
> ChatGPT(MA) | 0.474
> 0.441 | 0.421
> 0.396 | 0.527
> 0.500 | 0.482
> 0.454 | 0.599
> 0.664 | 0.549
> 0.607 | 0.576
> 0.602 | 0.558
> 0.583 | 0.544
> 0.552 | 0.503
> 0.510
- **Location:** Table 2, GPT-4 single-agent and multi-agent rows (`table`)
> GPT-4(SA)
> GPT-4(MA) | 0.532
> 0.630 | 0.483
> 0.571 | 0.591
> 0.619 | 0.535
> 0.561 | 0.734
> 0.765 | 0.676
> 0.695 | 0.774
> 0.722 | 0.750
> 0.700 | 0.658
> 0.684 | 0.611
> 0.632

**Math / Logic Trace:**

Recomputed every Table 2 Average cell as the mean of its four dimension cells; all nine rows match the printed Average column within 0.001 rounding, so the Average column itself is not the error. Multi-agent minus single-agent, by dimension (Spearman / Kendall-Tau): ChatGPT Naturalness -0.033/-0.025, Coherence -0.027/-0.028, Engagingness +0.065/+0.058, Groundedness +0.026/+0.025, Average column +0.008/+0.007; GPT-4 Naturalness +0.098/+0.088, Coherence +0.028/+0.026, Engagingness +0.031/+0.019, Groundedness -0.052/-0.050, Average column +0.026/+0.021. The declines (at least 0.025 in magnitude) are far larger than the roughly 0.001 rounding error possible from three-decimal cells. Sensitivity: ChatGPT excluding Engagingness averages -0.011/-0.009; GPT-4 excluding Naturalness averages +0.002/-0.002, so each positive Average-column gain depends on a single dimension. For scale only, the illustrative independent-observation 95% Fisher-z interval width for a single correlation near the reported values at n=360 (the 60 contexts x 6 systems design stated for this benchmark) is about 0.11-0.15, an order of magnitude larger than the ChatGPT average gain. That illustration is not a paired test: the correlation between single-agent and multi-agent scores and any clustering of turns are unreported, and the paper reports no interval or test anywhere for Table 2, so significance of the differences cannot be assessed from the paper as printed. The ticket therefore charges unsupported spin in the blanket wording, not an arithmetic error in the Average column, and not a proven-zero effect.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 3.5 the paper says that, compared with a single agent, ChatEval amplifies performance for both ChatGPT and GPT-4. Table 2 shows a more mixed picture. For ChatGPT, the multi-agent version is worse than the single-agent version on Naturalness (recomputed differences: Spearman -0.033, Kendall-Tau -0.025) and on Coherence (-0.027, -0.028), and its average gain is only +0.008 / +0.007. That average gain comes entirely from Engagingness: excluding that one dimension, the remaining average change is negative (-0.011 / -0.009). For GPT-4, Groundedness falls on both measures (-0.052 / -0.050), and excluding Naturalness leaves essentially no average gain (+0.002 / -0.002). The paper reports no confidence interval or statistical test for these correlation differences, and a paired test cannot be reconstructed from the published averages alone, so a blanket amplification claim is presented as established when the table itself shows dimension-level reversals and negligible, single-dimension-driven average changes.
  - **Anchor (Section 3.5, Results for Dialogue Response Generation, `text`):**
    > ChatEval amplifies the performance both for ChatGPT and GPT-4
  - **Anchor (Section 3.5, Results for Dialogue Response Generation, `text`):**
    > calculating the turn-level Spearman and Kendall-Tau correlation in correspondence with human judgments on four aspects (naturalness, coherence, engagingness and groundedness)
  - **Anchor (Table 2, ChatGPT single-agent and multi-agent rows, `table`):**
    > ChatGPT(SA)
    > ChatGPT(MA) | 0.474
    > 0.441 | 0.421
    > 0.396 | 0.527
    > 0.500 | 0.482
    > 0.454 | 0.599
    > 0.664 | 0.549
    > 0.607 | 0.576
    > 0.602 | 0.558
    > 0.583 | 0.544
    > 0.552 | 0.503
    > 0.510
  - **Anchor (Table 2, GPT-4 single-agent and multi-agent rows, `table`):**
    > GPT-4(SA)
    > GPT-4(MA) | 0.532
    > 0.630 | 0.483
    > 0.571 | 0.591
    > 0.619 | 0.535
    > 0.561 | 0.734
    > 0.765 | 0.676
    > 0.695 | 0.774
    > 0.722 | 0.750
    > 0.700 | 0.658
    > 0.684 | 0.611
    > 0.632
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed multi-agent minus single-agent differences from the Table 2 cells: ChatGPT Naturalness -0.033/-0.025 and Coherence -0.027/-0.028 (Spearman/Kendall-Tau), Engagingness +0.065/+0.058, Groundedness +0.026/+0.025, printed Average column only +0.008/+0.007; GPT-4 Groundedness -0.052/-0.050, Naturalness +0.098/+0.088, printed Average +0.026/+0.021. Recomputed row averages match the printed Average column within rounding, so the flaw is interpretation, not arithmetic: excluding Engagingness, ChatGPT averages -0.011/-0.009, and excluding Naturalness GPT-4 averages +0.002/-0.002, so each positive average depends on one dimension. I checked the Analysis, Conclusion, footnotes, appendices and tables for a defense: there is no confidence interval or test for these correlation differences, no dimension-level caveat, and no paired-correlation or clustering information from which a test could be reconstructed. The printed average column is positive, and the ticket correctly limits its charge to unsupported blanket spin ('amplifies the performance both for ChatGPT and GPT-4') over descriptive dimension-level reversals and a negligible ChatGPT gain, rather than a proven-zero effect. No valid defense in the text rescues the blanket wording.
  - **Anchor (Section 3.5, Results for Dialogue Response Generation, `text`):**
    > ChatEval amplifies the performance both for ChatGPT and GPT-4
  - **Anchor (Section 3.5, Results for Dialogue Response Generation, `text`):**
    > calculating the turn-level Spearman and Kendall-Tau correlation in correspondence with human judgments on four aspects (naturalness, coherence, engagingness and groundedness)
  - **Anchor (Table 2, ChatGPT single-agent and multi-agent rows, `table`):**
    > ChatGPT(SA)
    > ChatGPT(MA) | 0.474
    > 0.441 | 0.421
    > 0.396 | 0.527
    > 0.500 | 0.482
    > 0.454 | 0.599
    > 0.664 | 0.549
    > 0.607 | 0.576
    > 0.602 | 0.558
    > 0.583 | 0.544
    > 0.552 | 0.503
    > 0.510
  - **Anchor (Table 2, GPT-4 single-agent and multi-agent rows, `table`):**
    > GPT-4(SA)
    > GPT-4(MA) | 0.532
    > 0.630 | 0.483
    > 0.571 | 0.591
    > 0.619 | 0.535
    > 0.561 | 0.734
    > 0.765 | 0.676
    > 0.695 | 0.774
    > 0.722 | 0.750
    > 0.700 | 0.658
    > 0.684 | 0.611
    > 0.632

### [HIGH] Matched ChatGPT comparison to G-EVAL-3.5 is omitted despite a clear average deficit in Table 2 (`tkt_b70e9f53f0ac`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `outcome_switching`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The caption of Table 2 instructs readers to compare the ChatGPT settings with G-EVAL-3.5 and the GPT-4 settings with G-EVAL-4. The Section 3.5 text highlights only the GPT-4 comparison, where the multi-agent average does beat G-EVAL-4 (+0.096 Spearman and +0.057 Kendall-Tau, which recompute correctly), and otherwise compares multi-agent with its own single-agent version. It never states the matched ChatGPT result visible in the same table: ChatGPT multi-agent trails G-EVAL-3.5 on average by 0.033 Spearman (0.552 versus 0.585) and 0.064 Kendall-Tau (0.510 versus 0.574), trails on three of the four Spearman dimensions, and trails on all four Kendall-Tau dimensions. Its small gain over single-agent ChatGPT (+0.008 / +0.007) does not close that gap, because the single-agent version trails G-EVAL-3.5 by even more (-0.041 / -0.071). Following the caption's prescribed comparison, the ChatGPT variant on this benchmark is worse than the prior G-EVAL baseline, which sits uneasily with the paper's broad framing of superior correlation and is omitted from the Section 3.5 narrative.

**Evidence Anchors:**
- **Location:** Table 2 caption (`text`)
> should be compared to G-EVAL-3.5, and GPT-4 settings should be compared to G-EVAL-4.
- **Location:** Section 3.5, Results for Dialogue Response Generation (`text`)
> Tau correlation by 0.096 (16.3%) and 0.057 (10.0%) respectively.
- **Location:** Abstract (`text`)
> Our experiments on two benchmark tasks illustrate that ChatEval delivers superior accuracy and correlation in alignment with human assessment.
- **Location:** Table 2, G-EVAL-3.5 and G-EVAL-4 rows (`table`)
> G-EVAL-3.5
> G-EVAL-4 | 0.539
> 0.565 | 0.532
> 0.549 | 0.544
> 0.605 | 0.519
> 0.594 | 0.691
> 0.631 | 0.660
> 0.627 | 0.567
> 0.551 | 0.586
> 0.531 | 0.585
> 0.588 | 0.574
> 0.575
- **Location:** Table 2, ChatGPT single-agent and multi-agent rows (`table`)
> ChatGPT(SA)
> ChatGPT(MA) | 0.474
> 0.441 | 0.421
> 0.396 | 0.527
> 0.500 | 0.482
> 0.454 | 0.599
> 0.664 | 0.549
> 0.607 | 0.576
> 0.602 | 0.558
> 0.583 | 0.544
> 0.552 | 0.503
> 0.510

**Math / Logic Trace:**

Using the Table 2 Average column: ChatGPT multi-agent minus G-EVAL-3.5 is 0.552-0.585 = -0.033 Spearman (about -5.6%) and 0.510-0.574 = -0.064 Kendall-Tau (about -11.1%). By dimension (Spearman / Kendall-Tau): Naturalness -0.098/-0.136, Coherence -0.044/-0.065, Engagingness -0.027/-0.053, Groundedness +0.035/-0.003, i.e. behind on 3 of 4 Spearman dimensions and all 4 Kendall-Tau dimensions. ChatGPT single-agent minus G-EVAL-3.5 is -0.041/-0.071 on average, so the multi-agent gain over single-agent (+0.008/+0.007) leaves the deficit essentially intact. By contrast GPT-4 multi-agent minus G-EVAL-4 is +0.096/+0.057 on the Average column as stated in Section 3.5 (with one exception cell, Coherence Kendall-Tau -0.033), so the GPT-4 average claim itself recomputes correctly; the flaw is the selective switch to the GPT-4-versus-G-EVAL and versus-own-single-agent comparisons while omitting the caption-prescribed ChatGPT-versus-G-EVAL-3.5 result.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The caption of Table 2 instructs readers to compare the ChatGPT settings with G-EVAL-3.5 and the GPT-4 settings with G-EVAL-4. The Section 3.5 text highlights only the GPT-4 comparison, where the multi-agent average does beat G-EVAL-4 (+0.096 Spearman and +0.057 Kendall-Tau, which recompute correctly), and otherwise compares multi-agent with its own single-agent version. It never states the matched ChatGPT result visible in the same table: ChatGPT multi-agent trails G-EVAL-3.5 on average by 0.033 Spearman (0.552 versus 0.585) and 0.064 Kendall-Tau (0.510 versus 0.574), trails on three of the four Spearman dimensions, and trails on all four Kendall-Tau dimensions. Its small gain over single-agent ChatGPT (+0.008 / +0.007) does not close that gap, because the single-agent version trails G-EVAL-3.5 by even more (-0.041 / -0.071). Following the caption's prescribed comparison, the ChatGPT variant on this benchmark is worse than the prior G-EVAL baseline, which sits uneasily with the paper's broad framing of superior correlation and is omitted from the Section 3.5 narrative.
  - **Anchor (Table 2 caption, `text`):**
    > should be compared to G-EVAL-3.5, and GPT-4 settings should be compared to G-EVAL-4.
  - **Anchor (Section 3.5, Results for Dialogue Response Generation, `text`):**
    > Tau correlation by 0.096 (16.3%) and 0.057 (10.0%) respectively.
  - **Anchor (Abstract, `text`):**
    > Our experiments on two benchmark tasks illustrate that ChatEval delivers superior accuracy and correlation in alignment with human assessment.
  - **Anchor (Table 2, G-EVAL-3.5 and G-EVAL-4 rows, `table`):**
    > G-EVAL-3.5
    > G-EVAL-4 | 0.539
    > 0.565 | 0.532
    > 0.549 | 0.544
    > 0.605 | 0.519
    > 0.594 | 0.691
    > 0.631 | 0.660
    > 0.627 | 0.567
    > 0.551 | 0.586
    > 0.531 | 0.585
    > 0.588 | 0.574
    > 0.575
  - **Anchor (Table 2, ChatGPT single-agent and multi-agent rows, `table`):**
    > ChatGPT(SA)
    > ChatGPT(MA) | 0.474
    > 0.441 | 0.421
    > 0.396 | 0.527
    > 0.500 | 0.482
    > 0.454 | 0.599
    > 0.664 | 0.549
    > 0.607 | 0.576
    > 0.602 | 0.558
    > 0.583 | 0.544
    > 0.552 | 0.503
    > 0.510
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** The Table 2 caption prescribes the matched comparisons (ChatGPT settings to G-EVAL-3.5, GPT-4 settings to G-EVAL-4). Section 3.5 highlights only the GPT-4 comparison, whose average gain recomputes correctly (+0.096 Spearman, +0.057 Kendall-Tau), and otherwise switches to multi-agent versus its own single-agent version. The caption-prescribed ChatGPT result, independently recomputed, is a deficit: ChatGPT multi-agent trails G-EVAL-3.5 on the printed Average column by 0.552-0.585 = -0.033 Spearman (about -5.6%) and 0.510-0.574 = -0.064 Kendall-Tau (about -11.1%), behind on 3 of 4 Spearman dimensions (Naturalness -0.098, Coherence -0.044, Engagingness -0.027; Groundedness +0.035 the exception) and all 4 Kendall-Tau dimensions. The small gain over single-agent ChatGPT (+0.008/+0.007) does not close the gap because single-agent ChatGPT trails G-EVAL-3.5 by -0.041/-0.071. I searched Section 3.5, the Analysis, the Conclusion and the abstract framing: the matched ChatGPT deficit is never stated, despite the broad claim of superior correlation. That the numbers appear in the table does not cure the selective narrative switch, which is the charge as framed. No footnote, appendix or discussion passage defends or acknowledges the omission.
  - **Anchor (Table 2 caption, `text`):**
    > should be compared to G-EVAL-3.5, and GPT-4 settings should be compared to G-EVAL-4.
  - **Anchor (Section 3.5, Results for Dialogue Response Generation, `text`):**
    > Tau correlation by 0.096 (16.3%) and 0.057 (10.0%) respectively.
  - **Anchor (Abstract, `text`):**
    > Our experiments on two benchmark tasks illustrate that ChatEval delivers superior accuracy and correlation in alignment with human assessment.
  - **Anchor (Table 2, G-EVAL-3.5 and G-EVAL-4 rows, `table`):**
    > G-EVAL-3.5
    > G-EVAL-4 | 0.539
    > 0.565 | 0.532
    > 0.549 | 0.544
    > 0.605 | 0.519
    > 0.594 | 0.691
    > 0.631 | 0.660
    > 0.627 | 0.567
    > 0.551 | 0.586
    > 0.531 | 0.585
    > 0.588 | 0.574
    > 0.575
  - **Anchor (Table 2, ChatGPT single-agent and multi-agent rows, `table`):**
    > ChatGPT(SA)
    > ChatGPT(MA) | 0.474
    > 0.441 | 0.421
    > 0.396 | 0.527
    > 0.500 | 0.482
    > 0.454 | 0.599
    > 0.664 | 0.549
    > 0.607 | 0.576
    > 0.602 | 0.558
    > 0.583 | 0.544
    > 0.552 | 0.503
    > 0.510

### [HIGH] Main FairEval gains are only one to five questions out of 80 (`tkt_c3ee1f154797`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** On the 80-question FairEval test, the main gains are only 1 to 5 questions. The paper presents ChatEval as improving on single-agent judging, surpassing the earlier FairEval method, needing diverse roles, and favouring one discussion style over others, but it gives no uncertainty range or paired test. Even if every changed question had moved in ChatEval's favour, none of these headline differences would reach the usual 0.05 significance level, so the claims are stated much more firmly than the evidence allows.

**Evidence Anchors:**
- **Location:** Section 3.2, FairEval benchmark description (`text`, file `parsed/paper.md`)
> encompasses a collection of 80 open-ended questions originating from a wide array of categories,
- **Location:** Section 3.4, Table 1 results (`text`, file `parsed/paper.md`)
> method improves the accuracy by 6.2% for ChatGPT and 2.5% for GPT-4; (2) ChatEval surpasses
- **Location:** Section 4.1, diverse role prompts, Table 3 (`text`, file `parsed/paper.md`)
> can significantly improve the performance of evaluation
- **Location:** Section 4.2, communication strategies, Table 4 (`text`, file `parsed/paper.md`)
> the one-by-one communication strategy is more effective than other strategies for ChatGPT setting.
- **Location:** Section 4.1, diverse role prompts, Table 3 (`text`, file `parsed/paper.md`)
> cruciality of diverse role prompt design in the multi-agent debate framework.

**Math / Logic Trace:**

Section 3.2 gives 80 questions, so each question is 1.25 points and the reported one-decimal percentages correspond to integer counts out of 80: Table 1 ChatGPT single-agent 43/80 = 53.8% vs multi-agent 48/80 = 60.0% (net 5); GPT-4 single-agent 49/80 = 61.3% vs multi-agent 51/80 = 63.8% (net 2) and vs FairEval GPT-4 MEC+BPC 50/80 = 62.5% (net 1); Table 3 diverse-role 48 vs same-role 43 (net 5); Table 4 one-by-one 48 vs simultaneous-talk 44 (net 4) and simultaneous-talk vs Table 1 single-agent 43 (net 1); Figure 3 peak 50/80 = 62.5% at 3 roles vs the 2-role default 48 (net 2). For paired binary correctness with a net difference d, the smallest possible number of discordant questions is d, attained only if every change went in ChatEval's favour. The exact two-sided McNemar/sign p-value in that most favourable case is 2 x (1/2)^d (capped at 1): d=5 gives 0.0625, d=4 gives 0.1250, d=2 gives 0.5000 and d=1 gives 1.0000. Any additional balanced discordant questions would move the actual p-value closer to 1, so these are lower bounds. The paper reports no paired counts, test or confidence interval, yet uses 'significantly improve', 'surpasses', 'more effective' and 'cruciality' language. The bound therefore shows the headline differences cannot establish a statistically reliable improvement on this sample; it does not prove the true effect is zero.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** On the 80-question FairEval test, the main gains are only 1 to 5 questions. The paper presents ChatEval as improving on single-agent judging, surpassing the earlier FairEval method, needing diverse roles, and favouring one discussion style over others, but it gives no uncertainty range or paired test. Even if every changed question had moved in ChatEval's favour, none of these headline differences would reach the usual 0.05 significance level, so the claims are stated much more firmly than the evidence allows.
  - **Anchor (Section 3.2, FairEval benchmark description, `text`, `parsed/paper.md`):**
    > encompasses a collection of 80 open-ended questions originating from a wide array of categories,
  - **Anchor (Section 3.4, Table 1 results, `text`, `parsed/paper.md`):**
    > method improves the accuracy by 6.2% for ChatGPT and 2.5% for GPT-4; (2) ChatEval surpasses
  - **Anchor (Section 4.1, diverse role prompts, Table 3, `text`, `parsed/paper.md`):**
    > can significantly improve the performance of evaluation
  - **Anchor (Section 4.2, communication strategies, Table 4, `text`, `parsed/paper.md`):**
    > the one-by-one communication strategy is more effective than other strategies for ChatGPT setting.
  - **Anchor (Section 4.1, diverse role prompts, Table 3, `text`, `parsed/paper.md`):**
    > cruciality of diverse role prompt design in the multi-agent debate framework.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed after a full-text check of Sections 3.2, 3.4 and 4.1-4.3, the conclusion, footnotes and appendices: the paper reports no confidence interval, paired counts or significance test anywhere, yet uses firm comparative language ('significantly improve', 'surpasses', 'more effective', 'cruciality'). The arithmetic in the ticket is correct. FairEval has 80 questions, so the Table 1 ChatGPT gain is 48 vs 43 correct (net 5), the GPT-4 gain is 51 vs 49 (net 2) and vs FairEval MEC+BPC 51 vs 50 (net 1); Table 3 is net 5 and Table 4 one-by-one vs simultaneous-talk is net 4. For paired binary outcomes the most favourable possible pairing (every discordant question moving in ChatEval's favour) gives exact two-sided sign/McNemar p = 2 x (1/2)^d, i.e. 0.0625 for d=5, 0.1250 for d=4, 0.5000 for d=2 and 1.0000 for d=1, and any extra balanced discordant questions only move p toward 1. So none of the headline FairEval differences could reach the usual 0.05 level on this sample even under the authors' best-case pairing. The point differences are descriptively real on these 80 questions, but as the ticket correctly states, they do not establish a statistically reliable improvement, and the paper offers no caveat to that effect.
  - **Anchor (Section 3.2, FairEval benchmark description, `text`, `parsed/paper.md`):**
    > encompasses a collection of 80 open-ended questions originating from a wide array of categories,
  - **Anchor (Section 3.4, Table 1 results, `text`, `parsed/paper.md`):**
    > method improves the accuracy by 6.2% for ChatGPT and 2.5% for GPT-4; (2) ChatEval surpasses
  - **Anchor (Section 4.1, diverse role prompts, Table 3, `text`, `parsed/paper.md`):**
    > can significantly improve the performance of evaluation
  - **Anchor (Section 4.2, communication strategies, Table 4, `text`, `parsed/paper.md`):**
    > the one-by-one communication strategy is more effective than other strategies for ChatGPT setting.
  - **Anchor (Section 4.1, diverse role prompts, Table 3, `text`, `parsed/paper.md`):**
    > cruciality of diverse role prompt design in the multi-agent debate framework.

### [HIGH] The same three-agent setup is reported with two different scores (`tkt_7ae5ff7581cc`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 4 reports 60% accuracy for ChatGPT judging one after another with three agents over two discussion rounds. The text describing Figure 3 reports 62.5% when there are three roles under the same stated setup: ChatGPT on FairEval, one-by-one discussion and two rounds. Both numbers cannot describe the same run, so at least one score or one setup description is wrong. This leaves the communication-style comparison in Table 4 and the role-number curve in Figure 3 unreliable until the authors say which configuration produced which score.

**Evidence Anchors:**
- **Location:** Section 4.2, communication strategies experiment setup (`text`, file `parsed/paper.md`)
> We experiment with 3 agents and 2 discussion turns with
- **Location:** Section 4 introduction, default benchmark and backbone for the analysis (`text`, file `parsed/paper.md`)
> otherwise, we choose the FairEval benchmark and ChatGPT as the backbone LLM for the analysis.
- **Location:** Table 4 caption (`table`, file `parsed/paper.md`)
> Table 4: Comparing of different communication strategies on FairEval benchmark.
- **Location:** Figure 3 caption, panel (a) (`text`, file `parsed/paper.md`)
> Figure 3: (a) Performance with Increased Different Roles on FairEval Dataset. We adopt one-by-one communication strategy and 2 discussion turns.
- **Location:** Section 4.3, role numbers and discussion turns, Figure 3 (`text`, file `parsed/paper.md`)
> This pattern reaches an apex with an Acc. of 62.5% at role numbers 3 and 4 before declining at role number 5.

**Math / Logic Trace:**

Section 4 states that, unless otherwise specified, the analysis uses FairEval with ChatGPT. Section 4.2 then specifies Table 4's run as 3 agents, 2 discussion turns, diverse role prompts and the one-by-one strategy, reporting 60% for one-by-one. Figure 3's caption specifies panel (a) as one-by-one with 2 discussion turns, and Section 4.3 reports Acc. 62.5% at role number 3. Role number 3 means 3 agents/roles, so the nominal configuration (ChatGPT, FairEval, one-by-one, 3 agents/roles, 2 turns) is the same, but 62.5% - 60.0% = 2.5 points = 2 questions out of 80 (50 vs 48). Either the Table 4 score, the Figure 3 score, or an undisclosed configuration difference is wrong. Table 4's one-by-one entry (60%, Kappa 0.33) is also numerically identical to the separate 2-agent default in Table 1 and Table 3, which further undermines confidence that the 3-agent entry was transcribed from its own run, although the direct 60% vs 62.5% contradiction is the verifiable point.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 4 reports 60% accuracy for ChatGPT judging one after another with three agents over two discussion rounds. The text describing Figure 3 reports 62.5% when there are three roles under the same stated setup: ChatGPT on FairEval, one-by-one discussion and two rounds. Both numbers cannot describe the same run, so at least one score or one setup description is wrong. This leaves the communication-style comparison in Table 4 and the role-number curve in Figure 3 unreliable until the authors say which configuration produced which score.
  - **Anchor (Section 4.2, communication strategies experiment setup, `text`, `parsed/paper.md`):**
    > We experiment with 3 agents and 2 discussion turns with
  - **Anchor (Section 4 introduction, default benchmark and backbone for the analysis, `text`, `parsed/paper.md`):**
    > otherwise, we choose the FairEval benchmark and ChatGPT as the backbone LLM for the analysis.
  - **Anchor (Table 4 caption, `table`, `parsed/paper.md`):**
    > Table 4: Comparing of different communication strategies on FairEval benchmark.
  - **Anchor (Figure 3 caption, panel (a), `text`, `parsed/paper.md`):**
    > Figure 3: (a) Performance with Increased Different Roles on FairEval Dataset. We adopt one-by-one communication strategy and 2 discussion turns.
  - **Anchor (Section 4.3, role numbers and discussion turns, Figure 3, `text`, `parsed/paper.md`):**
    > This pattern reaches an apex with an Acc. of 62.5% at role numbers 3 and 4 before declining at role number 5.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed as an as-reported inconsistency. Section 4 states the analysis defaults to FairEval with ChatGPT unless otherwise specified, and no otherwise-specification appears in Section 4.3. Section 4.2 specifies Table 4 as 3 agents, 2 discussion turns, diverse role prompts, with the one-by-one row at 60% (48/80). Figure 3(a)'s caption specifies one-by-one communication with 2 discussion turns, and Section 4.3 reports 62.5% (50/80) at role number 3, i.e. 3 agents/roles under the same nominal configuration. The 2.5-point gap is 2 questions. I found no footnote, appendix or caption disclosing a different backbone, persona set, speaking order or separate rerun that would reconcile the two numbers; the paper instead states temperature 0 was set 'to ensure reproducibility'. The only possible reconciliations (an undisclosed rerun or configuration difference) are themselves the reporting flaw the ticket identifies, so at least one reported score or setup description must be corrected before the Table 4 comparison and the Figure 3 role-number curve can both be relied on.
  - **Anchor (Section 4.2, communication strategies experiment setup, `text`, `parsed/paper.md`):**
    > We experiment with 3 agents and 2 discussion turns with
  - **Anchor (Section 4 introduction, default benchmark and backbone for the analysis, `text`, `parsed/paper.md`):**
    > otherwise, we choose the FairEval benchmark and ChatGPT as the backbone LLM for the analysis.
  - **Anchor (Table 4 caption, `table`, `parsed/paper.md`):**
    > Table 4: Comparing of different communication strategies on FairEval benchmark.
  - **Anchor (Figure 3 caption, panel (a), `text`, `parsed/paper.md`):**
    > Figure 3: (a) Performance with Increased Different Roles on FairEval Dataset. We adopt one-by-one communication strategy and 2 discussion turns.
  - **Anchor (Section 4.3, role numbers and discussion turns, Figure 3, `text`, `parsed/paper.md`):**
    > This pattern reaches an apex with an Acc. of 62.5% at role numbers 3 and 4 before declining at role number 5.
  - **Anchor (Section 3.1, implementation details, `text`, `parsed/paper.md`):**
    > and ChatGPT (GPT-3.5-turbo) and set the temperature to 0 to ensure reproducibility.

### [LOW] One baseline percentage cannot come from 80 questions (`tkt_13b5205dd074`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `grim_failure`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The earlier FairEval method's ChatGPT score is reported as 58.7%, but no whole number of correct answers out of the stated 80 questions rounds to 58.7%. The nearest result is 47 out of 80, which is 58.8% when rounded to one decimal place. Every other FairEval percentage in Tables 1, 3 and 4 does fit a count out of 80, so this looks like a copying or rounding error, or an undisclosed different denominator for that one baseline. The 0.1-point discrepancy does not by itself change the ordering in Table 1, so it is minor on its own.

**Evidence Anchors:**
- **Location:** Section 3.2, FairEval benchmark description (`text`, file `parsed/paper.md`)
> encompasses a collection of 80 open-ended questions originating from a wide array of categories,
- **Location:** Section 3.4, definition of accuracy (`text`, file `parsed/paper.md`)
> measures the proportion of correctly classified instances out of the total instances
- **Location:** Table 1 caption (`table`, file `parsed/paper.md`)
> Table 1: Accuracy (Acc.) and Kappa correlation coefficient (Kap.) of different methods on FairEval
- **Location:** Table 1, FairEval ChatGPT MEC+BPC accuracy (`table`, file `parsed/paper.md`)
> 58.7

**Math / Logic Trace:**

With N=80, one-decimal percentages must come from integer counts k/80. Checking every k from 0 to 80 with half-up rounding to one decimal place: 68.8% <- 55, 76.3% <- 61, 70.0% <- 56, 62.5% <- 50, 53.8% <- 43, 60.0% <- 48, 61.3% <- 49, 63.8% <- 51 and 55.0% <- 44 all have exactly one possible count, but 58.7% has none. The nearest counts are 46/80 = 57.5% and 47/80 = 58.75%, which rounds to 58.8% (half-up and half-even both give 58.8 here). So 58.7% is inconsistent with the stated 80-question denominator used by all neighbouring entries; correcting it to 58.8% would leave ChatEval's 60.0% ahead by about one question, which is why this ticket is minor rather than major.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The earlier FairEval method's ChatGPT score is reported as 58.7%, but no whole number of correct answers out of the stated 80 questions rounds to 58.7%. The nearest result is 47 out of 80, which is 58.8% when rounded to one decimal place. Every other FairEval percentage in Tables 1, 3 and 4 does fit a count out of 80, so this looks like a copying or rounding error, or an undisclosed different denominator for that one baseline. The 0.1-point discrepancy does not by itself change the ordering in Table 1, so it is minor on its own.
  - **Anchor (Section 3.2, FairEval benchmark description, `text`, `parsed/paper.md`):**
    > encompasses a collection of 80 open-ended questions originating from a wide array of categories,
  - **Anchor (Section 3.4, definition of accuracy, `text`, `parsed/paper.md`):**
    > measures the proportion of correctly classified instances out of the total instances
  - **Anchor (Table 1 caption, `table`, `parsed/paper.md`):**
    > Table 1: Accuracy (Acc.) and Kappa correlation coefficient (Kap.) of different methods on FairEval
  - **Anchor (Table 1, FairEval ChatGPT MEC+BPC accuracy, `table`, `parsed/paper.md`):**
    > 58.7
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed as a minor GRIM-style inconsistency. With the stated 80 FairEval questions and accuracy defined as the proportion correct, every neighbouring Table 1/3/4 percentage maps to a unique integer count out of 80 under standard one-decimal half-up rounding (68.8=55, 76.3=61, 70.0=56, 62.5=50, 53.8=43, 60.0=48, 61.3=49, 63.8=51, 55.0=44), but 58.7% maps to none: the nearest counts are 46/80=57.5% and 47/80=58.75%, which rounds to 58.8%. Section 3.4 notes the FairEval MEC+BPC numbers were taken from Wang et al.'s paper, so this may be a copied rounding error or an undisclosed different denominator in the source; the paper itself gives no denominator or rounding note for that entry. Either way, as reported in Table 1 on the same 80-question benchmark, 58.7% is not attainable, while correcting it to 58.8% would not change the Table 1 ordering, which is why the ticket's minor tier is appropriate.
  - **Anchor (Section 3.2, FairEval benchmark description, `text`, `parsed/paper.md`):**
    > encompasses a collection of 80 open-ended questions originating from a wide array of categories,
  - **Anchor (Section 3.4, definition of accuracy, `text`, `parsed/paper.md`):**
    > measures the proportion of correctly classified instances out of the total instances
  - **Anchor (Table 1 caption, `table`, `parsed/paper.md`):**
    > Table 1: Accuracy (Acc.) and Kappa correlation coefficient (Kap.) of different methods on FairEval
  - **Anchor (Table 1, FairEval ChatGPT MEC+BPC accuracy, `table`, `parsed/paper.md`):**
    > 58.7
  - **Anchor (Section 3.4, provenance of human and FairEval baseline results, `text`, `parsed/paper.md`):**
    > take the human annotation results and FairEval’s (Wang et al., 2023b) best results from their paper.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
