# Audit Report: Root-mean-square error (RMSE) or mean absolute error (MAE): when to use them or not

## Executive Summary

- **Paper ID:** `10_5194_gmd_15_5481_2022_df635ef27a`
- **Status:** `completed`
- **Authors:** Timothy Hodson
- **Year:** 2022
- **Venue:** Geoscientific model development
- **Discipline:** Physical Sciences
- **DOI:** `10.5194/gmd-15-5481-2022`
- **Paper Type:** `methodological`
- **Identification Strategy:** No causal identification strategy; theoretical derivation via maximum likelihood. The paper starts from Bayes' theorem and a flat prior, then shows minimization of MSE/RMSE or MAE is equivalent to likelihood maximization under specific error distributions (normal-iid for RMSE/MSE, Laplacian for MAE).
- **Generated At:** 2026-12-17 23:03:54 UTC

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

- **`C1`** [Abstract]: Neither RMSE nor MAE is inherently better: RMSE is optimal for normal (Gaussian) errors and MAE is optimal for Laplacian errors, and when errors deviate from these distributions other metrics are superior, so the RMSE-versus-MAE comparison is a false dichotomy.
  > inherently better: RMSE is optimal for normal (Gaussian) errors, and MAE is optimal for Laplacian errors.
- **`C2`** [Section 3 (The normal case), Eqs. (8)-(11)]: For normal iid errors, maximizing the Gaussian log-likelihood is equivalent to minimizing the sum of squared errors, the MSE, or RMSE, so the model that minimizes MSE/RMSE is the most likely model, all other things being equal.
  > MSE. Thus, for normal iid errors, the model that minimizes
- **`C3`** [Section 4 (The Laplace case), Eqs. (12)-(14)]: For Laplacian errors, maximizing the Laplace log-likelihood is equivalent to minimizing the sum of absolute errors (the L1 norm), so the model that minimizes MAE also maximizes the likelihood.
  > the MAE (or the L1-norm) also maximizes the likelihood.
- **`C4`** [Section 5 (Other options), Sections 5.2-5.4; reinforced in Conclusions (Section 7)]: When errors are neither normal, Laplacian, nor iid, practitioners should consider transforming the data, using robust methods, or constructing a formal likelihood; formal likelihood-based inference is presented as the most versatile option and subsumes the others.
  > The final option, likelihood-based inference, is the most versatile and subsumes the others in that each can be incorporated within its framework.
- **`C5`** [Section 5.3 (Robust inference), Eq. (15), and Section 6 (Why not use both RMSE and MAE?)]: MAD (median absolute deviation, scaled by b=1.483 to match the normal standard deviation) is claimed, on cited empirical evidence, to be more robust than MAE, despite being less theoretically grounded and relatively inefficient for normal distributions; presenting both RMSE and MAE is unnecessary and potentially confusing when the evidence strongly supports one over the other.
  > Although MAD is less theoretically grounded, empirical evidence indicates it is more robust than MAE.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [HIGH] Equation (15) defines MAD with predictions minus the median observation, rewarding a constant prediction over a perfect one (`tkt_20d7aca23efd`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Section 5.3, Equation (15) is printed as the median of the model predictions minus the median observed value, multiplied by 1.483. That is not a measure of prediction error: a perfect model would still score above zero whenever the observations vary, while a model that always predicts the median observation would score exactly zero and therefore look best. The correct median absolute deviation for model errors would centre each error on the median error (or, for the observations themselves, use the observed values, not the predictions). As printed, the formula reverses the ranking of a perfect and a useless constant model, so the paper's presentation of MAD as a more robust error measure cannot be followed from Equation (15). This does not overturn the main normal-versus-Laplace argument for RMSE and MAE, but it undermines the specific robust alternative offered in Section 5.3.

**Evidence Anchors:**
- **Location:** Section 5.3 (Robust inference), paragraph introducing Equation (15) (`text`)
> emerged, including the median absolute deviation or MAD,
- **Location:** Section 5.3, Equation (15) (`text`)
> MAD = bmediann
> i=1| ˆyi −median(y)|,
- **Location:** Section 5.3, text following Equation (15) on MAD robustness (`text`)
> MADσ). Although MAD is less theoretically grounded, empirical evidence indicates it is more robust than MAE. MAD

**Math / Logic Trace:**

Equation (15) as printed is MAD = b * median_i |yhat_i - median(y)| with b = 1.483. yhat_i is a prediction for observation i, while median(y) is a single number from the observations, so the expression measures how spread out the predictions are around the observed median; it never compares a prediction with its own observation. Take y = [1, 2, 3, 4, 10], whose median is 3. For perfect predictions yhat = y, |yhat_i - 3| = [2, 1, 0, 1, 7], whose median is 1, so printed MAD = 1.483. For constant predictions yhat_i = 3 for every i, every |yhat_i - 3| is 0, so printed MAD = 0. Minimising the printed quantity therefore prefers the constant model, even though its mean absolute error is 2.2 versus 0 for the perfect model. The median absolute deviation of the errors, b * median_i |(y_i - yhat_i) - median(y - yhat)|, gives the sensible ordering: 0 for perfect predictions and 1.483 for the constant median model in this example. The printed formula mixes the wrong variable (predictions instead of observations or errors) with the wrong centre (median of y instead of median of the quantity inside the absolute value).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 5.3, Equation (15) is printed as the median of the model predictions minus the median observed value, multiplied by 1.483. That is not a measure of prediction error: a perfect model would still score above zero whenever the observations vary, while a model that always predicts the median observation would score exactly zero and therefore look best. The correct median absolute deviation for model errors would centre each error on the median error (or, for the observations themselves, use the observed values, not the predictions). As printed, the formula reverses the ranking of a perfect and a useless constant model, so the paper's presentation of MAD as a more robust error measure cannot be followed from Equation (15). This does not overturn the main normal-versus-Laplace argument for RMSE and MAE, but it undermines the specific robust alternative offered in Section 5.3.
  - **Anchor (Section 5.3 (Robust inference), paragraph introducing Equation (15), `text`):**
    > emerged, including the median absolute deviation or MAD,
  - **Anchor (Section 5.3, Equation (15), `text`):**
    > MAD = bmediann
    > i=1| ˆyi −median(y)|,
  - **Anchor (Section 5.3, text following Equation (15) on MAD robustness, `text`):**
    > MADσ). Although MAD is less theoretically grounded, empirical evidence indicates it is more robust than MAE. MAD
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Section 5.3 as printed and re-ran the standalone check with hardcoded y = [1, 2, 3, 4, 10] and b = 1.483. Equation (15) is b times the median of |predicted value minus median(observed y)|, so it never compares a prediction with its own observation. The printed formula gives 1.483 for perfect predictions and 0.0 for the constant median prediction, reversing the sensible MAE ordering of 0.0 versus 2.2. A median absolute deviation of the errors, centred on the median error, gives 0.0 for perfect predictions instead. I checked the following discussion, Section 6, the Conclusions, and the whole paper for a footnote, appendix, erratum, or alternative reading that redefines the symbols; none corrects Equation (15), and the text instead presents MAD as an error-scale measure whose magnitude corresponds to the typical error. The flaw is therefore real as printed, major for the specific robust alternative in Section 5.3, while not overturning the separate normal-versus-Laplace argument for RMSE and MAE.
  - **Anchor (Section 5.3 (Robust inference), paragraph introducing Equation (15), `text`):**
    > emerged, including the median absolute deviation or MAD,
  - **Anchor (Section 5.3, Equation (15), `text`):**
    > MAD = bmediann
    > i=1| ˆyi −median(y)|,
  - **Anchor (Section 5.3, text following Equation (15) on MAD robustness, `text`):**
    > MADσ). Although MAD is less theoretically grounded, empirical evidence indicates it is more robust than MAE. MAD
  - **Anchor (Section 5.3, paragraph beginning In addition to being robust, MAD and MAE also preserve scale, `text`):**
    > scalepreserving error metrics have the same units as the data, such
    > that their magnitude roughly corresponds to the magnitude of
    > the typical error.

### [LOW] Equations (8), (9) and (12) omit the per-observation normalising factor/product, and Equation (11) misnames the sum of squares as the L2 norm (`tkt_5d342b8d5692`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Several displayed formulas in Sections 3 and 4 are misstated as printed. In Equations (8) and (9) the Gaussian normalising constant 1/sqrt(2 pi sigma^2) is written once outside the product over observations instead of once per observation (equivalently, raised to the power n). Equation (12) gives a single Laplace term with no product over observations and writes y instead of y_i inside a sum indexed by i in the surrounding derivation. Equation (11) also calls the sum of squared errors itself the L2 norm. The later log-likelihoods in Equations (10) and (13) use the correct per-observation factors and sums, and dividing the sum of squares by n does give the mean squared error, so the model rankings and the main conclusions are unchanged when the scale parameter is held fixed; the errors are in the printed intermediate formulas, not in the final equivalence.

**Evidence Anchors:**
- **Location:** Section 3, text after Equation (8) describing the product (`text`)
> where 5 is the product of the terms, μ is the population
- **Location:** Section 3, Equation (10) (`text`)
> logL = −nlogσ −n
- **Location:** Section 3, Equation (11) (`text`)
> (y −f (θ,xi))2,
- **Location:** Section 3, text after Equation (11) (`text`)
> which is the L2 norm. Dividing by n also has no effect on the
- **Location:** Section 4, Equation (12) (`text`)
> L(θ,b|y,x) = 1
- **Location:** Section 4, Equation (12), term inside the absolute value (`text`)
> −|y −f (θ,xi)|
- **Location:** Section 4, Equation (13) (`text`)
> logL = −nlog(2b) −1
- **Location:** Section 4, Equation (13), summed term (`text`)
> |yi −f (θ,xi)|,

**Math / Logic Trace:**

For n independent normal observations the likelihood must contain the normalising constant once per observation: prod_i [(2 pi sigma^2)^(-1/2) exp(-(y_i-mu)^2/(2 sigma^2))] = (2 pi sigma^2)^(-n/2) prod_i exp(...). Equations (8) and (9) as printed place a single 1/sqrt(2 pi sigma^2) outside the product. Taking logs of the printed Equation (8) gives -0.5 log(2 pi sigma^2) - sum e_i^2/(2 sigma^2), whereas Equation (10) correctly gives -n log sigma - (n/2) log(2 pi) - sum e_i^2/(2 sigma^2); with n = 3, sigma = 2 and errors [1, -1, 2] these are -2.3621 as printed versus -5.5863 from Equation (10), a gap of (n-1)/2 * log(2 pi sigma^2) = 3.2242. Equation (12) as printed is a single term (1/(2b)) exp(-|y - f(theta, x_i)|/b) with no product over i and y lacking subscript i, while Equation (13) correctly has -n log(2b) - (1/b) sum_i |y_i - f(theta, x_i)|; for b = 1.5 and the same errors the single-term log value is -1.7653 versus -5.9625 from Equation (13). Finally, Equation (11) is sum_i e_i^2 = 25 for e = [3, 4]; the L2 norm is sqrt(25) = 5, and (L2 norm)/n = 2.5, not the mean squared error 12.5 (the sum of squares divided by n, in squared units). Because the discrepancies in Equations (8)-(9) and (12) are constant with respect to theta when sigma or b is fixed, and because Equations (10) and (13) state the correct sums, the minimising/maximising equivalence for theta survives; hence minor impact.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Several displayed formulas in Sections 3 and 4 are misstated as printed. In Equations (8) and (9) the Gaussian normalising constant 1/sqrt(2 pi sigma^2) is written once outside the product over observations instead of once per observation (equivalently, raised to the power n). Equation (12) gives a single Laplace term with no product over observations and writes y instead of y_i inside a sum indexed by i in the surrounding derivation. Equation (11) also calls the sum of squared errors itself the L2 norm. The later log-likelihoods in Equations (10) and (13) use the correct per-observation factors and sums, and dividing the sum of squares by n does give the mean squared error, so the model rankings and the main conclusions are unchanged when the scale parameter is held fixed; the errors are in the printed intermediate formulas, not in the final equivalence.
  - **Anchor (Section 3, text after Equation (8) describing the product, `text`):**
    > where 5 is the product of the terms, μ is the population
  - **Anchor (Section 3, Equation (10), `text`):**
    > logL = −nlogσ −n
  - **Anchor (Section 3, Equation (11), `text`):**
    > (y −f (θ,xi))2,
  - **Anchor (Section 3, text after Equation (11), `text`):**
    > which is the L2 norm. Dividing by n also has no effect on the
  - **Anchor (Section 4, Equation (12), `text`):**
    > L(θ,b|y,x) = 1
  - **Anchor (Section 4, Equation (12), term inside the absolute value, `text`):**
    > −|y −f (θ,xi)|
  - **Anchor (Section 4, Equation (13), `text`):**
    > logL = −nlog(2b) −1
  - **Anchor (Section 4, Equation (13), summed term, `text`):**
    > |yi −f (θ,xi)|,
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the printed PDF and parsed text, and re-ran the standalone numerical check. Equations (8) and (9) place a single 1/sqrt(2 pi sigma squared) outside the product over observations instead of once per observation. With errors [1, -1, 2], n = 3 and sigma = 2, the literal Equation (8) log-likelihood is -2.362085713764618 whereas Equation (10) gives -5.586257141293854, a difference of -3.2241714275292357 matching (n-1)/2 times log(2 pi sigma squared). Equation (12) is a single Laplace term with y lacking the i subscript and no product over observations: for b = 1.5 its literal log value is -1.7652789553347765 versus -5.962503532670995 from Equation (13). Equation (11), the sum of squared errors, is also misnamed: for errors [3, 4] the sum of squares is 25.0, the L2 norm is 5.0 and that divided by n is 2.5, not the mean squared error 12.5. No footnote, appendix, discussion passage, or conclusion corrects these printed intermediate formulas. I agree the impact is minor rather than major because Equations (10) and (13) state the correct per-observation sums, and the discrepancies do not change the minimising/maximising ranking for the model parameters when the scale is held fixed or profiled in the usual monotonic way.
  - **Anchor (Section 3, text after Equation (8) describing the product, `text`):**
    > where 5 is the product of the terms, μ is the population
  - **Anchor (Section 3, Equation (10), `text`):**
    > logL = −nlogσ −n
  - **Anchor (Section 3, Equation (11), `text`):**
    > (y −f (θ,xi))2,
  - **Anchor (Section 3, text after Equation (11), `text`):**
    > which is the L2 norm. Dividing by n also has no effect on the
  - **Anchor (Section 4, Equation (12), `text`):**
    > L(θ,b|y,x) = 1
  - **Anchor (Section 4, Equation (12), term inside the absolute value, `text`):**
    > −|y −f (θ,xi)|
  - **Anchor (Section 4, Equation (13), `text`):**
    > logL = −nlog(2b) −1
  - **Anchor (Section 4, Equation (13), summed term, `text`):**
    > |yi −f (θ,xi)|,


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
