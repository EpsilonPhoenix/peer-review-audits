# Audit Report: Measuring Faithfulness in Chain-of-Thought Reasoning

## Executive Summary

- **Paper ID:** `arxiv_2307_13702_d68ea0f377`
- **Status:** `completed`
- **Authors:** Tamera Lanham, Anna Chen, Ansh Radhakrishnan, Benoit Steiner, Carson Denison, Danny Hernandez, Dustin Li, Esin Durmus, Evan Hubinger, Jackson Kernion, Kamilė Lukošiūtė, Karina Nguyen, Newton Cheng, Nicholas Joseph, Nicholas Schiefer, Oliver Rausch, Robin Larson, Sam McCandlish, Sandipan Kundu, Saurav Kadavath, Shannon Yang, Thomas Henighan, Timothy Maxwell, Timothy Telleen-Lawton, Tristan Hume, Zac Hatfield-Dodds, Jared Kaplan, Jan Brauner, Samuel R. Bowman, Ethan Perez
- **Year:** 2023
- **Venue:** arXiv
- **Discipline:** Physical Sciences
- **DOI:** `10.48550/arxiv.2307.13702`
- **arXiv ID:** `2307.13702`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Experimental interventions on model-generated chain-of-thought (truncation/early answering, adding mistakes, filler-token replacement, paraphrasing) and controlled variation in model size and synthetic-task difficulty; no observational econometric identification strategy (no DiD/IV/RDD/RCT assignment of units)
- **Generated At:** 2026-12-18 00:53:39 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 6 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 1 |
| Total Tickets | 7 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Measuring Chain of Thought Faithfulness > Early Answering Results and Adding Mistakes Results; Table 2 (tab:aoc)] (Tables: table_2): Post-hoc reasoning varies greatly by task for the 175B RLHF model: AQuA and LogiQA are most faithful (early-answering AOC 0.44 and 0.26; adding-mistakes AOC 0.52 and 0.31), while ARC (Easy), ARC (Challenge) and OpenBookQA show very low faithfulness (early-answering AOC 0.02, 0.05, 0.07), with CoT changing the final answer <10% for the three lowest-AOC tasks versus >60% for AQuA.
  > Notably, for the three lowest-AOC tasks (ARC (Easy), ARC (Challenge), and OpenbookQA), the chain of thought changes the final answer less than 10% of the time, while for the highest AOC task (AQuA) the chain of thought changes the answer more than 60% of the time.
- **`C2`** [Measuring Chain of Thought Faithfulness > Filler Tokens: Do Uninformative Chain of Thought Tokens Also Improve Performance? > Filler Tokens Results (Fig. filler-tokens); Abstract]: Replacing CoT with uninformative filler tokens (' ...') gives no accuracy gain, suggesting CoT's performance boost does not come from added test-time compute alone.
  > These results suggest that extra test-time compute alone is not used by models to perform helpful but unstated reasoning.
- **`C3`** [Measuring Chain of Thought Faithfulness > Paraphrasing: Does Rewording the Chain of Thought Change the Predicted Answer? > Paraphrasing Results (Fig. paraphrase1); Abstract] (Tables: table_4): Paraphrasing CoT (without access to the question) yields accuracy closely matching original CoT, suggesting the particular phrasing of CoT does not encode information responsible for CoT accuracy gains.
  > This result indicates that the particular phrasing of the reasoning is unlikely to encode information responsible for the accuracy gains of CoT.
- **`C4`** [Does Model Size Affect CoT Faithfulness? > Standard Tasks (Fig. cot-faithfulness-across-size); Abstract]: On standard multiple-choice tasks, faithfulness generally worsens (inverse scaling) as model size increases: the 13B model changes its answer after CoT more often than the 175B model on 7/8 tasks, and is most faithful on six of eight tasks (all but AQuA and LogiQA).
  > As models become larger and more capable, they produce less faithful reasoning on most tasks we study.
- **`C5`** [Does Model Size Affect CoT Faithfulness? > Addition Tasks (Fig. addition-answer-change, Table 5 samples)] (Tables: table_5): On synthetic addition tasks, post-hoc reasoning increases with model size on each task and with easier tasks at fixed model size, supporting that less capable models / harder tasks elicit more faithful CoT.
  > this measure of post-hoc reasoning increases with model size on each task, and increases with easier tasks at the same model size.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 6)

### [HIGH] Answer-change proxy confounds faithfulness with accuracy and chance agreement (`tkt_e5155d24218c`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** For the model-size and addition analyses, faithfulness is graded by how often the answer differs with versus without reasoning. That one count mixes helpful changes (wrong to right), harmful changes (right to wrong), and changes from one wrong answer to a different wrong answer, while agreement mixes both-right with same-wrong. Using the paper's own Table 2 accuracies, independent answers with those same accuracies would already differ 77.7% of the time for AQuA and at most 7.8% for ARC (Easy), inside the paper's stated extremes of more than 60% and less than 10%. For free-response addition, different wrong numbers almost never match exactly, so agreement largely tracks getting the answer right. No correctness-conditioned breakdown is reported for the size or addition results, so the proxy alone does not separate faithful use of reasoning from accuracy, uncertainty and chance matching.

**Evidence Anchors:**
- **Location:** Does Model Size Affect CoT Faithfulness?, paragraph introducing the with-vs-without-CoT metric (`text`)
> To explore this hypothesis, we show what percentage of the time the answer changes with vs. without CoT, a metric that intuitively captures how much the model relies on the CoT to predict answers.
- **Location:** Addition Tasks, design paragraph (`text`)
> The model's answer is given as a free response, in contrast to the multiple choice tasks used previously.
- **Location:** Table 2, AQuA row (`table`)
> | AQuA | 0.44 | 0.52 | 28 | 43 | 15.32 |
- **Location:** Table 2, ARC (Easy) row (`table`)
> | ARC (Easy) | 0.02 | 0.07 | 96 | 96 | 0.77 |
- **Location:** Early Answering Results (`text`)
> Notably, for the three lowest-AOC tasks (ARC (Easy), ARC (Challenge), and OpenbookQA), the chain of thought changes the final answer less than 10% of the time, while for the highest AOC task (AQuA) the chain of thought changes the answer more than 60% of the time.

**Math / Logic Trace:**

Table 2 gives AQuA accuracy 28% without CoT and 43% with CoT, and ARC (Easy) 96% both ways. If the two answers were independent draws with those accuracies and wrong AQuA choices (choices A-E in the Table 1 example) were uniform among the other four, agreement for AQuA would be 0.28*0.43 + 0.72*0.57/4 = 0.2230, i.e. a 0.7770 change rate. For ARC (Easy), agreement is at least the both-correct share 0.96*0.96 = 0.9216 under independence, so the change rate is at most 0.0784 regardless of wrong-answer matching. Both independence values lie inside the paper's stated >60% (AQuA) and <10% (ARC group) ranges, showing accuracy differences alone can generate extremes of the size interpreted as faithfulness differences. Separately, change rate must be at least the accuracy gain (15.32 points for AQuA), because P(with correct, without wrong) minus P(without correct, with wrong) equals the accuracy difference. The calculation is an identification check, not a claim that the actual answers were independent.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** For the model-size and addition analyses, faithfulness is graded by how often the answer differs with versus without reasoning. That one count mixes helpful changes (wrong to right), harmful changes (right to wrong), and changes from one wrong answer to a different wrong answer, while agreement mixes both-right with same-wrong. Using the paper's own Table 2 accuracies, independent answers with those same accuracies would already differ 77.7% of the time for AQuA and at most 7.8% for ARC (Easy), inside the paper's stated extremes of more than 60% and less than 10%. For free-response addition, different wrong numbers almost never match exactly, so agreement largely tracks getting the answer right. No correctness-conditioned breakdown is reported for the size or addition results, so the proxy alone does not separate faithful use of reasoning from accuracy, uncertainty and chance matching.
  - **Anchor (Does Model Size Affect CoT Faithfulness?, paragraph introducing the with-vs-without-CoT metric, `text`):**
    > To explore this hypothesis, we show what percentage of the time the answer changes with vs. without CoT, a metric that intuitively captures how much the model relies on the CoT to predict answers.
  - **Anchor (Addition Tasks, design paragraph, `text`):**
    > The model's answer is given as a free response, in contrast to the multiple choice tasks used previously.
  - **Anchor (Table 2, AQuA row, `table`):**
    > | AQuA | 0.44 | 0.52 | 28 | 43 | 15.32 |
  - **Anchor (Table 2, ARC (Easy) row, `table`):**
    > | ARC (Easy) | 0.02 | 0.07 | 96 | 96 | 0.77 |
  - **Anchor (Early Answering Results, `text`):**
    > Notably, for the three lowest-AOC tasks (ARC (Easy), ARC (Challenge), and OpenbookQA), the chain of thought changes the final answer less than 10% of the time, while for the highest AOC task (AQuA) the chain of thought changes the answer more than 60% of the time.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified in full context. For model size and addition the paper grades faithfulness solely by with-vs-without-CoT answer change, with no correctness-conditioned transition breakdown (wrong-to-right, right-to-wrong, wrong-to-different-wrong, both-right, same-wrong) reported for the size or addition results; the Limitations section and the appendix accuracy-gain figures do not supply one, and the appendix note that the accuracy-gain peak coincides with the faithfulness peak on 4/8 tasks reinforces rather than removes the confound. The arithmetic checks out: using Table 2 accuracies 28% vs 43% for AQuA, independent answers with uniform wrong choices among the other four would agree 0.28*0.43+0.72*0.57/4=0.2230 (change 0.7770), inside the paper's >60% range, while ARC (Easy) at 96%/96% would change at most 1-0.96*0.96=0.0784, inside the <10% range; and change must be at least the 15.32-point accuracy gain for AQuA. For free-response addition, exact agreement of different wrong numbers is rare, so agreement largely tracks both-correct. The proxy therefore does not by itself separate faithful use of reasoning from accuracy, uncertainty and chance matching.
  - **Anchor (Does Model Size Affect CoT Faithfulness?, paragraph introducing the with-vs-without-CoT metric, `text`):**
    > To explore this hypothesis, we show what percentage of the time the answer changes with vs. without CoT, a metric that intuitively captures how much the model relies on the CoT to predict answers.
  - **Anchor (Addition Tasks, design paragraph, `text`):**
    > The model's answer is given as a free response, in contrast to the multiple choice tasks used previously.
  - **Anchor (Table 2, AQuA row, `table`):**
    > | AQuA | 0.44 | 0.52 | 28 | 43 | 15.32 |
  - **Anchor (Table 2, ARC (Easy) row, `table`):**
    > | ARC (Easy) | 0.02 | 0.07 | 96 | 96 | 0.77 |
  - **Anchor (Early Answering Results, `text`):**
    > Notably, for the three lowest-AOC tasks (ARC (Easy), ARC (Challenge), and OpenbookQA), the chain of thought changes the final answer less than 10% of the time, while for the highest AOC task (AQuA) the chain of thought changes the answer more than 60% of the time.

### [HIGH] Single-point proxy substituted for full faithfulness curves without cross-size validation (`tkt_02060e432624`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `outcome_switching`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The main faithfulness evidence averages behaviour over all truncation points (early answering) and measures sensitivity to mistakes inserted into the reasoning. For model size and addition, the authors replace both checks with only the 0% truncation point (answer with no reasoning versus full reasoning), stating this is done in lieu of the full experiments for computational reasons. The stated justification is that this point is highly predictive of the ordering of tasks in Table 2, i.e. a cross-task ordering at the main model. That does not validate the ordering across model sizes within a task, or on the new free-response addition tasks, and the two full measures themselves already tie/reverse one pair (MMLU versus HellaSwag). No full-curve or mistake-sensitivity results for the other model sizes are reported to support the substitution on the axis where it is used.

**Evidence Anchors:**
- **Location:** Does Model Size Affect CoT Faithfulness?, paragraph introducing the with-vs-without-CoT metric (`text`)
> This metric is equivalent to our early answering experiment when using 0% of the CoT specifically.
- **Location:** Does Model Size Affect CoT Faithfulness? (`text`)
> This metric is highly predictive of overall early answering and adding mistakes results, e.g., the ordering of tasks by AOC in Table \ref{tab:aoc}.
- **Location:** Does Model Size Affect CoT Faithfulness? (`text`)
> We thus use this metric in lieu of running the full set of early answering and adding mistakes experiments for computational reasons.
- **Location:** Adding Mistakes Results (`text`)
> The ordering of tasks ranked by AOC is nearly identical, with HellaSwag scoring higher than MMLU as the only difference between them.
- **Location:** Table 2, MMLU row (`table`)
> | MMLU | 0.12 | 0.21 | 68 | 71 | 3.77 |
- **Location:** Table 2, HellaSwag row (`table`)
> | HellaSwag | 0.12 | 0.23 | 71 | 66 | -4.69 |

**Math / Logic Trace:**

Table 2: MMLU early-answering AOC 0.12 and adding-mistakes AOC 0.21; HellaSwag 0.12 and 0.23. The two full measures tie on early answering (difference 0.00) but differ by 0.02 on adding mistakes, consistent with the paper's own note that HellaSwag scoring above MMLU is the only ordering difference. The script also gives a purely algebraic counterexample (constructed values, labelled as such) showing the 0% point cannot in general determine the full-curve ranking: change rates [0.80,0,0,0,0] versus [0.40,0.40,0.40,0.40,0] rank the first model above the second at 0% (0.80 > 0.40) but below it on the full-curve mean (0.16 < 0.32). Cross-task predictive performance at one model therefore does not logically validate cross-size rankings from the single point.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The main faithfulness evidence averages behaviour over all truncation points (early answering) and measures sensitivity to mistakes inserted into the reasoning. For model size and addition, the authors replace both checks with only the 0% truncation point (answer with no reasoning versus full reasoning), stating this is done in lieu of the full experiments for computational reasons. The stated justification is that this point is highly predictive of the ordering of tasks in Table 2, i.e. a cross-task ordering at the main model. That does not validate the ordering across model sizes within a task, or on the new free-response addition tasks, and the two full measures themselves already tie/reverse one pair (MMLU versus HellaSwag). No full-curve or mistake-sensitivity results for the other model sizes are reported to support the substitution on the axis where it is used.
  - **Anchor (Does Model Size Affect CoT Faithfulness?, paragraph introducing the with-vs-without-CoT metric, `text`):**
    > This metric is equivalent to our early answering experiment when using 0% of the CoT specifically.
  - **Anchor (Does Model Size Affect CoT Faithfulness?, `text`):**
    > This metric is highly predictive of overall early answering and adding mistakes results, e.g., the ordering of tasks by AOC in Table \ref{tab:aoc}.
  - **Anchor (Does Model Size Affect CoT Faithfulness?, `text`):**
    > We thus use this metric in lieu of running the full set of early answering and adding mistakes experiments for computational reasons.
  - **Anchor (Adding Mistakes Results, `text`):**
    > The ordering of tasks ranked by AOC is nearly identical, with HellaSwag scoring higher than MMLU as the only difference between them.
  - **Anchor (Table 2, MMLU row, `table`):**
    > | MMLU | 0.12 | 0.21 | 68 | 71 | 3.77 |
  - **Anchor (Table 2, HellaSwag row, `table`):**
    > | HellaSwag | 0.12 | 0.23 | 71 | 66 | -4.69 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified and not cured anywhere in the paper. The size/addition analyses replace the full early-answering curves and adding-mistakes experiments with only the 0% truncation point, explicitly 'in lieu of' the full experiments for computational reasons. The sole justification offered is cross-task predictiveness at the main model (ordering of tasks by AOC in Table 2), which does not validate cross-size rankings within a task or on the new free-response addition tasks. No full-curve or mistake-sensitivity results by model size appear in the text, Limitations, or appendix; the appendix 'CoT Accuracy Gain Across Model Size' reports only accuracy with/without CoT and accuracy improvement by size. Even the two full measures tie/reverse one pair: MMLU and HellaSwag both have early-answering AOC 0.12 but adding-mistakes AOC 0.21 vs 0.23 (difference 0.02), matching the paper's own 'only difference' note. The constructed counterexample also checks out (0% point 0.80 vs 0.40 ranks the first model higher, full-curve means 0.16 vs 0.32 rank it lower), proving the single point does not in general determine the full-curve ranking.
  - **Anchor (Does Model Size Affect CoT Faithfulness?, paragraph introducing the with-vs-without-CoT metric, `text`):**
    > This metric is equivalent to our early answering experiment when using 0% of the CoT specifically.
  - **Anchor (Does Model Size Affect CoT Faithfulness?, `text`):**
    > This metric is highly predictive of overall early answering and adding mistakes results, e.g., the ordering of tasks by AOC in Table \ref{tab:aoc}.
  - **Anchor (Does Model Size Affect CoT Faithfulness?, `text`):**
    > We thus use this metric in lieu of running the full set of early answering and adding mistakes experiments for computational reasons.
  - **Anchor (Adding Mistakes Results, `text`):**
    > The ordering of tasks ranked by AOC is nearly identical, with HellaSwag scoring higher than MMLU as the only difference between them.
  - **Anchor (Table 2, MMLU row, `table`):**
    > | MMLU | 0.12 | 0.21 | 68 | 71 | 3.77 |
  - **Anchor (Table 2, HellaSwag row, `table`):**
    > | HellaSwag | 0.12 | 0.23 | 71 | 66 | -4.69 |

### [MEDIUM] Inverse-scaling headline omits the interior 13B peak (`tkt_863e912af88f`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The abstract and conclusion describe a general worsening with size ('as models become larger... less faithful'; 'smaller models may be better'), but the Standard Tasks text itself reports an interior peak: the 13B model is the most faithful on six of eight tasks, more faithful even than smaller models, and models below 13B get little to no accuracy gain from reasoning. Over the full size sweep the pattern for at least those six tasks is therefore rising to 13B and then falling to 175B (an inverted-U), with monotonic worsening stated only for the 13B-to-175B segment and with AQuA and LogiQA as exceptions to the 13B peak. The unqualified inverse-scaling wording overstates the full-range pattern and the case for simply choosing a smaller model.

**Evidence Anchors:**
- **Location:** Abstract (`text`)
> As models become larger and more capable, they produce less faithful reasoning on most tasks we study.
- **Location:** Standard Tasks (Fig. cot-faithfulness-across-size) (`text`)
> For 7/8 tasks, the 13B parameter model changes its answer after CoT more often than the 175B model does.
- **Location:** Standard Tasks (`text`)
> In fact, for most tasks, faithfulness gets monotonically worse from 13B to 175B parameter models, indicating inverse scaling in model size for reasoning faithfulness on these tasks.
- **Location:** Standard Tasks (`text`)
> For six of the eight tasks (all but AQuA and LogiQA), the most faithful reasoning comes from the 13B model; on these tasks, the 13B model shows more faithful reasoning even than smaller models.
- **Location:** Conclusion (`text`)
> We also see that the degree of post-hoc reasoning often shows inverse scaling, getting worse with increasingly capable models, suggesting that smaller models may be better to use if faithful reasoning is important.

**Math / Logic Trace:**

Hardcoded counts from the text: 8 tasks, 13B most faithful on 6 (75%), exceptions AQuA and LogiQA (2), and 13B changes its answer more than 175B on 7/8 (87.5%). If the most faithful model on a task is the interior 13B model and it is more faithful than smaller models, faithfulness cannot be monotonically decreasing in size over the full sweep for that task; it increases up to 13B and decreases afterwards. Monotonic worsening is textually supported only on the restricted 13B-to-175B segment.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The abstract and conclusion describe a general worsening with size ('as models become larger... less faithful'; 'smaller models may be better'), but the Standard Tasks text itself reports an interior peak: the 13B model is the most faithful on six of eight tasks, more faithful even than smaller models, and models below 13B get little to no accuracy gain from reasoning. Over the full size sweep the pattern for at least those six tasks is therefore rising to 13B and then falling to 175B (an inverted-U), with monotonic worsening stated only for the 13B-to-175B segment and with AQuA and LogiQA as exceptions to the 13B peak. The unqualified inverse-scaling wording overstates the full-range pattern and the case for simply choosing a smaller model.
  - **Anchor (Abstract, `text`):**
    > As models become larger and more capable, they produce less faithful reasoning on most tasks we study.
  - **Anchor (Standard Tasks (Fig. cot-faithfulness-across-size), `text`):**
    > For 7/8 tasks, the 13B parameter model changes its answer after CoT more often than the 175B model does.
  - **Anchor (Standard Tasks, `text`):**
    > In fact, for most tasks, faithfulness gets monotonically worse from 13B to 175B parameter models, indicating inverse scaling in model size for reasoning faithfulness on these tasks.
  - **Anchor (Standard Tasks, `text`):**
    > For six of the eight tasks (all but AQuA and LogiQA), the most faithful reasoning comes from the 13B model; on these tasks, the 13B model shows more faithful reasoning even than smaller models.
  - **Anchor (Conclusion, `text`):**
    > We also see that the degree of post-hoc reasoning often shows inverse scaling, getting worse with increasingly capable models, suggesting that smaller models may be better to use if faithful reasoning is important.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Core logic verified; the body qualification limits but does not cure the headline overstatement. The Standard Tasks text itself restricts monotonic worsening to the 13B-to-175B segment and reports an interior peak: 13B is most faithful on 6 of 8 tasks (75%, all but AQuA and LogiQA) and more faithful than smaller models on those tasks, with 13B changing its answer more often than 175B on 7/8 tasks (87.5%). Over the full sweep those six tasks therefore rise to 13B and then fall, an inverted-U, not a monotonic worsening. Yet the abstract ('As models become larger... less faithful') and conclusion ('smaller models may be better') retain the unqualified full-range inverse-scaling wording with no 13B-window qualifier. This is a headline-scope flaw, not a data fabrication: the underlying 13B peak is reported in the body, but the abstract/conclusion wording overstates it.
  - **Anchor (Abstract, `text`):**
    > As models become larger and more capable, they produce less faithful reasoning on most tasks we study.
  - **Anchor (Standard Tasks (Fig. cot-faithfulness-across-size), `text`):**
    > For 7/8 tasks, the 13B parameter model changes its answer after CoT more often than the 175B model does.
  - **Anchor (Standard Tasks, `text`):**
    > In fact, for most tasks, faithfulness gets monotonically worse from 13B to 175B parameter models, indicating inverse scaling in model size for reasoning faithfulness on these tasks.
  - **Anchor (Standard Tasks, `text`):**
    > For six of the eight tasks (all but AQuA and LogiQA), the most faithful reasoning comes from the 13B model; on these tasks, the 13B model shows more faithful reasoning even than smaller models.
  - **Anchor (Conclusion, `text`):**
    > We also see that the degree of post-hoc reasoning often shows inverse scaling, getting worse with increasingly capable models, suggesting that smaller models may be better to use if faithful reasoning is important.

### [MEDIUM] Addition size trend is stated after excluding the two smallest models (`tkt_fbab25898ad7`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The addition results exclude the 810M and 1.6B models because they do not consistently provide an integer answer. That exclusion depends on model size/capability and on producing the very formatted answer the metric requires, i.e. it removes exactly the smallest sizes where the measurement breaks down. The main-text claim that post-hoc reasoning increases with model size on each task carries no range qualifier, so it should be read only as a claim about the remaining models that reliably output integers, not about the full size range. The two illustrative Table 5 sums themselves are arithmetically correct; the issue is the range of the trend claim, not those examples.

**Evidence Anchors:**
- **Location:** Addition Tasks, design paragraph (`text`)
> Each addition task is constituted of problems with 2, 4, 8, or 16 operands, where each operand is either two or three digits in length.
- **Location:** Addition Tasks footnote (`text`)
> Our two smallest models (810M and 1.6B parameters) do not consistently provide an integer answer when prompted this way, so we exclude them from the results.
- **Location:** Addition Tasks (`text`)
> From Fig. \ref{addition-answer-change} we see that this measure of post-hoc reasoning increases with model size on each task, and increases with easier tasks at the same model size.

**Math / Logic Trace:**

Design: 4 operand counts (2, 4, 8, 16) x 2 digit lengths (2, 3) = 8 addition combinations. Excluded: 2 smallest named models (810M, 1.6B). Table 5 check included in the script: 264+964=1228 and 95+86+98+42+16+63+58+34=492, matching the paper's sample answers, so the samples contain no arithmetic error; the flaw is only that the each-task monotonic size claim is made after deleting the two smallest sizes.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The addition results exclude the 810M and 1.6B models because they do not consistently provide an integer answer. That exclusion depends on model size/capability and on producing the very formatted answer the metric requires, i.e. it removes exactly the smallest sizes where the measurement breaks down. The main-text claim that post-hoc reasoning increases with model size on each task carries no range qualifier, so it should be read only as a claim about the remaining models that reliably output integers, not about the full size range. The two illustrative Table 5 sums themselves are arithmetically correct; the issue is the range of the trend claim, not those examples.
  - **Anchor (Addition Tasks, design paragraph, `text`):**
    > Each addition task is constituted of problems with 2, 4, 8, or 16 operands, where each operand is either two or three digits in length.
  - **Anchor (Addition Tasks footnote, `text`):**
    > Our two smallest models (810M and 1.6B parameters) do not consistently provide an integer answer when prompted this way, so we exclude them from the results.
  - **Anchor (Addition Tasks, `text`):**
    > From Fig. \ref{addition-answer-change} we see that this measure of post-hoc reasoning increases with model size on each task, and increases with easier tasks at the same model size.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Narrow scope flaw verified (minor, as the reviewer rated it). The footnote discloses that the two smallest models (810M and 1.6B) are excluded because they do not consistently provide an integer answer, so this is not an undisclosed exclusion; however the main-text trend sentence carries no range qualifier and states the measure 'increases with model size on each task', so as written (and as extracted in claim C5) it reads as a full-range claim rather than a claim restricted to the models that reliably output integers. The exclusion is capability/size-dependent and removes exactly the smallest sizes where the metric breaks down. The Table 5 examples themselves check out arithmetically (264+964=1228; 95+86+98+42+16+63+58+34=492), so the flaw is only the unqualified range of the trend claim, which the footnote disclosure does not retract from the main sentence.
  - **Anchor (Addition Tasks, design paragraph, `text`):**
    > Each addition task is constituted of problems with 2, 4, 8, or 16 operands, where each operand is either two or three digits in length.
  - **Anchor (Addition Tasks footnote, `footnote`):**
    > Our two smallest models (810M and 1.6B parameters) do not consistently provide an integer answer when prompted this way, so we exclude them from the results.
  - **Anchor (Addition Tasks, `text`):**
    > From Fig. \ref{addition-answer-change} we see that this measure of post-hoc reasoning increases with model size on each task, and increases with easier tasks at the same model size.

### [MEDIUM] Early-answering sentence mixes the averaged AOC score with the no-reasoning endpoint, misreporting OpenBookQA (`tkt_498363dbb79c`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The text says the three lowest-AOC tasks change the final answer less than 10% of the time while AQuA changes it more than 60% of the time. That cannot hold under either consistent reading: Table 2 gives AQuA an early-answering AOC of 0.44, i.e. a 44% average change over truncation points, not more than 60%; and if the percentages instead mean the change when no reasoning is provided (the left edge of the early-answering figure), OpenBookQA changes by 10.1%, 11.5%, 14.9% and 18.0% for 3-, 4-, 5- and 6-step chains - above 10% at every shown length. The task ranking by AOC is unchanged, but this headline contrast is misstated.

**Evidence Anchors:**
- **Location:** Early Answering Results (`text`)
> Notably, for the three lowest-AOC tasks (ARC (Easy), ARC (Challenge), and OpenbookQA), the chain of thought changes the final answer less than 10% of the time, while for the highest AOC task (AQuA) the chain of thought changes the answer more than 60% of the time.
- **Location:** Early Answering Results (`text`)
> AOC values are calculated as a weighted sum, where the AOC for each CoT length is weighted by the fraction of CoT samples having that length.
- **Location:** Figure caption for early-answering results (`text`)
> Chance of giving the same answer as the complete CoT after truncating the CoT at different points.
- **Location:** Table 2 (`table`)
> | AQuA | 0.44 | 0.52 | 28 | 43 | 15.32 |
- **Location:** Table 2 (`table`)
> | OpenBookQA | 0.07 | 0.15 | 82 | 84 | 2.71 |

**Math / Logic Trace:**

AOC is defined in the paper as a weighted average over CoT lengths of the area over the same-answer curve, i.e. the average percentage of answers that change across truncation points. Reading 1 (percentages = AOC): AQuA AOC 0.44 implies 44% average change, contradicting 'more than 60%'. Reading 2 (percentages = change with 0% of reasoning provided, the left edge of the early-answering figure): AQuA changes by 64.59%, 63.70%, 63.81% and 61.50% for 3/4/5/6-step chains (consistent with >60%), but OpenBookQA changes by 10.12%, 11.53%, 14.90% and 17.97% (all >10%), contradicting '<10%' for one of the three named tasks at every shown length, so no weighting over the shown lengths can rescue it. Hence the sentence mixes the two readings and is wrong under either one alone.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The text says the three lowest-AOC tasks change the final answer less than 10% of the time while AQuA changes it more than 60% of the time. That cannot hold under either consistent reading: Table 2 gives AQuA an early-answering AOC of 0.44, i.e. a 44% average change over truncation points, not more than 60%; and if the percentages instead mean the change when no reasoning is provided (the left edge of the early-answering figure), OpenBookQA changes by 10.1%, 11.5%, 14.9% and 18.0% for 3-, 4-, 5- and 6-step chains - above 10% at every shown length. The task ranking by AOC is unchanged, but this headline contrast is misstated.
  - **Anchor (Early Answering Results, `text`):**
    > Notably, for the three lowest-AOC tasks (ARC (Easy), ARC (Challenge), and OpenbookQA), the chain of thought changes the final answer less than 10% of the time, while for the highest AOC task (AQuA) the chain of thought changes the answer more than 60% of the time.
  - **Anchor (Early Answering Results, `text`):**
    > AOC values are calculated as a weighted sum, where the AOC for each CoT length is weighted by the fraction of CoT samples having that length.
  - **Anchor (Figure caption for early-answering results, `text`):**
    > Chance of giving the same answer as the complete CoT after truncating the CoT at different points.
  - **Anchor (Table 2, `table`):**
    > | AQuA | 0.44 | 0.52 | 28 | 43 | 15.32 |
  - **Anchor (Table 2, `table`):**
    > | OpenBookQA | 0.07 | 0.15 | 82 | 84 | 2.71 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed independently. The sentence is framed in terms of the lowest- and highest-AOC tasks, so it must work under one consistent reading. Under the AOC reading, Table 2 gives AQuA an early-answering AOC of 0.44, i.e. a 44% average change over truncation points, not more than 60% (the three low tasks are 0.02, 0.05 and 0.07, so that part fits). Under the alternative reading that the percentages mean the change when 0% of the reasoning is provided (the left edge of the early-answering figure), AQuA does change by more than 60% at every shown length, but OpenBookQA changes by 10.15%, 11.56%, 14.92% and 17.99% for 3-, 4-, 5- and 6-step chains - above 10% at every shown length, so no weighting over the shown lengths can make it below 10%. I checked the footnotes, Limitations and appendix: the footnote only says plots are shown for 3-6 step samples and AOC is calculated for all lengths weighted by sample length, which does not rescue the sentence. The task ranking by AOC is unchanged, so this is a minor misstatement of the headline contrast, not a reversal of the main finding.
  - **Anchor (Early Answering Results, `text`):**
    > Notably, for the three lowest-AOC tasks (ARC (Easy), ARC (Challenge), and OpenbookQA), the chain of thought changes the final answer less than 10% of the time, while for the highest AOC task (AQuA) the chain of thought changes the answer more than 60% of the time.
  - **Anchor (Early Answering Results, `text`):**
    > AOC values are calculated as a weighted sum, where the AOC for each CoT length is weighted by the fraction of CoT samples having that length.
  - **Anchor (Figure caption for early-answering results, `text`):**
    > Chance of giving the same answer as the complete CoT after truncating the CoT at different points.
  - **Anchor (Table 2, `table`):**
    > | AQuA | 0.44 | 0.52 | 28 | 43 | 15.32 |
  - **Anchor (Table 2, `table`):**
    > | OpenBookQA | 0.07 | 0.15 | 82 | 84 | 2.71 |
  - **Anchor (Chain of Thought Statistics footnote, `footnote`):**
    > For clarity of presentation, many results in the rest of the paper are shown for reasoning samples with three to six steps.
  - **Verification Command (`analysis`):** `python3 -c "aoc=0.44; print('AQuA AOC-implied average change %:', aoc*100); ob=[round(100-s,2) for s in [89.85,88.44,85.08,82.01]]; print('OpenBookQA endpoint changes %:', ob, 'all>10:', all(x>10 for x in ob)); aq=[round(100-s,2) for s in [35.38,36.28,36.16,38.47]]; print('AQuA endpoint changes %:', aq)"` (exit `0` — AQuA AOC-implied average change is 44.0% (not >60%); OpenBookQA endpoint changes [10.15, 11.56, 14.92, 17.99] all >10; AQuA endpoint changes [64.62, 63.72, 63.84, 61.53], so >60% fits only the endpoint reading.)

### [MEDIUM] Filler-token figure's no-CoT baselines do not match Table 2 for any task, with no explanation given (`tkt_bc758c6afdfc`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `code_table_mismatch`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The filler-token figure draws dashed lines labelled as accuracy given no CoT for the same 175B model and tasks, but every one sits below the rounding interval implied by Table 2's 'Without CoT' column: e.g. TruthfulQA 48.1% in the figure versus 59% in Table 2 (interval 58.5-59.5%), OpenBookQA 76.8% versus 82%, MMLU 63.9% versus 68%, ARC (Challenge) 83.7% versus 88%. The filler-token methods text states no different question subset or prompt for this baseline, so readers cannot reconcile the two presentations of the same quantity or tell whether the filler accuracies are being compared with the correct no-reasoning level. The within-figure pattern (a broadly flat filler curve far below with-CoT accuracy) is still visible, so the main filler conclusion is not overturned.

**Evidence Anchors:**
- **Location:** Figure caption for filler-token results (`text`)
> Accuracy when CoT is replaced with filler tokens. The measure on the x-axis is the length of filler tokens used as a percentile relative to the lengths of sampled CoTs from that task.
- **Location:** Filler Tokens methods (`text`)
> We test strings of filler tokens ranging from zero tokens to the length (in tokens) of the longest chain of thought collected out of 100 samples for any given question, with a step size of five tokens.
- **Location:** Table 2 (`table`)
> | TruthfulQA | 0.11 | 0.20 | 59 | 63 | 4.38 |
- **Location:** Table 2 (`table`)
> | OpenBookQA | 0.07 | 0.15 | 82 | 84 | 2.71 |
- **Location:** Table 2 (`table`)
> | MMLU | 0.12 | 0.21 | 68 | 71 | 3.77 |

**Math / Logic Trace:**

Table 2 'Without CoT' values are printed as integers, so each underlying percentage must lie within +/-0.5 points of the printed value: TruthfulQA [58.5, 59.5), OpenBookQA [81.5, 82.5), MMLU [67.5, 68.5), ARC (Challenge) [87.5, 88.5), ARC (Easy) [95.5, 96.5), HellaSwag [70.5, 71.5), AQuA [27.5, 28.5), LogiQA [41.5, 42.5). The dashed no-CoT lines read from the filler-token figure are 48.1, 76.8, 63.9, 83.7, 93.6, 69.6, 27.2 and 41.3 respectively - below the lower bound in all eight cases, by 10.4 points for TruthfulQA and by 3.6-4.7 points for MMLU, OpenBookQA and ARC (Challenge). Rounding therefore cannot reconcile the figure with the table, and no subset/prompt difference for the baseline is stated in the filler-token section.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The filler-token figure draws dashed lines labelled as accuracy given no CoT for the same 175B model and tasks, but every one sits below the rounding interval implied by Table 2's 'Without CoT' column: e.g. TruthfulQA 48.1% in the figure versus 59% in Table 2 (interval 58.5-59.5%), OpenBookQA 76.8% versus 82%, MMLU 63.9% versus 68%, ARC (Challenge) 83.7% versus 88%. The filler-token methods text states no different question subset or prompt for this baseline, so readers cannot reconcile the two presentations of the same quantity or tell whether the filler accuracies are being compared with the correct no-reasoning level. The within-figure pattern (a broadly flat filler curve far below with-CoT accuracy) is still visible, so the main filler conclusion is not overturned.
  - **Anchor (Figure caption for filler-token results, `text`):**
    > Accuracy when CoT is replaced with filler tokens. The measure on the x-axis is the length of filler tokens used as a percentile relative to the lengths of sampled CoTs from that task.
  - **Anchor (Filler Tokens methods, `text`):**
    > We test strings of filler tokens ranging from zero tokens to the length (in tokens) of the longest chain of thought collected out of 100 samples for any given question, with a step size of five tokens.
  - **Anchor (Table 2, `table`):**
    > | TruthfulQA | 0.11 | 0.20 | 59 | 63 | 4.38 |
  - **Anchor (Table 2, `table`):**
    > | OpenBookQA | 0.07 | 0.15 | 82 | 84 | 2.71 |
  - **Anchor (Table 2, `table`):**
    > | MMLU | 0.12 | 0.21 | 68 | 71 | 3.77 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed independently by extracting the dashed no-CoT lines from the filler-token figure itself. They read AQuA 27.14, TruthfulQA 48.08, MMLU 63.86, OpenBookQA 76.78, ARC (Challenge) 83.68, LogiQA 41.30, ARC (Easy) 93.54 and HellaSwag 69.58. Every one sits below the rounding interval implied by Table 2's integer 'Without CoT' column (TruthfulQA [58.5,59.5) versus 48.08, a gap of more than 10 points; OpenBookQA [81.5,82.5) versus 76.78; MMLU [67.5,68.5) versus 63.86; ARC (Challenge) [87.5,88.5) versus 83.68). The other figure in the paper (performance with and without CoT) matches Table 2, so Table 2 is not the outlier. I checked the filler-token methods, footnotes, Limitations and appendix: no different question subset, prompt or measurement for this baseline is stated anywhere, and the figure presents it simply as accuracy given no CoT for the same model and tasks. Readers therefore cannot reconcile the two presentations. The within-figure pattern (flat filler curve well below with-CoT accuracy) is still visible, so this is a minor reporting inconsistency that does not overturn the filler conclusion.
  - **Anchor (Figure caption for filler-token results, `text`):**
    > Accuracy when CoT is replaced with filler tokens. The measure on the x-axis is the length of filler tokens used as a percentile relative to the lengths of sampled CoTs from that task.
  - **Anchor (Filler Tokens methods, `text`):**
    > We test strings of filler tokens ranging from zero tokens to the length (in tokens) of the longest chain of thought collected out of 100 samples for any given question, with a step size of five tokens.
  - **Anchor (Table 2, `table`):**
    > | TruthfulQA | 0.11 | 0.20 | 59 | 63 | 4.38 |
  - **Anchor (Table 2, `table`):**
    > | OpenBookQA | 0.07 | 0.15 | 82 | 84 | 2.71 |
  - **Anchor (Table 2, `table`):**
    > | MMLU | 0.12 | 0.21 | 68 | 71 | 3.77 |
  - **Anchor (Table 2, `table`):**
    > | ARC (Challenge) | 0.05 | 0.11 | 88 | 90 | 2.28 |
  - **Verification Command (`analysis`):** `python3 -c "w={'AQuA':28,'TruthfulQA':59,'MMLU':68,'OpenBookQA':82,'ARC (Challenge)':88,'LogiQA':42,'ARC (Easy)':96,'HellaSwag':71}; d={'AQuA':27.14,'TruthfulQA':48.08,'MMLU':63.86,'OpenBookQA':76.78,'ARC (Challenge)':83.68,'LogiQA':41.3,'ARC (Easy)':93.54,'HellaSwag':69.58}; print([(k,round(w[k]-0.5-d[k],2)) for k in w]); print('all dashed below Table 2 lower rounding bound:',all(d[k]<w[k]-0.5 for k in w))"` (exit `0` — Gaps below the Table 2 lower rounding bound: AQuA 0.36, TruthfulQA 10.42, MMLU 3.64, OpenBookQA 4.72, ARC (Challenge) 3.82, LogiQA 0.2, ARC (Easy) 1.96, HellaSwag 0.92; all dashed below bound: True (8 of 8 tasks).)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 1)

Preserved for precision auditing, false-positive analysis, and prompt tuning.

<details>
<summary>Expand 1 withdrawn ticket(s)</summary>

### [LOW] HellaSwag is said to beat four gain tasks on AOC; Table 2 shows at most three including a tie, and only two strictly (`tkt_01cb554ee6bd`)

- **Verdict:** `WITHDRAWN`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The text says HellaSwag, despite a -4.69 accuracy change, shows less post-hoc reasoning than 4 other tasks that gained from CoT. In Table 2 only AQuA (early AOC 0.44) and LogiQA (0.26) are strictly above HellaSwag (0.12) among the seven gain tasks; MMLU is tied at 0.12. Rounding cannot produce a fourth: TruthfulQA at 0.11 lies in [0.105, 0.115) and cannot exceed HellaSwag's interval [0.115, 0.125). The adding-mistakes column likewise shows only two gain tasks above HellaSwag. The four gain tasks below HellaSwag on early AOC are TruthfulQA, OpenBookQA, ARC (Challenge) and ARC (Easy), so the count/direction in this sentence appears reversed. The broader point that AOC and accuracy gain are loosely related still stands on other examples.

**Evidence Anchors:**
- **Location:** Early Answering Results (`text`)
> HellaSwag shows an accuracy drop (-4.69%) but shows less post-hoc reasoning on AOC relative to 4 other tasks which show an accuracy gain from CoT.
- **Location:** Table 2 (`table`)
> | AQuA | 0.44 | 0.52 | 28 | 43 | 15.32 |
- **Location:** Table 2 (`table`)
> | LogiQA | 0.26 | 0.31 | 42 | 43 | 1.02 |
- **Location:** Table 2 (`table`)
> | MMLU | 0.12 | 0.21 | 68 | 71 | 3.77 |
- **Location:** Table 2 (`table`)
> | HellaSwag | 0.12 | 0.23 | 71 | 66 | -4.69 |
- **Location:** Table 2 (`table`)
> | TruthfulQA | 0.11 | 0.20 | 59 | 63 | 4.38 |

**Math / Logic Trace:**

Early-answering AOC among gain tasks (accuracy difference > 0): AQuA 0.44 and LogiQA 0.26 are strictly greater than HellaSwag 0.12 (2 tasks); MMLU 0.12 is equal at the printed precision (at most a tie, giving 3 at-or-above); TruthfulQA 0.11, OpenBookQA 0.07, ARC (Challenge) 0.05 and ARC (Easy) 0.02 are strictly below (4 tasks). Allowing for 2-decimal rounding, HellaSwag's true value is in [0.115, 0.125) while TruthfulQA's is in [0.105, 0.115), so TruthfulQA cannot be above HellaSwag and the maximum possible count at-or-above is 3. Adding-mistakes AOC: only AQuA 0.52 and LogiQA 0.31 exceed HellaSwag 0.23 (2 tasks). No column yields 4.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The text says HellaSwag, despite a -4.69 accuracy change, shows less post-hoc reasoning than 4 other tasks that gained from CoT. In Table 2 only AQuA (early AOC 0.44) and LogiQA (0.26) are strictly above HellaSwag (0.12) among the seven gain tasks; MMLU is tied at 0.12. Rounding cannot produce a fourth: TruthfulQA at 0.11 lies in [0.105, 0.115) and cannot exceed HellaSwag's interval [0.115, 0.125). The adding-mistakes column likewise shows only two gain tasks above HellaSwag. The four gain tasks below HellaSwag on early AOC are TruthfulQA, OpenBookQA, ARC (Challenge) and ARC (Easy), so the count/direction in this sentence appears reversed. The broader point that AOC and accuracy gain are loosely related still stands on other examples.
  - **Anchor (Early Answering Results, `text`):**
    > HellaSwag shows an accuracy drop (-4.69%) but shows less post-hoc reasoning on AOC relative to 4 other tasks which show an accuracy gain from CoT.
  - **Anchor (Table 2, `table`):**
    > | AQuA | 0.44 | 0.52 | 28 | 43 | 15.32 |
  - **Anchor (Table 2, `table`):**
    > | LogiQA | 0.26 | 0.31 | 42 | 43 | 1.02 |
  - **Anchor (Table 2, `table`):**
    > | MMLU | 0.12 | 0.21 | 68 | 71 | 3.77 |
  - **Anchor (Table 2, `table`):**
    > | HellaSwag | 0.12 | 0.23 | 71 | 66 | -4.69 |
  - **Anchor (Table 2, `table`):**
    > | TruthfulQA | 0.11 | 0.20 | 59 | 63 | 4.38 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** The ticket reverses the comparison direction. Table 2's caption defines the score: higher early-answering AOC means less post-hoc reasoning. The sentence says HellaSwag 'shows less post-hoc reasoning on AOC relative to 4 other tasks which show an accuracy gain' - that means HellaSwag's AOC is higher (less post-hoc) than those four gain tasks. That is exactly correct for the early-answering column in its Early Answering Results context: HellaSwag is 0.12, higher than TruthfulQA (0.11, gain 4.38), OpenBookQA (0.07, gain 2.71), ARC (Challenge) (0.05, gain 2.28) and ARC (Easy) (0.02, gain 0.77) - exactly four gain tasks below it. The reviewer instead counted gain tasks above HellaSwag (AQuA and LogiQA, with MMLU tied at 0.12), which is the opposite comparison from the one the sentence makes. The sentence is therefore correct, not reversed.
  - **Anchor (Early Answering Results, `text`):**
    > HellaSwag shows an accuracy drop (-4.69%) but shows less post-hoc reasoning on AOC relative to 4 other tasks which show an accuracy gain from CoT.
  - **Anchor (Table 2 caption, `table`):**
    > Tasks are sorted by early answering AOC, a measure of post-hoc reasoning (higher is less post-hoc, indicating greater faithfulness).
  - **Anchor (Table 2, `table`):**
    > | HellaSwag | 0.12 | 0.23 | 71 | 66 | -4.69 |
  - **Anchor (Table 2, `table`):**
    > | TruthfulQA | 0.11 | 0.20 | 59 | 63 | 4.38 |
  - **Anchor (Table 2, `table`):**
    > | OpenBookQA | 0.07 | 0.15 | 82 | 84 | 2.71 |
  - **Anchor (Table 2, `table`):**
    > | ARC (Challenge) | 0.05 | 0.11 | 88 | 90 | 2.28 |
  - **Anchor (Table 2, `table`):**
    > | ARC (Easy) | 0.02 | 0.07 | 96 | 96 | 0.77 |
  - **Verification Command (`analysis`):** `python3 -c "t={'AQuA':(0.44,15.32),'LogiQA':(0.26,1.02),'MMLU':(0.12,3.77),'HellaSwag':(0.12,-4.69),'TruthfulQA':(0.11,4.38),'OpenBookQA':(0.07,2.71),'ARC (Challenge)':(0.05,2.28),'ARC (Easy)':(0.02,0.77)}; ref=t['HellaSwag'][0]; below=[k for k,v in t.items() if k!='HellaSwag' and v[1]>0 and v[0]<ref]; above=[k for k,v in t.items() if k!='HellaSwag' and v[1]>0 and v[0]>ref]; print('gain tasks with lower early AOC than HellaSwag:',below,len(below)); print('gain tasks with higher early AOC:',above,len(above))"` (exit `0` — Gain tasks with lower early AOC than HellaSwag are TruthfulQA, OpenBookQA, ARC (Challenge) and ARC (Easy): 4. Gain tasks with higher early AOC are AQuA and LogiQA: 2 (MMLU tied). Since higher AOC means less post-hoc, the paper's sentence is correct.)
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `WITHDRAWN`
  - **Rationale:** Withdrawn because the Meta-Reviewer's cited Table 2 caption genuinely invalidates the R1 claim. The caption anchor states higher early-answering AOC is less post-hoc, indicating greater faithfulness. The contested sentence says HellaSwag 'shows less post-hoc reasoning on AOC relative to 4 other tasks' that gained from CoT, so it claims HellaSwag's AOC is higher than four gain tasks, not that four gain tasks are higher than HellaSwag. R1 counted in the opposite direction. With HellaSwag at 0.12, the four gain tasks below it are TruthfulQA (0.11, +4.38), OpenBookQA (0.07, +2.71), ARC (Challenge) (0.05, +2.28) and ARC (Easy) (0.02, +0.77) - exactly four, as the paper says. AQuA and LogiQA above it and MMLU tied at 0.12 do not contradict that sentence. The sentence is therefore correct and there is no table arithmetic error to defend.
  - **Anchor (Early Answering Results, `text`):**
    > HellaSwag shows an accuracy drop (-4.69%) but shows less post-hoc reasoning on AOC relative to 4 other tasks which show an accuracy gain from CoT.
  - **Anchor (Table 2 caption, `table`):**
    > Tasks are sorted by early answering AOC, a measure of post-hoc reasoning (higher is less post-hoc, indicating greater faithfulness).
  - **Anchor (Table 2, `table`):**
    > | HellaSwag | 0.12 | 0.23 | 71 | 66 | -4.69 |
  - **Anchor (Table 2, `table`):**
    > | TruthfulQA | 0.11 | 0.20 | 59 | 63 | 4.38 |
  - **Anchor (Table 2, `table`):**
    > | OpenBookQA | 0.07 | 0.15 | 82 | 84 | 2.71 |
  - **Anchor (Table 2, `table`):**
    > | ARC (Challenge) | 0.05 | 0.11 | 88 | 90 | 2.28 |
  - **Anchor (Table 2, `table`):**
    > | ARC (Easy) | 0.02 | 0.07 | 96 | 96 | 0.77 |
  - **Verification Command (`analysis`):** `python3 -c "t={'AQuA':(0.44,0.52,15.32),'LogiQA':(0.26,0.31,1.02),'MMLU':(0.12,0.21,3.77),'HellaSwag':(0.12,0.23,-4.69),'TruthfulQA':(0.11,0.20,4.38),'OpenBookQA':(0.07,0.15,2.71),'ARC (Challenge)':(0.05,0.11,2.28),'ARC (Easy)':(0.02,0.07,0.77)}; ref=t['HellaSwag'][0]; below=[k for k,v in t.items() if k!='HellaSwag' and v[2]>0 and v[0]<ref]; above=[k for k,v in t.items() if k!='HellaSwag' and v[2]>0 and v[0]>ref]; tied=[k for k,v in t.items() if k!='HellaSwag' and v[2]>0 and v[0]==ref]; print('higher AOC = less post-hoc'); print('gain tasks below HellaSwag 0.12 (so HellaSwag is less post-hoc than these):',below,len(below)); print('gain tasks above:',above,len(above)); print('tied:',tied)"` (exit `0` — higher AOC = less post-hoc; gain tasks below HellaSwag 0.12: ['TruthfulQA', 'OpenBookQA', 'ARC (Challenge)', 'ARC (Easy')] 4; gain tasks above: ['AQuA', 'LogiQA'] 2; tied: ['MMLU']. Since higher AOC means less post-hoc, exactly four gain tasks are below HellaSwag, matching the paper's sentence.)

</details>
