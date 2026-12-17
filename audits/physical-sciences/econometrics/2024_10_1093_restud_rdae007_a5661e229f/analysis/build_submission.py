import json, pathlib
root = pathlib.Path("/tmp/apr-swarm-work/paper_c2b8ccf4797e/data/papers/10_1093_restud_rdae007_a5661e229f")
sign_script = (root/"analysis/verify_sign_typo.py").read_text(encoding="utf-8")
prop6_script = (root/"analysis/verify_prop6.py").read_text(encoding="utf-8")
sign_stdout = """Expected outcomes from Table 1: {('A', 1): 2.0, ('A', 2): 9.0, ('A', 3): 18.0, ('B', 1): 5.0, ('B', 2): 8.0, ('B', 3): 18.0}
OLS static coefficient: 2.5000
Proposition 3 estimand tau_A2 + 0.5*tau_B3 - 0.5*tau_A3: 2.5000
Formula printed in text (YB2-YA2) - 0.5*(YB1-YA1) - 0.5*(YB3-YA3): -2.5000
Printed formula equals negative of OLS: True
Homogeneous tau=10 case, printed formula: -10.0000 (correct static OLS value is 10.0000)"""
prop6_stdout = """E[Y_A4(0)] = alpha_A + beta_4: smallest possible max coefficient mismatch = 1.0000 -> NO unbiased linear estimator from untreated observations
E[Y_B4(0)] = alpha_B + beta_4: smallest possible max coefficient mismatch = 1.0000 -> NO unbiased linear estimator from untreated observations
difference part alpha_A - alpha_B: smallest possible max coefficient mismatch = 0.0000 -> exists
Difference estimator (YA4-YB4)-(YA1-YB1) = 7 vs true tau_A4-tau_B4 = 7
Conclusion: aggregate difference is identified and unbiased, but no individually
unbiased imputation of E[Y_A4(0)] or E[Y_B4(0)] from untreated data exists,
so Proposition 6 Step 1 cannot be carried out as stated for this estimand."""

ticket_sign = {
  "violation_type": "math_derivation_error",
  "severity": "low",
  "title": "Sign error in the printed static-estimator formula in Section 3.3",
  "summary": "Proposition 3 itself is correct: in the two-unit example in Table 1, the standard static estimator puts weight 1 on the early unit's first effect, weight 1/2 on the late unit's effect, and weight -1/2 on the early unit's long-run effect. But the sentence that follows writes the estimator as a combination of the period-by-period outcome differences with the opposite overall sign. Evaluated on the expected outcomes in Table 1, the printed expression gives the negative of the static regression coefficient; for example, when every treated effect equals 10, the printed expression returns -10 instead of 10. This is a localized sign error in the illustrative formula and does not change Proposition 3's conclusion or any later result.",
  "headline": "The worked formula for the standard estimator gives the opposite sign",
  "impact_tier": "minor",
  "claim_ids": ["C1"],
  "direction": "weakens",
  "anchors": [
    {"exact_quote": "weight (−1/2). Thus, larger long-run effects make the coefficient smaller.", "location": "Section 3.3, discussion following Proposition 3", "source_kind": "text"},
    {"exact_quote": "= (YB2 −YA2) −1", "location": "Section 3.3, paragraph following Proposition 3 giving the static estimator formula", "source_kind": "text"},
    {"exact_quote": "2(YB1 −YA1) −1", "location": "Section 3.3, paragraph following Proposition 3 giving the static estimator formula", "source_kind": "text"},
    {"exact_quote": "2(YB3 −YA3).18", "location": "Section 3.3, paragraph following Proposition 3 giving the static estimator formula", "source_kind": "text"}
  ],
  "math_or_logic_trace": "Step 1: Table 1 (unit A treated at t=2, unit B at t=3, beta_1=0) gives expected outcomes alpha_A, alpha_A+beta_2+tau_A2, alpha_A+beta_3+tau_A3 for A and alpha_B, alpha_B+beta_2, alpha_B+beta_3+tau_B3 for B. Step 2: Direct OLS of Y on unit effects, period effects and the treatment indicator for these expected outcomes returns tau_A2 + (1/2)tau_B3 - (1/2)tau_A3, exactly Proposition 3; e.g. with alpha_A=2, alpha_B=5, beta=(0,3,7), tau_A2=4, tau_A3=9, tau_B3=6 both OLS and Proposition 3 give 2.5. Step 3: The formula printed in the following paragraph, (YB2-YA2) - (1/2)(YB1-YA1) - (1/2)(YB3-YA3), expands to -(tau_A2 + (1/2)tau_B3 - (1/2)tau_A3) plus the same unit and period terms, i.e. it is the negative of the OLS estimator in this design; in the numeric example it gives -2.5, and in the homogeneous case tau=10 for all treated observations it gives -10 instead of 10. Therefore the printed expression has an overall sign error, while Proposition 3's estimand and negative weight are correct.",
  "verification_script": sign_script,
  "verification_stdout": sign_stdout,
  "related_flag_ids": []
}

ticket_prop6 = {
  "violation_type": "math_derivation_error",
  "severity": "medium",
  "title": "Proposition 6 Step 1 requires individually unbiased imputations that need not exist",
  "summary": "Section 4.1 states that any linear estimator unbiased for a weighted sum of effects can be obtained by first estimating, for every treated observation, its untreated outcome with an unbiased estimator that uses untreated observations only, and then averaging. That step is impossible for the paper's own identified difference estimand in footnote 20, tau_A4 - tau_B4: the difference of the two effects is identified, but neither individual untreated outcome at t=4 can be estimated unbiasedly from untreated data, because the period-4 effect never appears in any untreated observation. Proposition 6 as stated therefore needs either an extra condition that each weighted effect is individually identified, or a weakening of Step 1 to require only that the weighted sum of imputations be unbiased. The main efficient estimator for identified weighted sums in Theorems 1-2 is unaffected, because arbitrary normalizations cancel in the aggregate, but the generality claimed for Proposition 6 does not hold as written.",
  "headline": "The claim that every unbiased estimate can be built by filling in missing outcomes one by one fails for a comparison of two effects",
  "impact_tier": "major",
  "claim_ids": ["C3"],
  "direction": "weakens",
  "anchors": [
    {"exact_quote": "Proposition 6 (Imputation representation for all unbiased estimators).", "location": "Section 4.1, Proposition 6 statement", "source_kind": "text"},
    {"exact_quote": "that is, a null Assumption 3) can be obtained via imputation:", "location": "Section 4.1, Proposition 6 statement", "source_kind": "text"},
    {"exact_quote": "by some unbiased linear estimator", "location": "Section 4.1, Proposition 6, Step 1", "source_kind": "text"},
    {"exact_quote": "using data from the untreated observations only.", "location": "Section 4.1, Proposition 6, Step 1", "source_kind": "text"},
    {"exact_quote": "τA4 −τB4 would be identified (by (YA4 −YB4) −(YA1 −YB1)), even though neither τA4 nor τB4 is identified.", "location": "Section 3.4, footnote 20 on Proposition 5", "source_kind": "footnote"}
  ],
  "math_or_logic_trace": "Counterexample from the paper's footnote 20: extend Table 1 to t=4 (A treated at t=2, B at t=3), and take the estimand tau_w = tau_A4 - tau_B4 (weights 1 and -1, allowed for difference estimands in Section 2). The linear estimator (YA4-YB4) - (YA1-YB1) is unbiased for this difference under Assumptions 1' and 2 with arbitrary heterogeneity, since its expectation is (alpha_A+beta_4+tau_A4) - (alpha_B+beta_4+tau_B4) - (alpha_A+beta_1) + (alpha_B+beta_1) = tau_A4 - tau_B4. Untreated observations are only A1, B1, B2, with expectations alpha_A+beta_1, alpha_B+beta_1, alpha_B+beta_2 in parameters [alpha_A, alpha_B, beta_1, beta_2, beta_3, beta_4]. A linear estimator from these three observations can unbiasedly estimate E[Y_A4(0)]=alpha_A+beta_4 only if coefficients c satisfy c @ U = (1,0,0,0,0,1), where U is the 3x6 untreated expectation matrix; beta_4 never appears in U, so the smallest possible mismatch is 1.0 and no such estimator exists (same for E[Y_B4(0)]). By contrast alpha_A-alpha_B is in the row space of U with mismatch 0.0, which is why the aggregate difference is identified. Hence Proposition 6 Step 1, which requires an individually unbiased imputation for every treated observation, cannot be carried out for this unbiased linear estimator of an identified estimand, contradicting the proposition as stated; only a jointly/weighted-unbiased version of the step holds.",
  "verification_script": prop6_script,
  "verification_stdout": prop6_stdout,
  "related_flag_ids": []
}

submission = {
  "new_tickets": [ticket_sign, ticket_prop6],
  "clean_audit_summary": None,
  "checks_performed": [
    "Proposition 3 and Table 1: recomputed the static regression weights from the Table 1 expected outcomes by direct OLS; treated-observation weights are 1 on tau_A2, -1/2 on tau_A3 and +1/2 on tau_B3, matching Proposition 3 and confirming the negative long-run weight -1/2. This recomputation exposed the separate overall-sign error in the illustrative estimator formula printed immediately afterwards (ticket 1).",
    "Proposition 1 (Section 3.2): verified the trend shift {tau_h + kappa(h+1)} is absorbed by adding kappa*t to period effects and subtracting kappa*E_i from unit effects (the shift is zero at the excluded horizon h=-1); numerically confirmed a rank deficiency of the fully dynamic design without never-treated units and no deficiency (beyond the usual fixed-effect normalization) once a never-treated unit is added and coded with no horizon dummies.",
    "Proposition 5 (Section 3.4): verified the period-shift argument - at horizons K_it >= max E_i - min E_i, calendar time is at least the latest event date, so every observed unit is treated and that period effect can be shifted against all treatment effects in that period, changing any nonzero non-negative weighted sum; this matches footnote 20's statement that differences such as tau_A4 - tau_B4 can still be identified.",
    "Proposition 4 (Section 3.3): enumerated 1,358 complete-panel configurations with genuine staggered variation (at least two distinct finite event dates, up to 6 periods and 6 units, including never-treated units) and found the stated equivalence (no negative static weights iff N*_1 >= N*_0) holds in every case; the degenerate single-cohort case with no never-treated units has the treatment indicator collinear with period effects, so the static coefficient is undefined and was not counted.",
    "Section 3.4 semi-dynamic example: expanded the printed long-run estimator [(YA3-YA1)-(YB3-YB1)] + [(YA2-YA1)-(YB2-YB1)] and confirmed it equals tau_A3 - tau_B3 + tau_A2, so it is biased for tau_A3 exactly when tau_A2 != tau_B3, as stated.",
    "Theorem 1 (Section 4.1): checked the Gauss-Markov logic - under Assumptions 1', 2 and 3' the regression in equation (4) is correctly specified with fixed design, so (generalized-inverse) OLS is unbiased for estimable combinations even with non-spherical errors and is the unique minimum-variance linear unbiased estimator under spherical errors for identified estimands.",
    "Theorem 2 (Section 4.1): numerically verified that full-sample OLS with saturated treated-observation effects equals the untreated-only imputation estimator for identified estimands (e.g. tau_A2 and tau_A3-tau_B3 in the Table 1 design, and all effects when a never-treated unit covers every period), while individual non-identified effects depend on the normalization chosen - aggregate invariance that leaves Theorem 2's conclusion intact.",
    "Proposition 6 (Section 4.1): tested the Step 1 requirement with the footnote-20 difference estimand by linear algebra (row space of the untreated expectation matrix); neither E[Y_A4(0)] nor E[Y_B4(0)] admits an unbiased linear estimator from untreated observations (minimum coefficient mismatch 1.0) although their difference and tau_A4-tau_B4 are identified - this is ticket 2.",
    "Proposition 7 / Assumption 6 (Section 4.2): verified by Minkowski's inequality that bounded variances plus independent units bound the estimator variance by a constant times the clustered Herfindahl index, so Assumption 6 indeed delivers L2 consistency; also checked the footnote-24 eigenvalue bounds for the covariance matrix (largest eigenvalue at most the trace, and at most the largest variance when errors are uncorrelated).",
    "Proposition 8 (Section 4.2): checked that the stated conditions (uniform 2+kappa moments, the weight-concentration condition scaled by sqrt(n_H), and liminf n_H sigma_w^2 > 0) are the standard Lindeberg-type requirements for asymptotic normality of the independent unit-level sums - no algebraic contradiction found.",
    "Theorem 3 and equation (8) (Section 4.3): read equation (8) from the typeset page and verified by differentiation that its weights minimize the single-group excess variance sigma_tau^2 = sum_i (sum_t v_it (tau_it - tau_bar))^2; also verified that unit-specific nuisance estimates drop out of the per-unit sums in equation (7) because unbiasedness forces sum_t v_it A_it' = 0 for each unit's parameters.",
    "Proposition 9 / Test 1 (Section 4.4): verified algebraically that OLS estimator weights lie in the column space of the regression design, so the untreated-observation segment of the Theorem 1 estimator's weights is orthogonal to the pre-trend coefficient weights under spherical errors, giving zero covariance (and independence under normality) as stated.",
    "Section 2 framework: checked the equivalence of Assumptions 3 and 3' by dimension counting (null space of a full-row-rank B has dimension N1-M), the homogeneous/null special cases, the footnote-7 slope weights (R_it - Rbar)/sum(R_js-Rbar)^2 by the linear-projection formula, and the Table 1 normalization beta_1=0 against the table entries.",
    "Deterministic forensics triage: reviewed the forensics summary (9 checks run, 0 flags) and found no contradicting flags in Sections 2-4 or Table 1; no replication files are present in the workspace, so the theory audit was performed by independent algebraic and numerical recomputation as recorded above."
  ]
}
out = root/"analysis/pkt_3f14d1195823_submission.json"
out.write_text(json.dumps(submission, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
print("wrote", out)
