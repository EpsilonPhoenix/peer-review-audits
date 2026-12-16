# Audit Report: Explainable Artificial Intelligence (XAI): Concepts, taxonomies, opportunities and challenges toward responsible AI

## Executive Summary

- **Paper ID:** `10_1016_j_inffus_2019_12_012_a893f2a370`
- **Status:** `completed`
- **Authors:** Alejandro Barredo Arrieta, Natalia Díaz-Rodríguez, Javier Del Ser, Adrien Bennetot, Siham Tabik, Alberto Barbado, Salvador García, Sergio Gil-López, Daniel Molina, Richard Benjamins, Raja Chatila, Francisco Herrera
- **Year:** 2019
- **Venue:** Information Fusion
- **Discipline:** Physical Sciences
- **DOI:** `10.1016/j.inffus.2019.12.012`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Not applicable - narrative literature review and taxonomy construction; no causal identification strategy, experiment, or econometric model is estimated
- **Generated At:** 2026-12-16 05:39:12 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 4 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 4 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 2.2 (What?), p.6] (Tables: Table 1): The paper proposes a novel audience-centred definition of explainable AI: explainability depends on the target audience, who must be given details or reasons that make the model's functioning clear or easy to understand for them.
  > Given an audience, an explainable Artificial Intelligence is one that produces details or reasons to
- **`C2`** [Section 1, contributions list item 3; Sections 3-4 and Subsection 4.4] (Tables: Table 1, Table 2): The review thoroughly analyses XAI literature published to date, covering approximately 400 contributions arranged into two taxonomies: a general taxonomy separating transparent models from post-hoc explainability, and a second taxonomy dedicated to explaining Deep Learning models.
  > We thoroughly analyze the literature on XAI and related concepts published to date, covering approximately 400 contributions arranged into two different taxonomies.
- **`C3`** [Section 2.5.1; Table 2 (p.14)] (Tables: Table 2): Machine learning models are classified by three levels of transparency - algorithmic transparency, decomposability and simulatability - while opaque models such as tree ensembles, support vector machines and neural networks require post-hoc explainability techniques rather than being transparent by design.
  > Within transparency, three levels are contemplated: algorithmic transparency, decomposability and
- **`C4`** [Section 6; Section 7 Conclusions and Outlook (p.45-46)]: Responsible AI is presented as a paradigm requiring a set of principles to be met when implementing AI models in practice, including fairness, transparency and privacy, with explainability presented as a core concept for ensuring those principles - including the risk that XAI in data fusion can compromise the privacy of protected data.
  > of Responsible AI, a paradigm that imposes a series of AI principles to be met when implementing AI
- **`C5`** [Section 5.3 Challenges to achieve Explainable Deep Learning (p.32)]: A central unresolved challenge is that XAI lacks standardized terminology and objective metrics for what constitutes a good explanation, so the quality of explanations remains subjective and audience-dependent.
  > challenge in XAI is establishing objective metrics on what constitutes a good explanation. A possibility

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 4)

### [HIGH] Table 2 gives unconditional 'Not needed' verdicts that contradict the text's conditional post-hoc needs (`tkt_bf7ea6f3e480`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 2 (p.14) lists six transparent model families, including Linear/Logistic Regression and General Additive Models, as not needing post-hoc analysis, with no qualification. Section 3.1 says linear and logistic regression may also demand post-hoc techniques, mainly visualization, when explained to non-expert audiences. Section 3.5 says most reviewed General Additive Model contributions use visualization methods, and Section 2.5.2 counts visual explanations as post-hoc techniques. Because the paper defines explainability as depending on the audience in Section 2.2, a single unconditional 'Not needed' label in the summary table misstates its own conditional classification for at least these model families.

**Evidence Anchors:**
- **Location:** Section 3.1 (Linear/Logistic Regression), discussion of regression for non-expert audiences (`text`)
> post-hoc explainability techniques (mainly, visualization), particularly when the model is to be explained
- **Location:** Table 2 (p.14), Linear/Logistic Regression row, Post-hoc analysis column (`table`)
> minimum them have grown to force decomposition | Not needed |
- **Location:** Section 3.5 (General Additive Models) (`text`)
> energy [200]. Most of these contributions use visualization methods to further ease the interpretation of
- **Location:** Table 2 (p.14), General Additive Models row, Post-hoc analysis column (`table`)
> capabilities for understanding tools | Not needed |
- **Location:** Section 2.2 (What?), audience-centred definition of explainable AI (`text`)
> Given an audience, an explainable Artificial Intelligence is one that produces details or reasons to
- **Location:** Section 2.5.2 (Post-hoc Explainability Techniques), definition of post-hoc techniques (`text`)
> diverse means to enhance their interpretability, such as text explanations, visual explanations, local

**Math / Logic Trace:**

Step 1: Table 2 assigns 'Not needed' unconditionally to all six transparent families (count verified by the standalone script: 6 of 6). Step 2: Section 2.5.2 defines visual explanations as a post-hoc technique. Step 3: Section 3.1 explicitly states linear/logistic regression may demand post-hoc techniques (mainly visualization) for non-expert audiences, and Section 3.5 states most reviewed GAM contributions use visualization methods. Therefore at least 2 of the 6 unconditional Table 2 entries contradict the paper's own text and its audience-dependent definition in Section 2.2. The transparent/post-hoc distinction itself survives for expert audiences, so this distorts rather than destroys the classification (major, not critical).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 2 (p.14) lists six transparent model families, including Linear/Logistic Regression and General Additive Models, as not needing post-hoc analysis, with no qualification. Section 3.1 says linear and logistic regression may also demand post-hoc techniques, mainly visualization, when explained to non-expert audiences. Section 3.5 says most reviewed General Additive Model contributions use visualization methods, and Section 2.5.2 counts visual explanations as post-hoc techniques. Because the paper defines explainability as depending on the audience in Section 2.2, a single unconditional 'Not needed' label in the summary table misstates its own conditional classification for at least these model families.
  - **Anchor (Section 3.1 (Linear/Logistic Regression), discussion of regression for non-expert audiences, `text`):**
    > post-hoc explainability techniques (mainly, visualization), particularly when the model is to be explained
  - **Anchor (Table 2 (p.14), Linear/Logistic Regression row, Post-hoc analysis column, `table`):**
    > minimum them have grown to force decomposition | Not needed |
  - **Anchor (Section 3.5 (General Additive Models), `text`):**
    > energy [200]. Most of these contributions use visualization methods to further ease the interpretation of
  - **Anchor (Table 2 (p.14), General Additive Models row, Post-hoc analysis column, `table`):**
    > capabilities for understanding tools | Not needed |
  - **Anchor (Section 2.2 (What?), audience-centred definition of explainable AI, `text`):**
    > Given an audience, an explainable Artificial Intelligence is one that produces details or reasons to
  - **Anchor (Section 2.5.2 (Post-hoc Explainability Techniques), definition of post-hoc techniques, `text`):**
    > diverse means to enhance their interpretability, such as text explanations, visual explanations, local
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 2, Sections 2.2, 2.5.2, 3.1 and 3.5, with no qualifying footnote in Table 2 (footnotes are empty) and no defense in the discussion. Table 2 marks all six transparent families 'Not needed' unconditionally (6 of 6), unlike the opaque rows qualified with 'Usually'. Section 3.1 is dispositive for linear/logistic regression: it explicitly says such models 'may also demand post-hoc explainability techniques (mainly, visualization)' for non-expert audiences, and says a model can fall under both categories depending on the audience. Section 2.5.2 lists visual explanations among post-hoc techniques, and Section 3.5 says most reviewed GAM contributions use visualization methods. That contradicts the unconditional table entries under the paper's own audience-dependent definition in Section 2.2. The transparent/post-hoc distinction for expert audiences survives, so major rather than critical is the right scale.
  - **Anchor (Section 3.1 (Linear/Logistic Regression), discussion of regression for non-expert audiences, `text`):**
    > post-hoc explainability techniques (mainly, visualization), particularly when the model is to be explained
  - **Anchor (Table 2 (p.14), Linear/Logistic Regression row, Post-hoc analysis column, `table`):**
    > minimum them have grown to force decomposition | Not needed |
  - **Anchor (Section 3.5 (General Additive Models), `text`):**
    > energy [200]. Most of these contributions use visualization methods to further ease the interpretation of
  - **Anchor (Table 2 (p.14), General Additive Models row, Post-hoc analysis column, `table`):**
    > capabilities for understanding tools | Not needed |
  - **Anchor (Section 2.2 (What?), audience-centred definition of explainable AI, `text`):**
    > Given an audience, an explainable Artificial Intelligence is one that produces details or reasons to
  - **Anchor (Section 2.5.2 (Post-hoc Explainability Techniques), definition of post-hoc techniques, `text`):**
    > diverse means to enhance their interpretability, such as text explanations, visual explanations, local

### [HIGH] Federated Learning is said to guarantee data privacy, contradicting the paper's own evidence on model exposure (`tkt_267ba8f67dfb`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 6.3.2 states that because data do not leave the local device in Federated Learning, the process guarantees data privacy. That absolute guarantee does not follow: the same section discusses inferring information from shared model parts, and Section 6.3.3 notes that model parameters of a deep neural network can be exposed by input queries and that a query interface can be used to predict training hyperparameters with privacy consequences. Keeping raw data local reduces one sharing channel, but the paper's own cited evidence shows shared models and query access still leak information, so privacy is not guaranteed.

**Evidence Anchors:**
- **Location:** Section 6.3.2 (Emerging Data Fusion Approaches), Federated Learning paragraph (`text`)
> devices. This lightens the training process for network-compromised settings and guarantees data privacy
- **Location:** Section 6.3.3 (Opportunities and Challenges in Privacy and Data Fusion) (`text`)
> a DNN can be exposed by simply performing input queries on the model [356, 357]. An approach to
- **Location:** Section 6.3.3 (Opportunities and Challenges in Privacy and Data Fusion), distributed fusion and privacy discussion (`text`)
> black-box model based on a DNN from which an input/output query interface is given can be used to

**Math / Logic Trace:**

Logic trace: (1) The claim is unconditional - local training plus transmitting only model updates 'guarantees data privacy'. (2) The paper itself states that model parameters can be exposed through an input/output query interface [356, 357] and that such an interface can be used to predict every hyperparameter value used for training, allowing privacy-related consequences. (3) Model updates are information derived from local data transmitted through exactly such a model channel, so exposure/inference remains possible. Therefore 'guarantees' is false as an absolute; the supportable claim is reduced raw-data sharing, not a guarantee. This overstatement sits in the Responsible AI privacy discussion (Claim C4) and could mislead implementation decisions, but it does not by itself overturn the paper's taxonomy conclusions (major, not critical).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 6.3.2 states that because data do not leave the local device in Federated Learning, the process guarantees data privacy. That absolute guarantee does not follow: the same section discusses inferring information from shared model parts, and Section 6.3.3 notes that model parameters of a deep neural network can be exposed by input queries and that a query interface can be used to predict training hyperparameters with privacy consequences. Keeping raw data local reduces one sharing channel, but the paper's own cited evidence shows shared models and query access still leak information, so privacy is not guaranteed.
  - **Anchor (Section 6.3.2 (Emerging Data Fusion Approaches), Federated Learning paragraph, `text`):**
    > devices. This lightens the training process for network-compromised settings and guarantees data privacy
  - **Anchor (Section 6.3.3 (Opportunities and Challenges in Privacy and Data Fusion), `text`):**
    > a DNN can be exposed by simply performing input queries on the model [356, 357]. An approach to
  - **Anchor (Section 6.3.3 (Opportunities and Challenges in Privacy and Data Fusion), distributed fusion and privacy discussion, `text`):**
    > black-box model based on a DNN from which an input/output query interface is given can be used to
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** The sentence in Section 6.3.2 is unqualified: because data do not leave the local device and only model updates are transmitted, it 'guarantees data privacy'. I found no footnote, appendix or later qualification limiting that guarantee to non-transmission of raw data. The paper's own surrounding discussion contradicts an absolute guarantee: Section 6.3.3 states DNN parameters can be exposed by input queries, and the same Federated Learning paragraph states an input/output query interface on a DNN model can be used to predict training hyperparameters with privacy-related consequences, followed by the remark that blurring images does not guarantee privacy preservation. Model updates are information derived from local data sent through a model channel, so keeping raw data local reduces one sharing channel but does not guarantee privacy. The later caveats do not retract the guarantee; they evidence the overstatement. Major in the Responsible AI privacy discussion, not critical for the taxonomy.
  - **Anchor (Section 6.3.2 (Emerging Data Fusion Approaches), Federated Learning paragraph, `text`):**
    > devices. This lightens the training process for network-compromised settings and guarantees data privacy
  - **Anchor (Section 6.3.3 (Opportunities and Challenges in Privacy and Data Fusion), `text`):**
    > a DNN can be exposed by simply performing input queries on the model [356, 357]. An approach to
  - **Anchor (Section 6.3.3 (Opportunities and Challenges in Privacy and Data Fusion), distributed fusion and privacy discussion, `text`):**
    > black-box model based on a DNN from which an input/output query interface is given can be used to

### [LOW] Figure 5 Bayesian formula omits the prior division and can flip the predicted class (`tkt_a4c69abb45d1`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Figure 5(f), illustrating Bayesian models, gives the posterior as proportional to p(y|x1) times p(y|x2). Under the conditional independence that defines naive Bayes, Bayes' rule gives an extra division by the class prior p(y): the posterior is proportional to p(y|x1) times p(y|x2) divided by p(y). Dropping that factor over-weights the prior odds (they are effectively squared). The standalone script constructs a valid example where the correct posterior predicts class 0 while the printed formula predicts class 1. The error is confined to this illustrative formula and does not change the paper's placement of Bayesian models among transparent models.

**Evidence Anchors:**
- **Location:** Figure 5(f) (Bayesian Models), formula shown in the figure (`text`)
> p(y|x1, x2) ∝p(y|x1)p(y|x2)
- **Location:** Figure 5 caption, part (f) identified as Bayesian Models (`text`)
> regression; (b) Decision trees; (c) K-Nearest Neighbors; (d) Rule-based Learners; (e) Generalized Additive Models; (f) Bayesian

**Math / Logic Trace:**

Derivation: p(y|x1,x2) proportional to p(y)p(x1|y)p(x2|y) under conditional independence. Substituting p(xi|y)=p(y|xi)p(xi)/p(y) gives p(y|x1,x2) proportional to p(y|x1)p(y|x2)/p(y), not the printed product alone. The standalone script uses prior P(y=1)=0.9 and, for each feature, P(xi|y=1)=0.18 and P(xi|y=0)=0.9 (likelihood ratio 0.2 against class 1). Correct posterior P(y=1|x1,x2)=0.264706 (class 0); the printed formula normalised gives 0.764151 (class 1): classification_flip=True. Hence the formula as printed is mathematically incorrect in general (it coincides only when prior odds are 1). Localized to Figure 5(f): minor.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Figure 5(f), illustrating Bayesian models, gives the posterior as proportional to p(y|x1) times p(y|x2). Under the conditional independence that defines naive Bayes, Bayes' rule gives an extra division by the class prior p(y): the posterior is proportional to p(y|x1) times p(y|x2) divided by p(y). Dropping that factor over-weights the prior odds (they are effectively squared). The standalone script constructs a valid example where the correct posterior predicts class 0 while the printed formula predicts class 1. The error is confined to this illustrative formula and does not change the paper's placement of Bayesian models among transparent models.
  - **Anchor (Figure 5(f) (Bayesian Models), formula shown in the figure, `text`):**
    > p(y|x1, x2) ∝p(y|x1)p(y|x2)
  - **Anchor (Figure 5 caption, part (f) identified as Bayesian Models, `text`):**
    > regression; (b) Decision trees; (c) K-Nearest Neighbors; (d) Rule-based Learners; (e) Generalized Additive Models; (f) Bayesian
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Figure 5(f) is identified in the caption as Bayesian Models and the panel ties the formula to the independence assumption. Under conditional independence, p(y|x1,x2) is proportional to p(y)p(x1|y)p(x2|y), which equals p(y|x1)p(y|x2)/p(y), because p(xi|y)=p(y|xi)p(xi)/p(y). The printed formula drops the /p(y) factor. No uniform-prior qualification appears in Figure 5 or Section 3.6; the formula coincides with the correct one only when p(y) is the same for every class. A valid counterexample with P(y=1)=0.9 and, for each observed feature, P(xi|y=1)=0.18 and P(xi|y=0)=0.9 gives true posterior P(y=1|x1,x2)=0.264706 (class 0), whereas the printed formula normalised gives 0.764151 (class 1), so the predicted class flips. I reproduced those numbers with the standalone calculation from the ticket. The error is confined to this illustrative formula, so minor is correct.
  - **Anchor (Figure 5(f) (Bayesian Models), formula shown in the figure, `text`):**
    > p(y|x1, x2) ∝p(y|x1)p(y|x2)
  - **Anchor (Figure 5 caption, part (f) identified as Bayesian Models, `text`):**
    > regression; (b) Decision trees; (c) K-Nearest Neighbors; (d) Rule-based Learners; (e) Generalized Additive Models; (f) Bayesian
  - **Anchor (Figure 5(f) (Bayesian Models), caption text under the panel, `text`):**
    > The independence assumption permits

### [LOW] Random Forest variable-importance claim cites a decision-tree book instead of the Random Forest source (`tkt_e6d746ac36cf`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 4.2.1 attributes the first analysis of variable importance within Random Forests, using permutation of a variable in out-of-bag samples (mean decrease accuracy / mean increase error), to Breiman reference [286]. The bibliography entry for [286] is 'Classification and regression trees', a book about classification and regression trees, not the Random Forest paper that introduced random forests and permutation importance. The described permutation method is indeed the well-known Random Forest importance measure, so the method description is substantively right, but the cited source does not support it. This is a localized attribution error in a review whose core value is accurate literature mapping.

**Evidence Anchors:**
- **Location:** Section 4.2.1 (Tree Ensembles, Random Forests and Multiple Classifier Systems), feature relevance techniques paragraph (`text`)
> ensembles. Breiman [286] was the first to analyze the variable importance within Random Forests. His
- **Location:** Bibliography entry [286] for Breiman (`text`)
> [286] L. Breiman, Classification and regression trees, Routledge, 2017. 63

**Math / Logic Trace:**

Step 1: The text claim is specific - first Random Forest variable-importance analysis, measuring accuracy decrease/error increase when a variable is randomly permuted in out-of-bag samples. Step 2: The cited bibliography title is Classification and Regression Trees (Routledge), a work on CART whose subject predates Random Forests and does not present the Random Forest out-of-bag permutation procedure as its own contribution. Step 3: No Breiman Random Forest paper appears as the source for this claim in the bibliography entry provided. Therefore the citation does not support the stated attribution, although the permutation-importance description itself is standard and the taxonomy placement of tree-ensemble feature relevance is unaffected (minor).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 4.2.1 attributes the first analysis of variable importance within Random Forests, using permutation of a variable in out-of-bag samples (mean decrease accuracy / mean increase error), to Breiman reference [286]. The bibliography entry for [286] is 'Classification and regression trees', a book about classification and regression trees, not the Random Forest paper that introduced random forests and permutation importance. The described permutation method is indeed the well-known Random Forest importance measure, so the method description is substantively right, but the cited source does not support it. This is a localized attribution error in a review whose core value is accurate literature mapping.
  - **Anchor (Section 4.2.1 (Tree Ensembles, Random Forests and Multiple Classifier Systems), feature relevance techniques paragraph, `text`):**
    > ensembles. Breiman [286] was the first to analyze the variable importance within Random Forests. His
  - **Anchor (Bibliography entry [286] for Breiman, `text`):**
    > [286] L. Breiman, Classification and regression trees, Routledge, 2017. 63
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Section 4.2.1 specifically attributes to Breiman [286] the first Random Forest variable-importance analysis using MDA/MIE when a variable is randomly permuted in out-of-bag samples. The bibliography entry actually cited for [286] is Breiman's 'Classification and regression trees' book, not a Random Forest source presenting that out-of-bag permutation procedure, and no Breiman Random Forests entry appears in the reference list to rescue the citation. The permutation-importance description itself is the standard Random Forest measure and the taxonomy placement is unaffected, so this is a localized citation/attribution error, correctly rated minor, rather than a substantive method error.
  - **Anchor (Section 4.2.1 (Tree Ensembles, Random Forests and Multiple Classifier Systems), feature relevance techniques paragraph, `text`):**
    > ensembles. Breiman [286] was the first to analyze the variable importance within Random Forests. His
  - **Anchor (Bibliography entry [286] for Breiman, `text`):**
    > [286] L. Breiman, Classification and regression trees, Routledge, 2017. 63
  - **Anchor (Section 4.2.1, description of the MDA/MIE permutation method, `text`):**
    > forest when a certain variable is randomly permuted in the out-of-bag samples. Following this contribution


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
