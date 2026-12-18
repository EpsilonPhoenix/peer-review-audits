# Audit Report: Interpretable machine learning: Fundamental principles and 10 grand challenges

## Executive Summary

- **Paper ID:** `10_1214_21_ss133_edabda2080`
- **Status:** `completed`
- **Authors:** Cynthia D Rudin, Chaofan Chen, Zhi Chen, Haiyang Huang, Lesia Semenova, Chudi Zhong
- **Year:** 2022
- **Venue:** Statistics Surveys
- **Discipline:** Physical Sciences
- **DOI:** `10.1214/21-ss133`
- **arXiv ID:** `2103.11251`
- **Paper Type:** `review_survey`
- **Identification Strategy:** None - theoretical and narrative survey: formal optimization problem formulations (e.g., Equations 1-3) and synthesis of published literature with illustrative examples; no primary sampling design, estimator, or causal identification strategy. The paper proposes five fundamental principles of interpretable ML and identifies 10 technical grand challenges.
- **Generated At:** 2026-12-18 01:18:38 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 2 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 2 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [General Principles of Interpretable Machine Learning, Principle 1 and Equation (1)] (Tables: Table 1): An interpretable ML model is defined as a model obeying a domain-specific set of constraints (hard constraints and/or an interpretability penalty in a loss-minimization problem, Equation 1) that make the model, its predictions, or the data easier for humans to understand; the appropriate constraints differ by domain.
  > Principle 1 An interpretable machine learning model obeys a domain-specific set of constraints to
allow it (or its predictions, or the data) to be more easily understood by humans. These constraints
can differ dramatically depending on the domain.
- **`C2`** [General Principles of Interpretable Machine Learning, discussion introducing Principle 3]: There is no scientific evidence for a general tradeoff between accuracy and interpretability when the full data science process is considered; per Principle 3, interpretability often improves accuracy (e.g., through troubleshooting) rather than requiring a sacrifice in accuracy, and interpretable models are claimed not to be generally less accurate on static datasets either.
  > An important point about interpretable machine learning models is that there is no scientific
evidence for a general tradeoff between accuracy and interpretability when one considers the full
data science process for turning data into knowledge. (Examples of such pipelines include KDD,
- **`C3`** [General Principles of Interpretable Machine Learning, Principle 5]: For high-stakes decisions, inherently interpretable models should be used if possible rather than explained (post-hoc explained) black-box models; the survey is explicitly about interpretable ML, not Explainable AI/XAI for black boxes.
  > Principle 5 For high stakes decisions, interpretable models should be used if possible, rather than
“explained” black box models.
- **`C4`** [Characterization of the Rashomon set of good models (Challenge 9)]: When the Rashomon set (the set of models with loss within epsilon of the best/reference model) is large, it must, under weak assumptions (Semenova et al. 2019, as cited), contain a simple, possibly more interpretable model, so interpretable models can often match black-box accuracy.
  > It has been shown by Semenova et al. (2019) that when the Rashomon set is large, under weak
assumptions, it must contain a simple (perhaps more interpretable) model within it.
- **`C5`** [Abstract] (Tables: Table 1, Table 2): The survey identifies 10 technical grand-challenge areas in interpretable machine learning, spanning (1) optimizing sparse logical models/decision trees, (2) optimizing scoring systems, (3) constraining generalized additive models, (4) modern case-based reasoning, (5) complete supervised disentanglement of neural networks, (6) complete or partial unsupervised disentanglement, (7) dimensionality reduction for visualization, (8) ML models incorporating physics/generative/causal constraints, (9) characterization of the Rashomon set, and (10) interpretable reinforcement learning.
  > We also identify
10 technical challenge areas in interpretable machine learning and provide history and background on each problem.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [LOW] Table 2 row count and condition label are internally inconsistent (`tkt_276f7e19a364`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The sleep-apnea scoring table lists five items (age at least 60; hypertension; body mass index at least 30; body mass index at least 40; female), and the surrounding text lists the same five point values (4, 4, 2, 2, and -6). However, the table footer says to add points from rows 1-6, even though there is no row 6. The paragraph introducing the table also says points are added for diabetes, whereas row 2 of the table is hypertension and no diabetes row is listed. A reader following the prose or footer would look for a missing row or use the wrong condition. The listed rows and points themselves are clear enough to compute a score, so this local inconsistency does not overturn the survey's broader discussion of scoring systems, but it should be corrected to rows 1-5 and diabetes changed to hypertension.

**Evidence Anchors:**
- **Location:** Scoring systems section, Table 2 footer (`table`)
> Add points from row 1-6
- **Location:** Scoring systems section, paragraph before Table 2 (`text`)
> using point scores such as “4, 4, 2, 2, and -6.”
- **Location:** Scoring systems section, paragraph introducing Table 2 (`text`)
> whether they have diabetes
- **Location:** Scoring systems section, Table 2, row 2 (`table`)
> hypertension

**Math / Logic Trace:**

Table 2 rows are numbered 1, 2, 3, 4, 5, so there are five rows and row 6 does not exist; the footer 'row 1-6' therefore refers to a non-existent row. The prose point list '4, 4, 2, 2, and -6' also contains five values, matching the five listed rows. Separately, the introducing paragraph names diabetes as a condition contributing points, but the table's five conditions are age, hypertension, two body-mass-index thresholds, and female; diabetes is not among them and hypertension is row 2.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The sleep-apnea scoring table lists five items (age at least 60; hypertension; body mass index at least 30; body mass index at least 40; female), and the surrounding text lists the same five point values (4, 4, 2, 2, and -6). However, the table footer says to add points from rows 1-6, even though there is no row 6. The paragraph introducing the table also says points are added for diabetes, whereas row 2 of the table is hypertension and no diabetes row is listed. A reader following the prose or footer would look for a missing row or use the wrong condition. The listed rows and points themselves are clear enough to compute a score, so this local inconsistency does not overturn the survey's broader discussion of scoring systems, but it should be corrected to rows 1-5 and diabetes changed to hypertension.
  - **Anchor (Scoring systems section, Table 2 footer, `table`):**
    > Add points from row 1-6
  - **Anchor (Scoring systems section, paragraph before Table 2, `text`):**
    > using point scores such as “4, 4, 2, 2, and -6.”
  - **Anchor (Scoring systems section, paragraph introducing Table 2, `text`):**
    > whether they have diabetes
  - **Anchor (Scoring systems section, Table 2, row 2, `table`):**
    > hypertension
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against parsed/paper.md, parsed/tables/table_2.json, and the raw PDF (page 15): Table 2 lists exactly five numbered rows (age >=60; hypertension; body mass index >=30; body mass index >=40; female) with points 4, 4, 2, 2, -6, yet the footer says 'Add points from row 1-6' with no row 6. The introducing paragraph says points are added for 'whether they have diabetes', but diabetes is not a table row and row 2 is hypertension; the later counterfactual sentence about developing hypertension matches the table, not the diabetes wording. No footnote, discussion passage, or appendix explains a missing sixth row or a different condition (table_2.json footnotes are empty). This is a genuine local inconsistency, correctly rated minor because the five listed rows and points still allow the score to be computed.
  - **Anchor (Scoring systems section, Table 2 footer, `table`):**
    > Add points from row 1-6
  - **Anchor (Scoring systems section, paragraph before Table 2, `text`):**
    > using point scores such as “4, 4, 2, 2, and -6.”
  - **Anchor (Scoring systems section, paragraph introducing Table 2, `text`):**
    > whether they have diabetes
  - **Anchor (Scoring systems section, Table 2, row 2, `table`):**
    > hypertension

### [LOW] Figure 17 caption reverses the zero-one loss and misstates the mistake count (`tkt_939674525e3b`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the worked example for the Rashomon ratio, the caption defines the loss as 1 when the prediction equals the true label, then immediately describes that same value as occurring when the model makes a mistake. Those two statements are opposites: as written, a correct prediction gets a loss of 1 and a mistake gets 0. The caption also says a summed loss of at most 0.2 means the model made 2 mistakes, but a sum of 0/1 mistake indicators is a whole number, so at most 0.2 can only mean 0 mistakes; 2 mistakes would correspond to an average loss of 0.2 over ten cases, not the sum as written. The intended meaning (1 for a mistake, average loss) is clear from the surrounding words, so the illustrative ratios appear to be based on the intended definition, but a reader implementing the caption literally would reverse the set of good models. This is confined to one illustrative caption and does not overturn the survey's general Rashomon-set discussion.

**Evidence Anchors:**
- **Location:** Challenge 9, Figure 17 caption (`text`)
> loss(f, x, y) = 1[f(x)=y], which is 1
- **Location:** Challenge 9, Figure 17 caption (`text`)
> if the model makes a mistake and zero otherwise.
- **Location:** Challenge 9, Figure 17 caption (`text`)
> i loss(f, xi, yi) ≤0.2, that is, the model made 2 mistakes.

**Math / Logic Trace:**

As written, 1[f(x)=y] equals 1 exactly when f(x)=y (a correct prediction) and 0 when f(x) differs from y (a mistake), which contradicts the caption's own next clause saying 1 means a mistake. For the threshold, each intended 0/1 mistake indicator contributes a whole number, so their sum is an integer; the only integer <= 0.2 is 0, not 2. Two mistakes give an average of 2/10 = 0.2 only if the summed loss is divided by ten cases, which the caption does not write.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the worked example for the Rashomon ratio, the caption defines the loss as 1 when the prediction equals the true label, then immediately describes that same value as occurring when the model makes a mistake. Those two statements are opposites: as written, a correct prediction gets a loss of 1 and a mistake gets 0. The caption also says a summed loss of at most 0.2 means the model made 2 mistakes, but a sum of 0/1 mistake indicators is a whole number, so at most 0.2 can only mean 0 mistakes; 2 mistakes would correspond to an average loss of 0.2 over ten cases, not the sum as written. The intended meaning (1 for a mistake, average loss) is clear from the surrounding words, so the illustrative ratios appear to be based on the intended definition, but a reader implementing the caption literally would reverse the set of good models. This is confined to one illustrative caption and does not overturn the survey's general Rashomon-set discussion.
  - **Anchor (Challenge 9, Figure 17 caption, `text`):**
    > loss(f, x, y) = 1[f(x)=y], which is 1
  - **Anchor (Challenge 9, Figure 17 caption, `text`):**
    > if the model makes a mistake and zero otherwise.
  - **Anchor (Challenge 9, Figure 17 caption, `text`):**
    > i loss(f, xi, yi) ≤0.2, that is, the model made 2 mistakes.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against parsed/paper.md Figure 17 caption and confirmed in the raw PDF text layer (page 47), ruling out a parser dropping a normalization or inequality: the caption writes loss(f, x, y) = 1[f(x)=y], which is 1 for a correct prediction under the paper's own indicator convention (cf. 1[x<=a] is 1 if x<=a), yet immediately calls that 1 the case 'if the model makes a mistake'. The threshold is written as a sum of 0/1 losses <=0.2, which for integer mistake counts means 0 mistakes, not 2; 2 mistakes correspond to an average loss of 0.2 over ten cases, a normalization the caption does not write and the PDF does not contain. No later discussion or footnote corrects either statement. The intended meaning is clear from context, so this remains a minor caption flaw, as the reviewer rated it, but as written it reverses the loss.
  - **Anchor (Challenge 9, Figure 17 caption, `text`):**
    > loss(f, x, y) = 1[f(x)=y], which is 1
  - **Anchor (Challenge 9, Figure 17 caption, `text`):**
    > if the model makes a mistake and zero otherwise.
  - **Anchor (Challenge 9, Figure 17 caption, `text`):**
    > i loss(f, xi, yi) ≤0.2, that is, the model made 2 mistakes.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
