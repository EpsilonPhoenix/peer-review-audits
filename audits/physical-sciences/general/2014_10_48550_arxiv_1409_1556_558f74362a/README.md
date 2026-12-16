# Audit Report: Very Deep Convolutional Networks for Large-Scale Image Recognition

## Executive Summary

- **Paper ID:** `10_48550_arxiv_1409_1556_558f74362a`
- **Status:** `in_review`
- **Authors:** Karen Simonyan, Andrew Zisserman
- **Year:** 2014
- **Venue:** Oxford University Research Archive (ORA) (University of Oxford)
- **Discipline:** Physical Sciences
- **DOI:** `10.48550/arxiv.1409.1556`
- **Paper Type:** `methodological`
- **Identification Strategy:** Controlled benchmark experiments on ILSVRC-2012 varying ConvNet depth (and filter/scale choices) with other architecture parameters held fixed by design; performance measured as top-1/top-5 validation error and official test error. No econometric identification strategy (no RCT/IV/DiD/RDD).
- **Generated At:** 2026-12-16 05:02:36 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 0 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 5 |
| Total Tickets | 5 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Section 2.2 ConvNet Configurations; Section 4.1 Single Scale Evaluation (Tables 1-3)] (Tables: Table 1, Table 2, Table 3, Table 4): Increasing ConvNet depth with very small 3x3 filters improves ILSVRC-2012 classification accuracy, with error generally decreasing from the 11-layer A network to the 16-19-layer D/E networks, and local response normalisation (LRN) does not improve performance.
  > Second, we observe that the classification error decreases with the increased ConvNet depth: from
- **`C2`** [Section 2.3 Discussion; Section 4.1 Single Scale Evaluation (Table 3)] (Tables: Table 1, Table 3): Deep networks with stacked small filters outperform shallow networks with large filters of equivalent receptive field, and 3x3 spatial filters (configuration D) outperform 1x1 conv. layers (configuration C) at the same 16-layer depth, although the extra non-linearity in C improves on B.
  > of B (on a center crop), which confirms that a deep net with small filters outperforms a shallow net
- **`C3`** [Section 3 Training/Testing; Section 4.2 Multi-Scale Evaluation; Section 4.3 Multi-Crop Evaluation; Section 4.4 ConvNet Fusion (Tables 3-6)] (Tables: Table 3, Table 4, Table 5, Table 6, Table 7): Scale jittering during training, multi-scale testing, and combining dense with multi-crop evaluation improve accuracy; the best single jitter-trained networks D/E reach 24.8% top-1 / 7.5% top-5 validation error, and E with combined dense and multi-crop evaluation reaches 24.4% / 7.1% validation and 7.0% top-5 test error.
  > Our best single-network performance on the validation set is 24.8%/7.5%
- **`C4`** [Abstract; Section 4.5 Comparison with the State of the Art; Appendix A ILSVRC Localisation (Tables 7-10)] (Tables: Table 7, Table 8, Table 9, Table 10): The VGG system secured 1st place in ILSVRC-2014 localisation and 2nd place in classification; its 2-net classification test error of 6.8% is competitive with the winning GoogLeNet (6.7%, 7 nets), its single-net 7.0% test error beats a single GoogLeNet (7.9%) by 0.9 percentage points, and its localisation test error of 25.3% beats GoogLeNet (26.7%) and OverFeat (29.9%).
  > submission, where our team secured the first and the second places in the localisation and classification tracks respectively.
- **`C5`** [Abstract; Appendix B Generalisation to Other Datasets (Tables 11-12)] (Tables: Table 11, Table 12): Fixed (non-fine-tuned) deep features from the publicly released Net-D and Net-E, classified by a linear SVM, generalise to other datasets and set state-of-the-art results on PASCAL VOC-2007/2012 classification, Caltech-101/256 (best on Caltech-256), and VOC-2012 single-image action classification.
  > improves the results. Our methods set the new state of the art across image representations, pre-trained on the ILSVRC dataset, outperforming the previous best result of Chatfield et al. (2014) by

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (5)

### [HIGH] 19-layer E does not improve on 16-layer D at matched training/test scales in Tables 3-4 (`tkt_3985abc1f787`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper says the error decreases as depth rises from 11 layers in network A to 19 layers in network E and only saturates at 19 layers. At matched settings in Table 3, network E (19 layers) is worse than network D (16 layers) when both are trained at smallest side 256 (top-1 error 27.3% versus 27.0%) and slightly worse at 384 (26.9% versus 26.8%); under scale jitter it is only 0.1 percentage points better. Table 4 at multiple test scales shows the same pattern: E is worse at fixed 256, worse on top-1 at fixed 384, and tied with D under jitter at 24.8% top-1 and 7.5% top-5. The improvement from 11 to 16 layers is clear, but an improvement from pushing depth all the way to 19 layers is not shown at matched settings.

**Evidence Anchors:**
- **Location:** Section 4.1 Single Scale Evaluation, first paragraph on depth (`text`)
> Second, we observe that the classification error decreases with the increased ConvNet depth: from
- **Location:** Section 4.1 Single Scale Evaluation (`text`)
> 11 layers in A to 19 layers in E. Notably, in spite of the same depth, the configuration C (which
- **Location:** Section 4.1, Table 3 caption (`table`)
> Table 3: ConvNet performance at a single test scale.
- **Location:** Section 4.2, Table 4 caption (`table`)
> Table 4: ConvNet performance at multiple test scales.

**Math / Logic Trace:**

Using E minus D (positive means E has higher error, i.e. is worse): Table 3 single-scale: S=256: +0.3 pp top-1, +0.2 pp top-5; S=384: +0.1 pp top-1, 0.0 pp top-5; jitter: -0.1 pp on both. Table 4 multi-scale: S=256: +0.3/+0.1 pp; S=384: +0.2/0.0 pp; jitter: 0.0/0.0 pp. So at every matched fixed-scale protocol the 19-layer model fails to improve on the 16-layer model, and under jitter it at best ties (Table 4) or improves by a single rounding unit, 0.1 pp (Table 3). This contradicts a monotonic decrease to 19 layers; 'saturates at 19' understates that saturation/reversal already appears in the 16-to-19 step at matched scales.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper says the error decreases as depth rises from 11 layers in network A to 19 layers in network E and only saturates at 19 layers. At matched settings in Table 3, network E (19 layers) is worse than network D (16 layers) when both are trained at smallest side 256 (top-1 error 27.3% versus 27.0%) and slightly worse at 384 (26.9% versus 26.8%); under scale jitter it is only 0.1 percentage points better. Table 4 at multiple test scales shows the same pattern: E is worse at fixed 256, worse on top-1 at fixed 384, and tied with D under jitter at 24.8% top-1 and 7.5% top-5. The improvement from 11 to 16 layers is clear, but an improvement from pushing depth all the way to 19 layers is not shown at matched settings.
  - **Anchor (Section 4.1 Single Scale Evaluation, first paragraph on depth, `text`):**
    > Second, we observe that the classification error decreases with the increased ConvNet depth: from
  - **Anchor (Section 4.1 Single Scale Evaluation, `text`):**
    > 11 layers in A to 19 layers in E. Notably, in spite of the same depth, the configuration C (which
  - **Anchor (Section 4.1, Table 3 caption, `table`):**
    > Table 3: ConvNet performance at a single test scale.
  - **Anchor (Section 4.2, Table 4 caption, `table`):**
    > Table 4: ConvNet performance at multiple test scales.

### [HIGH] Depth and scale-jitter comparisons are confounded by staged pre-training and fine-tuning (`tkt_a55c9d62c3d3`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper frames depth as changed while other parameters are fixed, in a fair setting. In practice deeper networks were started from parts of the already-trained network A, the networks trained at image size 384 were started from networks already trained at 256, and the jitter-trained networks were then fine-tuned from the 384 models. The paper does not report an equal-extra-training control (for example, continuing a fixed-size model for the same extra iterations) or the iteration counts for these later stages. Improvements credited to depth up to 19 layers or to jitter alone may therefore partly reflect this head start and extra training. This does not erase the large improvement from 11 to 16 layers, but it weakens attribution of the smaller gains at 19 layers and for jitter.

**Evidence Anchors:**
- **Location:** Introduction, paragraph describing the depth study (`text`)
> we fix other parameters of the architecture, and steadily increase the
- **Location:** Section 3.1 Training, weight initialisation (`text`)
> training deeper architectures, we initialised the first four convolutional layers and the last three fullyconnected layers with the layers of net A (the intermediate layers were initialised randomly). We did
- **Location:** Section 3.1 Training, training image size (`text`)
> using S = 256. To speed-up training of the S = 384 network, it was initialised with the weights
- **Location:** Section 3.1 Training, training image size (`text`)
> pre-trained with S = 256, and we used a smaller initial learning rate of 10−3.
- **Location:** Section 3.1 Training, multi-scale training (`text`)
> multi-scale models by fine-tuning all layers of a single-scale model with the same configuration,
- **Location:** Section 3.1 Training, multi-scale training (`text`)
> pre-trained with fixed S = 384.

**Math / Logic Trace:**

Stage chain actually used: (1) network A trained from random initialisation at S=256; deeper B-E networks initialised in their first four convolutional and last three fully-connected layers from trained A (intermediate layers random); (2) each S=384 network initialised from its S=256 network at initial learning rate 1e-3; (3) jitter/multi-scale models fine-tuned in all layers from the S=384 model. Arithmetic from Table 3: the total A-at-256 (29.6%) to E-with-jitter (25.5%) gap is 4.1 pp, but within jitter models the D-to-E gap is only 0.1 pp and within E the jitter-versus-384 gap is 1.4 pp; the latter coincides exactly with the extra fine-tuning stage, and the former with the extra depth stage. Because stage iteration counts and an equal-iterations fixed-scale continuation are absent, the 4.1 pp total and the 1.4 pp jitter step cannot be decomposed into depth, image-size curriculum, and extra training from the reported evidence.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper frames depth as changed while other parameters are fixed, in a fair setting. In practice deeper networks were started from parts of the already-trained network A, the networks trained at image size 384 were started from networks already trained at 256, and the jitter-trained networks were then fine-tuned from the 384 models. The paper does not report an equal-extra-training control (for example, continuing a fixed-size model for the same extra iterations) or the iteration counts for these later stages. Improvements credited to depth up to 19 layers or to jitter alone may therefore partly reflect this head start and extra training. This does not erase the large improvement from 11 to 16 layers, but it weakens attribution of the smaller gains at 19 layers and for jitter.
  - **Anchor (Introduction, paragraph describing the depth study, `text`):**
    > we fix other parameters of the architecture, and steadily increase the
  - **Anchor (Section 3.1 Training, weight initialisation, `text`):**
    > training deeper architectures, we initialised the first four convolutional layers and the last three fullyconnected layers with the layers of net A (the intermediate layers were initialised randomly). We did
  - **Anchor (Section 3.1 Training, training image size, `text`):**
    > using S = 256. To speed-up training of the S = 384 network, it was initialised with the weights
  - **Anchor (Section 3.1 Training, training image size, `text`):**
    > pre-trained with S = 256, and we used a smaller initial learning rate of 10−3.
  - **Anchor (Section 3.1 Training, multi-scale training, `text`):**
    > multi-scale models by fine-tuning all layers of a single-scale model with the same configuration,
  - **Anchor (Section 3.1 Training, multi-scale training, `text`):**
    > pre-trained with fixed S = 384.

### [MEDIUM] LRN conclusion rests on one 0.1-point single run and is then applied to deeper networks (`tkt_8853559fcb8f`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Network A and network A-LRN differ by only 0.1 percentage points on both measures in Table 3 (top-1 error 29.6% versus 29.7%; top-5 error 10.4% versus 10.5%) on the 50,000-image validation set. A simple binomial calculation gives a standard error of about 0.20 percentage points for a top-1 rate near 29.6%, and about 0.29 points for the difference of two independent rates, so a 0.1-point gap from a single training run is well within ordinary variation (a paired test on the same images could be sharper, but the paper reports neither paired counts nor repeated runs). The paper nevertheless drops this normalisation for all deeper networks B-E without testing it at those depths. The results are consistent with no benefit for network A, but they do not firmly prove no benefit at any depth.

**Evidence Anchors:**
- **Location:** Section 4.1 Single Scale Evaluation, LRN paragraph (`text`)
> First, we note that using local response normalisation (A-LRN network) does not improve on the
- **Location:** Section 4.1 Single Scale Evaluation (`text`)
> model A without any normalisation layers. We thus do not employ normalisation in the deeper
- **Location:** Section 4.1 Single Scale Evaluation (`text`)
> architectures (B–E).
- **Location:** Section 4 Classification Experiments, Dataset paragraph (`text`)
> validation (50K images)
- **Location:** Section 4.1, Table 3 caption (`table`)
> Table 3: ConvNet performance at a single test scale.

**Math / Logic Trace:**

Table 3: A top-1/top-5 = 29.6/10.4, A-LRN = 29.7/10.5, differences = +0.1/+0.1 pp on n=50,000. Binomial SE for p=0.296 is sqrt(0.296*0.704/50000)=0.204 pp; for p=0.104 it is 0.137 pp. The unpaired difference SEs are sqrt(2) times these, about 0.289 pp (top-1) and 0.193 pp (top-5), giving difference/SE ratios of about 0.35 and 0.52. This is a benchmark, not an exact paired test: the exact paired precision needs the discordant-image counts (one model right, the other wrong), which are not reported, and training-run variation is not reported either. The evidential point stands: a single 0.1 pp gap, extrapolated from the 11-layer A pair to B-E, cannot support a firm general conclusion.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Network A and network A-LRN differ by only 0.1 percentage points on both measures in Table 3 (top-1 error 29.6% versus 29.7%; top-5 error 10.4% versus 10.5%) on the 50,000-image validation set. A simple binomial calculation gives a standard error of about 0.20 percentage points for a top-1 rate near 29.6%, and about 0.29 points for the difference of two independent rates, so a 0.1-point gap from a single training run is well within ordinary variation (a paired test on the same images could be sharper, but the paper reports neither paired counts nor repeated runs). The paper nevertheless drops this normalisation for all deeper networks B-E without testing it at those depths. The results are consistent with no benefit for network A, but they do not firmly prove no benefit at any depth.
  - **Anchor (Section 4.1 Single Scale Evaluation, LRN paragraph, `text`):**
    > First, we note that using local response normalisation (A-LRN network) does not improve on the
  - **Anchor (Section 4.1 Single Scale Evaluation, `text`):**
    > model A without any normalisation layers. We thus do not employ normalisation in the deeper
  - **Anchor (Section 4.1 Single Scale Evaluation, `text`):**
    > architectures (B–E).
  - **Anchor (Section 4 Classification Experiments, Dataset paragraph, `text`):**
    > validation (50K images)
  - **Anchor (Section 4.1, Table 3 caption, `table`):**
    > Table 3: ConvNet performance at a single test scale.

### [MEDIUM] Shallow-versus-deep 5x5/3x3 comparison is unverifiable: no centre-crop baseline and ambiguous '7%' (`tkt_2607dcb93f31`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The only direct shallow-versus-deep test reported replaces network B's paired 3x3 layers with five 5x5 layers and states that the shallow network's top-1 error was 7% higher than B's on a centre crop. The paper never reports B's centre-crop error, the shallow network's error, its top-5 error, or its training details in a table, and centre-crop testing differs from the dense testing used in Tables 3 and 4. The phrase '7% higher' is also ambiguous between 7 percentage points and 7% in relative terms, which differ by about 5 points if illustratively applied to B's tabulated dense value of 28.7% (itself a different protocol). This sentence therefore cannot be checked from the paper and cannot by itself confirm that deep small filters beat shallow large filters, although the separate C-versus-D comparison in Table 3 does support 3x3 over 1x1 layers at 16 layers.

**Evidence Anchors:**
- **Location:** Section 4.1 Single Scale Evaluation, shallow-network paragraph (`text`)
> The top-1 error of the shallow net was measured to be 7% higher than that
- **Location:** Section 4.1 Single Scale Evaluation (`text`)
> of B (on a center crop), which confirms that a deep net with small filters outperforms a shallow net
- **Location:** Section 4.1 Single Scale Evaluation (`text`)
> with larger filters.
- **Location:** Section 4.1, Table 3 caption (`table`)
> Table 3: ConvNet performance at a single test scale.

**Math / Logic Trace:**

Network B has 10 convolutional layers in Table 1, so replacing pairs gives 5 layers of 5x5, matching the text; that part checks. The quantitative claim does not: neither B's centre-crop top-1 error nor the shallow net's top-1 error is printed anywhere in Tables 1-7, and Table 3's B value (28.7% top-1) uses dense single-scale evaluation, not a centre crop. Illustrative arithmetic on 28.7% shows the unit ambiguity alone: relative reading 28.7 x 1.07 = 30.7%; percentage-point reading 28.7 + 7 = 35.7%; the readings differ by 5.0 pp. Without the baseline, protocol match, training details, and units, '7% higher' is an unverifiable assertion rather than tabulated evidence.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The only direct shallow-versus-deep test reported replaces network B's paired 3x3 layers with five 5x5 layers and states that the shallow network's top-1 error was 7% higher than B's on a centre crop. The paper never reports B's centre-crop error, the shallow network's error, its top-5 error, or its training details in a table, and centre-crop testing differs from the dense testing used in Tables 3 and 4. The phrase '7% higher' is also ambiguous between 7 percentage points and 7% in relative terms, which differ by about 5 points if illustratively applied to B's tabulated dense value of 28.7% (itself a different protocol). This sentence therefore cannot be checked from the paper and cannot by itself confirm that deep small filters beat shallow large filters, although the separate C-versus-D comparison in Table 3 does support 3x3 over 1x1 layers at 16 layers.
  - **Anchor (Section 4.1 Single Scale Evaluation, shallow-network paragraph, `text`):**
    > The top-1 error of the shallow net was measured to be 7% higher than that
  - **Anchor (Section 4.1 Single Scale Evaluation, `text`):**
    > of B (on a center crop), which confirms that a deep net with small filters outperforms a shallow net
  - **Anchor (Section 4.1 Single Scale Evaluation, `text`):**
    > with larger filters.
  - **Anchor (Section 4.1, Table 3 caption, `table`):**
    > Table 3: ConvNet performance at a single test scale.

### [LOW] Text attaches 7.3% and 7.1% to the wrong kind of result (ensemble/single, test/validation) (`tkt_a74710d0183b`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** After Table 4, which reports validation errors only, the text says that on the test set configuration E achieves a 7.3% top-5 error. In Tables 6 and 7, however, 7.3% is tabulated as the seven-network ILSVRC submission result, while the tabulated single-network test result is 7.0% (Section 4.5 also calls 7.0% the single-network test error). Similarly, Section 4.4 says the best single model achieves 7.1% error, citing Table 5, in a paragraph about test errors; Table 5's 7.1% is a validation top-5 error, and that model's test error in Table 7 is 7.0%. The tables themselves contain the correct figures and the ranking is unchanged, but as published the text mislabels which result each percentage belongs to (or relies on a separate test run that is never tabulated).

**Evidence Anchors:**
- **Location:** Section 4.2 Multi-Scale Evaluation, paragraph after Table 4 (`text`)
> top-1/top-5 error (highlighted in bold in Table 4). On the test set, the configuration E achieves 7.3%
- **Location:** Section 4.4 ConvNet Fusion (`text`)
> layers rather than all layers). The resulting ensemble of 7 networks has 7.3% ILSVRC test error.
- **Location:** Section 4.4 ConvNet Fusion, final sentence (`text`)
> achieves 7.1% error (model E, Table 5).
- **Location:** Section 4.3, Table 5 column heading (`table`)
> top-5 val. error (%)
- **Location:** Section 4.5 Comparison with the State of the Art (`text`)
> result (7.0% test error), outperforming a single GoogLeNet by 0.9%. Notably, we did not depart
- **Location:** Section 4.5, Table 7 row label (`table`)
> VGG (ILSVRC submission, 7 nets, dense eval.)

**Math / Logic Trace:**

Cross-check of the four printed values: Table 5, model E with multi-crop & dense: top-5 validation = 7.1%. Table 7, VGG 1 net multi-crop & dense: top-5 validation = 7.1%, top-5 test = 7.0%. Table 7, VGG ILSVRC submission (7 nets): top-5 test = 7.3%; Table 6 gives the same 7.3% for the 7-network submission and 7.0% for the post-submission 2-network dense ensemble. Hence the only tabulated 7.3% test results are seven-network ensembles, the only tabulated single-network test result is 7.0%, and the 7.1% cited from Table 5 is a validation figure. Section 4.2's single-configuration-E attribution of 7.3% on the test set is therefore not reconciled by any table in Sections 4.2-4.5.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** After Table 4, which reports validation errors only, the text says that on the test set configuration E achieves a 7.3% top-5 error. In Tables 6 and 7, however, 7.3% is tabulated as the seven-network ILSVRC submission result, while the tabulated single-network test result is 7.0% (Section 4.5 also calls 7.0% the single-network test error). Similarly, Section 4.4 says the best single model achieves 7.1% error, citing Table 5, in a paragraph about test errors; Table 5's 7.1% is a validation top-5 error, and that model's test error in Table 7 is 7.0%. The tables themselves contain the correct figures and the ranking is unchanged, but as published the text mislabels which result each percentage belongs to (or relies on a separate test run that is never tabulated).
  - **Anchor (Section 4.2 Multi-Scale Evaluation, paragraph after Table 4, `text`):**
    > top-1/top-5 error (highlighted in bold in Table 4). On the test set, the configuration E achieves 7.3%
  - **Anchor (Section 4.4 ConvNet Fusion, `text`):**
    > layers rather than all layers). The resulting ensemble of 7 networks has 7.3% ILSVRC test error.
  - **Anchor (Section 4.4 ConvNet Fusion, final sentence, `text`):**
    > achieves 7.1% error (model E, Table 5).
  - **Anchor (Section 4.3, Table 5 column heading, `table`):**
    > top-5 val. error (%)
  - **Anchor (Section 4.5 Comparison with the State of the Art, `text`):**
    > result (7.0% test error), outperforming a single GoogLeNet by 0.9%. Notably, we did not depart
  - **Anchor (Section 4.5, Table 7 row label, `table`):**
    > VGG (ILSVRC submission, 7 nets, dense eval.)


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
