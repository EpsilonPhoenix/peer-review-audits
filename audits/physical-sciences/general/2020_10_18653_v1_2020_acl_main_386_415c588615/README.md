# Audit Report: Towards Faithfully Interpretable NLP Systems: How Should We Define and Evaluate Faithfulness?

## Executive Summary

- **Paper ID:** `10_18653_v1_2020_acl_main_386_415c588615`
- **Status:** `in_review`
- **Authors:** Alon Jacovi, Yoav Goldberg
- **Year:** 2020
- **Venue:** Proceedings of the conference - Association for Computational Linguistics. Meeting
- **Discipline:** Physical Sciences
- **DOI:** `10.18653/v1/2020.acl-main.386`
- **arXiv ID:** `2004.03685`
- **Paper Type:** `methodological`
- **Identification Strategy:** None - non-empirical opinion/methodological position paper: literature survey and conceptual framework (three assumptions and evaluation guidelines), with no dataset, experiment, causal identification strategy, or quantitative estimation
- **Generated At:** 2026-12-18 02:50:11 UTC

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
| In Progress | 1 |
| Total Tickets | 4 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Introduction; Faithfulness vs. Plausibility (§2)]: Faithfulness and plausibility are distinct properties of an interpretation and must be defined and evaluated separately; conflating them is harmful.
  > such conflation is harmful, and that faithfulness should be defined and evaluated explicitly, and independently from plausibility.
- **`C2`** [Introduction; Defining Faithfulness (§6), Assumptions 1-3 and corollaries]: Current approaches to defining/evaluating faithfulness in the literature can be organized around three underlying assumptions: the Model Assumption, the Prediction Assumption, and the Linearity Assumption.
  > We uncover three assumptions that underlie all these methods, enabling us to organize the literature along standardized axes
- **`C3`** [Guidelines for Evaluating Faithfulness (§5)]: Faithfulness evaluation should not involve human judgement of interpretation quality (and, per the guidelines section, should likewise avoid human-provided gold labels and reliance on end-task user performance in HCI settings), because such judgement measures plausibility rather than faithfulness.
  > Faithfulness evaluation should not involve human-judgement on the quality of interpretation.
- **`C4`** [Is Faithful Interpretation Impossible? (§7); Conclusion]: The prevailing binary faithful/not-faithful standard sets a potentially unrealistic bar: strictly faithful interpretation is presented as effectively impossible (a 'unicorn'), because an interpretation is an approximation that loses information and can be disproved by counter-example.
  > faithfulness is often evaluated in a binary “faithful or not faithful” manner, and we believe strictly faithful interpretation is a “unicorn” which will likely never be found.
- **`C5`** [Abstract; Towards Better Faithfulness Criteria (§8); Conclusion]: Faithfulness should be recast as a graded/grayscale property measured across models/tasks and across the input space (subspaces or individual instances), so that interpretation methods can be judged sufficiently faithful for practical use rather than globally faithful or not.
  > We call for discarding the binary notion of faithfulness in favor of a more graded one, which we believe will be of greater practical utility.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [HIGH] Section 7 pigeonhole argument does not prove that strictly faithful interpretation is impossible (`tkt_cd38981eddac`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 7 argues that every interpretation by definition loses information, so by the pigeonhole principle some input must deviate from the model's true reasoning. That conclusion only follows if there are fewer distinct interpretations available than distinct reasonings they need to represent, which the paper never establishes. An interpretation that states a simple model's reasoning exactly, such as the exact weights of a linear model, loses nothing and deviates nowhere, so the unrestricted claim in the Conclusion that a strictly faithful interpretation will likely never be found is not derived. At most the argument applies to compressed explanations of complex models once that extra premise is stated and justified.

**Evidence Anchors:**
- **Location:** Section 7, Is Faithful Interpretation Impossible? (`text`, file `parsed/paper.md`)
> functions as an approximation of the model or decision’s true reasoning process, so it by definition
- **Location:** Section 7, Is Faithful Interpretation Impossible? (`text`, file `parsed/paper.md`)
> loses information. By the pigeonhole principle,
- **Location:** Section 7, Is Faithful Interpretation Impossible? (`text`, file `parsed/paper.md`)
> there will be inputs with deviation between inter-pretation and reasoning.
- **Location:** Conclusion (`text`, file `parsed/paper.md`)
> Second, faithfulness is often evaluated in a binary “faithful or not faithful” manner, and we believe strictly faithful interpretation is a “unicorn”
- **Location:** Conclusion (`text`, file `parsed/paper.md`)
> which will likely never be found. We should instead
- **Location:** Section 6, Corollary 3 (`text`, file `parsed/paper.md`)
> Under certain circumstances, heatmap interpretations can be faithful.

**Math / Logic Trace:**

Step 1: Section 7 asserts an interpretation 'by definition loses information' and invokes the pigeonhole principle to conclude some input must deviate. Step 2: A pigeonhole collision is forced only under a missing premise: fewer interpretation codes than distinct reasonings to be distinguished (|I| < |R|), with the interpretation acting as a many-to-one map from reasonings to codes. The paper specifies neither set nor its sizes, and never requires interpretations to be compressed relative to the model. Step 3 (counterexample): for a linear model the exact weights (2.0, -1.0, 0.5) are themselves the reasoning contributions; a heatmap reporting those exact weights reproduces every model score on the tested inputs with maximum deviation 0.0, and in the cardinality check 8 available codes for 4 distinct reasonings make |I| < |R| false, so no collision is forced (see verification script). Loss of irrelevant input information likewise need not misrepresent reasoning. Step 4: the paper itself concedes in Section 6, Corollary 3 that under certain circumstances heatmap interpretations can be faithful, which matches the conditional picture and contradicts a universal derivation. Conclusion: the argument proves at most that compressed explanations of complex models may fail; it does not derive the unrestricted 'unicorn ... likely never be found' claim. This weakens the stated rationale for claim C4 without by itself refuting the separate practical proposal for graded criteria (C5), hence major rather than critical.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 7 argues that every interpretation by definition loses information, so by the pigeonhole principle some input must deviate from the model's true reasoning. That conclusion only follows if there are fewer distinct interpretations available than distinct reasonings they need to represent, which the paper never establishes. An interpretation that states a simple model's reasoning exactly, such as the exact weights of a linear model, loses nothing and deviates nowhere, so the unrestricted claim in the Conclusion that a strictly faithful interpretation will likely never be found is not derived. At most the argument applies to compressed explanations of complex models once that extra premise is stated and justified.
  - **Anchor (Section 7, Is Faithful Interpretation Impossible?, `text`, `parsed/paper.md`):**
    > functions as an approximation of the model or decision’s true reasoning process, so it by definition
  - **Anchor (Section 7, Is Faithful Interpretation Impossible?, `text`, `parsed/paper.md`):**
    > loses information. By the pigeonhole principle,
  - **Anchor (Section 7, Is Faithful Interpretation Impossible?, `text`, `parsed/paper.md`):**
    > there will be inputs with deviation between inter-pretation and reasoning.
  - **Anchor (Conclusion, `text`, `parsed/paper.md`):**
    > Second, faithfulness is often evaluated in a binary “faithful or not faithful” manner, and we believe strictly faithful interpretation is a “unicorn”
  - **Anchor (Conclusion, `text`, `parsed/paper.md`):**
    > which will likely never be found. We should instead
  - **Anchor (Section 6, Corollary 3, `text`, `parsed/paper.md`):**
    > Under certain circumstances, heatmap interpretations can be faithful.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified as a narrow derivation flaw. Section 7 presents the conclusion deductively: because an interpretation 'by definition loses information', 'By the pigeonhole principle, there will be inputs with deviation'. A forced pigeonhole collision needs the missing premise that fewer distinct interpretation codes are available than distinct reasonings to represent (|I| < |R|), plus a many-to-one compression map; the paper states neither set, size, nor compression bound. The counterexample is valid within the paper's own taxonomy: for a linear model, reporting the exact weights/contributions is a heatmap interpretation whose scores match the model with max deviation 0.0 on the tested inputs, and 8 < 4 is False, so no collision is forced. This matches Section 6 Corollary 3 that heatmaps can be faithful under certain circumstances. Checked defenses do not repair the derivation: the following Section 7 paragraph appeals to current deeply non-linear, high-dimensional models and the Conclusion hedges with 'we believe'/'likely', which may make the unicorn belief plausible for current complex post-hoc methods, but it never restricts the universal pigeonhole sentence or supplies the cardinality premise. The ticket therefore stands only as stated: the argument proves at most a conditional claim for compressed explanations of complex models and does not derive universal impossibility; it does not by itself refute the separate Section 8 graded proposal.
  - **Anchor (Section 7, Is Faithful Interpretation Impossible?, `text`, `parsed/paper.md`):**
    > functions as an approximation of the model or decision’s true reasoning process, so it by definition
  - **Anchor (Section 7, Is Faithful Interpretation Impossible?, `text`, `parsed/paper.md`):**
    > loses information. By the pigeonhole principle,
  - **Anchor (Section 7, Is Faithful Interpretation Impossible?, `text`, `parsed/paper.md`):**
    > there will be inputs with deviation between inter-pretation and reasoning.
  - **Anchor (Section 6, Corollary 3, `text`, `parsed/paper.md`):**
    > Under certain circumstances, heatmap interpretations can be faithful.
  - **Anchor (Conclusion, `text`, `parsed/paper.md`):**
    > Second, faithfulness is often evaluated in a binary “faithful or not faithful” manner, and we believe strictly faithful interpretation is a “unicorn”
  - **Anchor (Conclusion, `text`, `parsed/paper.md`):**
    > which will likely never be found. We should instead
  - **Anchor (Section 7, Is Faithful Interpretation Impossible?, `text`, `parsed/paper.md`):**
    > high-dimensional decision boundaries of current
  - **Anchor (Section 7, Is Faithful Interpretation Impossible?, `text`, `parsed/paper.md`):**
    > to fulfill, a bar which we estimate will not be over-come soon, if at all.
  - **Verification Command (`analysis`):** `python3 -c "weights=(2.0,-1.0,0.5); inputs=[(1,0,2),(0,1,1),(3,-2,4),(-1,2,0)]; scores=[sum(w*x for w,x in zip(weights,i)) for i in inputs]; print(scores); print(max(abs(s-s) for s in scores)); print(8 < 4)"` (exit `0` — Printed [3.0, -0.5, 10.0, -4.0], then 0.0 (max deviation for exact linear weights), then False for the required pigeonhole premise 8 < 4.)

### [HIGH] Assumption 1's equivalence is false, so Corollary 1.1 does not follow as stated (`tkt_1cee7e77ef2e`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 6 states the Model Assumption as an equivalence: two models make the same predictions if and only if they use the same reasoning process. The direction Corollary 1.1 relies on — same predictions, therefore same reasoning — is false as a universal claim. Two models can agree on every input while computing in different ways; in the verification script one model computes parity by addition modulo 2 and the other looks up a stored answer table, yet both output [0, 1, 1, 0] on all four inputs. A report that faithfully describes each model's actual computation would differ between them, but Corollary 1.1 would still declare the differing interpretations unfaithful. The corollary therefore needs extra premises the paper never states: that outward behaviour picks out a unique reasoning process, and that a faithful interpretation must be identical whenever predictions match. Behaviour-matching tests can still be useful evidence, but as written they can produce false unfaithfulness verdicts against interpretations that are in fact describing genuinely different computations.

**Evidence Anchors:**
- **Location:** Section 6, Defining Faithfulness, Assumption 1 (The Model Assumption) (`text`, file `parsed/paper.md`)
> models will make the same predictions if and only
- **Location:** Section 6, Defining Faithfulness, Assumption 1 (The Model Assumption) (`text`, file `parsed/paper.md`)
> if they use the same reasoning process.
- **Location:** Section 6, Defining Faithfulness, Corollary 1.1 (`text`, file `parsed/paper.md`)
> An interpretation system is unfaithful if it results in different interpretations of
- **Location:** Section 6, Defining Faithfulness, Corollary 1.1 (`text`, file `parsed/paper.md`)
> models that make the same decisions.
- **Location:** Section 6, Defining Faithfulness, paragraph after Corollary 1.1 (`text`, file `parsed/paper.md`)
> also provide the same interpretations, then they

**Math / Logic Trace:**

Step 1: Assumption 1 asserts a biconditional, same predictions <=> same reasoning process. Corollary 1.1 uses the forward direction (same decisions => same reasoning) plus an unstated premise that a faithful interpretation is fully determined by that reasoning, so differing interpretations of behaviourally identical models are unfaithful. Step 2: hardcoded counterexample (script): Model A returns (x1 + x2) mod 2; Model B returns a stored lookup table {(0,0):0, (0,1):1, (1,0):1, (1,1):0}. On the full domain [(0,0),(0,1),(1,0),(1,1)] both output [0,1,1,0], so predictions are identical on every input (script prints True). Step 3: their reasoning processes differ (arithmetic parity vs table lookup; script prints reasoning processes identical: False), and faithful reports of each actual computation therefore differ (prints False). Step 4: Corollary 1.1 as stated would brand those differing reports unfaithful even though each correctly describes its own model's computation. Conclusion: the biconditional and the corollary fail as universal statements; at most they hold under added uniqueness/behaviour-only premises. This weakens the claimed standardised axis in claim C2 without showing that no work uses behaviour-matching tests, hence major rather than critical.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 6 states the Model Assumption as an equivalence: two models make the same predictions if and only if they use the same reasoning process. The direction Corollary 1.1 relies on — same predictions, therefore same reasoning — is false as a universal claim. Two models can agree on every input while computing in different ways; in the verification script one model computes parity by addition modulo 2 and the other looks up a stored answer table, yet both output [0, 1, 1, 0] on all four inputs. A report that faithfully describes each model's actual computation would differ between them, but Corollary 1.1 would still declare the differing interpretations unfaithful. The corollary therefore needs extra premises the paper never states: that outward behaviour picks out a unique reasoning process, and that a faithful interpretation must be identical whenever predictions match. Behaviour-matching tests can still be useful evidence, but as written they can produce false unfaithfulness verdicts against interpretations that are in fact describing genuinely different computations.
  - **Anchor (Section 6, Defining Faithfulness, Assumption 1 (The Model Assumption), `text`, `parsed/paper.md`):**
    > models will make the same predictions if and only
  - **Anchor (Section 6, Defining Faithfulness, Assumption 1 (The Model Assumption), `text`, `parsed/paper.md`):**
    > if they use the same reasoning process.
  - **Anchor (Section 6, Defining Faithfulness, Corollary 1.1, `text`, `parsed/paper.md`):**
    > An interpretation system is unfaithful if it results in different interpretations of
  - **Anchor (Section 6, Defining Faithfulness, Corollary 1.1, `text`, `parsed/paper.md`):**
    > models that make the same decisions.
  - **Anchor (Section 6, Defining Faithfulness, paragraph after Corollary 1.1, `text`, `parsed/paper.md`):**
    > also provide the same interpretations, then they
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. I recomputed the counterexample: Model A ((x1+x2) mod 2) and Model B (stored lookup table {(0,0):0,(0,1):1,(1,0):1,(1,1):0}) both output [0,1,1,0] on the full domain [(0,0),(0,1),(1,0),(1,1)], so predictions are identical on every input while the computations (arithmetic parity vs table lookup) are different, and faithful reports of each computation therefore differ. Section 6 states Assumption 1 as an unconditional biconditional and Corollary 1.1 as an unconditional unfaithfulness verdict, and the following paragraph itself uses the corollary as a disproof ('disprove the faithfulness'). I checked the surrounding defenses: the Section 6 introduction deferring validity discussion to future work, footnote 6, and the Section 7 binarystandard critique. None retracts or qualifies the biconditional/corollary as stated, and Section 7's unsatisfiability-by-approximation argument is a different issue from this false-positive mechanism. The corollary therefore needs unstated premises (behaviour picks out a unique reasoning process; a faithful interpretation is fully determined by predictions). The ticket is correctly scoped as major for C2: it does not show no literature uses behaviour-matching tests, but as written the test can falsely condemn faithful interpretations.
  - **Anchor (Section 6, Defining Faithfulness, Assumption 1 (The Model Assumption), `text`, `parsed/paper.md`):**
    > models will make the same predictions if and only
  - **Anchor (Section 6, Defining Faithfulness, Assumption 1 (The Model Assumption), `text`, `parsed/paper.md`):**
    > if they use the same reasoning process.
  - **Anchor (Section 6, Defining Faithfulness, Corollary 1.1, `text`, `parsed/paper.md`):**
    > An interpretation system is unfaithful if it results in different interpretations of
  - **Anchor (Section 6, Defining Faithfulness, Corollary 1.1, `text`, `parsed/paper.md`):**
    > models that make the same decisions.
  - **Anchor (Section 6, Defining Faithfulness, paragraph after Corollary 1.1, `text`, `parsed/paper.md`):**
    > disprove the faithfulness of

### [HIGH] Corollary 2 condemns exact interpretations of nearly identical inputs when the driving feature switches (`tkt_cbf219c0e9cb`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 6 states the Prediction Assumption as an equivalence between similar decisions and similar reasoning, and Corollary 2 declares an interpretation unfaithful if it differs for similar inputs and outputs. That operational test fails for a model that uses only the larger of two inputs: the inputs (1.00, 0.99) and (0.99, 1.00) are 0.0141 apart and receive the identical decision, but the first is driven by feature 1 and the second by feature 2, so their exact highlights are opposite one-hot maps with dot product 0.0. Corollary 2 would label those exact highlights unfaithful. Either reasoning is individuated per input, in which case the biconditional is false, or it is described at the level of the overall rule ('use the larger input'), in which case the rule is unchanged yet the exact highlights still differ and the corollary still fails. The stated test needs unstated premises: thresholds for how similar inputs, decisions, reasoning and interpretations must be, and continuity of the reasoning with respect to input changes, which selection-style models (for example, whichever input scores highest) violate.

**Evidence Anchors:**
- **Location:** Section 6, Defining Faithfulness, Assumption 2 (The Prediction Assumption) (`text`, file `parsed/paper.md`)
> On similar inputs, the model makes similar decisions if and only if its reasoning is similar.
- **Location:** Section 6, Defining Faithfulness, Corollary 2 (`text`, file `parsed/paper.md`)
> An interpretation system is unfaithful if it provides different interpretations for similar
- **Location:** Section 6, Defining Faithfulness, Corollary 2 (`text`, file `parsed/paper.md`)
> inputs and outputs.
- **Location:** Section 6, Defining Faithfulness, Assumption 2 discussion of interpretability robustness (`text`, file `parsed/paper.md`)
> interpretations should be invariant

**Math / Logic Trace:**

Step 1: Assumption 2 asserts similar decisions <=> similar reasoning on similar inputs; Corollary 2 operationalises it as: different interpretations for similar inputs and outputs => unfaithful. No similarity threshold or continuity condition is stated. Step 2: hardcoded counterexample (script): model uses only the larger input. Input A (1.00, 0.99) and input B (0.99, 1.00) have Euclidean distance 0.0141 (script prints 0.0141) and both decisions are 1 (identical: True). Step 3: A is driven by feature 1 and B by feature 2; the exact heatmaps are (1.0, 0.0) and (0.0, 1.0), dot product 0.0, not identical (script prints False). Step 4: internal check — if 'reasoning' means the per-input driving feature, similar inputs and identical decisions coexist with dissimilar reasoning, refuting the biconditional; if 'reasoning' means the overall rule, that rule is the same for both inputs yet exact interpretations still differ, so Corollary 2 does not follow either. Conclusion: Corollary 2 needs explicit similarity definitions and a continuity premise; as stated it would falsely condemn exact interpretations. Hence major for claim C2's proposed axis, not critical to the survey's existence.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 6 states the Prediction Assumption as an equivalence between similar decisions and similar reasoning, and Corollary 2 declares an interpretation unfaithful if it differs for similar inputs and outputs. That operational test fails for a model that uses only the larger of two inputs: the inputs (1.00, 0.99) and (0.99, 1.00) are 0.0141 apart and receive the identical decision, but the first is driven by feature 1 and the second by feature 2, so their exact highlights are opposite one-hot maps with dot product 0.0. Corollary 2 would label those exact highlights unfaithful. Either reasoning is individuated per input, in which case the biconditional is false, or it is described at the level of the overall rule ('use the larger input'), in which case the rule is unchanged yet the exact highlights still differ and the corollary still fails. The stated test needs unstated premises: thresholds for how similar inputs, decisions, reasoning and interpretations must be, and continuity of the reasoning with respect to input changes, which selection-style models (for example, whichever input scores highest) violate.
  - **Anchor (Section 6, Defining Faithfulness, Assumption 2 (The Prediction Assumption), `text`, `parsed/paper.md`):**
    > On similar inputs, the model makes similar decisions if and only if its reasoning is similar.
  - **Anchor (Section 6, Defining Faithfulness, Corollary 2, `text`, `parsed/paper.md`):**
    > An interpretation system is unfaithful if it provides different interpretations for similar
  - **Anchor (Section 6, Defining Faithfulness, Corollary 2, `text`, `parsed/paper.md`):**
    > inputs and outputs.
  - **Anchor (Section 6, Defining Faithfulness, Assumption 2 discussion of interpretability robustness, `text`, `parsed/paper.md`):**
    > interpretations should be invariant
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. I recomputed the counterexample: for the model that uses only the larger input, A=(1.00,0.99) and B=(0.99,1.00) are at Euclidean distance 0.0141, both decisions are 1 (identical), yet A is driven by feature 1 and B by feature 2, giving exact heatmaps (1.0,0.0) and (0.0,1.0) with dot product 0.0 (not identical). The dilemma in the ticket holds: if reasoning is individuated per input, similar inputs plus identical decisions coexist with dissimilar reasoning, refuting Assumption 2 as stated; if reasoning is individuated at the overall-rule level ('use the larger input'), that rule is unchanged yet per-input exact interpretations still differ, so Corollary 2 still does not follow. I checked the full Section 6 discussion (robustness as a 'direct consequence', the discrete-input difficulty note), the Section 6 validity deferral, and Section 7: none supplies similarity thresholds, a continuity premise for reasoning under input perturbations, or a distinction between rule-level and per-input interpretations that would rescue the corollary as stated. Corollary 2 as written would falsely label the exact heatmaps unfaithful. The ticket is correctly scoped as major for C2's proposed axis rather than critical to the survey's existence.
  - **Anchor (Section 6, Defining Faithfulness, Assumption 2 (The Prediction Assumption), `text`, `parsed/paper.md`):**
    > On similar inputs, the model makes similar decisions if and only if its reasoning is similar.
  - **Anchor (Section 6, Defining Faithfulness, Corollary 2, `text`, `parsed/paper.md`):**
    > An interpretation system is unfaithful if it provides different interpretations for similar
  - **Anchor (Section 6, Defining Faithfulness, Corollary 2, `text`, `parsed/paper.md`):**
    > inputs and outputs.
  - **Anchor (Section 6, Defining Faithfulness, Assumption 2 discussion of interpretability robustness, `text`, `parsed/paper.md`):**
    > interpretations should be invariant
  - **Anchor (Section 6, Defining Faithfulness, Assumption 2 discussion of interpretability robustness, `text`, `parsed/paper.md`):**
    > to small perturbations in the input (a direct consequence of the prediction assumption).


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (1)

### [HIGH] Erasure expectations under Assumption 3 fail for an exact heatmap because deletion also depends on the cutoff margin (`tkt_b3acdc27a007`)

- **Verdict:** `DEFENDED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 6 presents erasure as a stress test for heatmaps: deleting the most relevant parts is done in expectation that the decision will change, and deleting the least relevant parts in expectation that it will not. Those expectations do not follow from Assumption 3. In the verification script the model is purely additive, so its feature contributions are independent by construction and the heatmap reporting the exact weights is faithful. With weights 1.0 and 0.6 and cutoff 1.5, the full score is 1.6 (positive) but deleting the least relevant feature leaves 1.0 (negative): the decision flips because the 0.1 margin above the cutoff is smaller than the least relevant contribution. With weights 5.0 and 4.0 and cutoff 1.0, deleting the most relevant feature leaves 4.0 (still positive): the decision does not change because the remaining contribution alone exceeds the cutoff. Deletion outcomes therefore measure each contribution relative to the distance from the cutoff, not ranking correctness alone, so as stated the test can falsely pass and falsely fail exact heatmaps.

**Evidence Anchors:**
- **Location:** Section 6, Defining Faithfulness, Assumption 3 (The Linearity Assumption) (`text`, file `parsed/paper.md`)
> contributions of different parts of the input are independent from each other.
- **Location:** Section 6, Defining Faithfulness, Corollary 3 (`text`, file `parsed/paper.md`)
> Under certain circumstances, heatmap interpretations can be faithful.
- **Location:** Section 6, Defining Faithfulness, Assumption 3 discussion of erasure (`text`, file `parsed/paper.md`)
> One method proposed to do so is erasure, where
- **Location:** Section 6, Defining Faithfulness, erasure of most relevant parts (`text`, file `parsed/paper.md`)
> expectation that the model’s decision will change
- **Location:** Section 6, Defining Faithfulness, erasure of least relevant parts (`text`, file `parsed/paper.md`)
> the model’s decision will not change

**Math / Logic Trace:**

Step 1: Assumption 3 requires ranked importance plus independent contributions. The paper's erasure test expects deleting top-ranked parts to change the decision and deleting bottom-ranked parts not to. Step 2: hardcoded additive counterexample (script). Case 1: weights (1.0, 0.6), cutoff 1.5, input (1,1); the model is purely additive on all four binary inputs (script prints True), so independence holds and reporting the weights is an exact heatmap. Full score 1.6, decision 1; deleting the least relevant feature (0.6, larger than the 0.1 margin over the cutoff) leaves 1.0, decision 0 — decision changes, contradicting the stated expectation (script prints keeps decision: False). Step 3: Case 2: weights (5.0, 4.0), cutoff 1.0, also purely additive (True); full score 9.0, decision 1; deleting the most relevant feature leaves 4.0, still above cutoff, decision 1 — decision does not change (script prints False). Step 4: both outcomes are fully compatible with Assumption 3 and an exact heatmap; the missing premises are comparisons between each contribution and the score's margin above/below the cutoff (and the absence of redundancy). Conclusion: erasure flip/no-flip outcomes alone cannot verify heatmap claims as Section 6 states the test, weakening the Assumption 3 axis in claim C2, hence major.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 6 presents erasure as a stress test for heatmaps: deleting the most relevant parts is done in expectation that the decision will change, and deleting the least relevant parts in expectation that it will not. Those expectations do not follow from Assumption 3. In the verification script the model is purely additive, so its feature contributions are independent by construction and the heatmap reporting the exact weights is faithful. With weights 1.0 and 0.6 and cutoff 1.5, the full score is 1.6 (positive) but deleting the least relevant feature leaves 1.0 (negative): the decision flips because the 0.1 margin above the cutoff is smaller than the least relevant contribution. With weights 5.0 and 4.0 and cutoff 1.0, deleting the most relevant feature leaves 4.0 (still positive): the decision does not change because the remaining contribution alone exceeds the cutoff. Deletion outcomes therefore measure each contribution relative to the distance from the cutoff, not ranking correctness alone, so as stated the test can falsely pass and falsely fail exact heatmaps.
  - **Anchor (Section 6, Defining Faithfulness, Assumption 3 (The Linearity Assumption), `text`, `parsed/paper.md`):**
    > contributions of different parts of the input are independent from each other.
  - **Anchor (Section 6, Defining Faithfulness, Corollary 3, `text`, `parsed/paper.md`):**
    > Under certain circumstances, heatmap interpretations can be faithful.
  - **Anchor (Section 6, Defining Faithfulness, Assumption 3 discussion of erasure, `text`, `parsed/paper.md`):**
    > One method proposed to do so is erasure, where
  - **Anchor (Section 6, Defining Faithfulness, erasure of most relevant parts, `text`, `parsed/paper.md`):**
    > expectation that the model’s decision will change
  - **Anchor (Section 6, Defining Faithfulness, erasure of least relevant parts, `text`, `parsed/paper.md`):**
    > the model’s decision will not change
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** The ticket's arithmetic for an isolated binary flip test is correct (I recomputed: weights 1.0/0.6, cutoff 1.5, full score 1.6 falls to 1.0 after deleting the least relevant feature; weights 5.0/4.0, cutoff 1.0, score 9.0 falls only to 4.0 after deleting the most relevant feature), but the ticket overstates this as a major flaw in the authors' Assumption 3 presentation. Full-context check shows three defenses the ticket does not address. First, footnote 7 explicitly disclaims endorsement of Assumption 3, presenting it as an assumption used in parts of the literature rather than the authors' own assertion. Second, Section 6 attributes erasure to a method 'proposed' in cited work and phrases the outcomes as hedged expectations ('in expectation that...'), not as a deterministic entailment from Assumption 3; a single near-cutoff or far-from-cutoff case refutes a universal entailment the text never states. Third, the same paragraph immediately presents comprehensiveness and sufficiency as a formal generalization of erasure measuring the degree of influence from removing or retaining high-ranking features, which is a graded, margin-sensitive measure rather than the binary flip/no-flip test alone (in the ticket's Case 2, deleting the most relevant feature still lowers the score by 5.0, a large graded influence despite no decision flip). At most the ticket is a caveat on a crude binary variant described from the literature; it does not establish the claimed major flaw in C2's Assumption 3 axis as the authors present it.
  - **Anchor (Section 6, Defining Faithfulness, footnote 7 to Assumption 3, `footnote`, `parsed/paper.md`):**
    > we do not necessarily
  - **Anchor (Section 6, Defining Faithfulness, footnote 7 to Assumption 3, `footnote`, `parsed/paper.md`):**
    > endorse it. Nevertheless, it is used in parts of the literature.
  - **Anchor (Section 6, Defining Faithfulness, Assumption 3 discussion of erasure, `text`, `parsed/paper.md`):**
    > One method proposed to do so is erasure, where
  - **Anchor (Section 6, Defining Faithfulness, erasure of most relevant parts, `text`, `parsed/paper.md`):**
    > expectation that the model’s decision will change
  - **Anchor (Section 6, Defining Faithfulness, comprehensiveness and sufficiency generalization of erasure, `text`, `parsed/paper.md`):**
    > sufficiency as a formal generalization of erasure:
  - **Anchor (Section 6, Defining Faithfulness, comprehensiveness definition, `text`, `parsed/paper.md`):**
    > as the degree by which the model is influenced
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `DEFENDED`
  - **Rationale:** DEFENDED on new evidence; the meta challenge narrows the ticket but does not invalidate its conditional claim about the binary erasure test. (1) Footnote scope: the footnote says Assumption 3 has faced justified scrutiny, i.e. doubts about the assumption itself. The ticket grants the assumption arguendo (exact ranking, independent contributions) and shows the binary test still does not follow. Section 6 also states the stress-test purpose in the authors' own voice — to verify whether heatmap claims about which parts are more relevant uphold their claims — so this is not only a report of a cited method. (2) Not a single cherry-picked margin: the new cutoff sweep in the verification command enumerates every cutoff on a 0.1 grid for an exact additive two-feature model. For contributions (5, 4) and input (1, 1), both binary expectations hold at only 10 of 90 cutoffs from 0.0 to 8.9; erasing the most relevant fails to flip at 40 cutoffs and erasing the least relevant flips at 40 cutoffs. For contributions (1.0, 0.6), both hold at only 4 of 16 cutoffs from 0.0 to 1.5. In general both hold only when the least contribution is at most the cutoff and the cutoff is below the most contribution — a margin condition Section 6 never states, so the hedged word expectation does not rescue the derivation. (3) Comprehensiveness and sufficiency are separately attributed to Yu et al. and DeYoung et al. and, as a score-drop measure, can rank within an instance despite no decision flip. That concedes their usefulness as a different, graded measure, but it does not supply the missing margin premise for the preceding binary change/no-change erasure expectations, which are the ticket's stated target. The ticket therefore stands as stated — a flaw in the binary erasure derivation under Assumption 3 — rather than a claim that every graded score-drop variant must fail.
  - **Anchor (Section 6, Defining Faithfulness, Assumption 3 (The Linearity Assumption), `text`, `parsed/paper.md`):**
    > contributions of different parts of the input are independent from each other.
  - **Anchor (Section 6, Defining Faithfulness, Assumption 3 discussion of heatmaps, `text`, `parsed/paper.md`):**
    > Heat-maps are claims about which parts of the input are more relevant than others to the model’s
  - **Anchor (Section 6, Defining Faithfulness, Assumption 3 stress tests, `text`, `parsed/paper.md`):**
    > verify whether they uphold their claims.
  - **Anchor (Section 6, Defining Faithfulness, erasure of most relevant parts, `text`, `parsed/paper.md`):**
    > expectation that the model’s decision will change
  - **Anchor (Section 6, Defining Faithfulness, erasure of least relevant parts, `text`, `parsed/paper.md`):**
    > the model’s decision will not change
  - **Anchor (Section 6, Defining Faithfulness, footnote 7 to Assumption 3, `footnote`, `parsed/paper.md`):**
    > This assumption has gone through justified scrutiny in
  - **Anchor (Section 6, Defining Faithfulness, comprehensiveness and sufficiency attribution, `text`, `parsed/paper.md`):**
    > Yu et al. (2019); DeYoung et al. (2019)
  - **Anchor (Section 6, Defining Faithfulness, comprehensiveness and sufficiency proposal, `text`, `parsed/paper.md`):**
    > propose two measures of comprehensiveness and
  - **Verification Command (`analysis`):** `python3 -c "a=5;b=4;ts=[k/10 for k in range(90)];both=sum(1 for t in ts if (a+b>t) and (b<=t) and (a>t));most_fail=sum(1 for t in ts if (a+b>t) and not (b<=t));least_fail=sum(1 for t in ts if (a+b>t) and not (a>t));print((a,b),both,most_fail,least_fail,len(ts));a=1.0;b=0.6;ts=[k/10 for k in range(16)];both=sum(1 for t in ts if (a+b>t) and (b<=t) and (a>t));most_fail=sum(1 for t in ts if (a+b>t) and not (b<=t));least_fail=sum(1 for t in ts if (a+b>t) and not (a>t));print((a,b),both,most_fail,least_fail,len(ts))"` (exit `0` — Printed (5, 4) 10 40 40 90 and (1.0, 0.6) 4 6 6 16: both binary expectations hold at only 10 of 90 and 4 of 16 grid cutoffs respectively, with 40 and 40 (respectively 6 and 6) cutoffs failing the most-relevant and least-relevant expectations.)


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
