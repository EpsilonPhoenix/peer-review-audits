# Audit Report: Counterfactual Explanations without Opening the Black Box: Automated Decisions and the GDPR

## Executive Summary

- **Paper ID:** `arxiv_1711_00399_bc9834edc5`
- **Status:** `completed`
- **Authors:** Sandra Wachter, Brent Mittelstadt, Chris Russell
- **Year:** 2017
- **Venue:** SSRN Electronic Journal
- **Discipline:** Physical Sciences
- **DOI:** `10.2139/ssrn.3063289`
- **arXiv ID:** `1711.00399`
- **Paper Type:** `theoretical_formal`
- **Identification Strategy:** None applicable - doctrinal legal/theoretical analysis with illustrative machine-learning optimisation examples; no causal identification strategy
- **Generated At:** 2026-12-18 00:40:27 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 5 total (5 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 6 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 6 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Section I Introduction (pp. 3-4); Section V.A (pp. 25-34); Conclusion (pp. 43-44)]: The GDPR does not create a legally binding right to explanation that requires disclosing a model's internal logic: Recital 71 is non-binding and Articles 13-15 require only a general, meaningful overview of intended processing rather than an explanation of a specific decision.
  > Although the GDPR’s “right to explanation” is not legally binding, it has nonetheless connected discussion of data protection law to the longstanding question of how algorithmic decisions can be explained
- **`C2`** [Section I Introduction (p. 4); Section V.C and Conclusion (pp. 42-44)]: Explanations for data subjects serve three aims - (1) understanding why a decision was reached, (2) contesting adverse decisions, and (3) learning what to change for a desired future outcome - but the GDPR offers little support for any of these aims, none of which requires explaining internal logic.
  > As we show, the GDPR offers little support to achieve any of these aims. However, none hinge on explaining the internal logic of automated decision-making systems.
- **`C3`** [Section III Generating Counterfactuals (pp. 16-18); Section III.B Pima example (pp. 20-21); Conclusion (p. 43)]: Counterfactual explanations can be computed for standard classifiers (including neural networks) by holding model weights fixed and optimising, with ADAM and multiple random restarts, for the closest point that reaches a target outcome, preferably using an L1 distance weighted by inverse median absolute deviation to obtain sparse, human-readable changes.
  > In practice, any optimiser capable of training the classifier under Equation 1 seems to work equally well, and we use ADAM62 for all experiments. As local minima are a concern, we initialise each run with different random values for x' and select as our counterfactual the best minimizer of Equation 2.
- **`C4`** [Section III.A LSAT Dataset (pp. 18-20), Tables 1-3] (Tables: Table 1 - Unnormalized L2, Table 2 - Normalised L2, Table 3 - Normalised L1): On the stripped-down LSAT fairness dataset (race, prior GPA, entrance-exam score; three-layer network with two 20-neuron hidden layers, 941 weights stated in the text), the distance metric determines whether counterfactuals are valid and sparse: unnormalised L2 yields fractional/negative race values and GPA distortion, whereas normalised L1 (hybrid, race clamped to 0/1) yields sparse changes, keeps GPA unchanged, and for Persons 3-4 includes changing race to 'white' to reach predicted score 0, revealing race dependence.
  > The algorithm now suggests always changing the race to ‘white’ as part of the counterfactual.
- **`C5`** [Section I Introduction (p. 5); Sections V.A-C (pp. 34-43); Conclusion (pp. 44-47)]: Controllers should provide unconditional counterfactual explanations - for positive and negative decisions regardless of solely-automated status or legal/significant effect - because they meet and exceed GDPR transparency duties while supporting understanding, contesting (including spotting inaccurate influential data), and future behaviour change, without disclosing internal logic, trade secrets, or other people's data, subject to limits on the number provided to prevent gaming.
  > These unconditional explanations should be given whenever requested, regardless of outcome

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 6)

### [HIGH] Post-decision counterfactuals cannot satisfy pre-processing notification duties (`tkt_f9f2c4f5838b`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper claims counterfactual explanations meet and exceed the notification duties in Articles 13 and 14. But it also says those notices must be given before processing and before automated decision-making starts, so the person can assess the risks in advance. A counterfactual needs a decision and a model output, so the paper proposes computing it at decision time or later from an archived model. That is too late to replace the before-processing notice. It can be a useful addition after a decision, but it cannot by itself do the notice job described in the paper.

**Evidence Anchors:**
- **Location:** Section V.A, Understanding through counterfactuals (`text`)
> Counterfactual explanations meet and exceed the aims and requirements
- **Location:** Section V.A (`text`)
> Each disclosure under Art. 13–14 must occur prior to data
- **Location:** Section V.A (`text`)
> decision-making, it is essential that information is provided before the
- **Location:** Section V.A (`text`)
> start, else the right not to be subject of an automated decision can never
- **Location:** Conclusion, implementation of unconditional explanations (`text`)
> counterfactuals either need to be computed automatically at the time a
- **Location:** Conclusion, implementation of unconditional explanations (`text`)
> decision is made, or a copy of the model archived to compute

**Math / Logic Trace:**

On the paper's own premises: (1) Article 13-14 disclosure must occur prior to processing and before automated decision-making starts, because information before the start is essential to assess risk and exercise the right not to be subject to such a decision. (2) A counterfactual for a specific decision can only be computed once that decision and model output exist; the paper therefore proposes computing it at decision time or archiving the model to compute it later. A notice that necessarily arrives at or after the decision cannot perform the before-processing function. The counterfactual can supplement later access and contesting, but the claim that it meets the Article 13-14 notification duties is overstated for a counterfactual alone.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper claims counterfactual explanations meet and exceed the notification duties in Articles 13 and 14. But it also says those notices must be given before processing and before automated decision-making starts, so the person can assess the risks in advance. A counterfactual needs a decision and a model output, so the paper proposes computing it at decision time or later from an archived model. That is too late to replace the before-processing notice. It can be a useful addition after a decision, but it cannot by itself do the notice job described in the paper.
  - **Anchor (Section V.A, Understanding through counterfactuals, `text`):**
    > Counterfactual explanations meet and exceed the aims and requirements
  - **Anchor (Section V.A, `text`):**
    > Each disclosure under Art. 13–14 must occur prior to data
  - **Anchor (Section V.A, `text`):**
    > decision-making, it is essential that information is provided before the
  - **Anchor (Section V.A, `text`):**
    > start, else the right not to be subject of an automated decision can never
  - **Anchor (Conclusion, implementation of unconditional explanations, `text`):**
    > counterfactuals either need to be computed automatically at the time a
  - **Anchor (Conclusion, implementation of unconditional explanations, `text`):**
    > decision is made, or a copy of the model archived to compute
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified on the paper's own premises after checking Sections V.A, the access subsection, footnotes, and the Conclusion. The paper says Article 13-14 disclosure must occur prior to processing and before automated decision-making starts, because information before the start is essential to assess risk and exercise the right not to be subject to such a decision. It distinguishes this from the anytime right of access, yet then states that counterfactual explanations meet and exceed the requirements of the notification duties in Articles 13 and 14. A specific counterfactual needs a decision and a model output, and the paper's own implementation is to compute it at decision time or archive the model to compute it later. That timing can supplement access and contesting, but a counterfactual alone cannot perform the before-processing notice function the paper describes. No footnote, appendix, or later passage resolves this timing contradiction.
  - **Anchor (Section V.A, Understanding through counterfactuals, `text`):**
    > Counterfactual explanations meet and exceed the aims and requirements
  - **Anchor (Section V.A, `text`):**
    > Each disclosure under Art. 13–14 must occur prior to data
  - **Anchor (Section V.A, `text`):**
    > decision-making, it is essential that information is provided before the
  - **Anchor (Section V.A, `text`):**
    > start, else the right not to be subject of an automated decision can never
  - **Anchor (Conclusion, implementation of unconditional explanations, `text`):**
    > counterfactuals either need to be computed automatically at the time a
  - **Anchor (Conclusion, implementation of unconditional explanations, `text`):**
    > decision is made, or a copy of the model archived to compute

### [HIGH] Gaming and trade-secret protection is conditional on limits the unconditional proposal does not specify (`tkt_fb9bd12ce3b4`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper says counterfactuals are less likely to reveal trade secrets or allow gaming only if reasonable limits are set on how many must be provided. Yet the recommendation is to give them whenever requested, provide a diverse set, and offer an access service that may compute them directly on request. No actual limit, rate, or access restriction is specified. Repeated examples from that service could teach someone where the decision boundary lies, so the safety claim is not established for the version actually proposed.

**Evidence Anchors:**
- **Location:** Conclusion (`text`)
> explanations should be given whenever requested, regardless of outcome
- **Location:** Conclusion, implementation options (`text`)
> a diverse set of counterfactual
- **Location:** Conclusion, auditing access proposal (`text`)
> provide individuals or third party auditors with access to “auditing
- **Location:** Conclusion, auditing access proposal (`text`)
> the service provider, and perhaps compute them directly via the API.
- **Location:** Conclusion, trade-secret and gaming caveat (`text`)
> Assuming reasonable limitations are set on the number of
- **Location:** Conclusion, trade-secret and gaming caveat (`text`)
> to provide information that reveals trade secrets or allows gaming of

**Math / Logic Trace:**

The safety conclusion is expressly conditional: counterfactuals are less likely to reveal trade secrets or allow gaming assuming reasonable limitations on the number provided. The operative recommendation, however, is unconditional whenever requested, includes a diverse set, and contemplates an auditing access service that may compute counterfactuals directly. No number cap, rate limit, query budget, authentication rule, or trusted-only restriction is specified; the paper leaves requirements for a sufficient set to future research. Therefore the conditional safety premise is not shown to hold for the unconditional, diverse-set, direct-access implementation as proposed. This is an underspecification and internal tension, not a claim that a single counterfactual always reveals a secret.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper says counterfactuals are less likely to reveal trade secrets or allow gaming only if reasonable limits are set on how many must be provided. Yet the recommendation is to give them whenever requested, provide a diverse set, and offer an access service that may compute them directly on request. No actual limit, rate, or access restriction is specified. Repeated examples from that service could teach someone where the decision boundary lies, so the safety claim is not established for the version actually proposed.
  - **Anchor (Conclusion, `text`):**
    > explanations should be given whenever requested, regardless of outcome
  - **Anchor (Conclusion, implementation options, `text`):**
    > a diverse set of counterfactual
  - **Anchor (Conclusion, auditing access proposal, `text`):**
    > provide individuals or third party auditors with access to “auditing
  - **Anchor (Conclusion, auditing access proposal, `text`):**
    > the service provider, and perhaps compute them directly via the API.
  - **Anchor (Conclusion, trade-secret and gaming caveat, `text`):**
    > Assuming reasonable limitations are set on the number of
  - **Anchor (Conclusion, trade-secret and gaming caveat, `text`):**
    > to provide information that reveals trade secrets or allows gaming of
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified after checking the Conclusion implementation options, the future-research passage, and earlier discussion of a sufficient set. The safety conclusion is expressly conditional on reasonable limitations being set on the number of counterfactuals provided. The operative recommendation, however, is to give explanations whenever requested, provide a diverse set, and offer auditing access that may compute counterfactuals directly via an API, with permissive terms for auditing. The paper specifies no number cap, rate limit, query budget, authentication rule, or trusted-only restriction, and leaves requirements for a sufficient and relevant set to future research. The conditional premise is therefore not shown to hold for the unconditional, diverse-set, direct-access version actually proposed. This confirms underspecification and internal tension, not that a single counterfactual always reveals a secret.
  - **Anchor (Conclusion, `text`):**
    > explanations should be given whenever requested, regardless of outcome
  - **Anchor (Conclusion, implementation options, `text`):**
    > a diverse set of counterfactual
  - **Anchor (Conclusion, auditing access proposal, `text`):**
    > provide individuals or third party auditors with access to “auditing
  - **Anchor (Conclusion, auditing access proposal, `text`):**
    > the service provider, and perhaps compute them directly via the API.
  - **Anchor (Conclusion, trade-secret and gaming caveat, `text`):**
    > Assuming reasonable limitations are set on the number of
  - **Anchor (Conclusion, trade-secret and gaming caveat, `text`):**
    > to provide information that reveals trade secrets or allows gaming of

### [MEDIUM] Stated LSAT network weight count (941) does not match the stated two-hidden-layer architecture (`tkt_8226d6f483f1`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section III.A describes the LSAT network as having three inputs (race, prior GPA and entrance-exam score), two hidden layers of 20 neurons feeding a final classifier, and then says a model like this has 941 weights and 40 neurons. Counting connections for the described network gives 480 weights, or 521 if biases are counted as weights, under either usual counting convention; neither is 941. The figure 941 instead matches exactly a network with three hidden layers of 20 neurons (880 weights, 941 including biases), which would have 60 hidden neurons rather than the stated 40. So the architecture description and the weight count cannot both be right, and a reader cannot rebuild the exact LSAT model from the text. This is a localised error in the illustrative example and does not by itself overturn the paper's finding that race appears in the counterfactuals, so its impact on the main conclusion is minor.

**Evidence Anchors:**
- **Location:** Section III.A LSAT Dataset, p. 18 (`text`)
> the basis of their race, grade-point average prior to law school, and law
- **Location:** Section III.A LSAT Dataset, p. 18 (`text`)
> two hidden layers of 20 neurons each feeding into a final classifier. Even
- **Location:** Section III.A LSAT Dataset, p. 18 (`text`)
> a small model like this has 941 different weights controlling its behaviour
- **Location:** Section III.A LSAT Dataset, p. 18 (`text`)
> and 40 neurons that exhibit complex interdependencies, which makes

**Math / Logic Trace:**

Inputs = 3 (race, GPA, LSAT score from the text and Table 1 columns), hidden sizes 20 and 20, one output score. Weights only: 3*20 + 20*20 + 20*1 = 60 + 400 + 20 = 480. Including biases: 480 + 20 + 20 + 1 = 521. Neither counting convention gives the stated 941; the gap to the inclusive count is 941 - 521 = 420, exactly one extra 20-to-20 block including biases (400 + 20). A three-hidden-layer network [20,20,20] gives 60+400+400+20 = 880 weights only and 880 + 60 + 1 = 941 including biases, matching the stated count but contradicting both 'two hidden layers' and '40 neurons' (3*20 = 60). Hence at least one stated number is wrong.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section III.A describes the LSAT network as having three inputs (race, prior GPA and entrance-exam score), two hidden layers of 20 neurons feeding a final classifier, and then says a model like this has 941 weights and 40 neurons. Counting connections for the described network gives 480 weights, or 521 if biases are counted as weights, under either usual counting convention; neither is 941. The figure 941 instead matches exactly a network with three hidden layers of 20 neurons (880 weights, 941 including biases), which would have 60 hidden neurons rather than the stated 40. So the architecture description and the weight count cannot both be right, and a reader cannot rebuild the exact LSAT model from the text. This is a localised error in the illustrative example and does not by itself overturn the paper's finding that race appears in the counterfactuals, so its impact on the main conclusion is minor.
  - **Anchor (Section III.A LSAT Dataset, p. 18, `text`):**
    > the basis of their race, grade-point average prior to law school, and law
  - **Anchor (Section III.A LSAT Dataset, p. 18, `text`):**
    > two hidden layers of 20 neurons each feeding into a final classifier. Even
  - **Anchor (Section III.A LSAT Dataset, p. 18, `text`):**
    > a small model like this has 941 different weights controlling its behaviour
  - **Anchor (Section III.A LSAT Dataset, p. 18, `text`):**
    > and 40 neurons that exhibit complex interdependencies, which makes
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed independently from the text on p.18 and by recounting. The paper states three inputs (race, prior GPA, LSAT score), two hidden layers of 20 neurons, 40 neurons, and 941 weights. For that architecture the weights-only count is 3*20 + 20*20 + 20*1 = 480, and including biases it is 480 + 20 + 20 + 1 = 521; neither counting convention gives 941. The stated 941 instead equals a three-hidden-layer network including biases (880 weights + 61 biases = 941), which contradicts both 'two hidden layers' and '40 neurons' (it would have 60 hidden neurons). I searched the full text, footnotes and appendices: 941 appears only at this spot, with no erratum or alternative counting convention explained, and the Pima paragraph repeats the same two-hidden-layer wording without a weight count that could resolve it. The inconsistency is real but localised to the illustrative LSAT model description and does not by itself overturn the finding that race appears in the counterfactuals, so the minor impact assessment is agreed.
  - **Anchor (Section III.A LSAT Dataset, p. 18, `text`):**
    > the basis of their race, grade-point average prior to law school, and law
  - **Anchor (Section III.A LSAT Dataset, p. 18, `text`):**
    > two hidden layers of 20 neurons each feeding into a final classifier. Even
  - **Anchor (Section III.A LSAT Dataset, p. 18, `text`):**
    > a small model like this has 941 different weights controlling its behaviour
  - **Anchor (Section III.A LSAT Dataset, p. 18, `text`):**
    > and 40 neurons that exhibit complex interdependencies, which makes

### [MEDIUM] Equation 6 divides by the standard deviation once instead of twice, so it is not the stated standardisation (`tkt_3fb817ee9605`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section III.A says Table 2 was obtained by normalising each component by its standard deviation. For a squared distance, dividing a difference by the standard deviation and then squaring gives the squared difference divided by the standard deviation squared. Equation 6 as printed on p. 19 instead divides the squared difference by the standard deviation only once. That assigns each feature a relative weight of 1/standard-deviation rather than the standardised 1/standard-deviation-squared, so the ratio between any two features' weights is wrong by a factor equal to the ratio of their standard deviations. A reader implementing Equation 6 literally therefore gets a different distance metric from the normalised L2 metric described in the text and used to explain Table 2. The error is confined to this intermediate Table 2 illustration and does not affect the final normalised L1 examples in Table 3, so its impact on the main conclusion is minor.

**Evidence Anchors:**
- **Location:** Section III.A LSAT Dataset, p. 19, Equation 6 (`text`)
> normalising each component by its standard deviation, i.e.
- **Location:** Section III.A LSAT Dataset, p. 19, Equation 6 (`text`)
> Equation 6
- **Location:** Section III.A LSAT Dataset, p. 19, Equation 6 and Table 2 (`text`)
> gives the set of counterfactuals shown in Table 2.

**Math / Logic Trace:**

Let diff = x_i,k - x'_k and s = std over the dataset for feature k. Stated standardisation: ((diff)/s)^2 = diff^2 / s^2. Equation 6 as printed: diff^2 / s. For a unit difference (diff=1) the printed term is 1/s while the standardised term is 1/s^2; their ratio is s. Exact fraction arithmetic: s=1/2 gives printed 2 vs standardised 4 (ratio 1/2); s=2 gives 1/2 vs 1/4 (ratio 2); s=10 gives 1/10 vs 1/100 (ratio 10). The two agree only when s=1, so Equation 6 as printed is not the standardisation described in the surrounding text.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section III.A says Table 2 was obtained by normalising each component by its standard deviation. For a squared distance, dividing a difference by the standard deviation and then squaring gives the squared difference divided by the standard deviation squared. Equation 6 as printed on p. 19 instead divides the squared difference by the standard deviation only once. That assigns each feature a relative weight of 1/standard-deviation rather than the standardised 1/standard-deviation-squared, so the ratio between any two features' weights is wrong by a factor equal to the ratio of their standard deviations. A reader implementing Equation 6 literally therefore gets a different distance metric from the normalised L2 metric described in the text and used to explain Table 2. The error is confined to this intermediate Table 2 illustration and does not affect the final normalised L1 examples in Table 3, so its impact on the main conclusion is minor.
  - **Anchor (Section III.A LSAT Dataset, p. 19, Equation 6, `text`):**
    > normalising each component by its standard deviation, i.e.
  - **Anchor (Section III.A LSAT Dataset, p. 19, Equation 6, `text`):**
    > Equation 6
  - **Anchor (Section III.A LSAT Dataset, p. 19, Equation 6 and Table 2, `text`):**
    > gives the set of counterfactuals shown in Table 2.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed by reading Equation 6 as rendered on p.19 against its surrounding text (also checked in parsed/figures/fig_p19_5.png). The text says Table 2 was obtained by normalising each component by its standard deviation, i.e. Equation 6, and that Equation 6 gives Table 2. Standardising before squaring gives (difference/standard deviation)^2 = squared difference divided by standard deviation squared. As printed, however, Equation 6 divides the squared difference by std over P to the first power only. For a unit difference the printed term versus the standardised term is 2 versus 4 at std=1/2, 1/2 versus 1/4 at std=2, and 1/10 versus 1/100 at std=10; the two agree only when std=1. No footnote or appendix corrects the formula. Implementing it literally therefore assigns relative feature weights of 1/std rather than 1/std^2, a different metric from the standardisation described. The error is confined to this intermediate Table 2 illustration and does not affect the final normalised L1 examples in Table 3, so the minor impact assessment is agreed.
  - **Anchor (Section III.A LSAT Dataset, p. 19, Equation 6, `text`):**
    > normalising each component by its standard deviation, i.e.
  - **Anchor (Section III.A LSAT Dataset, p. 19, Equation 6, `text`):**
    > Equation 6
  - **Anchor (Section III.A LSAT Dataset, p. 19, Equation 6 and Table 2, `text`):**
    > gives the set of counterfactuals shown in Table 2.

### [LOW] Rejected draft icons and permissive icon use do not establish a generic-only notice scope (`tkt_aa8b84a3ee1a`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper argues that detailed information is not necessary because Article 12(7) allows the required information to be provided along with standardised icons. It also uses sample icons that were ultimately not adopted to suggest that individual-level information is not required. Allowing icons alongside information does not prove that icons or a simple generic notice are enough, and a rejected draft cannot show what the final law requires. This weakens one supporting argument for a generic-only reading, although other material in the paper would still need to be assessed separately.

**Evidence Anchors:**
- **Location:** Section V.A (`text`)
> Detailed information appears to not be necessary as Art. 12(7) states that
- **Location:** Section V.A (`text`)
> the required information can be provided along with standardised icons.
- **Location:** Section V.A (`text`)
> that were ultimately not adopted (see Appendix 2). Despite this, the
- **Location:** Appendix 2: Example Transparency Infographic (`appendix`)
> The reliance on generic icons suggests that individual-level,
- **Location:** Appendix 2: Example Transparency Infographic (`appendix`)
> contextualised information is not required, meaning Art. 13–14 are not

**Math / Logic Trace:**

Premise as stated in the paper: Article 12(7) allows required information to be provided along with standardised icons. Inference drawn: detailed information appears not necessary, and Appendix 2 treats reliance on generic icons from a non-adopted proposal as suggesting individual-level information is not required. Logic gap: permission to accompany information with icons does not imply icons alone suffice, and a proposal ultimately not adopted cannot by itself establish the adopted scope of Articles 13-14. The inference therefore overstates this strand of support for the generic-only reading in claim C1.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper argues that detailed information is not necessary because Article 12(7) allows the required information to be provided along with standardised icons. It also uses sample icons that were ultimately not adopted to suggest that individual-level information is not required. Allowing icons alongside information does not prove that icons or a simple generic notice are enough, and a rejected draft cannot show what the final law requires. This weakens one supporting argument for a generic-only reading, although other material in the paper would still need to be assessed separately.
  - **Anchor (Section V.A, `text`):**
    > Detailed information appears to not be necessary as Art. 12(7) states that
  - **Anchor (Section V.A, `text`):**
    > the required information can be provided along with standardised icons.
  - **Anchor (Section V.A, `text`):**
    > that were ultimately not adopted (see Appendix 2). Despite this, the
  - **Anchor (Appendix 2: Example Transparency Infographic, `appendix`):**
    > The reliance on generic icons suggests that individual-level,
  - **Anchor (Appendix 2: Example Transparency Infographic, `appendix`):**
    > contextualised information is not required, meaning Art. 13–14 are not
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified as a narrow, minor flaw in one supporting strand, after checking the surrounding Section V.A discussion, footnotes, Working Party material, and Appendix 2 in full. The paper does disclose that the sample icons were ultimately not adopted and it hedges with appears and suggests, and other material in the paper supports a generic-overview reading separately. Nevertheless, the specific inference attacked here remains overstated: permission in Article 12(7) for required information to be provided along with standardised icons does not by itself show that detailed or individual-level information is unnecessary, and reliance on generic icons from a proposal that was not adopted does not by itself establish the adopted scope of Articles 13-14. Article 12(8)'s mandate to develop comparable icons supports icons as an acceptable accompaniment, but it does not cure the along-with or rejected-draft inference. The ticket correctly limits the impact to weakening this strand of claim C1.
  - **Anchor (Section V.A, `text`):**
    > Detailed information appears to not be necessary as Art. 12(7) states that
  - **Anchor (Section V.A, `text`):**
    > the required information can be provided along with standardised icons.
  - **Anchor (Section V.A, `text`):**
    > that were ultimately not adopted (see Appendix 2). Despite this, the
  - **Anchor (Appendix 2: Example Transparency Infographic, `appendix`):**
    > The reliance on generic icons suggests that individual-level,
  - **Anchor (Appendix 2: Example Transparency Infographic, `appendix`):**
    > contextualised information is not required, meaning Art. 13–14 are not

### [LOW] Article 22 is described too narrowly in the introduction and its statutory-law exception is incomplete (`tkt_37015e36fdcd`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The introduction says the limited cases concern a negative solely automated decision. Article 22 does not add the word negative; the paper itself later restates the test without that qualifier. A favourable automated decision can still have legal or similarly significant effects, even if an affected person has less reason to complain. The paper also describes the statutory-law exception as Member State law only, leaving out Union law and the required safeguards. This is a local scope error and does not by itself overturn the paper's later argument.

**Evidence Anchors:**
- **Location:** Section I Introduction (`text`)
> limited cases (when a negative decision was solely automated and had
- **Location:** Conclusion, Article 22 thresholds (`text`)
> processing,” and have “legal effects” or similarly significant effects.
- **Location:** Section V.A, Article 22 exceptions (`text`)
> authorised by Member State law,141 or if the data subject has given

**Math / Logic Trace:**

Article 22(1) applies to a decision based solely on automated processing which produces legal effects or similarly significantly affects the person; it contains no negative or unfavourable qualifier, and the paper's later restatement likewise omits that qualifier. Adding 'negative' in the introduction therefore narrows the stated legal trigger. Separately, Article 22(2)(b) covers authorisation by Union or Member State law laying down suitable safeguards, so describing the exception as Member State law only is incomplete. Both points are local and are corrected or qualified by the paper's later broader restatement.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The introduction says the limited cases concern a negative solely automated decision. Article 22 does not add the word negative; the paper itself later restates the test without that qualifier. A favourable automated decision can still have legal or similarly significant effects, even if an affected person has less reason to complain. The paper also describes the statutory-law exception as Member State law only, leaving out Union law and the required safeguards. This is a local scope error and does not by itself overturn the paper's later argument.
  - **Anchor (Section I Introduction, `text`):**
    > limited cases (when a negative decision was solely automated and had
  - **Anchor (Conclusion, Article 22 thresholds, `text`):**
    > processing,” and have “legal effects” or similarly significant effects.
  - **Anchor (Section V.A, Article 22 exceptions, `text`):**
    > authorised by Member State law,141 or if the data subject has given
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified as a local minor scope error after checking the Introduction, Section V.A, footnotes, and Conclusion. The Introduction narrows the limited cases to a negative solely automated decision, while Article 22 contains no negative or unfavourable qualifier and the paper's own Conclusion restates the test in terms of solely automated processing with legal or similarly significant effects, without that qualifier. A favourable decision can still produce legal or similarly significant effects. Separately, the paper describes the statutory-law exception as authorised by Member State law only, whereas Article 22(2)(b) covers authorisation by Union or Member State law laying down suitable safeguards; the Conclusion again repeats the Member State-only formulation for exemptions. The later broader restatement of the negative-decision point limits the impact but does not erase the Introduction's narrowing or the incomplete statutory-law exception.
  - **Anchor (Section I Introduction, `text`):**
    > limited cases (when a negative decision was solely automated and had
  - **Anchor (Conclusion, Article 22 thresholds, `text`):**
    > processing,” and have “legal effects” or similarly significant effects.
  - **Anchor (Section V.A, Article 22 exceptions, `text`):**
    > authorised by Member State law,141 or if the data subject has given


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
