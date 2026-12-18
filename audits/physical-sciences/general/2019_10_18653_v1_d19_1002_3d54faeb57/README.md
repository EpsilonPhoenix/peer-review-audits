# Audit Report: Attention is not not Explanation

## Executive Summary

- **Paper ID:** `10_18653_v1_d19_1002_3d54faeb57`
- **Status:** `completed`
- **Authors:** Sarah Wiegreffe, Yuval Pinter
- **Year:** 2019
- **Venue:** Conference on Empirical Methods in Natural Language Processing (EMNLP)
- **Discipline:** Physical Sciences
- **DOI:** `10.18653/v1/d19-1002`
- **arXiv ID:** `1908.04626`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Controlled model experiments and ablations, not causal identification (no DiD/IV/RCT/RDD): frozen uniform-attention baseline, multi-seed variance calibration (8 seeds), frozen-weight MLP diagnostic, and end-to-end model-consistent adversarial attention training with a TVD/JSD loss tradeoff varying lambda.
- **Generated At:** 2026-12-18 02:38:41 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 3 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 3 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 3.2, Table 2 (p. 3-4)] (Tables: Table 2): A frozen uniform attention distribution matches learned attention on several datasets (AgNews, 20News, and SST), so those tasks cannot usefully test whether attention is explanation because attention is not needed for good performance there.
  > Somewhat surprisingly, for
three of the classification tasks the attention layer
appears to offer little to no improvement whatsoever. We conclude that these datasets, notably AG
NEWS and 20 NEWSGROUPS, are not useful test
cases for the debated question: attention is not explanation if you don’t need it.
- **`C2`** [Section 3.3, Figure 3 (p. 4)] (Tables: Figure 3): Variance across 8 random-seed retrainings provides a normal background level of attention variation: SST attention is robust to seed change, whereas Diabetes negative-class attention is already relatively arbitrary across seeds, making per-instance adversarial divergences less impressive without that baseline.
  > see that SST distributions (c, e) are surprisingly robust to random seed change, validating our choice
to continue examining this dataset despite its borderline F1 score. On the Diabetes dataset, the negative class is already subject to relatively arbitrary
distributions from the different random seed settings (d), making the highly divergent results from
- **`C3`** [Section 3.4, Table 3 (p. 4-5)] (Tables: Table 3): In a non-contextual MLP diagnostic, frozen base-LSTM attention weights outperform MLP-learned weights, which outperform uniform weights, indicating trained attention encodes token importance not dependent on LSTM context.
  > The results are presented in Table 3. The first
important result, consistent across datasets, is that
using pre-trained LSTM attention weights is better than letting the MLP learn them on its own,
which is in turn better than the unweighted baseline. Comparing with results from §3.2, we see
- **`C4`** [Section 4, Table 4 and Appendix Table 5 (p. 5-7)] (Tables: Table 4, Table 5): Model-consistent adversarial training can find attention distributions at average JSD above 0.4 from the base model while keeping test F1 close to the base model and TVD small, but with far less freedom than Jain and Wallace's per-instance adversary.
  > original model results reported in Table 2, indicating the effectiveness of our adversarial models at
imitating base model scores on the test sets.
- **`C5`** [Section 4 (Table 3 adversary row) and Sections 5-6 Conclusion (p. 6-8)] (Tables: Table 3, Table 4): Consistent adversarial attention distributions perform poorly as guides in the diagnostic MLP (except on Anemia), so they are not equally useful explanations; whether attention counts as explanation also depends on defining explanation as plausible versus faithful.
  > We’ve shown that alternative attention distributions found via adversarial training methods perform poorly relative to traditional attention mechanisms when used in our diagnostic MLP model.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [HIGH] Dataset usefulness and diagnostic rankings rest on sub-noise single-run gaps (`tkt_d6cc1f3d628a`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.2 declares three datasets useless for testing attention because learned attention barely beats a frozen uniform baseline, and Section 3.4 calls the ordering base-LSTM weights > MLP-learned weights > uniform weights consistent across datasets. Those conclusions are drawn from single reported scores with no repeat runs, confidence intervals, or significance tests for Tables 2 and 3. The gaps are smaller than the run-to-run variation visible in the paper itself: in Table 2 the reproduced-minus-uniform gap is 0.009 for SST, while the same table's reported and reproduced base scores for SST differ by 0.021 (and the uniform score actually exceeds the reported base score by 0.012). For IMDb the reproduced gap is 0.023, about the same as its 0.022 reported-versus-reproduced difference, so the gap is 0.001 against the reported column. In Table 3 the SST margins are 0.007 and 0.005, and the Anemia base-versus-trained margin is 0.011, again below the corresponding Table 2 cross-run differences (0.021 and 0.018). The paper's own Section 3.3 shows it considers seed-to-seed variation essential background, yet no equivalent repeats are reported for the F1 tables on which these rankings rest, so the SST/Anemia parts of the claims are not established beyond noise.

**Evidence Anchors:**
- **Location:** Section 3.2, discussion of Table 2 (`text`, file `parsed/paper.md`)
> appears to offer little to no improvement whatsoever. We conclude that these datasets, notably AG
- **Location:** Section 3.4, discussion of Table 3 (`text`, file `parsed/paper.md`)
> using pre-trained LSTM attention weights is better than letting the MLP learn them on its own,
- **Location:** Section 3.3, seed-variance analysis (`text`, file `parsed/paper.md`)
> do this by repeating their analysis on eight models trained from the main setup using different initialization random seeds. The variance introduced
- **Location:** Section 3.1, reproduction of Jain and Wallace results (`text`, file `parsed/paper.md`)
> to a satisfactory degree (see middle columns of Table 2). We refer to this architecture as the main

**Math / Logic Trace:**

1) Table 2 gaps (reproduced base minus uniform): AgNews 0.004, 20News 0.008, SST 0.009, IMDb 0.023, Anemia 0.039, Diabetes 0.069. Section 3.2 uses the three smallest to declare datasets not useful and keeps SST as borderline. 2) The same setup run twice (Jain and Wallace reported vs authors' reproduction) differs by Diabetes 0.015, Anemia 0.018, IMDb 0.022, SST 0.021, AgNews 0.004, 20News 0.002. Hence the SST gap (0.009) is less than half the demonstrated cross-run swing (0.021), reported-minus-uniform for SST is -0.012, and the IMDb classification flips between +0.023 (reproduced) and +0.001 (reported). 3) Table 3 margins: SST BASE-TRAINED 0.007, TRAINED-UNIFORM 0.005, BASE-guided MLP minus LSTM-uniform 0.002; Anemia BASE-TRAINED 0.011 < cross-run 0.018. 4) Seeds are reported only for the Section 3.3 attention-variance analysis (8 seeds); Tables 2 and 3 report one score per cell with no variance estimate. Therefore the ordering and dataset-usefulness conclusions for SST (and the Anemia base-vs-trained step) are within the paper's own demonstrated run-to-run noise scale. Large gaps (e.g. Diabetes Table 3 uniform 0.404 vs base 0.753; adversary gaps in Table 3) are unaffected, so this weakens rather than overturns the main claims.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.2 declares three datasets useless for testing attention because learned attention barely beats a frozen uniform baseline, and Section 3.4 calls the ordering base-LSTM weights > MLP-learned weights > uniform weights consistent across datasets. Those conclusions are drawn from single reported scores with no repeat runs, confidence intervals, or significance tests for Tables 2 and 3. The gaps are smaller than the run-to-run variation visible in the paper itself: in Table 2 the reproduced-minus-uniform gap is 0.009 for SST, while the same table's reported and reproduced base scores for SST differ by 0.021 (and the uniform score actually exceeds the reported base score by 0.012). For IMDb the reproduced gap is 0.023, about the same as its 0.022 reported-versus-reproduced difference, so the gap is 0.001 against the reported column. In Table 3 the SST margins are 0.007 and 0.005, and the Anemia base-versus-trained margin is 0.011, again below the corresponding Table 2 cross-run differences (0.021 and 0.018). The paper's own Section 3.3 shows it considers seed-to-seed variation essential background, yet no equivalent repeats are reported for the F1 tables on which these rankings rest, so the SST/Anemia parts of the claims are not established beyond noise.
  - **Anchor (Section 3.2, discussion of Table 2, `text`, `parsed/paper.md`):**
    > appears to offer little to no improvement whatsoever. We conclude that these datasets, notably AG
  - **Anchor (Section 3.4, discussion of Table 3, `text`, `parsed/paper.md`):**
    > using pre-trained LSTM attention weights is better than letting the MLP learn them on its own,
  - **Anchor (Section 3.3, seed-variance analysis, `text`, `parsed/paper.md`):**
    > do this by repeating their analysis on eight models trained from the main setup using different initialization random seeds. The variance introduced
  - **Anchor (Section 3.1, reproduction of Jain and Wallace results, `text`, `parsed/paper.md`):**
    > to a satisfactory degree (see middle columns of Table 2). We refer to this architecture as the main
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed after checking Sections 3.1-3.4, Tables 2 and 3, the footnotes, Section 5, and the Conclusion. Tables 2 and 3 report one F1 score per cell with no repeat runs, confidence intervals, or significance tests, and I recomputed the cited gaps from the paper's own numbers: SST reproduced-minus-uniform is 0.009 while reported-versus-reproduced base F1 differs by 0.021 (reported-minus-uniform is -0.012); IMDb's gap is 0.023 against the reproduced column but only 0.001 against the reported column; Table 3 SST margins are 0.007 and 0.005, and the Anemia base-versus-trained margin is 0.011, below its 0.018 reported-versus-reproduced difference. The authors do hedge SST as borderline and retain it partly because of the seed-robustness analysis, but Section 3.3's eight-seed analysis covers attention-distribution variance, not F1 variability for Tables 2 and 3, and Section 3.4 still presents the base > trained > uniform ordering as consistent across datasets. The flaw therefore weakens the SST and small-margin Anemia parts of the claims, while leaving the large gaps (for example Diabetes and the adversary comparisons) untouched, exactly as scoped by the reviewer.
  - **Anchor (Section 3.2, discussion of Table 2, `text`, `parsed/paper.md`):**
    > appears to offer little to no improvement whatsoever. We conclude that these datasets, notably AG
  - **Anchor (Section 3.4, discussion of Table 3, `text`, `parsed/paper.md`):**
    > using pre-trained LSTM attention weights is better than letting the MLP learn them on its own,
  - **Anchor (Section 3.3, seed-variance analysis, `text`, `parsed/paper.md`):**
    > do this by repeating their analysis on eight models trained from the main setup using different initialization random seeds. The variance introduced
  - **Anchor (Section 3.1, reproduction of Jain and Wallace results, `text`, `parsed/paper.md`):**
    > to a satisfactory degree (see middle columns of Table 2). We refer to this architecture as the main
  - **Anchor (Section 3.2, SST retained despite borderline gap, `text`, `parsed/paper.md`):**
    > we deem borderline.

### [MEDIUM] Diagnostic MLP can receive neighbour context through the imposed base-LSTM weights (`tkt_cb12c1ae10a7`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Section 3.4 diagnostic is presented as a clean test in which the trained parts of the simpler model cannot see neighbouring tokens, and the fact that base-LSTM weights help that model is taken to show the weights encode token importance that is not model-dependent. That identification does not hold for the base-LSTM guide: those weights are produced by the base model's bidirectional LSTM attention layer, whose hidden state at each token summarises surrounding context, and one imposed weight per token is then fed to the diagnostic model. Neighbour information can therefore enter the supposedly non-contextual model through the weight channel, so beating uniform weights and a token-level MLP that must learn its own weights may partly reflect smuggled contextual information rather than purely context-free token importance. This does not by itself invalidate the separate base-versus-adversary comparison in Table 3, because adversary weights are also produced by a contextual LSTM model; it undermines the specific interpretation that the weights' usefulness is shown to be independent of LSTM context and not model-dependent.

**Evidence Anchors:**
- **Location:** Section 3.4, diagnostic setup (`text`, file `parsed/paper.md`)
> no access to neighboring tokens of the instance.
- **Location:** Section 3.1, experimental setup (`text`, file `parsed/paper.md`)
> We use a single-layer bidirectional LSTM with
- **Location:** Section 3.1, experimental setup (`text`, file `parsed/paper.md`)
> tanh activation, followed by an additive attention
- **Location:** Section 3.4, guide weights definition (`text`, file `parsed/paper.md`)
> LSTM, where we take the weights learned by the
- **Location:** Section 3.4, guide weights definition (`text`, file `parsed/paper.md`)
> base LSTM model’s attention layer; and Adversary, based on distributions found adversarially
- **Location:** Section 3.4, interpretation of Table 3 (`text`, file `parsed/paper.md`)
> token-level models that have no access to contextual information find them useful, indicating that
- **Location:** Section 3.4, interpretation of Table 3 (`text`, file `parsed/paper.md`)
> which is not model-dependent.

**Math / Logic Trace:**

Step 1: The base model is a single-layer bidirectional LSTM followed by additive attention (Section 3.1), so the attention weight at token t is a function of the bidirectional hidden state at t, which by construction incorporates tokens before and after t. Step 2: Section 3.4 imposes those base-LSTM weights, one scalar per token, on the diagnostic MLP during training and testing, and describes the setting as one where the trained parts have no access to neighbouring tokens. Step 3: 'Trained parts have no access' does not imply the diagnostic input representation has no access: the imposed per-token scalars are themselves computed from neighbouring tokens, opening a contextual channel into the MLP. Step 4: The comparisons against uniform weights (no channel) and MLP-learned token-level weights (channel computed without LSTM context) therefore confound (a) better context-free token scoring with (b) contextual information carried by base-LSTM weights. Step 5: The conclusion that the weights encode importance 'which is not model-dependent' (and, in the extracted claim, not dependent on LSTM context) is consequently not identified by this design; a context-free control (e.g. weights computed from the token alone, or shuffled-context controls) would be needed. Scope: adversary weights come from a similarly contextual trained model, so this flaw targets the base-vs-uniform/trained-MLP interpretation (claim C3), not automatically the base-vs-adversary gap.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Section 3.4 diagnostic is presented as a clean test in which the trained parts of the simpler model cannot see neighbouring tokens, and the fact that base-LSTM weights help that model is taken to show the weights encode token importance that is not model-dependent. That identification does not hold for the base-LSTM guide: those weights are produced by the base model's bidirectional LSTM attention layer, whose hidden state at each token summarises surrounding context, and one imposed weight per token is then fed to the diagnostic model. Neighbour information can therefore enter the supposedly non-contextual model through the weight channel, so beating uniform weights and a token-level MLP that must learn its own weights may partly reflect smuggled contextual information rather than purely context-free token importance. This does not by itself invalidate the separate base-versus-adversary comparison in Table 3, because adversary weights are also produced by a contextual LSTM model; it undermines the specific interpretation that the weights' usefulness is shown to be independent of LSTM context and not model-dependent.
  - **Anchor (Section 3.4, diagnostic setup, `text`, `parsed/paper.md`):**
    > no access to neighboring tokens of the instance.
  - **Anchor (Section 3.1, experimental setup, `text`, `parsed/paper.md`):**
    > We use a single-layer bidirectional LSTM with
  - **Anchor (Section 3.1, experimental setup, `text`, `parsed/paper.md`):**
    > tanh activation, followed by an additive attention
  - **Anchor (Section 3.4, guide weights definition, `text`, `parsed/paper.md`):**
    > LSTM, where we take the weights learned by the
  - **Anchor (Section 3.4, guide weights definition, `text`, `parsed/paper.md`):**
    > base LSTM model’s attention layer; and Adversary, based on distributions found adversarially
  - **Anchor (Section 3.4, interpretation of Table 3, `text`, `parsed/paper.md`):**
    > token-level models that have no access to contextual information find them useful, indicating that
  - **Anchor (Section 3.4, interpretation of Table 3, `text`, `parsed/paper.md`):**
    > which is not model-dependent.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed in the narrow scope stated by the reviewer. The base model in Section 3.1 is a bidirectional LSTM followed by additive attention, so each base attention weight is computed from a hidden state that incorporates neighbouring tokens. Section 3.4 then imposes those base-LSTM weights on the diagnostic MLP, a setting described in terms of trained parts having no access to neighbouring tokens, and interprets their usefulness by token-level models with no access to contextual information as showing token importance that is not model-dependent. Because the imposed per-token weights themselves are computed with neighbour context, contextual information can enter the diagnostic model through the weight channel, confounding the base-versus-uniform and base-versus-trained-MLP interpretation behind claim C3. I found no context-free control or rebuttal in the footnotes (including footnote 7), Section 5, the Conclusion, or the appendices. This does not by itself invalidate the separate base-versus-adversary comparison in Table 3, since adversary weights are also produced by a contextual model, which matches the reviewer's scoped impact assessment.
  - **Anchor (Section 3.4, diagnostic setup, `text`, `parsed/paper.md`):**
    > no access to neighboring tokens of the instance.
  - **Anchor (Section 3.1, experimental setup, `text`, `parsed/paper.md`):**
    > We use a single-layer bidirectional LSTM with
  - **Anchor (Section 3.1, experimental setup, `text`, `parsed/paper.md`):**
    > tanh activation, followed by an additive attention
  - **Anchor (Section 3.4, guide weights definition, `text`, `parsed/paper.md`):**
    > LSTM, where we take the weights learned by the
  - **Anchor (Section 3.4, guide weights definition, `text`, `parsed/paper.md`):**
    > base LSTM model’s attention layer; and Adversary, based on distributions found adversarially
  - **Anchor (Section 3.4, interpretation of Table 3, `text`, `parsed/paper.md`):**
    > token-level models that have no access to contextual information find them useful, indicating that
  - **Anchor (Section 3.4, interpretation of Table 3, `text`, `parsed/paper.md`):**
    > which is not model-dependent.

### [MEDIUM] Table 4 headline adversarial models are test-set maxima selected from a sweep (`tkt_78ff0daa7d52`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `multiple_comparisons`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** All analysis is performed on the test set, and Table 4 reports, for each dataset, the highest test F1 among swept adversarial models whose average attention divergence is at least 0.4. That rule selects the winner of 5 eligible Diabetes models, 6 Anemia models, 10 SST models, and 4 IMDb models (from sweeps of 11, 10, 16, and 10 settings in Appendix Table 5), so the headline scores are maxima over models compared on the same test set used for reporting, with no held-out selection split. The winning margins over the runner-up eligible model are only 0.016 (Diabetes), 0.004 (Anemia), 0.002 (SST), and 0.001 (IMDb), and the SST winner sits at a discontinuous jump: raising the tradeoff parameter by under 1% moves average divergence from 0.150 to 0.514 with total variation distance unchanged, after which the next setting falls back to 0.420. The full sweep is disclosed in the appendix, which mitigates the problem, but the Table 4 message that adversarial models stay close to base scores rests on test-set-selected maxima, and the SST pick in particular looks like an isolated lucky run rather than a stable setting.

**Evidence Anchors:**
- **Location:** Section 3.1, evaluation protocol (`text`, file `parsed/paper.md`)
> Following Jain and Wallace, all analysis is performed on the test set. We report F1 scores on
- **Location:** Section 4, adversarial model selection (`text`, file `parsed/paper.md`)
> relationship. We report the highest F1 scores of
- **Location:** Section 4, adversarial model selection (`text`, file `parsed/paper.md`)
> the base, on average, by at least 0.4 in JSD, as
- **Location:** Table 4 caption (`text`, file `parsed/paper.md`)
> Best-performing adversarial models with
- **Location:** Table 4 caption (`text`, file `parsed/paper.md`)
> instance-average JSD > 0.4.
- **Location:** Section 4, TVD/JSD tradeoff discussion (`text`, file `parsed/paper.md`)
> the SST dataset emerges as an outlier: not only

**Math / Logic Trace:**

1) Evaluation protocol: all analysis on the test set (Section 3.1). 2) Selection rule: report the highest F1 among models with instance-average JSD at least 0.4 (Section 4; Table 4 caption). 3) Applying that rule to the Appendix Table 5 sweep gives eligible counts Diabetes 5, Anemia 6, SST 10, IMDb 4, with winners F1 0.775, 0.942, 0.823, 0.906 and margins over the runner-up eligible model of 0.016, 0.004, 0.002, 0.001 respectively. Selecting maxima on the reporting set biases the headline 'close to base' comparison upward by an unquantified amount; no validation split or correction is reported. 4) SST winner fragility: at tradeoff parameter 5.2e-4 the sweep has JSD 0.150/TVD 0.036, at 5.25e-4 (a 0.96% increase) JSD 0.514/TVD 0.036, and at 5.35e-4 JSD falls to 0.420/TVD 0.039; across the 15 SST steps JSD decreases on 5 steps and TVD decreases on 6 steps as the parameter increases, with one reported model per setting and no repeats. A smooth tradeoff parameter should not produce an isolated 0.364 JSD jump at unchanged prediction distance, so the selected SST model is not a stable operating point. 5) Disclosure of the full sweep in Appendix Table 5 means readers can see alternatives, and eligible models at other settings still exist, so this weakens the headline Table 4 evidence rather than erasing the existence of adversarial models.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** All analysis is performed on the test set, and Table 4 reports, for each dataset, the highest test F1 among swept adversarial models whose average attention divergence is at least 0.4. That rule selects the winner of 5 eligible Diabetes models, 6 Anemia models, 10 SST models, and 4 IMDb models (from sweeps of 11, 10, 16, and 10 settings in Appendix Table 5), so the headline scores are maxima over models compared on the same test set used for reporting, with no held-out selection split. The winning margins over the runner-up eligible model are only 0.016 (Diabetes), 0.004 (Anemia), 0.002 (SST), and 0.001 (IMDb), and the SST winner sits at a discontinuous jump: raising the tradeoff parameter by under 1% moves average divergence from 0.150 to 0.514 with total variation distance unchanged, after which the next setting falls back to 0.420. The full sweep is disclosed in the appendix, which mitigates the problem, but the Table 4 message that adversarial models stay close to base scores rests on test-set-selected maxima, and the SST pick in particular looks like an isolated lucky run rather than a stable setting.
  - **Anchor (Section 3.1, evaluation protocol, `text`, `parsed/paper.md`):**
    > Following Jain and Wallace, all analysis is performed on the test set. We report F1 scores on
  - **Anchor (Section 4, adversarial model selection, `text`, `parsed/paper.md`):**
    > relationship. We report the highest F1 scores of
  - **Anchor (Section 4, adversarial model selection, `text`, `parsed/paper.md`):**
    > the base, on average, by at least 0.4 in JSD, as
  - **Anchor (Table 4 caption, `text`, `parsed/paper.md`):**
    > Best-performing adversarial models with
  - **Anchor (Table 4 caption, `text`, `parsed/paper.md`):**
    > instance-average JSD > 0.4.
  - **Anchor (Section 4, TVD/JSD tradeoff discussion, `text`, `parsed/paper.md`):**
    > the SST dataset emerges as an outlier: not only
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed after checking Sections 3.1 and 4, Tables 4 and 5 in the appendix, the footnotes, Section 5, and the Conclusion. The paper states that all analysis is performed on the test set and that Table 4 reports the highest F1 among adversarial models whose average JSD is at least 0.4. Recomputing that rule from the Appendix Table 5 sweep gives 5 eligible Diabetes, 6 Anemia, 10 SST, and 4 IMDb models, with winner margins over the runner-up of only 0.016, 0.004, 0.002, and 0.001. The SST winner is also unstable: a 0.96% increase in lambda moves JSD from 0.150 to 0.514 with TVD unchanged at 0.036, the next setting falls back to 0.420, and across the sweep JSD decreases on 5 of 15 steps and TVD on 6 of 15 steps, with one reported run per setting and no held-out selection split or repeats. Disclosure of the full sweep and the acknowledgement that SST is an outlier mitigate concealment, but they do not remove test-set maximum-selection bias or the instability of the selected operating point. As the reviewer scoped it, this weakens the headline Table 4 evidence that adversarial models stay close to base scores rather than denying that eligible models exist in the sweep.
  - **Anchor (Section 3.1, evaluation protocol, `text`, `parsed/paper.md`):**
    > Following Jain and Wallace, all analysis is performed on the test set. We report F1 scores on
  - **Anchor (Section 4, adversarial model selection, `text`, `parsed/paper.md`):**
    > relationship. We report the highest F1 scores of
  - **Anchor (Section 4, adversarial model selection, `text`, `parsed/paper.md`):**
    > the base, on average, by at least 0.4 in JSD, as
  - **Anchor (Table 4 caption, `text`, `parsed/paper.md`):**
    > Best-performing adversarial models with
  - **Anchor (Table 4 caption, `text`, `parsed/paper.md`):**
    > instance-average JSD > 0.4.
  - **Anchor (Section 4, TVD/JSD tradeoff discussion, `text`, `parsed/paper.md`):**
    > the SST dataset emerges as an outlier: not only


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
