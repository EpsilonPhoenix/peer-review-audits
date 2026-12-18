# Audit Report: Time Series Forecasting With Deep Learning: A Survey

## Executive Summary

- **Paper ID:** `arxiv_2004_13408_25c18469e8`
- **Status:** `in_review`
- **Authors:** Bryan Lim, Stefan Zohren
- **Year:** 2020
- **Venue:** Philosophical Transactions of the Royal Society A Mathematical Physical and Engineering Sciences
- **Discipline:** Physical Sciences
- **DOI:** `10.1098/rsta.2020.0209`
- **arXiv ID:** `2004.13408`
- **Paper Type:** `review_survey`
- **Identification Strategy:** none - narrative survey with no original empirical identification strategy, dataset, or estimation
- **Generated At:** 2026-12-18 00:15:38 UTC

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

- **`C1`** [Abstract and Introduction]: Deep-learning time-series forecasting can be surveyed around common encoder-decoder designs for one-step-ahead and multi-horizon forecasting, describing how each model incorporates temporal information into predictions.
  > we survey common encoder and decoder designs used in both one-step-ahead and multi-horizon time series forecasting -- describing how temporal information is incorporated into predictions by each model
- **`C2`** [Deep Learning Architectures for Time Series Forecasting - Convolutional Neural Networks]: Causal temporal CNNs are time-invariant, limited to a defined lookback/receptive field, FIR-like; a single linear causal CNN layer is equivalent to an autoregressive model, and dilated convolutions extend the usable history efficiently.
  > It is worth noting that a single causal CNN layer with a linear activation function is equivalent to an auto-regressive (AR) model.
- **`C3`** [Deep Learning Architectures for Time Series Forecasting - Attention Mechanisms]: Attention mechanisms benefit time-series forecasting, improving long-term dependency handling and performing better than comparable recurrent networks in cited work, and can attend directly to significant past events or regime-specific patterns.
  > Recent work has also demonstrated the benefits of using attention mechanisms in time series forecasting applications, with improved performance over comparable recurrent networks \cite{JDLstm,LiTransformer,tft}.
- **`C4`** [Multi-horizon Forecasting Models - Iterative Methods and Direct Methods]: Iterative multi-horizon deep-learning methods can accumulate error over longer horizons by recursively feeding predictions, whereas direct sequence-to-sequence methods produce forecasts directly using all available inputs and alleviate those issues.
  > the recursive structure of iterative methods can potentially lead to large error accumulations over longer forecasting horizons
- **`C5`** [Incorporating Domain Knowledge with Hybrid Models; also Abstract and Conclusions]: Hybrid models combining well-studied statistical time-series models with deep-learning components improve over pure statistical or pure machine-learning methods in a variety of applications, exemplified by ES-RNN, described as the M4 competition winner.
  > A recent trend in deep learning has been in developing hybrid models which address these limitations, demonstrating improved performance over pure statistical or machine learning models in a variety of applications \cite{esrnn,DSSM,dmns,hybrid_weather_climate_ex}.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [HIGH] Attention weight size is treated as importance despite value-vector confounding (`tkt_78320ff6a25f`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The interpretability section says attention weights constrained to sum to one can be read as relative importance, and that larger weights indicate which past time points were most significant. That reading ignores the size of the values being averaged and any later processing. A past moment receiving 90% of the attention but carrying a tiny value can affect the output far less than a moment receiving 10% of the attention with a large value, and quite different attention patterns can produce the same output when values are similar. The size of an attention weight alone therefore does not establish how important that moment was for the prediction.

**Evidence Anchors:**
- **Location:** Interpretability With Time Series Data, paragraph on inherent interpretability with attention weights (`text`)
> An analysis of attention weights can then be used to understand the relative importance of features at each time step.
- **Location:** Interpretability With Time Series Data, discussion of instance-wise attention studies (`text`)
> where the authors used specific examples to show how the magnitudes of $\alpha(t, \tau)$ can indicate which time points were most significant for predictions.
- **Location:** Attention Mechanisms, equation defining the attention output as a sum of weights times values (`text`)
> \bm{h}_t = \sum_{\tau=0}^k\alpha(\bm{\kappa}_t, \bm{q}_\tau) \bm{v}_{t-\tau},

**Math / Logic Trace:**

The paper defines the attention output as h_t = sum_tau alpha(t,tau) * v_(t-tau). Summing to one makes this a convex combination, but the contribution of a time point is alpha * v, not alpha alone, and downstream layers can rescale it further. Counterexample 1 in the verification script: alpha = [0.9, 0.1] and values = [0.1, 10.0] give contributions [0.09, 1.0], so the largest attention weight corresponds to the smallest contribution. Counterexample 2: with identical values [5.0, 5.0], alpha [0.9, 0.1] and alpha [0.1, 0.9] both give output 5.0, so opposite importance rankings are compatible with the same prediction. Hence alpha magnitude does not in general identify relative importance or significance; value magnitudes, downstream sensitivity and ablation checks would be needed, and no such caveat is given.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The interpretability section says attention weights constrained to sum to one can be read as relative importance, and that larger weights indicate which past time points were most significant. That reading ignores the size of the values being averaged and any later processing. A past moment receiving 90% of the attention but carrying a tiny value can affect the output far less than a moment receiving 10% of the attention with a large value, and quite different attention patterns can produce the same output when values are similar. The size of an attention weight alone therefore does not establish how important that moment was for the prediction.
  - **Anchor (Interpretability With Time Series Data, paragraph on inherent interpretability with attention weights, `text`):**
    > An analysis of attention weights can then be used to understand the relative importance of features at each time step.
  - **Anchor (Interpretability With Time Series Data, discussion of instance-wise attention studies, `text`):**
    > where the authors used specific examples to show how the magnitudes of $\alpha(t, \tau)$ can indicate which time points were most significant for predictions.
  - **Anchor (Attention Mechanisms, equation defining the attention output as a sum of weights times values, `text`):**
    > \bm{h}_t = \sum_{\tau=0}^k\alpha(\bm{\kappa}_t, \bm{q}_\tau) \bm{v}_{t-\tau},
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. The full decision-support section (and Conclusions) contains no caveat that attention magnitude must be read together with value magnitudes and downstream processing. The paper presents sum-to-one weights as licensing a relative-importance/significance reading, while its own equation defines the output as a weighted sum of values. I reran the reviewer's standalone counterexample: alpha=[0.9,0.1] with values=[0.1,10.0] gives contributions [0.09,1.0], so the largest weight has the smallest contribution, and with identical values opposite weight patterns give the same output 5.0. The hedged wording 'can' does not cure the general inference drawn from summing to one. Consensus flaw, major.
  - **Anchor (Interpretability With Time Series Data, paragraph on inherent interpretability with attention weights, `text`):**
    > An analysis of attention weights can then be used to understand the relative importance of features at each time step.
  - **Anchor (Interpretability With Time Series Data, discussion of instance-wise attention studies, `text`):**
    > where the authors used specific examples to show how the magnitudes of $\alpha(t, \tau)$ can indicate which time points were most significant for predictions.
  - **Anchor (Attention Mechanisms, equation defining the attention output as a sum of weights times values, `text`):**
    > \bm{h}_t = \sum_{\tau=0}^k\alpha(\bm{\kappa}_t, \bm{q}_\tau) \bm{v}_{t-\tau},

### [HIGH] Counterfactual forecasts are described as unbiased without the conditions that make causal claims possible (`tkt_d7d10d643022`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The counterfactual section describes a weighting method as learning unbiased predictions and presents model-based and balanced-representation methods as ways to adjust for time-dependent confounding, while never stating the conditions those methods need: all confounders must be measured over time, every treatment path considered must actually be possible for cases like the one being predicted, and the fitted models must be adequate. If an unmeasured factor such as disease severity affects both treatment and outcome, weighting or modelling the observed history alone can remain badly biased. Readers are invited to compare actions for decision-making without being warned when the comparison is not identified.

**Evidence Anchors:**
- **Location:** Counterfactual Predictions & Causal Inference Over Time, description of the weighting approach (`text`)
> using one set of networks to estimate treatment application probabilities, and a sequence-to-sequence model to learn unbiased predictions.
- **Location:** Counterfactual Predictions & Causal Inference Over Time, opening of the methods discussion (`text`)
> Recently, several methods have emerged to train deep neural networks while adjusting for time-dependent confounding, based on extensions of statistical techniques and the design of new loss functions.
- **Location:** Counterfactual Predictions & Causal Inference Over Time, introductory paragraph on scenario analysis (`text`)
> allowing users to evaluate how different sets of actions can impact target trajectories.

**Math / Logic Trace:**

Inverse-probability weighting and G-computation identify counterfactual means only under sequential exchangeability given measured history (no unmeasured confounding), positivity for the treatment paths being compared, consistency, and adequate modelling; none of these conditions is stated anywhere in the counterfactual section. Exact-enumeration counterexample in the verification script: an unmeasured U with P(U=1)=0.5 affects treatment (P(A=1|U=1)=0.9, P(A=1|U=0)=0.1) and outcome Y=A+5U, so the true effect is 1.0. Because U is unmeasured, the propensity estimable from observed data is the constant 0.5, IPTW weights are constant, and the IPTW estimate is 5.0, a bias of 4.0. The unconditional wording 'learn unbiased predictions' is therefore false as stated; unbiasedness is conditional on assumptions the section omits.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The counterfactual section describes a weighting method as learning unbiased predictions and presents model-based and balanced-representation methods as ways to adjust for time-dependent confounding, while never stating the conditions those methods need: all confounders must be measured over time, every treatment path considered must actually be possible for cases like the one being predicted, and the fitted models must be adequate. If an unmeasured factor such as disease severity affects both treatment and outcome, weighting or modelling the observed history alone can remain badly biased. Readers are invited to compare actions for decision-making without being warned when the comparison is not identified.
  - **Anchor (Counterfactual Predictions & Causal Inference Over Time, description of the weighting approach, `text`):**
    > using one set of networks to estimate treatment application probabilities, and a sequence-to-sequence model to learn unbiased predictions.
  - **Anchor (Counterfactual Predictions & Causal Inference Over Time, opening of the methods discussion, `text`):**
    > Recently, several methods have emerged to train deep neural networks while adjusting for time-dependent confounding, based on extensions of statistical techniques and the design of new loss functions.
  - **Anchor (Counterfactual Predictions & Causal Inference Over Time, introductory paragraph on scenario analysis, `text`):**
    > allowing users to evaluate how different sets of actions can impact target trajectories.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified after checking the whole counterfactual section and Conclusions for any qualifications. The paper warns only that failing to adjust for time-dependent confounders can bias results and describes methods as adjusting for such confounding and learning 'unbiased predictions', but never states the identifying conditions: sequential exchangeability given measured history (no unmeasured confounding), positivity for the compared treatment paths, consistency, and adequate modelling. I reran the exact-enumeration counterexample: with unmeasured U (P=0.5 each), P(A=1|U=1)=0.9, P(A=1|U=0)=0.1 and Y=A+5U, the true effect is 1.0 while the only observable (constant) propensity gives an IPTW estimate of 5.0, bias 4.0. Unbiasedness as stated is therefore conditional on omitted assumptions. Consensus flaw, major.
  - **Anchor (Counterfactual Predictions & Causal Inference Over Time, description of the weighting approach, `text`):**
    > using one set of networks to estimate treatment application probabilities, and a sequence-to-sequence model to learn unbiased predictions.
  - **Anchor (Counterfactual Predictions & Causal Inference Over Time, opening of the methods discussion, `text`):**
    > Recently, several methods have emerged to train deep neural networks while adjusting for time-dependent confounding, based on extensions of statistical techniques and the design of new loss functions.
  - **Anchor (Counterfactual Predictions & Causal Inference Over Time, introductory paragraph on scenario analysis, `text`):**
    > allowing users to evaluate how different sets of actions can impact target trajectories.

### [LOW] Influence functions are misclassified as input-feature attribution (`tkt_5d4160a165aa`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The interpretability section groups saliency maps and influence functions together as gradient methods that determine which input features have the greatest impact on loss functions. Saliency maps do score input features, but influence functions score training examples: they estimate how upweighting or removing a particular training case would change the fitted parameters or a test loss. Treating an influence score as a feature-importance score misdirects anyone trying to explain a single prediction in terms of its inputs.

**Evidence Anchors:**
- **Location:** Interpretability With Time Series Data, paragraph on post-hoc interpretability techniques (`text`)
> Next, gradient-based method -- such as saliency maps \cite{saliency_maps, saliency_ts} and influence functions \cite{influence_functions} -- have been proposed, which analyse network gradients to determine which input features have the greatest impact on loss functions.

**Math / Logic Trace:**

Saliency is a derivative with respect to the inputs of one prediction, e.g. d f(x)/d x, so its unit is an input feature. The influence function for training point i on a test loss is -g_test^T H^-1 g_i, where g_i is the loss gradient of training point i, g_test is the test-loss gradient and H is the parameter Hessian, so its unit is a training example. The verification script computes both for a toy model f=theta*x with theta=0.5: saliency is the single per-feature value 0.5, while the two training points (same input x=1, labels 2 and -2) receive different influence scores, -0.375 and 0.625. One method cannot be redescribed as the other without changing what is being scored.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The interpretability section groups saliency maps and influence functions together as gradient methods that determine which input features have the greatest impact on loss functions. Saliency maps do score input features, but influence functions score training examples: they estimate how upweighting or removing a particular training case would change the fitted parameters or a test loss. Treating an influence score as a feature-importance score misdirects anyone trying to explain a single prediction in terms of its inputs.
  - **Anchor (Interpretability With Time Series Data, paragraph on post-hoc interpretability techniques, `text`):**
    > Next, gradient-based method -- such as saliency maps \cite{saliency_maps, saliency_ts} and influence functions \cite{influence_functions} -- have been proposed, which analyse network gradients to determine which input features have the greatest impact on loss functions.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. The sentence groups saliency maps and influence functions as gradient methods that determine which input features have the greatest impact. Saliency scores input features of a prediction, whereas an influence function scores a training example by its effect (via parameter gradients and the Hessian) on fitted parameters or a test loss. The broader earlier phrase about 'features or examples' does not correct this specific sentence. I reran the toy calculation: saliency df/dx is the single per-feature value 0.5, while two training points with the same input x=1 but labels 2 and -2 receive different per-example influences -0.375 and 0.625. Consensus flaw, minor.
  - **Anchor (Interpretability With Time Series Data, paragraph on post-hoc interpretability techniques, `text`):**
    > Next, gradient-based method -- such as saliency maps \cite{saliency_maps, saliency_ts} and influence functions \cite{influence_functions} -- have been proposed, which analyse network gradients to determine which input features have the greatest impact on loss functions.
  - **Anchor (Interpretability With Time Series Data, paragraph on post-hoc interpretability techniques, `text`):**
    > Post-hoc interpretable models are developed to interpret trained networks, and helping to identify important features or examples without modifying the original weights.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (3)

### [HIGH] Dilated convolution summation limit prevents dilation from widening the receptive field (`tkt_b49d6cc541cf`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The survey first writes an ordinary causal filter as a sum over steps tau = 0 to k, reaching k steps into the past. Its dilated version then changes the upper limit to floor(k/d) at the same time as it spaces the steps out by a factor d. Spacing the steps more makes each step reach further, but shrinking the number of steps by the same factor cancels that out: the furthest past input a layer can use never exceeds k steps back, and in a two-tap filter it collapses to the current input alone. That contradicts the surrounding text, which says dilation extends the usable history efficiently and, for WaveNet, reaches 2^l time steps. A correct dilated convolution keeps the number of filter taps fixed and lets the spacing grow, so the reach does grow. This is classified major rather than critical because the survey's overall taxonomy survives, but the printed equation undermines the mechanism claimed for dilated convolutions.

**Evidence Anchors:**
- **Location:** Convolutional Neural Networks section (`text`)
> \left(\bm{W} * \bm{h} \right) (l, t) &= \sum_{\tau=0}^{k} \bm{W}(l, \tau) \bm{h}_{t-\tau}^{l},
- **Location:** Convolutional Neural Networks section (`text`)
> \left(\bm{W} * \bm{h} \right) (l, t, d_l) &= \sum_{\tau=0}^{\lfloor k/d_l \rfloor } \bm{W}(l, \tau) \bm{h}_{t-d_l\tau }^{l},
- **Location:** Convolutional Neural Networks section (`text`)
> allowing for more history to be used in an efficient manner.
- **Location:** Convolutional Neural Networks section (`text`)
> allowing for $2^l$ time steps to be used at layer $l$ as shown in Figure \ref{fig:cnn}.

**Math / Logic Trace:**

Printed dilated sum: tau = 0..floor(k/d_l), offsets d_l*tau. The largest offset is d_l*floor(k/d_l) <= k for every dilation d_l, while the tap count floor(k/d_l)+1 decreases as d_l grows. Concrete recomputation: k=8 gives offsets [0..8] at d=1 (9 taps), [0,2,4,6,8] at d=2, [0,4,8] at d=4 and [0,8] at d=8 -- the reach stays 8. In the survey's own tau=0..k notation a two-tap WaveNet-style filter has k=1, so d=2 gives floor(1/2)=0: a single tap at offset 0, which aggregates nothing and cannot yield 2^l reachable steps. The standard form sum_{tau=0}^{K-1} W(tau) h_{t-d*tau} fixes the tap count K and has largest offset d*(K-1), which grows with d (two fixed taps: offsets [0,1], [0,2], [0,4], [0,8] for d=1,2,4,8). The printed formula therefore does not follow from, and contradicts, the extension and WaveNet claims around it. The accompanying standalone script recomputes all of these offset sets directly from the printed formula.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The survey first writes an ordinary causal filter as a sum over steps tau = 0 to k, reaching k steps into the past. Its dilated version then changes the upper limit to floor(k/d) at the same time as it spaces the steps out by a factor d. Spacing the steps more makes each step reach further, but shrinking the number of steps by the same factor cancels that out: the furthest past input a layer can use never exceeds k steps back, and in a two-tap filter it collapses to the current input alone. That contradicts the surrounding text, which says dilation extends the usable history efficiently and, for WaveNet, reaches 2^l time steps. A correct dilated convolution keeps the number of filter taps fixed and lets the spacing grow, so the reach does grow. This is classified major rather than critical because the survey's overall taxonomy survives, but the printed equation undermines the mechanism claimed for dilated convolutions.
  - **Anchor (Convolutional Neural Networks section, `text`):**
    > \left(\bm{W} * \bm{h} \right) (l, t) &= \sum_{\tau=0}^{k} \bm{W}(l, \tau) \bm{h}_{t-\tau}^{l},
  - **Anchor (Convolutional Neural Networks section, `text`):**
    > \left(\bm{W} * \bm{h} \right) (l, t, d_l) &= \sum_{\tau=0}^{\lfloor k/d_l \rfloor } \bm{W}(l, \tau) \bm{h}_{t-d_l\tau }^{l},
  - **Anchor (Convolutional Neural Networks section, `text`):**
    > allowing for more history to be used in an efficient manner.
  - **Anchor (Convolutional Neural Networks section, `text`):**
    > allowing for $2^l$ time steps to be used at layer $l$ as shown in Figure \ref{fig:cnn}.

### [HIGH] Attention equations pair retrieved values with features from the wrong times (`tkt_fe02febf4e1c`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Attention at time t should compare one current query against features from each past time in the look-back window, and retrieve the value belonging to that same past time. The printed general equation instead pairs a fixed feature kappa_t with features q_tau and retrieves values v_{t-tau}. Because the survey itself later indexes these past features by absolute time (it writes q_t), q_tau is the feature at absolute time tau -- for a late forecast time that is near the start of the series, not in the recent look-back window -- while the retrieved value v_{t-tau} comes from a recent time. The key and query roles are also reversed relative to the survey's own description of attention as a key-value lookup based on a given query: the feature that matches each past value should be the key at t-tau, and the fixed current feature should be the query. The worked example has the same index problem: its score eta_t has no tau index on the left but depends on q_tau on the right, even though the attention weights it feeds are a vector with one entry per tau. This distorts the mechanism presented for attention, although it does not by itself falsify the cited-work claim that attention implementations can help.

**Evidence Anchors:**
- **Location:** Attention Mechanisms section (`text`)
> \bm{h}_t = \sum_{\tau=0}^k\alpha(\bm{\kappa}_t, \bm{q}_\tau) \bm{v}_{t-\tau},
- **Location:** Attention Mechanisms section (`text`)
> Where the key $\bm{\kappa}_t$, query $\bm{q}_\tau$ and value $\bm{v}_{t-\tau}$ are intermediate features produced at different time steps by lower levels of the network.
- **Location:** Attention Mechanisms section (`text`)
> \bm{\eta}_t &= \mathbf{W}_{\eta_1} tanh(\mathbf{W}_{\eta_2} \bm{\kappa}_{t-1} + \mathbf{W}_{\eta_3} \bm{q}_\tau + \bm{b}_\eta),
- **Location:** Attention Mechanisms section (`text`)
> where $\bm{\alpha}(t) = [\alpha(t,0), \dots \alpha(t,k)]$ is a vector of attention weights, $\bm{\kappa}_{t-1}, \bm{q}_t$ are outputs from LSTM encoders used for feature extraction, and $softmax(.)$ is the softmax activation function.

**Math / Logic Trace:**

A consistent triplet at lag tau is (query at t, key at t-tau, value at t-tau). The printed equation uses (kappa_t fixed, q_tau, v_{t-tau}): the varying feature paired with the score is indexed tau alone, the retrieved value is indexed t-tau, and the fixed current feature is called the key. With the survey's absolute-time indexing for these features (q_t in the following paragraph), a concrete case t=100, k=10 gives query times {0,...,10} but value times {90,...,100}; the two sets are disjoint, so every score is computed from a feature outside the look-back window while retrieving a value inside it. The same holds whenever t > 2k. In the example equation, eta_t as printed is a single object with no tau index, yet its right side changes with tau and must supply k+1 distinct scores for the vector alpha(t) of length k+1; the score therefore needs a tau index, eta_{t,tau} (equivalently one score per past position t-tau). The standalone script recomputes the index sets and the per-tau scores for t=100, k=10.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Attention at time t should compare one current query against features from each past time in the look-back window, and retrieve the value belonging to that same past time. The printed general equation instead pairs a fixed feature kappa_t with features q_tau and retrieves values v_{t-tau}. Because the survey itself later indexes these past features by absolute time (it writes q_t), q_tau is the feature at absolute time tau -- for a late forecast time that is near the start of the series, not in the recent look-back window -- while the retrieved value v_{t-tau} comes from a recent time. The key and query roles are also reversed relative to the survey's own description of attention as a key-value lookup based on a given query: the feature that matches each past value should be the key at t-tau, and the fixed current feature should be the query. The worked example has the same index problem: its score eta_t has no tau index on the left but depends on q_tau on the right, even though the attention weights it feeds are a vector with one entry per tau. This distorts the mechanism presented for attention, although it does not by itself falsify the cited-work claim that attention implementations can help.
  - **Anchor (Attention Mechanisms section, `text`):**
    > \bm{h}_t = \sum_{\tau=0}^k\alpha(\bm{\kappa}_t, \bm{q}_\tau) \bm{v}_{t-\tau},
  - **Anchor (Attention Mechanisms section, `text`):**
    > Where the key $\bm{\kappa}_t$, query $\bm{q}_\tau$ and value $\bm{v}_{t-\tau}$ are intermediate features produced at different time steps by lower levels of the network.
  - **Anchor (Attention Mechanisms section, `text`):**
    > \bm{\eta}_t &= \mathbf{W}_{\eta_1} tanh(\mathbf{W}_{\eta_2} \bm{\kappa}_{t-1} + \mathbf{W}_{\eta_3} \bm{q}_\tau + \bm{b}_\eta),
  - **Anchor (Attention Mechanisms section, `text`):**
    > where $\bm{\alpha}(t) = [\alpha(t,0), \dots \alpha(t,k)]$ is a vector of attention weights, $\bm{\kappa}_{t-1}, \bm{q}_t$ are outputs from LSTM encoders used for feature extraction, and $softmax(.)$ is the softmax activation function.

### [MEDIUM] Binary cross-entropy as printed has the wrong sign outside the sum and rewards false alarms (`tkt_07a72fdc6900`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The survey names binary cross-entropy as the training loss for binary targets, but the printed formula places its second term outside both the summation and the leading minus sign, with a dangling time index. Read literally, when the event did not occur (label 0) the loss becomes negative and is made smaller by predicting that the event is almost certain -- the opposite of what training should do. The correct formula puts both terms inside one negated average over time. This is classified minor because it is a single localized equation, the correct loss is named in the text, and this survey reports no original experiment trained with the printed formula; but anyone implementing the formula exactly as written would train the network to raise false alarms.

**Evidence Anchors:**
- **Location:** Outputs and Loss Functions section, Point Estimates paragraph (`text`)
> networks are trained using binary cross-entropy and mean square error loss functions respectively:
- **Location:** Outputs and Loss Functions section, Point Estimates paragraph (`text`)
> \mathcal{L}_{classification} &= -\frac{1}{T} \sum_{t=1}^T y_t \log(\hat{y}_t) + (1-y_t) \log(1-\hat{y}_t)

**Math / Logic Trace:**

As typeset, sum_{t=1}^T and the minus sign bind only to y_t*log(yhat_t); the term (1-y_t)*log(1-yhat_t) is added, is not averaged, and still refers to t after the sum has closed. Correct binary cross-entropy is -(1/T)*sum_t [y_t*log(yhat_t) + (1-y_t)*log(1-yhat_t)], which is always non-negative. Literal evaluation at T=1: for label 0 and prediction 0.9 the printed expression gives -2.302585 versus the correct 2.302585; for label 0 and prediction 0.1 it gives -0.105361 versus the correct 0.105361. Minimizing the printed version therefore prefers predicting 0.9 when nothing happened, and the printed loss takes impossible negative values. Labels 1 are unaffected, which is why the sign error is easy to miss. The standalone script recomputes all four cases.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The survey names binary cross-entropy as the training loss for binary targets, but the printed formula places its second term outside both the summation and the leading minus sign, with a dangling time index. Read literally, when the event did not occur (label 0) the loss becomes negative and is made smaller by predicting that the event is almost certain -- the opposite of what training should do. The correct formula puts both terms inside one negated average over time. This is classified minor because it is a single localized equation, the correct loss is named in the text, and this survey reports no original experiment trained with the printed formula; but anyone implementing the formula exactly as written would train the network to raise false alarms.
  - **Anchor (Outputs and Loss Functions section, Point Estimates paragraph, `text`):**
    > networks are trained using binary cross-entropy and mean square error loss functions respectively:
  - **Anchor (Outputs and Loss Functions section, Point Estimates paragraph, `text`):**
    > \mathcal{L}_{classification} &= -\frac{1}{T} \sum_{t=1}^T y_t \log(\hat{y}_t) + (1-y_t) \log(1-\hat{y}_t)


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
