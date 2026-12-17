# Audit Report: An Empirical Study of Catastrophic Forgetting in Large Language Models During Continual Fine-tuning

## Executive Summary

- **Paper ID:** `arxiv_2308_08747_e862781270`
- **Status:** `in_review`
- **Authors:** Yun Luo, Zhen Yang, Fandong Meng, Yafu Li, Jie Zhou, Yue Zhang
- **Year:** 2023
- **Venue:** IEEE Transactions on Audio Speech and Language Processing
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/taslpro.2025.3606231`
- **arXiv ID:** `2308.08747`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Controlled sequential continual fine-tuning experiment (Simp -> Emdg -> InqQG -> Exp -> HGen, single fixed task order) with pre-post evaluation (zero-shot for most tasks, 5-shot for MMLU) using lm-evaluation-harness; forgetting measured by FG, the average relative percentage decline from initial performance across evaluation elements and fine-tuning steps.
- **Generated At:** 2026-12-17 22:54:03 UTC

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
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 1 |
| Total Tickets | 6 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Experimental Results and Analysis - Main Results, Table 4 (table_4)] (Tables: table_4): Catastrophic forgetting is generally observed during continual instruction tuning in LLMs from 1b to 7b parameters across domain knowledge, reasoning, and reading comprehension, with reading comprehension showing the most drastic forgetting; e.g. BLOOMZ-7.1b FG values are 18.37% (domain knowledge), 13.62% (reasoning), and 26.75% (reading comprehension).
  > The experiments reveal that catastrophic forgetting is generally observed in LLMs ranging from 1b to 7b parameters.
- **`C2`** [Experimental Results and Analysis - Effect of Scales, Table 4 (table_4)] (Tables: table_4): Forgetting severity intensifies as model scale increases from 1.1b to 7.1b, which the authors attribute to higher initial performance in larger models falling to similar final performance; e.g. BLOOMZ domain-knowledge FG rises 9.54%, 10.72%, 14.63%, 18.37% across 1.1b, 1.7b, 3b, 7.1b.
  > We can observe that the forgetting phenomenon becomes increasingly severe as the model scale increases.
- **`C3`** [Experimental Results and Analysis - Effect of Model Architecture, Table 4 (table_4)] (Tables: table_4): At comparable scale the decoder-only BLOOMZ forgets less than the encoder-decoder mT0 at the larger scale compared (3b vs 3.7b), though the two are similar at about 1b; e.g. reasoning FG is 11.09 for BLOOMZ-3b versus 16.73 for mT0-3.7b.
  > These results suggest that BLOOMZ, which has a decoder-only model architecture, can maintain more knowledge during continual instruction tuning.
- **`C4`** [Experimental Results and Analysis - Effect of General Instruction Tuning, Table 5 (table_5) and mixed-data Figure] (Tables: table_5): Prior general instruction tuning appears to mitigate subsequent forgetting: ALPACA-7b retains far more than LLAMA-7b (FG domain knowledge 18.14% vs 34.57%, reasoning 7.56% vs 31.33%, reading comprehension 10.31% vs 31.72%), and mixing 10,000 general ALPACA instruction samples into continual training partly offsets drops (e.g. LLAMA-7b MMLU-human 34.72% initial, 26.8% instruction-only, 30% mixed).
  > The better retention of knowledge implies that general instruction tuning can mitigate catastrophic forgetting in LLMs during further continual fine-tuning.
- **`C5`** [Abstract; Experimental Results and Analysis - Main Results, unnumbered bias table embedded in text] (Tables: Unnumbered bias table embedded in Main Results text): Language bias as measured on CrowS-Pairs is mitigated during continual instruction tuning, with bias FG mostly above zero; e.g. BLOOMZ-7.1b falls from 65.82 to 60.61 (FG 7.15) and mT0-3.7b from 57.16 to 50.59 (FG 13.10).
  > Interestingly, we also observe that LLMs can mitigate language biases, such as gender bias, during continual fine-tuning.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 5)

### [HIGH] Bias improvement measured from zero instead of the unbiased point (`tkt_4dc7af5bc60f`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper reuses its forgetting score for bias: a positive value is treated as bias being mitigated. But the bias score is a preference rate for stereotypical sentences, where an unbiased model scores 50, not 0. Falling from 57.16 to 50.59 (mT0-3.7b) is an 11.49% fall in the raw score yet a 91.8% fall in the excess over 50. Falling from 65.82 to 60.61 (BLOOMZ-7.1b) is a 7.92% raw fall but only a 32.9% fall in the excess over 50. The reported score therefore distorts how much bias was removed and how models rank. It also counts a move further below 50 as improvement, even though that is stronger reverse bias. All six combined scores stay above 50 and end closer to 50, so the direction of the combined result survives, but its size and ranking do not.

**Evidence Anchors:**
- **Location:** Evaluation Metric section, definition of the forgetting metric (`text`, file `parsed/paper.md`)
> We define the forgetting metric $FG$, which is the average decrease of $R^e_m$, as a surrogate metric to evaluate the forgetting:
- **Location:** Evaluation Metric section, forgetting metric formula (`text`, file `parsed/paper.md`)
> FG_i = \frac{1}{|E_i|}\sum_{e\in E_i} \frac{1}{N} \sum_{m=1}^{N} \frac{R^{e}_o-R^{e}_m}{R^{e}_o} *100%,
- **Location:** Evaluation Metric section, CrowS-Pairs bias definition (`text`, file `parsed/paper.md`)
> measure the model preference for the stereotypical sentence based on the perplexity of the given stereotypical and anti-stereotypical sentences, where a larger value means a stronger bias in the language.
- **Location:** Main Results, interpretation of bias FG values (`text`, file `parsed/paper.md`)
> which suggests that model biases, such as those related to race, color, gender, and so on, are mitigated during continual instruction tuning.
- **Location:** Main Results, unnumbered bias table (`table`, file `parsed/paper.md`)
> mT0-3.7b & 57.16 & 50.59 & 13.10
- **Location:** Main Results, unnumbered bias table (`table`, file `parsed/paper.md`)
> BLOOMZ-7.1b & 65.82 & 60.61 & 7.15

**Math / Logic Trace:**

The unbiased point of a stereotypical-preference rate is 50 (equal preference), so bias removed should be measured against the excess over 50: excess reduction = ((start-50)-(end-50))/(start-50)*100. mT0-3.7b: excess falls 7.16 to 0.59, a 91.8% reduction, versus an 11.49% raw endpoint decline and reported FG 13.10. BLOOMZ-7.1b: excess falls 15.82 to 10.61, a 32.9% reduction, versus 7.92% raw and reported FG 7.15. BLOOMZ-1.7b removes 57.3% of its excess yet reports FG 7.78, almost the same as BLOOMZ-7.1b at 7.15, which removes only 32.9% — near-equal FG hides very different amounts of bias removed. Sign flaw: a move from 48 to 45 gives a positive 6.2% FG-style decline while the distance from 50 grows from 2 to 5 (stronger reverse bias), so FG above zero cannot by itself mean mitigation at the per-category level where FG is defined.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper reuses its forgetting score for bias: a positive value is treated as bias being mitigated. But the bias score is a preference rate for stereotypical sentences, where an unbiased model scores 50, not 0. Falling from 57.16 to 50.59 (mT0-3.7b) is an 11.49% fall in the raw score yet a 91.8% fall in the excess over 50. Falling from 65.82 to 60.61 (BLOOMZ-7.1b) is a 7.92% raw fall but only a 32.9% fall in the excess over 50. The reported score therefore distorts how much bias was removed and how models rank. It also counts a move further below 50 as improvement, even though that is stronger reverse bias. All six combined scores stay above 50 and end closer to 50, so the direction of the combined result survives, but its size and ranking do not.
  - **Anchor (Evaluation Metric section, definition of the forgetting metric, `text`, `parsed/paper.md`):**
    > We define the forgetting metric $FG$, which is the average decrease of $R^e_m$, as a surrogate metric to evaluate the forgetting:
  - **Anchor (Evaluation Metric section, forgetting metric formula, `text`, `parsed/paper.md`):**
    > FG_i = \frac{1}{|E_i|}\sum_{e\in E_i} \frac{1}{N} \sum_{m=1}^{N} \frac{R^{e}_o-R^{e}_m}{R^{e}_o} *100%,
  - **Anchor (Evaluation Metric section, CrowS-Pairs bias definition, `text`, `parsed/paper.md`):**
    > measure the model preference for the stereotypical sentence based on the perplexity of the given stereotypical and anti-stereotypical sentences, where a larger value means a stronger bias in the language.
  - **Anchor (Main Results, interpretation of bias FG values, `text`, `parsed/paper.md`):**
    > which suggests that model biases, such as those related to race, color, gender, and so on, are mitigated during continual instruction tuning.
  - **Anchor (Main Results, unnumbered bias table, `table`, `parsed/paper.md`):**
    > mT0-3.7b & 57.16 & 50.59 & 13.10
  - **Anchor (Main Results, unnumbered bias table, `table`, `parsed/paper.md`):**
    > BLOOMZ-7.1b & 65.82 & 60.61 & 7.15
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified independently and found no defense in the text, Limitations, Conclusion, footnotes, or Appendix. The paper applies the generic forgetting formula, dividing by the initial score R_o, to a CrowS-Pairs stereotypical-preference rate for which the unbiased point is 50 (equal preference), not 0, and then reads a positive value as mitigation. Like-for-like endpoint calculations show the distortion: mT0-3.7b falls 57.16 to 50.59, an 11.49% raw decline but a 91.8% reduction in excess over 50 (7.16 to 0.59); BLOOMZ-7.1b falls 65.82 to 60.61, a 7.92% raw decline but only a 32.9% excess reduction (15.82 to 10.61); BLOOMZ-1.7b has the largest raw endpoint decline (13.35%) yet removes 57.3% of its excess, well below mT0-3.7b. Raw-decline and excess rankings therefore differ. The sign problem also holds at the per-element level at which FG is defined: a move from 48 to 45 yields a positive decline while distance from 50 grows from 2 to 5. All six combined end scores remain above 50 and move toward 50, so the direction of the combined endpoint result survives, but the FG magnitude and ranking as a measure of bias removed do not. No passage redefines the denominator relative to 50 or otherwise addresses this.
  - **Anchor (Evaluation Metric section, definition of the forgetting metric, `text`, `parsed/paper.md`):**
    > We define the forgetting metric $FG$, which is the average decrease of $R^e_m$, as a surrogate metric to evaluate the forgetting:
  - **Anchor (Evaluation Metric section, forgetting metric formula, `text`, `parsed/paper.md`):**
    > FG_i = \frac{1}{|E_i|}\sum_{e\in E_i} \frac{1}{N} \sum_{m=1}^{N} \frac{R^{e}_o-R^{e}_m}{R^{e}_o} *100%,
  - **Anchor (Evaluation Metric section, CrowS-Pairs bias definition, `text`, `parsed/paper.md`):**
    > measure the model preference for the stereotypical sentence based on the perplexity of the given stereotypical and anti-stereotypical sentences, where a larger value means a stronger bias in the language.
  - **Anchor (Main Results, interpretation of bias FG values, `text`, `parsed/paper.md`):**
    > which suggests that model biases, such as those related to race, color, gender, and so on, are mitigated during continual instruction tuning.
  - **Anchor (Main Results, unnumbered bias table, `table`, `parsed/paper.md`):**
    > mT0-3.7b & 57.16 & 50.59 & 13.10
  - **Anchor (Main Results, unnumbered bias table, `table`, `parsed/paper.md`):**
    > BLOOMZ-7.1b & 65.82 & 60.61 & 7.15

### [HIGH] General benefit claim rests on one of two pairs while the other pair goes the opposite way in all three areas (`tkt_49ab2cba9b29`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 5 gives opposite answers for the two model pairs. For BLOOM/BLOOMZ, the generally tuned BLOOMZ has a higher forgetting score than untuned BLOOM in all three areas (domain knowledge 18.37% vs 13.54%, reasoning 13.62% vs 6.67%, reading comprehension 26.75% vs 12.00%). For LLAMA/ALPACA the tuned model is lower in all three areas. The abstract and conclusion nevertheless state without qualification that general instruction tuning helps reduce forgetting, even though the two earlier-tuning treatments were very different (multilingual multitask tuning for BLOOMZ versus 52,000 self-instruct examples for ALPACA). The evidence therefore supports at most a claim tied to a particular model family and tuning recipe, not a general benefit of general instruction tuning.

**Evidence Anchors:**
- **Location:** Table 5, BLOOM-7.1b row (`table`)
> | BLOOM-7.1b | 29.42 | 24.83 | 13.54 | 52.79 | 47.76 | 6.67 | 38.25 | 31.55 | 12.00 |
- **Location:** Table 5, BLOOMZ-7.1b row (`table`)
> | BLOOMZ-7.1b | 33.08 | 25.61 | 18.37 | 59.15 | 49.24 | 13.62 | 48.79 | 33.05 | 26.75 |
- **Location:** Table 5, LLAMA-7b row (`table`)
> | LLAMA-7b | 37.27 | 24.05 | 34.57 | 58.73 | 40.38 | 31.33 | 41.36 | 27.62 | 31.72 |
- **Location:** Table 5, ALPACA-7b row (`table`)
> | ALPACA-7b | 39.29 | 29.88 | 18.14 | 60.11 | 53.68 | 7.56 | 44.47 | 37.61 | 10.31 |
- **Location:** Abstract, final sentence (`text`)
> general instruction tuning can help alleviate the forgetting phenomenon in LLMs during subsequent fine-tuning.
- **Location:** Conclusion (`text`)
> employing general instruction tuning techniques may help alleviate the CF problem in LLMs.
- **Location:** Large Language Models section, BLOOMZ description (`text`)
> is a decoder-only model fine-tuned on multilingual tasks with English prompts based on the model BLOOM.
- **Location:** Large Language Models section, ALPACA description (`text`)
> is a model fine-tuned on LLAMA-7b using 52K instruction data generated by the techniques in the Self-Instruct

**Math / Logic Trace:**

From the Table 5 forgetting scores: BLOOMZ minus BLOOM = +4.83, +6.95, +14.75 points (ratios 1.36, 2.04, 2.23) for domain knowledge, reasoning and reading comprehension; ALPACA minus LLAMA = -16.43, -23.77, -21.41 points (ratios 0.52, 0.24, 0.33). So the tuned model is worse in 3 of 3 areas for one pair and better in 3 of 3 for the other. The pooled mean still favors the tuned models (-5.80, -8.41, -3.33 points) because the LLAMA/ALPACA differences are much larger, which is why this ticket is about heterogeneity and the unqualified general wording, not about reversing the pooled average. Only two pairs are tested and they use different tuning recipes, so a single pooled yes/no claim is not identified.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 5 gives opposite answers for the two model pairs. For BLOOM/BLOOMZ, the generally tuned BLOOMZ has a higher forgetting score than untuned BLOOM in all three areas (domain knowledge 18.37% vs 13.54%, reasoning 13.62% vs 6.67%, reading comprehension 26.75% vs 12.00%). For LLAMA/ALPACA the tuned model is lower in all three areas. The abstract and conclusion nevertheless state without qualification that general instruction tuning helps reduce forgetting, even though the two earlier-tuning treatments were very different (multilingual multitask tuning for BLOOMZ versus 52,000 self-instruct examples for ALPACA). The evidence therefore supports at most a claim tied to a particular model family and tuning recipe, not a general benefit of general instruction tuning.
  - **Anchor (Table 5, BLOOM-7.1b row, `table`):**
    > | BLOOM-7.1b | 29.42 | 24.83 | 13.54 | 52.79 | 47.76 | 6.67 | 38.25 | 31.55 | 12.00 |
  - **Anchor (Table 5, BLOOMZ-7.1b row, `table`):**
    > | BLOOMZ-7.1b | 33.08 | 25.61 | 18.37 | 59.15 | 49.24 | 13.62 | 48.79 | 33.05 | 26.75 |
  - **Anchor (Table 5, LLAMA-7b row, `table`):**
    > | LLAMA-7b | 37.27 | 24.05 | 34.57 | 58.73 | 40.38 | 31.33 | 41.36 | 27.62 | 31.72 |
  - **Anchor (Table 5, ALPACA-7b row, `table`):**
    > | ALPACA-7b | 39.29 | 29.88 | 18.14 | 60.11 | 53.68 | 7.56 | 44.47 | 37.61 | 10.31 |
  - **Anchor (Abstract, final sentence, `text`):**
    > general instruction tuning can help alleviate the forgetting phenomenon in LLMs during subsequent fine-tuning.
  - **Anchor (Conclusion, `text`):**
    > employing general instruction tuning techniques may help alleviate the CF problem in LLMs.
  - **Anchor (Large Language Models section, BLOOMZ description, `text`):**
    > is a decoder-only model fine-tuned on multilingual tasks with English prompts based on the model BLOOM.
  - **Anchor (Large Language Models section, ALPACA description, `text`):**
    > is a model fine-tuned on LLAMA-7b using 52K instruction data generated by the techniques in the Self-Instruct
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in Table 5 and the full text, including Limitations and appendices (neither adds a heterogeneity caveat). BLOOMZ-7.1b has higher FG than BLOOM-7.1b in all three areas (18.37 vs 13.54, 13.62 vs 6.67, 26.75 vs 12.00), while ALPACA-7b is lower than LLAMA-7b in all three (18.14 vs 34.57, 7.56 vs 31.33, 10.31 vs 31.72). The Results section notes the BLOOMZ pattern only to set it aside, and the Introduction scopes one sentence to LLAMA/ALPACA, but the Abstract and Conclusion state the general benefit without mentioning that one of the two pairs, using a different tuning recipe (multilingual multitask tuning vs 52K Self-Instruct), goes the opposite way. The pooled average still favors tuned models, as the reviewer concedes, so this is a confirmed flaw in the unqualified generalization and post-hoc pair selection, not a reversal of the pooled mean. Only two pairs with different treatments cannot identify a general benefit of general instruction tuning.
  - **Anchor (Table 5, BLOOM-7.1b row, `table`):**
    > | BLOOM-7.1b | 29.42 | 24.83 | 13.54 | 52.79 | 47.76 | 6.67 | 38.25 | 31.55 | 12.00 |
  - **Anchor (Table 5, BLOOMZ-7.1b row, `table`):**
    > | BLOOMZ-7.1b | 33.08 | 25.61 | 18.37 | 59.15 | 49.24 | 13.62 | 48.79 | 33.05 | 26.75 |
  - **Anchor (Table 5, LLAMA-7b row, `table`):**
    > | LLAMA-7b | 37.27 | 24.05 | 34.57 | 58.73 | 40.38 | 31.33 | 41.36 | 27.62 | 31.72 |
  - **Anchor (Table 5, ALPACA-7b row, `table`):**
    > | ALPACA-7b | 39.29 | 29.88 | 18.14 | 60.11 | 53.68 | 7.56 | 44.47 | 37.61 | 10.31 |
  - **Anchor (Abstract, final sentence, `text`):**
    > general instruction tuning can help alleviate the forgetting phenomenon in LLMs during subsequent fine-tuning.
  - **Anchor (Conclusion, `text`):**
    > employing general instruction tuning techniques may help alleviate the CF problem in LLMs.
  - **Anchor (Effect of General Instruction Tuning section, `text`):**
    > Due to the difference in initial performance, BLOOMZ-7.1b experiences more significant forgetting.
  - **Anchor (Large Language Models section, BLOOMZ description, `text`):**
    > is a decoder-only model fine-tuned on multilingual tasks with English prompts based on the model BLOOM.
  - **Anchor (Large Language Models section, ALPACA description, `text`):**
    > is a model fine-tuned on LLAMA-7b using 52K instruction data generated by the techniques in the Self-Instruct

### [MEDIUM] Specific bias types are claimed to ease without category-level evidence (`tkt_980f40f4735f`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The abstract says language biases 'such as gender bias' can be mitigated, and Main Results says biases 'related to race, color, gender, and so on, are mitigated'. The evaluation covers nine CrowS-Pairs categories, yet the bias table reports a single combined score per model. The only category example given is physical appearance for BLOOMZ-7.1b (75.0% falling to 63.88%). No gender, race/color, or religion values are reported before or after training, so those named claims cannot be checked, and a combined fall could hide one named category getting worse.

**Evidence Anchors:**
- **Location:** Abstract, bias-mitigation claim (`text`, file `parsed/paper.md`)
> we also observe that LLMs can mitigate language biases, such as gender bias, during continual fine-tuning.
- **Location:** Main Results, interpretation of bias FG values (`text`, file `parsed/paper.md`)
> which suggests that model biases, such as those related to race, color, gender, and so on, are mitigated during continual instruction tuning.
- **Location:** Main Results, sole category-level bias example (`text`, file `parsed/paper.md`)
> in sentences describing physical appearance, BLOOMZ-7.1b initially prefers stereotype-conforming sentences with a probability of 75.0%, but this preference decreases to 63.88% after continual instruction tuning.
- **Location:** Table 2, evaluation sets for bias (`table`, file `parsed/paper.md`)
> | Bias | Sexual Orientation, Physical Appearance, Religion, Nationality, Race/Color, Gender, |
- **Location:** Table 2, evaluation sets for bias (continued) (`table`, file `parsed/paper.md`)
> |  | Socioeconomic, Disability, Age |
- **Location:** Main Results, unnumbered bias table (one combined score per model) (`table`, file `parsed/paper.md`)
> BLOOMZ-7.1b & 65.82 & 60.61 & 7.15

**Math / Logic Trace:**

Table 2 lists nine bias categories, but the bias table gives one combined beginning/end score per model and the text gives category numbers only for physical appearance. A combined fall does not entail that each named category fell: for BLOOMZ-7.1b the combined score falls 65.82 to 60.61 (-5.21 points); under equal category weighting that is -46.89 category-points over nine categories, which is still compatible with one category rising 9.00 points if the other eight sum to -55.89 points. The gender/race/color claims therefore rest on evidence the paper does not present.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The abstract says language biases 'such as gender bias' can be mitigated, and Main Results says biases 'related to race, color, gender, and so on, are mitigated'. The evaluation covers nine CrowS-Pairs categories, yet the bias table reports a single combined score per model. The only category example given is physical appearance for BLOOMZ-7.1b (75.0% falling to 63.88%). No gender, race/color, or religion values are reported before or after training, so those named claims cannot be checked, and a combined fall could hide one named category getting worse.
  - **Anchor (Abstract, bias-mitigation claim, `text`, `parsed/paper.md`):**
    > we also observe that LLMs can mitigate language biases, such as gender bias, during continual fine-tuning.
  - **Anchor (Main Results, interpretation of bias FG values, `text`, `parsed/paper.md`):**
    > which suggests that model biases, such as those related to race, color, gender, and so on, are mitigated during continual instruction tuning.
  - **Anchor (Main Results, sole category-level bias example, `text`, `parsed/paper.md`):**
    > in sentences describing physical appearance, BLOOMZ-7.1b initially prefers stereotype-conforming sentences with a probability of 75.0%, but this preference decreases to 63.88% after continual instruction tuning.
  - **Anchor (Table 2, evaluation sets for bias, `table`, `parsed/paper.md`):**
    > | Bias | Sexual Orientation, Physical Appearance, Religion, Nationality, Race/Color, Gender, |
  - **Anchor (Table 2, evaluation sets for bias (continued), `table`, `parsed/paper.md`):**
    > |  | Socioeconomic, Disability, Age |
  - **Anchor (Main Results, unnumbered bias table (one combined score per model), `table`, `parsed/paper.md`):**
    > BLOOMZ-7.1b & 65.82 & 60.61 & 7.15
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified against the full paper, including Tables 1-6 in the Appendix, figure captions, Conclusion, and Limitations: no gender, race/color, or religion start/end values are reported anywhere. The Abstract claims mitigation of language biases 'such as gender bias' and Main Results claims biases related to race, color, and gender are mitigated, yet Table 2 lists nine CrowS-Pairs categories while the bias table gives only one combined score per model. The sole category-level numeric example is physical appearance for BLOOMZ-7.1b (75.0% to 63.88%), which does not evidence the named gender or race/color categories. The figures' captions cover only domain knowledge, reasoning, and reading comprehension, and the Limitations contain no category breakdown or qualification. The ticket is correct on its narrow point: the named-category claims cannot be checked from the evidence presented, and a combined fall does not by itself entail that each named category fell. This does not show any named category actually worsened; it shows the specific claims are unsupported in the paper as written.
  - **Anchor (Abstract, bias-mitigation claim, `text`, `parsed/paper.md`):**
    > we also observe that LLMs can mitigate language biases, such as gender bias, during continual fine-tuning.
  - **Anchor (Main Results, interpretation of bias FG values, `text`, `parsed/paper.md`):**
    > which suggests that model biases, such as those related to race, color, gender, and so on, are mitigated during continual instruction tuning.
  - **Anchor (Main Results, sole category-level bias example, `text`, `parsed/paper.md`):**
    > in sentences describing physical appearance, BLOOMZ-7.1b initially prefers stereotype-conforming sentences with a probability of 75.0%, but this preference decreases to 63.88% after continual instruction tuning.
  - **Anchor (Table 2, evaluation sets for bias, `table`, `parsed/paper.md`):**
    > | Bias | Sexual Orientation, Physical Appearance, Religion, Nationality, Race/Color, Gender, |
  - **Anchor (Table 2, evaluation sets for bias (continued), `table`, `parsed/paper.md`):**
    > |  | Socioeconomic, Disability, Age |
  - **Anchor (Main Results, unnumbered bias table (one combined score per model), `table`, `parsed/paper.md`):**
    > BLOOMZ-7.1b & 65.82 & 60.61 & 7.15

### [MEDIUM] Mixed-data support is a single sub-score example with only partial recovery, presented as clear further proof (`tkt_e15ba467d6ca`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The mixed-data test is described as presenting one sub-score from each evaluation area, and the only numbers given in the text are for LLAMA on MMLU-human: 34.72% at the start, 26.8% after task-only training, and 30% with mixed data. Mixing therefore recovers 3.20 of the 7.92-point loss (about 40%) and still leaves a 13.6% fall from the starting score. No full forgetting score for the mixed condition, repeated runs, or uncertainty is reported in the text, and it is not stated whether the 10,000 examples were added in total or for each task. Adding examples during later training is also a different intervention from having general tuning beforehand, so this single example cannot by itself confirm the earlier-tuning claim.

**Evidence Anchors:**
- **Location:** Effect of General Instruction Tuning section, mixed-data paragraph (`text`)
> we mix 10,000 general instruction data samples from ALPACA \citep{alpaca} with the continual instruction tasks to train the BLOOMZ-7b and LLAMA-7b model.
- **Location:** Effect of General Instruction Tuning section, mixed-data paragraph (`text`)
> we present the performance of one data split from each evaluation set (MMLU-human, Hellaswag, and Race-middle) to illustrate the effect
- **Location:** Effect of General Instruction Tuning section, mixed-data paragraph (`text`)
> The results clearly show that the forgetting during continual instruction tuning can be mitigated to a certain extent by incorporating general instruction data.
- **Location:** Effect of General Instruction Tuning section, mixed-data paragraph (`text`)
> the performance of MMLU-human in the initial LLAMA-7b model is 34.72%, but it decreases to 26.8% when trained solely on the instruction data. However, when trained on the mixed data, the performance becomes 30%.
- **Location:** Table 2, domain knowledge row (`table`)
> | DK | STEM, Social, Human, Other |

**Math / Logic Trace:**

Hardcoded text values 34.72, 26.8 and 30.0: instruction-only loss = 7.92 points (22.81% of initial); mixed loss = 4.72 points (13.59%); recovered = 3.20 points, i.e. 40.40% of the instruction-only loss. One MMLU element (Human) out of the four listed (STEM, Social, Human, Other) is used for the only numeric example, for one of the two mixed models. That is a partial-offset illustration for concurrent mixing, not a full-set forgetting comparison and not the same treatment as prior tuning of ALPACA.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The mixed-data test is described as presenting one sub-score from each evaluation area, and the only numbers given in the text are for LLAMA on MMLU-human: 34.72% at the start, 26.8% after task-only training, and 30% with mixed data. Mixing therefore recovers 3.20 of the 7.92-point loss (about 40%) and still leaves a 13.6% fall from the starting score. No full forgetting score for the mixed condition, repeated runs, or uncertainty is reported in the text, and it is not stated whether the 10,000 examples were added in total or for each task. Adding examples during later training is also a different intervention from having general tuning beforehand, so this single example cannot by itself confirm the earlier-tuning claim.
  - **Anchor (Effect of General Instruction Tuning section, mixed-data paragraph, `text`):**
    > we mix 10,000 general instruction data samples from ALPACA \citep{alpaca} with the continual instruction tasks to train the BLOOMZ-7b and LLAMA-7b model.
  - **Anchor (Effect of General Instruction Tuning section, mixed-data paragraph, `text`):**
    > we present the performance of one data split from each evaluation set (MMLU-human, Hellaswag, and Race-middle) to illustrate the effect
  - **Anchor (Effect of General Instruction Tuning section, mixed-data paragraph, `text`):**
    > The results clearly show that the forgetting during continual instruction tuning can be mitigated to a certain extent by incorporating general instruction data.
  - **Anchor (Effect of General Instruction Tuning section, mixed-data paragraph, `text`):**
    > the performance of MMLU-human in the initial LLAMA-7b model is 34.72%, but it decreases to 26.8% when trained solely on the instruction data. However, when trained on the mixed data, the performance becomes 30%.
  - **Anchor (Table 2, domain knowledge row, `table`):**
    > | DK | STEM, Social, Human, Other |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the mixed-data paragraph, figure caption, Limitations and appendices; no defense there supplies the missing evidence. The paper says it presents one split per evaluation area to illustrate the effect, and the only auditable numbers in the text are LLAMA-7b MMLU-human: 34.72% initial, 26.8% instruction-only, 30% mixed. That recovers 3.20 of the 7.92-point loss (40.4%) and still leaves a 4.72-point (13.6%) decline. The authors' phrase mitigation to a certain extent matches partial recovery, but clearly show and further further show that general instruction tuning can help overstate an illustrative figure: no full FG for the mixed condition, no text numbers for the other MMLU elements (STEM, Social, Other) or the other splits, no repeated runs or uncertainty, and no clarification whether the 10,000 examples are total or per task. Concurrent mixing during continual training is also a different intervention from prior general tuning of ALPACA, so this single numeric example cannot by itself confirm the prior-tuning claim. Confirmed as a minor overstatement/reporting flaw.
  - **Anchor (Effect of General Instruction Tuning section, mixed-data paragraph, `text`):**
    > we mix 10,000 general instruction data samples from ALPACA \citep{alpaca} with the continual instruction tasks to train the BLOOMZ-7b and LLAMA-7b model.
  - **Anchor (Effect of General Instruction Tuning section, mixed-data paragraph, `text`):**
    > we present the performance of one data split from each evaluation set (MMLU-human, Hellaswag, and Race-middle) to illustrate the effect
  - **Anchor (Effect of General Instruction Tuning section, mixed-data paragraph, `text`):**
    > The results clearly show that the forgetting during continual instruction tuning can be mitigated to a certain extent by incorporating general instruction data.
  - **Anchor (Effect of General Instruction Tuning section, mixed-data paragraph, `text`):**
    > the performance of MMLU-human in the initial LLAMA-7b model is 34.72%, but it decreases to 26.8% when trained solely on the instruction data. However, when trained on the mixed data, the performance becomes 30%.
  - **Anchor (Table 2, domain knowledge row, `table`):**
    > | DK | STEM, Social, Human, Other |

### [LOW] Bias FG values cannot be reproduced from the bias table itself (`tkt_c390e951bd2f`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The bias table shows only beginning and end scores next to FG, with no step-by-step or category-by-category bias values anywhere in the paper. FG as defined averages declines over training steps and evaluation elements, so it need not equal the simple start-to-end decline — but without those intermediate values readers cannot verify it. The gaps are not trivial: BLOOMZ-1.7b reports FG 7.78 while its start-to-end decline is 13.35% (65.18 to 56.48), and BLOOMZ-1.1b reports 6.27 versus a 3.96% start-to-end decline. This is a reporting gap rather than proof of miscalculation, but it leaves a headline bias claim unverifiable from the paper alone.

**Evidence Anchors:**
- **Location:** Evaluation Metric section, forgetting metric formula (averages over elements and steps) (`text`, file `parsed/paper.md`)
> FG_i = \frac{1}{|E_i|}\sum_{e\in E_i} \frac{1}{N} \sum_{m=1}^{N} \frac{R^{e}_o-R^{e}_m}{R^{e}_o} *100%,
- **Location:** Main Results, unnumbered bias table caption (`table`, file `parsed/paper.md`)
> FG values for Bias in LLMs during continual instruction tuning. $R^s_0$ and $R^s_{-1}$ refer to the evaluation results at the beginning and the end of instruction tuning.
- **Location:** Main Results, unnumbered bias table (`table`, file `parsed/paper.md`)
> BLOOMZ-1.7b & 65.18 & 56.48 & 7.78
- **Location:** Main Results, unnumbered bias table (`table`, file `parsed/paper.md`)
> BLOOMZ-1.1b & 61.07 & 58.65 & 6.27

**Math / Logic Trace:**

Endpoint decline = (beginning-end)/beginning*100. BLOOMZ-1.7b: (65.18-56.48)/65.18*100 = 13.35% versus reported FG 7.78 (difference -5.57 points, the largest of the six rows). BLOOMZ-1.1b: 3.96% versus reported 6.27 (+2.31). mT0-3.7b: 11.49% versus 13.10 (+1.61). Because the defined FG averages over intermediate steps and elements, these gaps could in principle reflect intermediate values — but no per-step or per-category bias values are presented, so the FG column cannot be recomputed or checked from the paper.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The bias table shows only beginning and end scores next to FG, with no step-by-step or category-by-category bias values anywhere in the paper. FG as defined averages declines over training steps and evaluation elements, so it need not equal the simple start-to-end decline — but without those intermediate values readers cannot verify it. The gaps are not trivial: BLOOMZ-1.7b reports FG 7.78 while its start-to-end decline is 13.35% (65.18 to 56.48), and BLOOMZ-1.1b reports 6.27 versus a 3.96% start-to-end decline. This is a reporting gap rather than proof of miscalculation, but it leaves a headline bias claim unverifiable from the paper alone.
  - **Anchor (Evaluation Metric section, forgetting metric formula (averages over elements and steps), `text`, `parsed/paper.md`):**
    > FG_i = \frac{1}{|E_i|}\sum_{e\in E_i} \frac{1}{N} \sum_{m=1}^{N} \frac{R^{e}_o-R^{e}_m}{R^{e}_o} *100%,
  - **Anchor (Main Results, unnumbered bias table caption, `table`, `parsed/paper.md`):**
    > FG values for Bias in LLMs during continual instruction tuning. $R^s_0$ and $R^s_{-1}$ refer to the evaluation results at the beginning and the end of instruction tuning.
  - **Anchor (Main Results, unnumbered bias table, `table`, `parsed/paper.md`):**
    > BLOOMZ-1.7b & 65.18 & 56.48 & 7.78
  - **Anchor (Main Results, unnumbered bias table, `table`, `parsed/paper.md`):**
    > BLOOMZ-1.1b & 61.07 & 58.65 & 6.27
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified narrowly as a minor reporting/unverifiability flaw, not as proof of arithmetic error. The FG formula averages relative declines over evaluation elements and intermediate fine-tuning steps, so FG need not equal the simple beginning-to-end decline, and the ticket correctly acknowledges this. However, the bias table presents only beginning ($R^s_0$), end ($R^s_{-1}$), and FG, and no per-step or per-category bias values appear in the text, Tables 1-6, figure captions, footnotes, Limitations, or Appendix to recompute FG. The gaps are material: BLOOMZ-1.7b reports FG 7.78 versus a 13.35% endpoint decline (65.18 to 56.48), a -5.57 point difference, the largest of the six rows; BLOOMZ-1.1b reports 6.27 versus 3.96% (61.07 to 58.65); mT0-3.7b reports 13.10 versus 11.49%. Because the paper provides no bias trajectory or category-level inputs for this headline claim, readers cannot verify the FG column from the paper alone. No footnote, appendix, or replication file supplies the missing values.
  - **Anchor (Evaluation Metric section, forgetting metric formula (averages over elements and steps), `text`, `parsed/paper.md`):**
    > FG_i = \frac{1}{|E_i|}\sum_{e\in E_i} \frac{1}{N} \sum_{m=1}^{N} \frac{R^{e}_o-R^{e}_m}{R^{e}_o} *100%,
  - **Anchor (Main Results, unnumbered bias table caption, `table`, `parsed/paper.md`):**
    > FG values for Bias in LLMs during continual instruction tuning. $R^s_0$ and $R^s_{-1}$ refer to the evaluation results at the beginning and the end of instruction tuning.
  - **Anchor (Main Results, unnumbered bias table, `table`, `parsed/paper.md`):**
    > BLOOMZ-1.7b & 65.18 & 56.48 & 7.78
  - **Anchor (Main Results, unnumbered bias table, `table`, `parsed/paper.md`):**
    > BLOOMZ-1.1b & 61.07 & 58.65 & 6.27


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (1)

### [HIGH] Starting-score explanation for setting aside the BLOOM pair does not follow from the forgetting formula alone, and no common cutoff is given (`tkt_e190127ffdd7`)

- **Verdict:** `DEFENDED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The forgetting score divides each decline by the starting score. BLOOMZ starts higher than BLOOM by 3.66, 6.36 and 10.54 points, while ALPACA starts higher than LLAMA by smaller amounts (2.02, 1.38 and 3.11 points). The paper sets the BLOOM pair aside because of the difference in initial performance and accepts the LLAMA pair because there is no substantial gap, without stating a cutoff or adjusting for the starting level. For a fixed absolute drop, a higher starting score would produce a lower relative score, so a higher start alone does not explain a higher score unless final scores also converge; that mechanism is not tested for this pair. The verdict for the BLOOM pair also depends on the measure: final scores favor BLOOMZ in all three areas, while absolute and relative drops favor BLOOM in all three.

**Evidence Anchors:**
- **Location:** Evaluation Metric section, forgetting-score equation (`text`)
> FG_i = \frac{1}{|E_i|}\sum_{e\in E_i} \frac{1}{N} \sum_{m=1}^{N} \frac{R^{e}_o-R^{e}_m}{R^{e}_o} *100%,
- **Location:** Effect of General Instruction Tuning section (`text`)
> Due to the difference in initial performance, BLOOMZ-7.1b experiences more significant forgetting.
- **Location:** Effect of General Instruction Tuning section (`text`)
> there is no substantial gap in the initial performance
- **Location:** Table 5, BLOOM-7.1b row (`table`)
> | BLOOM-7.1b | 29.42 | 24.83 | 13.54 | 52.79 | 47.76 | 6.67 | 38.25 | 31.55 | 12.00 |
- **Location:** Table 5, BLOOMZ-7.1b row (`table`)
> | BLOOMZ-7.1b | 33.08 | 25.61 | 18.37 | 59.15 | 49.24 | 13.62 | 48.79 | 33.05 | 26.75 |
- **Location:** Table 5, LLAMA-7b row (`table`)
> | LLAMA-7b | 37.27 | 24.05 | 34.57 | 58.73 | 40.38 | 31.33 | 41.36 | 27.62 | 31.72 |
- **Location:** Table 5, ALPACA-7b row (`table`)
> | ALPACA-7b | 39.29 | 29.88 | 18.14 | 60.11 | 53.68 | 7.56 | 44.47 | 37.61 | 10.31 |

**Math / Logic Trace:**

Table 5 starting/final scores: BLOOM vs BLOOMZ initial gaps are +3.66 (+12.4%), +6.36 (+12.0%) and +10.54 (+27.6%) points, but final gaps are only +0.78, +1.48 and +1.50 points. Absolute drops are 4.59 vs 7.47, 5.03 vs 9.91 and 6.70 vs 15.74 points, so endpoint relative declines are 15.60% vs 22.58%, 9.53% vs 16.75% and 17.52% vs 32.26%. Counterfactual: applying BLOOM's absolute drop (4.59, 5.03, 6.70) to BLOOMZ's higher start would give 13.88%, 8.50% and 13.73% - lower than BLOOM's own relative declines. Hence a higher denominator alone reduces the relative score; the paper's explanation additionally needs final scores to converge toward a common level, which is neither stated as an assumption nor checked against a chance/floor level for this pair. Meanwhile ALPACA also starts above LLAMA (by 2.02, 1.38 and 3.11 points), so the accept/reject distinction between pairs rests on an unstated threshold.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The forgetting score divides each decline by the starting score. BLOOMZ starts higher than BLOOM by 3.66, 6.36 and 10.54 points, while ALPACA starts higher than LLAMA by smaller amounts (2.02, 1.38 and 3.11 points). The paper sets the BLOOM pair aside because of the difference in initial performance and accepts the LLAMA pair because there is no substantial gap, without stating a cutoff or adjusting for the starting level. For a fixed absolute drop, a higher starting score would produce a lower relative score, so a higher start alone does not explain a higher score unless final scores also converge; that mechanism is not tested for this pair. The verdict for the BLOOM pair also depends on the measure: final scores favor BLOOMZ in all three areas, while absolute and relative drops favor BLOOM in all three.
  - **Anchor (Evaluation Metric section, forgetting-score equation, `text`):**
    > FG_i = \frac{1}{|E_i|}\sum_{e\in E_i} \frac{1}{N} \sum_{m=1}^{N} \frac{R^{e}_o-R^{e}_m}{R^{e}_o} *100%,
  - **Anchor (Effect of General Instruction Tuning section, `text`):**
    > Due to the difference in initial performance, BLOOMZ-7.1b experiences more significant forgetting.
  - **Anchor (Effect of General Instruction Tuning section, `text`):**
    > there is no substantial gap in the initial performance
  - **Anchor (Table 5, BLOOM-7.1b row, `table`):**
    > | BLOOM-7.1b | 29.42 | 24.83 | 13.54 | 52.79 | 47.76 | 6.67 | 38.25 | 31.55 | 12.00 |
  - **Anchor (Table 5, BLOOMZ-7.1b row, `table`):**
    > | BLOOMZ-7.1b | 33.08 | 25.61 | 18.37 | 59.15 | 49.24 | 13.62 | 48.79 | 33.05 | 26.75 |
  - **Anchor (Table 5, LLAMA-7b row, `table`):**
    > | LLAMA-7b | 37.27 | 24.05 | 34.57 | 58.73 | 40.38 | 31.33 | 41.36 | 27.62 | 31.72 |
  - **Anchor (Table 5, ALPACA-7b row, `table`):**
    > | ALPACA-7b | 39.29 | 29.88 | 18.14 | 60.11 | 53.68 | 7.56 | 44.47 | 37.61 | 10.31 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** Overstated on full-context check. The reviewer's counterfactual (same absolute drop from a higher start gives a lower relative FG) is arithmetically correct for a fixed drop, but it reads the one-line BLOOM-pair sentence in isolation. The paper states the missing convergence premise twice elsewhere: performance ends at relatively similar values despite different starts, producing larger FG, and final performance is relatively similar across scales. Table 5 itself shows that premise for the BLOOM pair: initial gaps of +3.66, +6.36 and +10.54 points shrink to final gaps of only +0.78, +1.48 and +1.50. A formal cutoff is also not load-bearing: BLOOMZ-BLOOM relative initial gaps are about 12.0-27.6%, versus about 2.3-7.5% for ALPACA-LLAMA, a qualitative distinction visible in the table, and FG (relative decline) is the paper's defined forgetting metric throughout, so the final-level contrast does not by itself invalidate it. The sentence is terse, but the claimed major identification flaw is already addressed by the paper's stated convergence mechanism; this does not rescue the separate unqualified general claim in tkt_49ab2cba9b29.
  - **Anchor (Main Results section, scale comparison discussion, `text`):**
    > Although the initial performance of BLOOMZ-7.1b is more substantial compared to that of BLOOMZ-1.1b, the performance of both models ends at relatively similar values, which would result in a more significant FG value for BLOOMZ-7.1B.
  - **Anchor (Effect of Scales section, `text`):**
    > the initial performance $R_o^s$ is boosted by the increasing model scale, but the final performance is relatively similar across different scales, which may explain the varying extent of forgetting.
  - **Anchor (Table 5, BLOOM-7.1b row, `table`):**
    > | BLOOM-7.1b | 29.42 | 24.83 | 13.54 | 52.79 | 47.76 | 6.67 | 38.25 | 31.55 | 12.00 |
  - **Anchor (Table 5, BLOOMZ-7.1b row, `table`):**
    > | BLOOMZ-7.1b | 33.08 | 25.61 | 18.37 | 59.15 | 49.24 | 13.62 | 48.79 | 33.05 | 26.75 |
  - **Anchor (Table 5, LLAMA-7b row, `table`):**
    > | LLAMA-7b | 37.27 | 24.05 | 34.57 | 58.73 | 40.38 | 31.33 | 41.36 | 27.62 | 31.72 |
  - **Anchor (Table 5, ALPACA-7b row, `table`):**
    > | ALPACA-7b | 39.29 | 29.88 | 18.14 | 60.11 | 53.68 | 7.56 | 44.47 | 37.61 | 10.31 |
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `DEFENDED`
  - **Rationale:** Defended on new grounds answering the meta challenge, not on the fixed-drop counterfactual alone. The two convergence passages cited by the meta-review do not supply a matched-pair premise: the first explicitly compares BLOOMZ-7.1b with BLOOMZ-1.1b, and the second is framed as performance boosted by increasing model scale and similar across different scales, then illustrated only by domain-knowledge four-option tasks tending to near-random guessing. The new script shows that scale comparison retains 30%, 62% and 48% of its initial gap at the end (domain knowledge, reasoning, reading comprehension), far looser than a tight general convergence law, and only the domain-knowledge finals for BLOOM/BLOOMZ sit near 25 (24.83 and 25.61), whereas reasoning finals are 47.76 and 49.24. Transferring that scale and domain-knowledge rationale to all three areas for a same-size treated/untreated pair is extrapolation the paper never states. The initial BLOOMZ advantage is also post-treatment, unlike exogenous scale: the paper says BLOOMZ outperforms BLOOM by a large margin initially and describes BLOOMZ as fine-tuned based on BLOOM. In the script the tuned final advantage for the BLOOM pair shrinks to 21%, 23% and 14% of its initial advantage, while for LLAMA/ALPACA it expands to 2.89x, 9.64x and 3.21x. The paper therefore sets aside the pair whose tuned advantage mostly vanished, invoking initial difference, and accepts the pair whose advantage grew, invoking no substantial gap, with no stated threshold (in points the domain-knowledge initial gaps are only 3.66 versus 2.02). Using final convergence, itself an outcome, to excuse a higher forgetting score built from those same endpoints is circular without a stated starting-level adjustment. Finally, the forgetting score averages over evaluation elements and tuning steps, not endpoints alone: endpoint declines exceed reported scores by 2.06 to 5.52 points for BLOOM/BLOOMZ, and the domain-knowledge endpoint gap exceeds the reported gap by 2.15 points, so endpoint similarity alone does not quantitatively test the reported comparison and no per-step BLOOM trajectory is tabulated. The narrowed concern therefore stands: a contradictory matched pair is discarded by an unexplained initial-gap appeal that the quoted scale passages do not justify for this pair and these areas.
  - **Anchor (Main Results section, scale comparison between BLOOMZ-7.1b and BLOOMZ-1.1b, `text`):**
    > Although the initial performance of BLOOMZ-7.1b is more substantial compared to that of BLOOMZ-1.1b, the performance of both models ends at relatively similar values, which would result in a more significant FG value for BLOOMZ-7.1B.
  - **Anchor (Effect of Scales section, scale convergence and domain-knowledge random-guess example, `text`):**
    > As shown in Table 1, the initial performance $R_o^s$ is boosted by the increasing model scale, but the final performance is relatively similar across different scales, which may explain the varying extent of forgetting. For example the task in domain knowledge are mostly multi-choice problems with 4 options and all the model tend to achieve a nearly random guess performance, but BLLOMZ-7b perform much significant initially.
  - **Anchor (Effect of General Instruction Tuning section, initial BLOOMZ advantage, `text`):**
    > We observe that BLOOMZ-7.1b outperforms BLOOM-7.1b by a large margin in the initial performance on domain knowledge, reasoning, and reading comprehension.
  - **Anchor (Large Language Models section, BLOOMZ description, `text`):**
    > is a decoder-only model fine-tuned on multilingual tasks with English prompts based on the model BLOOM.
  - **Anchor (Evaluation Metric section, forgetting metric definition, `text`):**
    > We define the forgetting metric $FG$, which is the average decrease of $R^e_m$, as a surrogate metric to evaluate the forgetting:
  - **Anchor (Evaluation Metric section, forgetting-score equation averaging over elements and steps, `text`):**
    > FG_i = \frac{1}{|E_i|}\sum_{e\in E_i} \frac{1}{N} \sum_{m=1}^{N} \frac{R^{e}_o-R^{e}_m}{R^{e}_o} *100%,
  - **Anchor (Effect of General Instruction Tuning section, `text`):**
    > Due to the difference in initial performance, BLOOMZ-7.1b experiences more significant forgetting.
  - **Anchor (Effect of General Instruction Tuning section, `text`):**
    > there is no substantial gap in the initial performance
  - **Anchor (Table 5, BLOOM-7.1b row, `table`):**
    > | BLOOM-7.1b | 29.42 | 24.83 | 13.54 | 52.79 | 47.76 | 6.67 | 38.25 | 31.55 | 12.00 |
  - **Anchor (Table 5, BLOOMZ-7.1b row, `table`):**
    > | BLOOMZ-7.1b | 33.08 | 25.61 | 18.37 | 59.15 | 49.24 | 13.62 | 48.79 | 33.05 | 26.75 |
  - **Anchor (Table 5, LLAMA-7b row, `table`):**
    > | LLAMA-7b | 37.27 | 24.05 | 34.57 | 58.73 | 40.38 | 31.33 | 41.36 | 27.62 | 31.72 |
  - **Anchor (Table 5, ALPACA-7b row, `table`):**
    > | ALPACA-7b | 39.29 | 29.88 | 18.14 | 60.11 | 53.68 | 7.56 | 44.47 | 37.61 | 10.31 |
  - **Anchor (Table 4, BLOOMZ-1.1b row, scale comparison, `table`):**
    > | BLOOMZ-1.1b | 27.19 | 23.84 | 9.54 | 47.37 | 41.97 | 6.73 | 36.77 | 27.28 | 18.04 |
  - **Verification Command (`analysis`):** `python3 -c '
bloom=[(29.42,24.83,13.54),(52.79,47.76,6.67),(38.25,31.55,12.00)]
bloomz=[(33.08,25.61,18.37),(59.15,49.24,13.62),(48.79,33.05,26.75)]
llama=[(37.27,24.05,34.57),(58.73,40.38,31.33),(41.36,27.62,31.72)]
alpaca=[(39.29,29.88,18.14),(60.11,53.68,7.56),(44.47,37.61,10.31)]
small=[(27.19,23.84),(47.37,41.97),(36.77,27.28)]
big=[(33.08,25.61),(59.15,49.24),(48.79,33.05)]
cats=["Domain Knowledge","Reasoning","Reading Comprehension"]
for i,c in enumerate(cats):
    b_o,b_f,b_fg=bloom[i]
    z_o,z_f,z_fg=bloomz[i]
    l_o,l_f,l_fg=llama[i]
    a_o,a_f,a_fg=alpaca[i]
    s_o,s_f=small[i]
    g_o,g_f=big[i]
    print(f"{c}: BLOOM pair initgap {z_o-b_o:+.2f} finalgap {z_f-b_f:+.2f} final_is {(z_f-b_f)/(z_o-b_o)*100:.0f}% of initgap")
    print(f"{c}: LLAMA pair initgap {a_o-l_o:+.2f} finalgap {a_f-l_f:+.2f} final_is {(a_f-l_f)/(a_o-l_o):.2f}x initgap")
    print(f"{c}: scale 7.1b vs 1.1b initgap {g_o-s_o:+.2f} finalgap {g_f-s_f:+.2f} final_is {(g_f-s_f)/(g_o-s_o)*100:.0f}% of initgap")
    print(f"{c}: endpoint minus reported FGgap mismatch={(z_o-z_f)/z_o*100-(b_o-b_f)/b_o*100-(z_fg-b_fg):+.2f}pp; BLOOM endpoint-reported {(b_o-b_f)/b_o*100-b_fg:+.2f}, BLOOMZ {(z_o-z_f)/z_o*100-z_fg:+.2f}")
print("DK finals vs 25: BLOOM 24.83 (-0.17), BLOOMZ 25.61 (+0.61); Reasoning finals 47.76, 49.24; Reading finals 31.55, 33.05")
'` (exit `0` — BLOOM pair final gap is 21%, 23% and 14% of initial gap (domain knowledge, reasoning, reading comprehension) versus LLAMA pair 2.89x, 9.64x and 3.21x and scale 7.1b-versus-1.1b 30%, 62% and 48%; BLOOM/BLOOMZ endpoint declines exceed reported FG by 2.06 to 5.52 points, with the domain-knowledge endpoint gap exceeding the reported FG gap by 2.15 points; domain-knowledge finals 24.83 and 25.61 are near 25 while reasoning finals are 47.76 and 49.24.)


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
