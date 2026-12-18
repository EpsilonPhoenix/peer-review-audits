import json, subprocess, pathlib
root = pathlib.Path("/tmp/apr-swarm-work/paper_23f012a5977b/data/papers/10_1007_s00181_025_02807_z_679784ac30")
lines = (root/"parsed/paper.md").read_text(encoding="utf-8").splitlines()
def L(n): return lines[n-1]  # 1-based, exact line from paper.md
s6 = (root/"analysis/verify_s6.py").read_text(encoding="utf-8")
s7 = (root/"analysis/verify_s7.py").read_text(encoding="utf-8")
out6 = subprocess.run(["/home/epsilon/Desktop/auto-peer-review/.venv/bin/python", str(root/"analysis/verify_s6.py")], capture_output=True, text=True, check=True).stdout
out7 = subprocess.run(["/home/epsilon/Desktop/auto-peer-review/.venv/bin/python", str(root/"analysis/verify_s7.py")], capture_output=True, text=True, check=True).stdout

ticket1 = {
  "violation_type": "math_derivation_error",
  "severity": "low",
  "title": "Long-difference main covariate coefficient is mislabeled as the moderating effect",
  "headline": "A sentence in the event-study section equates the wrong long-difference coefficient with the moderating effect, although the treatment-effect equivalence itself is correct.",
  "impact_tier": "minor",
  "summary": (
    "In Section 6, after presenting the long-difference regression (6.5), the paper states that the coefficients "
    "on the centered covariates in that regression are the same as the moderating effects in the long leads-and-lags "
    "regression (6.4). That is not correct for the main covariate coefficients as written. In (6.5) the main covariate "
    "coefficient is the never-treated group's trend slope between the reference period and period s, whereas the "
    "moderating effect in (6.4) equals the coefficient on the treated-group interaction with the centered covariates "
    "in (6.5). The equivalence of the treatment-effect and pre-trend coefficients themselves is correct, so this is a "
    "localized mislabeling of one secondary coefficient mapping rather than a failure of the main event-study equivalence."
  ),
  "claim_ids": ["C4"],
  "direction": "weakens",
  "anchors": [
    {"exact_quote": L(1163), "location": "Section 6, discussion of equation (6.5)", "source_kind": "text", "file_path": "parsed/paper.md"},
    {"exact_quote": L(1160), "location": "Section 6, equation (6.5)", "source_kind": "text", "file_path": "parsed/paper.md"}
  ],
  "math_or_logic_trace": (
    "For fixed cohort g and period s, write the (6.4) never-treated trend slope from reference period g-1 to s as "
    "pi_s - pi_{g-1} (with pi_1 = 0 normalization when g-1 = 1) and the moderating effect as delta_gs. In the long "
    "difference y_is - y_i,g-1, never-treated units have covariate slope pi_s - pi_{g-1}, while cohort-g units have "
    "slope (pi_s - pi_{g-1}) + delta_gs because their outcome additionally contains delta_gs * (x_i - xbar_g). "
    "Regression (6.5) regresses on 1, dg, xdot_ig, dg*xdot_ig, which is a reparameterization of separate intercepts and "
    "slopes by group. Hence the main xdot_ig coefficient equals pi_s - pi_{g-1}, while the dg*xdot_ig interaction "
    "coefficient equals the treated-minus-control slope difference delta_gs. The main coefficient therefore equals the "
    "moderating effect only in the special case pi_s = pi_{g-1}. The verification script builds data exactly in the "
    "(6.4) span with pi_t = 0.3*t and delta_4,5 = 0.8: the (6.4) moderating effect and the (6.5) interaction both equal "
    "0.8000, while the (6.5) main covariate coefficient equals 0.6000 (= pi_5 - pi_3), a difference of -0.2000."
  ),
  "verification_script": s6,
  "verification_stdout": out6,
  "related_flag_ids": []
}

ticket2 = {
  "violation_type": "math_derivation_error",
  "severity": "low",
  "title": "Worked one-year exposure weight uses the wrong cohort weight for the last cohort",
  "headline": "The worked example for the one-year exposure effect uses a weight for the last cohort that contradicts the paper's own weight definition, so the printed example weights do not sum to one.",
  "impact_tier": "minor",
  "summary": (
    "Section 7 defines exposure-time weights that are positive and sum to one, with the e=1 weight for cohort g given by "
    "N_g divided by the total number of units in cohorts q through T-1. In the worked example for the one-year exposure "
    "effect, however, the final term is printed with the e=0 weight for cohort T-1, whose denominator includes cohort T. "
    "The correct subscript is the e=1 weight. The general formulas (7.5)-(7.6) stated just above are correct, so the "
    "aggregation method itself is sound; only the literal worked example is misprinted."
  ),
  "claim_ids": ["C2", "C4"],
  "direction": "weakens",
  "anchors": [
    {"exact_quote": L(1384), "location": "Section 7, worked exposure-time weights after equation (7.6)", "source_kind": "text", "file_path": "parsed/paper.md"},
    {"exact_quote": L(1389), "location": "Section 7, definition of the e=1 weights", "source_kind": "text", "file_path": "parsed/paper.md"},
    {"exact_quote": L(1390), "location": "Section 7, definition of the e=1 weights", "source_kind": "text", "file_path": "parsed/paper.md"},
    {"exact_quote": L(1378), "location": "Section 7, text following equation (7.6)", "source_kind": "text", "file_path": "parsed/paper.md"}
  ],
  "math_or_logic_trace": (
    "Let S_{T-1} = N_q + ... + N_{T-1} and S_T = S_{T-1} + N_T. The paper's e=1 definition gives omega_{T-1,1} = "
    "N_{T-1}/S_{T-1}, whereas the e=0 weight used in the printed example is omega_{T-1,0} = N_{T-1}/S_T. The shortfall "
    "is omega_{T-1,1} - omega_{T-1,0} = N_{T-1}*N_T/(S_{T-1}*S_T) > 0 whenever both cohorts are nonempty, so the printed "
    "example weights sum to 1 - N_{T-1}*N_T/(S_{T-1}*S_T) < 1, contradicting the stated sum-to-one property. With four "
    "cohorts of 10 units each the correct e=1 weights are 1/3, 1/3, 1/3 (sum 1.0000), while using the printed e=0 weight "
    "0.2500 for the last cohort gives a sum of 0.9167, as shown by the verification script."
  ),
  "verification_script": s7,
  "verification_stdout": out7,
  "related_flag_ids": []
}

submission = {
  "new_tickets": [ticket1, ticket2],
  "clean_audit_summary": None,
  "checks_performed": [
    "Numerically verified Theorem 3.1 and Corollary 3.2 on a simulated balanced panel: two-way Mundlak pooled OLS reproduced two-way fixed-effects coefficients, dropping time-constant/time-only controls left them unchanged, and one-way random-effects GLS at variance ratios 0.3 and 0.7 reproduced all pooled-OLS coefficients (max differences about 1e-14).",
    "Numerically verified Proposition 5.2 and equation (5.16) on a simulated staggered panel with covariates: cohort imputation, pooled OLS on cohort dummies, extended two-way fixed effects, random effects, and Borusyak-Jaravel-Spiess imputation gave identical cohort-by-period ATTs (max differences about 1e-14).",
    "Numerically verified the Section 6 leads-and-lags equivalence: regression (6.4) coefficients for ATTs and pre-trends matched the Callaway-Sant'Anna long-difference regressions (6.5), and the (6.5) treated-group interaction coefficients matched the (6.4) moderating effects; the (6.5) main covariate coefficients did not (ticket 1).",
    "Numerically verified Section 8 heterogeneous cohort trends: adding cohort-specific linear trends made pooled OLS identical to trend-adjusted imputation, and the closed-form three-period formula (8.3) matched the regression coefficient exactly; cluster-robust t statistics for the trend/pre-trend coefficients matched in absolute value as claimed.",
    "Checked scope conditions in simulations: with all units eventually treated the dropped-final-cohort extended TWFE matched pooled OLS for the relative effects; with time-varying covariates pooled OLS still matched imputation but not two-way fixed effects, as stated; and the unbalanced-panel pooled regression (10.6) for common timing reproduced fixed-effects estimates exactly.",
    "Audited Sections 4 and 7 formulas and counts, including the identification conditions for Procedure 4.1, the overall and exposure-time aggregation weights (7.1)-(7.6), and the Appendix A proof of Proposition A.1; this check found the worked e=1 weight inconsistency in Section 7 (ticket 2) while the general aggregation formulas were correct."
  ]
}

out = root/"analysis/pkt_34a7beeb77a0_submission.json"
out.write_text(json.dumps(submission, ensure_ascii=False, indent=2), encoding="utf-8")
print("wrote", out)
print("--- ticket1 stdout ---\n"+out6+"--- ticket2 stdout ---\n"+out7)
