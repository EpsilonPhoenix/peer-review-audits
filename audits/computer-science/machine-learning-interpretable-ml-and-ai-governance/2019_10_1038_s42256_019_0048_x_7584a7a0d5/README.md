# Audit Report: Stop explaining black box machine learning models for high stakes decisions and use interpretable models instead

## Executive Summary

- **Paper ID:** `10_1038_s42256_019_0048_x_7584a7a0d5`
- **Status:** `completed`
- **Authors:** Cynthia D Rudin
- **Year:** 2019
- **Venue:** Nature Machine Intelligence
- **DOI:** `10.1038/s42256-019-0048-x`
- **Paper Type:** `other`
- **Identification Strategy:** None (commentary and position paper synthesizing prior empirical case studies, optimization formulations, and policy arguments rather than presenting a new causal identification strategy or primary empirical study)
- **Generated At:** 2026-11-28 22:59:14 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-hydrogen-medium`
- **`reviewer`:** `gemini-4-neon-high`
- **`meta_reviewer`:** `gemini-4-neon-high`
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

- **`C1`** [Section: Key Issues with Explainable ML (i), pp. 2-3; Appendix B (Performance Comparisons), p. 19] (Tables: table_1): There is no necessary trade-off between predictive accuracy and interpretability, particularly on structured data with meaningful features and within iterative knowledge discovery workflows.
  > When considering problems that have structured data with meaningful features, there is often no signiﬁcant difference in performance between more complex classiﬁers (deep neural networks, boosted decision trees, random forests) and much simpler classiﬁers (logistic regression, decision lists) after preprocessing.
- **`C2`** [Section: Key Issues with Explainable ML (ii), pp. 3-4]: Post-hoc explanation models for black boxes cannot achieve perfect fidelity to the original model and can misrepresent which features the black box actually uses (e.g., attributing predictions to correlated variables such as race).
  > Explanations must be wrong. They cannot have perfect ﬁdelity with respect to the original model. If the explanation was completely faithful to what the original model computes, the explanation would equal the original model, and one would not need the original model in the ﬁrst place, only the explanation.
- **`C3`** [Section: Key Issues with Explainable ML (v), p. 5; Section: Key Issues with Interpretable ML (i), p. 6; Table 1; Figure 3 / Table 2] (Tables: table_1, table_2): In criminal recidivism prediction, the proprietary 130+-factor COMPAS model is matched in accuracy by a transparent 3-rule CORELS model using only age, prior offenses, and optionally gender, while avoiding licensing fees and typographical error risks.
  > The COMPAS model is equally accurate for recidivism prediction as the very simple three rule interpretable machine learning model involving only age and number of past crimes shown in Figure 3 below.
- **`C4`** [Section: Algorithmic Challenges in Interpretable ML (Challenges 1-3), pp. 9-13] (Tables: table_2): Constructing globally optimal interpretable models (such as CORELS rule lists, RiskSLIM integer scoring systems, and prototype-based neural networks for vision) involves computationally hard optimization problems, but specialized theoretical and systems-level algorithms can solve them practically.
  > The example of CORELS enforces two points discussed above, which are, ﬁrst, that interpretable models sometimes entail hard computational problems, and second, that these computational problems can be solved by leveraging a combination of theoretical and systems-level techniques.
- **`C5`** [Section: Algorithmic Challenges in Interpretable ML — A Technical Reason Why Accurate Interpretable Models Might Exist in Many Domains, p. 14; Appendix E, p. 20]: Accurate interpretable models are likely to exist across many domains because finite datasets admit a large Rashomon set of diverse, near-optimal models that frequently contains at least one simple interpretable function.
  > Consider that the data permit a large set of reasonably accurate predictive models to exist. Because this set of accurate models is large, it often contains at least one model that is interpretable. This model is thus both interpretable and accurate.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [MEDIUM] RiskSLIM optimization objective on p. 12 omits outcome labels y_i and intercept b_0 (`tkt_41fd5cd56def`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `gemini-4-neon-high`

**Summary:** In Challenge #2 (pp. 11-12), the displayed RiskSLIM mixed-integer nonlinear program (MINLP) claims to minimize logistic loss plus an L0 sparsity penalty to produce the Figure 4 scoring system (with nonzero integer coefficients +1 and -1), but completely omits the binary training outcome labels y_i (and never defines x_{i,j} as label-signed covariates) as well as the intercept b_0. As written, the objective is label-free and strictly decreasing in b_k whenever covariates are non-negative (as in Figure 4's binary indicators), making it mathematically impossible for any minimizer to contain the negative point score b_5 = -1 ('Age at Release >= 40'). In addition, Figure 4's RISK lookup table requires an omitted intercept b_0 = -1.

**Evidence Anchors:**
- **Location:** Section: Algorithmic Challenges in Interpretable ML — Challenge #2, pp. 11-12 (`text`, file `parsed/paper.md`)
> The model in Figure 4 arose from the solution to a very hard optimization problem. Let us discuss this
> optimization problem brieﬂy. The goal is to ﬁnd the coefﬁcients bj, j = 1...p for the linear predictive model
> f(z) = P
> j bjzj where zj is the jth covariate of a test observation z. In Figure 4, the bj’s are the point scores,
> 11
> which turned out to be 1, -1, and 0 as a result of optimization, where only the nonzero coefﬁcients are displayed
> in the ﬁgure. In particular, we want to solve:
- **Location:** Section: Algorithmic Challenges in Interpretable ML — Challenge #2, p. 12 (displayed MINLP equation) (`text`, file `parsed/paper.md`)
> min
> b1,b2,..,bp∈{−10,−9,...,9,10}
> 1
> n
> n
> X
> i=1
> log
> 
> 1 + exp
> 
> −
> p
> X
> j=1
> bjxi,j
> 
> 
> 
> + λ
> X
> j
> 1[bj̸=0],
> where the point scores bj are constrained to be integers between -10 and 10, the training observations are indexed
> by i = 1, ..., n, and p is the total number of covariates for our data. Here the model size is the number of
> non-zero coefﬁcients, and again λ is the trade-off parameter. The ﬁrst term is the logistic loss used in logistic
> regression. The problem is hard, speciﬁcally it is a mixed-integer-nonlinear program (MINLP) whose domain is
> the integer lattice.

**Math / Logic Trace:**

1. Standard binary logistic loss over training pairs (x_i, y_i) with y_i in {-1, +1} is (1/n) * sum_{i=1}^n log(1 + exp(-y_i * (b_0 + sum_{j=1}^p b_j x_{i,j}))), as used in the cited RiskSLIM formulation [44].
2. The manuscript's displayed objective on p. 12 writes min_{b_1,...,b_p in {-10,...,10}} (1/n) sum_{i=1}^n log(1 + exp(-sum_{j=1}^p b_j x_{i,j})) + lambda sum_j 1[b_j != 0], with no outcome label y_i anywhere in the equation or accompanying text (and without defining x_{i,j} as label-signed features).
3. Differentiating the i-th loss term L_i(b) = log(1 + exp(-sum_j b_j x_{i,j})) with respect to b_k yields dL_i/db_k = -x_{i,k} / (1 + exp(sum_j b_j x_{i,j})). Whenever covariates are non-negative (all 5 features in Figure 4 are binary indicators x_{i,k} in {0, 1}), dL_i/db_k <= 0 everywhere on R^p, and strictly negative for every observation with x_{i,k} = 1.
4. Consequently, for any negative weight b_k < 0 (specifically b_5 = -1 for 'Age at Release >= 40' in Figure 4) and any lambda > 0, setting b_k = 0 strictly lowers BOTH the logistic loss term (whenever at least one training observation has x_{i,k} = 1) AND the L0 penalty (by lambda). Thus the displayed optimization problem can never produce Figure 4's solution.
5. Independently, Figure 4's SCORE-to-RISK table (-1 -> 11.9%, 0 -> 26.9%, 1 -> 50.0%, 2 -> 73.1%, 3 -> 88.1%, 4 -> 95.3%) matches 1 / (1 + exp(-(SCORE + b_0))) to within 0.043 percentage points if and only if b_0 = -1 (without an intercept, SCORE = 1 gives 73.1% rather than 50.0%, max error 23.11 percentage points), yet both f(z) = sum_j b_j z_j and the displayed objective omit the intercept b_0 while stating only nonzero coefficients are displayed.
6. Scope note: Figure 4 is reproduced from [21, 44], where RiskSLIM is formulated with labels y_i and an intercept; thus this error invalidates the optimization problem as written in this manuscript without overturning the underlying empirical scoring system in [21] or the paper's qualitative policy thesis.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
uv run python verify_riskslim_objective.py
```
- **Observed Summary:** SymPy confirmed d/db_k log(1 + exp(-(rest + b_k*x_ik))) = -x_ik/(exp(b_k*x_ik + rest) + 1) < 0 for x_ik > 0; numeric check confirmed dropping b_5=-1 to 0 strictly reduces the written objective (0.402871 -> 0.253013) and b=10 dominates (0.081891); Figure 4 RISK percentages match 1/(1+exp(-(SCORE-1))) within 0.043% (vs 23.11% error without b_0=-1).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-neon-high):** `NEW` → `PROPOSED`
  - **Rationale:** In Challenge #2 (pp. 11-12), the displayed RiskSLIM mixed-integer nonlinear program (MINLP) claims to minimize logistic loss plus an L0 sparsity penalty to produce the Figure 4 scoring system (with nonzero integer coefficients +1 and -1), but completely omits the binary training outcome labels y_i (and never defines x_{i,j} as label-signed covariates) as well as the intercept b_0. As written, the objective is label-free and strictly decreasing in b_k whenever covariates are non-negative (as in Figure 4's binary indicators), making it mathematically impossible for any minimizer to contain the negative point score b_5 = -1 ('Age at Release >= 40'). In addition, Figure 4's RISK lookup table requires an omitted intercept b_0 = -1.
  - **Anchor (Section: Algorithmic Challenges in Interpretable ML — Challenge #2, pp. 11-12, `text`, `parsed/paper.md`):**
    > The model in Figure 4 arose from the solution to a very hard optimization problem. Let us discuss this
    > optimization problem brieﬂy. The goal is to ﬁnd the coefﬁcients bj, j = 1...p for the linear predictive model
    > f(z) = P
    > j bjzj where zj is the jth covariate of a test observation z. In Figure 4, the bj’s are the point scores,
    > 11
    > which turned out to be 1, -1, and 0 as a result of optimization, where only the nonzero coefﬁcients are displayed
    > in the ﬁgure. In particular, we want to solve:
  - **Anchor (Section: Algorithmic Challenges in Interpretable ML — Challenge #2, p. 12 (displayed MINLP equation), `text`, `parsed/paper.md`):**
    > min
    > b1,b2,..,bp∈{−10,−9,...,9,10}
    > 1
    > n
    > n
    > X
    > i=1
    > log
    > 
    > 1 + exp
    > 
    > −
    > p
    > X
    > j=1
    > bjxi,j
    > 
    > 
    > 
    > + λ
    > X
    > j
    > 1[bj̸=0],
    > where the point scores bj are constrained to be integers between -10 and 10, the training observations are indexed
    > by i = 1, ..., n, and p is the total number of covariates for our data. Here the model size is the number of
    > non-zero coefﬁcients, and again λ is the trade-off parameter. The ﬁrst term is the logistic loss used in logistic
    > regression. The problem is hard, speciﬁcally it is a mixed-integer-nonlinear program (MINLP) whose domain is
    > the integer lattice.
  - **Verification Command (`analysis`):** `uv run python verify_riskslim_objective.py` (exit `0` — SymPy confirmed d/db_k log(1 + exp(-(rest + b_k*x_ik))) = -x_ik/(exp(b_k*x_ik + rest) + 1) < 0 for x_ik > 0; numeric check confirmed dropping b_5=-1 to 0 strictly reduces the written objective (0.402871 -> 0.253013) and b=10 dominates (0.081891); Figure 4 RISK percentages match 1/(1+exp(-(SCORE-1))) within 0.043% (vs 23.11% error without b_0=-1).)
- **R2 — `meta_reviewer` (gemini-4-neon-high):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against both parsed/paper.md and the rendered source PDF (raw/paper.pdf, pp. 11-12), confirming this is not a PDF-parsing artifact. In Challenge #2, the displayed RiskSLIM MINLP literally omits the binary outcome labels y_i (and nowhere in the main text, appendices, or footnotes defines x_{i,j} as label-signed covariates), and both f(z) = sum_j b_j z_j and the MINLP omit the intercept b_0 while explicitly stating that Figure 4 is a 5-term model where 'only the nonzero coefficients are displayed in the figure.' Independent SymPy analysis confirms that for any non-negative covariates (all five features in Figure 4 are {0, 1} indicators) and any lambda > 0, replacing any negative coefficient b_k < 0 (such as b_5 = -1 for 'Age at Release >= 40') with b_k = 0 strictly lowers the displayed objective by at least lambda (strictly decreasing both the logistic loss whenever any x_{i,k} = 1 and the L0 penalty by lambda), so Figure 4 cannot be a minimizer of the written problem. Independent SciPy nonlinear least-squares fitting of Figure 4's SCORE-to-RISK table confirms unit slope (c = 1.0006) and an omitted nonzero intercept b_0 = -1 (b_0 = -1.0006; exact (c=1, b_0=-1) matches all six reported percentages within 0.0426 percentage points vs 23.11 percentage points without an intercept). The Reviewer's severity ('medium') and scope caveat (acknowledging [21, 44] formulate RiskSLIM properly) are well-calibrated.
  - **Anchor (Section: Algorithmic Challenges in Interpretable ML — Challenge #2, pp. 11-12, `text`, `parsed/paper.md`):**
    > The goal is to ﬁnd the coefﬁcients bj, j = 1...p for the linear predictive model
    > f(z) = P
    > j bjzj where zj is the jth covariate of a test observation z. In Figure 4, the bj’s are the point scores,
    > 11
    > which turned out to be 1, -1, and 0 as a result of optimization, where only the nonzero coefﬁcients are displayed
    > in the ﬁgure. In particular, we want to solve:
  - **Anchor (Section: Algorithmic Challenges in Interpretable ML — Challenge #2, p. 12, `text`, `parsed/paper.md`):**
    > min
    > b1,b2,..,bp∈{−10,−9,...,9,10}
    > 1
    > n
    > n
    > X
    > i=1
    > log
    > 
    > 1 + exp
    > 
    > −
    > p
    > X
    > j=1
    > bjxi,j
    > 
    > 
    > 
    > + λ
    > X
    > j
    > 1[bj̸=0],
    > where the point scores bj are constrained to be integers between -10 and 10, the training observations are indexed
    > by i = 1, ..., n, and p is the total number of covariates for our data.
  - **Verification Command (`analysis`):** `uv run python meta_verify_r2.py` (exit `0` — Raw PDF pp. 11-12 confirmed omission of y_i and b_0; SymPy proved dL_i/db_k < 0 for x_ik > 0 so replacing b_k < 0 with 0 reduces the objective by >= lambda > 0 for all non-negative datasets; SciPy curve_fit on Figure 4 RISK table yielded c=1.0006, b_0=-1.0006 (max abs err 0.0426 pp for b_0=-1 vs 23.11 pp for b_0=0).)

### [LOW] Main text states Figure 3 CORELS model uses 'only age and number of past crimes' despite Rule 1 conditioning on sex (`tkt_bb6e1edf1942`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `gemini-4-neon-high`

**Summary:** In Section 'Key Issues with Interpretable ML (i)' (p. 6), the prose introduces Figure 3 as a three-rule model 'involving only age and number of past crimes shown in Figure 3 below.' However, the first rule of Figure 3 (extracted as table_2) explicitly conditions on sex ('age between 18-20 and sex is male'), and Table 1 immediately below lists 'only age, priors, (optional) gender'. Misstating that the displayed criminal-recidivism rule list excludes sex directly contradicts Figure 3 on a protected demographic attribute.

**Evidence Anchors:**
- **Location:** Section: Key Issues with Interpretable ML (i), p. 6 (`text`, file `parsed/paper.md`)
> The COMPAS model is equally accurate for recidivism prediction as the very simple three rule interpretable
> machine learning model involving only age and number of past crimes shown in Figure 3 below. However, there
- **Location:** Figure 3 / Table 2 (p. 6), Rule 1 (`table`, file `parsed/tables/table_2.json`)
> IF | age between 18-20 and sex is male | THEN predict arrest (within 2 years)
- **Location:** Table 1 (p. 6), CORELS column (`table`, file `parsed/tables/table_1.json`)
> only age, priors, (optional) gender

**Math / Logic Trace:**

Let F_claimed = {age, number of past crimes} be the feature set claimed in the main text for Figure 3 ('involving only age and number of past crimes shown in Figure 3 below'). Inspecting Figure 3 (parsed as table_2), Rule 1 is: 'IF age between 18-20 and sex is male THEN predict arrest (within 2 years)'. Thus the displayed model's feature set is F_Fig3 = {age, sex, prior offenses}, so sex is in F_Fig3 \ F_claimed. For any defendant aged 18-20 with <= 3 prior offenses, Figure 3's prediction depends solely on sex (male -> predict arrest; female -> predict no arrest). Table 1 acknowledges gender as '(optional) gender', confirming the discrepancy in the main-text sentence pointing specifically to Figure 3. Severity is low because Figure 3 is printed verbatim immediately below on the same page and Angelino et al. [32] also show gender-free CORELS models.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-neon-high):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 'Key Issues with Interpretable ML (i)' (p. 6), the prose introduces Figure 3 as a three-rule model 'involving only age and number of past crimes shown in Figure 3 below.' However, the first rule of Figure 3 (extracted as table_2) explicitly conditions on sex ('age between 18-20 and sex is male'), and Table 1 immediately below lists 'only age, priors, (optional) gender'. Misstating that the displayed criminal-recidivism rule list excludes sex directly contradicts Figure 3 on a protected demographic attribute.
  - **Anchor (Section: Key Issues with Interpretable ML (i), p. 6, `text`, `parsed/paper.md`):**
    > The COMPAS model is equally accurate for recidivism prediction as the very simple three rule interpretable
    > machine learning model involving only age and number of past crimes shown in Figure 3 below. However, there
  - **Anchor (Figure 3 / Table 2 (p. 6), Rule 1, `table`, `parsed/tables/table_2.json`):**
    > IF | age between 18-20 and sex is male | THEN predict arrest (within 2 years)
  - **Anchor (Table 1 (p. 6), CORELS column, `table`, `parsed/tables/table_1.json`):**
    > only age, priors, (optional) gender
- **R2 — `meta_reviewer` (gemini-4-neon-high):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against parsed/paper.md, raw/paper.pdf (p. 6), table_1.json, and table_2.json, with full-document check across all sections and Appendices A-E. The main text on p. 6 explicitly states that COMPAS is matched by 'the very simple three rule interpretable machine learning model involving only age and number of past crimes shown in Figure 3 below.' However, Rule 1 of Figure 3 directly below explicitly conditions on sex ('age between 18-20 and sex is male'), so for any defendant aged 18-20 with <= 3 prior offenses Figure 3 predicts arrest for males and no arrest for females. While Table 1 below lists 'only age, priors, (optional) gender' (reflecting that CORELS in [32] can also be trained without gender), sex is not optional within the specific model displayed in Figure 3, and no footnote or appendix reconciles the prose misstatement. Because the contradiction is factual, grounded on the same page, and appropriately scoped at 'low' severity by the Reviewer, it stands as a consensus flaw.
  - **Anchor (Section: Key Issues with Interpretable ML (i), p. 6, `text`, `parsed/paper.md`):**
    > The COMPAS model is equally accurate for recidivism prediction as the very simple three rule interpretable
    > machine learning model involving only age and number of past crimes shown in Figure 3 below.
  - **Anchor (Figure 3 / Table 2 (p. 6), Rule 1, `table`, `parsed/tables/table_2.json`):**
    > IF | age between 18-20 and sex is male | THEN predict arrest (within 2 years)
  - **Anchor (Table 1 (p. 6), CORELS column, `table`, `parsed/tables/table_1.json`):**
    > only age, priors, (optional) gender
  - **Verification Command (`analysis`):** `uv run python meta_verify_r2.py` (exit `0` — Verified verbatim quotes in parsed/paper.md, raw/paper.pdf p. 6, table_1.json, and table_2.json; confirmed Figure 3 rule list predicts arrest=1 for (age=19, male, priors=0) vs arrest=0 for (age=19, female, priors=0).)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
