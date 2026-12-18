import json, subprocess, pathlib, sys
root = pathlib.Path("/tmp/apr-swarm-work/paper_2ed505307ab9/data/papers/arxiv_1812_01723_1716910779")
paper_text = (root / "parsed/paper.md").read_text()

script_twfe = r'''# Standalone verification: Table 1 TWFE row vs the stated Simulation 1 designs.
# Paper numbers hardcoded from Table 1 (panel data, n=1000, 10000 replications):
# TWFE average bias / RMSE / Asy.V by design:
#   DGP1 -20.952 / 21.123 / 6392.2    DGP2 -19.286 / 19.468 / 6640.3
#   DGP3 -13.170 / 13.364 / 12687.9   DGP4 -16.385 / 16.538 / 13160.7
# Method: exact Gauss-Hermite integration over the stated distribution
# X ~ N(0, I4). In a balanced two-period panel the TWFE coefficient (with or
# without time-invariant covariates in levels) is algebraically the treated
# minus comparison difference in mean changes. The change has conditional
# mean f_reg(Wreg) (the time-invariant term cancels, true ATT = 0), so its
# probability limit is E[f_reg(Wreg)|D=1] - E[f_reg(Wreg)|D=0], computed here
# directly from the stated DGPs. No files are read.
import math
import numpy as np

paper = {1: (-20.952, 21.123, 6392.2), 2: (-19.286, 19.468, 6640.3),
         3: (-13.170, 13.364, 12687.9), 4: (-16.385, 16.538, 13160.7)}

k = 16
nodes, weights = np.polynomial.hermite.hermgauss(k)
xs = np.sqrt(2.0) * nodes
ws = weights / np.sqrt(np.pi)
grids = np.meshgrid(xs, xs, xs, xs, indexing="ij")
X = np.stack([g.ravel() for g in grids], axis=1)
Wt = np.einsum("i,j,k,l->ijkl", ws, ws, ws, ws).ravel()

# Transformed covariates as stated, standardized by their population
# mean and standard deviation (computed from the same integration nodes).
T = np.column_stack([
    np.exp(0.5 * X[:, 0]),
    10.0 + X[:, 1] / (1.0 + np.exp(X[:, 0])),
    (0.6 + X[:, 0] * X[:, 2] / 25.0) ** 3,
    (20.0 + X[:, 1] + X[:, 3]) ** 2,
])
mu_t = np.sum(Wt[:, None] * T, axis=0)
sd_t = np.sqrt(np.sum(Wt[:, None] * T ** 2, axis=0) - mu_t ** 2)
Z = (T - mu_t) / sd_t

def freg(W):
    return 210.0 + 27.4 * W[:, 0] + 13.7 * (W[:, 1] + W[:, 2] + W[:, 3])

def fps(W):
    return 0.75 * (-W[:, 0] + 0.5 * W[:, 1] - 0.25 * W[:, 2] - 0.1 * W[:, 3])

for dgp in (1, 2, 3, 4):
    Wreg = Z if dgp in (1, 2) else X
    Wps = Z if dgp in (1, 3) else X
    p = 1.0 / (1.0 + np.exp(-fps(Wps)))
    f = freg(Wreg)
    Ep = np.sum(Wt * p)
    mu1 = np.sum(Wt * f * p) / Ep
    mu0 = np.sum(Wt * f * (1.0 - p)) / (1.0 - Ep)
    plim = mu1 - mu0
    # True asymptotic variance (x n) of the difference in mean changes:
    # Var(change|D=1)/P(D=1) + Var(change|D=0)/P(D=0); change noise var = 2.
    var1 = np.sum(Wt * p * (f - mu1) ** 2) / Ep + 2.0
    var0 = np.sum(Wt * (1.0 - p) * (f - mu0) ** 2) / (1.0 - Ep) + 2.0
    true_asyv = var1 / Ep + var0 / (1.0 - Ep)
    bias_p, rmse_p, asyv_p = paper[dgp]
    emp_var_n = (rmse_p ** 2 - bias_p ** 2) * 1000.0
    mcse = math.sqrt(max(rmse_p ** 2 - bias_p ** 2, 0.0)) / math.sqrt(10000)
    print(f"DGP{dgp}: TWFE plim under stated DGP = {plim:.3f} | Table 1 bias = {bias_p:.3f} "
          f"| difference = {bias_p - plim:.3f} ({(bias_p - plim) / mcse:.1f} Monte Carlo SEs) | "
          f"true Asy.V = {true_asyv:.1f} | Table 1 Asy.V = {asyv_p:.1f} | "
          f"Table 1 Asy.V / empirical Var*n from Table 1 = {asyv_p / emp_var_n:.3f}")
'''

script_or = r'''# Standalone verification: Table 1 outcome-regression (OR) row vs stated designs.
# Paper numbers hardcoded from Table 1 (panel data, n=1000, 10000 replications):
# OR average bias / RMSE by design:
#   DGP1 -0.001 / 0.100   DGP2 -0.001 / 0.100
#   DGP3 -1.384 / 1.868   DGP4 -5.204 / 5.364
# Method: exact Gauss-Hermite integration over the stated distribution
# X ~ N(0, I4). The panel OR estimator fits the change in outcome on the
# observed covariates by OLS among comparison units and averages the
# residual change over treated units. Its probability limit is computed
# here from the stated DGPs: population OLS coefficients among controls
# (weighted by 1-p), then E[D*(f_reg(Wreg) - mu0(Z))]/E[D].
# No files are read.
import math
import numpy as np

paper = {1: (-0.001, 0.100), 2: (-0.001, 0.100), 3: (-1.384, 1.868), 4: (-5.204, 5.364)}

k = 16
nodes, weights = np.polynomial.hermite.hermgauss(k)
xs = np.sqrt(2.0) * nodes
ws = weights / np.sqrt(np.pi)
grids = np.meshgrid(xs, xs, xs, xs, indexing="ij")
X = np.stack([g.ravel() for g in grids], axis=1)
Wt = np.einsum("i,j,k,l->ijkl", ws, ws, ws, ws).ravel()

T = np.column_stack([
    np.exp(0.5 * X[:, 0]),
    10.0 + X[:, 1] / (1.0 + np.exp(X[:, 0])),
    (0.6 + X[:, 0] * X[:, 2] / 25.0) ** 3,
    (20.0 + X[:, 1] + X[:, 3]) ** 2,
])
mu_t = np.sum(Wt[:, None] * T, axis=0)
sd_t = np.sqrt(np.sum(Wt[:, None] * T ** 2, axis=0) - mu_t ** 2)
Z = (T - mu_t) / sd_t
Xobs = np.column_stack([np.ones(len(X)), Z])

def freg(W):
    return 210.0 + 27.4 * W[:, 0] + 13.7 * (W[:, 1] + W[:, 2] + W[:, 3])

def fps(W):
    return 0.75 * (-W[:, 0] + 0.5 * W[:, 1] - 0.25 * W[:, 2] - 0.1 * W[:, 3])

for dgp in (1, 2, 3, 4):
    Wreg = Z if dgp in (1, 2) else X
    Wps = Z if dgp in (1, 3) else X
    p = 1.0 / (1.0 + np.exp(-fps(Wps)))
    f = freg(Wreg)
    wc = (1.0 - p) * Wt
    XtWX = (Xobs * wc[:, None]).T @ Xobs
    XtWy = (Xobs * wc[:, None]).T @ f
    beta = np.linalg.solve(XtWX, XtWy)
    mu0 = Xobs @ beta
    Ep = np.sum(Wt * p)
    plim = np.sum(Wt * p * (f - mu0)) / Ep
    bias_p, rmse_p = paper[dgp]
    mcse = math.sqrt(max(rmse_p ** 2 - bias_p ** 2, 0.0)) / math.sqrt(10000)
    print(f"DGP{dgp}: OR probability limit under stated DGP = {plim:.3f} | "
          f"Table 1 bias = {bias_p:.3f} | difference = {bias_p - plim:.3f} "
          f"({(bias_p - plim) / mcse:.1f} Monte Carlo SEs)")
'''

def run_script(src, name):
    p = root / "analysis" / name
    p.write_text(src)
    r = subprocess.run([sys.executable, str(p)], cwd=root, capture_output=True, text=True, timeout=120)
    if r.returncode != 0:
        print(r.stdout); print(r.stderr); raise SystemExit(f"script {name} failed")
    return r.stdout

out_twfe = run_script(script_twfe, "verify_twfe_table1.py")
out_or = run_script(script_or, "verify_or_table1.py")
print(out_twfe)
print(out_or)

def anchor(quote, location, kind):
    assert quote in paper_text, f"ANCHOR NOT FOUND: {quote!r}"
    return {"exact_quote": quote, "location": location, "source_kind": kind, "file_path": "parsed/paper.md"}

ticket_twfe = {
    "violation_type": "code_table_mismatch",
    "severity": "medium",
    "title": "Table 1 TWFE biases do not match the stated simulation designs in DGP1 and DGP2, and TWFE variances are overstated in DGP3 and DGP4",
    "summary": "In the panel simulation study the two-way fixed effects estimator is reported as having average bias -20.952 in design 1 and -19.286 in design 2, with root mean square errors of 21.123 and 19.468. Those numbers cannot arise from the designs as described. In a balanced two-period panel this estimator is exactly the difference between treated and comparison units in their average change over time, and under the stated designs (where the true effect is zero and the change is driven by the stated outcome function) its long-run bias is -12.18 in design 1 and -9.89 in design 2, roughly half the reported magnitudes. The gaps are hundreds of Monte Carlo standard errors over 10,000 replications, while the same calculation reproduces the reported design 4 bias almost exactly (-16.36 versus -16.39), which validates the calculation. In designs 3 and 4 the reported average variance for this estimator is also about two and a half times its actual sampling variance (ratios 2.48 and 2.63 against the exact large-sample variance), so its intervals there are far wider than its actual variability warrants. The qualitative message that this estimator is badly biased survives (a bias of -12.18 is still nearly five standard errors from zero), but the Table 1 magnitudes for this headline comparison method are materially wrong in three of the four designs.",
    "headline": "A standard comparison method is made to look far worse in the simulations than the stated design allows",
    "impact_tier": "major",
    "claim_ids": ["C4"],
    "direction": "weakens",
    "anchors": [
        anchor("$\\widehat{\\tau}^{fe}$ | -20.952 | -20.965 | 21.123 | 6392.2 | 0.000 | 9.906 |",
               "Table 1, two-way fixed effects row, DGP1 and DGP2 columns", "table"),
        anchor("$\\widehat{\\tau}^{fe}$ | -13.170 | -13.194 | 13.364 | 12687.9 | 0.004 | 13.960 |",
               "Table 1, two-way fixed effects row, DGP3 and DGP4 columns", "table"),
        anchor("DGP1. \\ Y_{0}\\left( 0\\right) & =f_{reg}\\left( Z\\right) +v\\left( Z,D\\right)",
               "Simulation 1, definition of DGP1", "text"),
        anchor("In the aforementioned DGPs, the true ATT is zero, and $v$ plays",
               "Simulation 1, paragraph after the four designs", "text"),
        anchor("First, note that the TWFE estimator $\\widehat{\\tau }^{fe}$ is severely",
               "Simulation 1, discussion of Table 1", "text"),
    ],
    "math_or_logic_trace": "For a balanced two-period panel, pooled OLS of the outcome on a constant, period and treatment main effects, their interaction and time-invariant covariates gives a coefficient on the interaction that is algebraically identical to the difference in group means of the within-unit change (verified numerically; with unit fixed effects in place of the main effects it is the same estimand). The within-unit change is Y1-Y0 = f_reg(Wreg) + eps1 - eps0: the time-invariant term v(W,D) is the same in both periods and cancels, the errors have mean zero, and the stated true ATT in every design is 0. Hence the probability limit of the TWFE estimator is E[f_reg(Wreg)|D=1] - E[f_reg(Wreg)|D=0], with DGP1/DGP2 using f_reg(Z) and DGP3/DGP4 using f_reg(X), and treatment generated by the stated logistic index in Z (DGP1/DGP3) or in X (DGP2/DGP4). Exact 4-dimensional Gauss-Hermite integration over X~N(0,I4), standardizing the transformed covariates by their population moments, gives -12.177 (DGP1), -9.886 (DGP2), -12.787 (DGP3) and -16.362 (DGP4), versus Table 1 average biases -20.952, -19.286, -13.170 and -16.385. Using each row's own RMSE and bias, the Monte Carlo standard error of a reported average bias over 10,000 replications is sqrt(RMSE^2-bias^2)/100 = 0.027 (DGP1), 0.027 (DGP2), 0.023 (DGP3) and 0.022 (DGP4), so the DGP1 and DGP2 gaps (-8.775 and -9.400) are about 330 and 350 Monte Carlo standard errors, the DGP3 gap (-0.383) is about 17, and the DGP4 gap (-0.023) is about 1, i.e. the calculation is validated where the designs do not involve the transformed covariates in the outcome or treatment generation. The same integration gives the exact large-sample variance (times n) of the difference in mean changes as Var(change|D=1)/P(D=1)+Var(change|D=0)/P(D=0): 6222, 6236, 5117 and 4996 for DGP1-DGP4. Table 1's reported average plug-in variances are 6392.2 and 6640.3 in DGP1/DGP2 (ratios 1.03 and 1.07 to the truth, consistent internally, since Table 1 Asy.V divided by its own empirical Var*n implied by RMSE and bias is 0.89 and 0.94) but 12687.9 and 13160.7 in DGP3/DGP4, ratios 2.48 and 2.63 to the truth and 2.47 and 2.61 to Table 1's own empirical Var*n (5147.6 and 5037.2). A direct 1,000-2,000 replication Monte Carlo from the stated designs confirms the probability limits (TWFE biases -12.19, -9.90, -12.73 and -16.34) and gives empirical Var*n of about 6262, 6318, 5432 and 5325, so finite-sample-at-n=1000 effects do not explain the gaps. Either the numbers were produced by code that does not implement the designs and estimator as described, or the description does not match the code; as printed, Table 1's TWFE row is not reproducible from the paper's own design.",
    "verification_script": script_twfe,
    "verification_stdout": out_twfe,
    "related_flag_ids": [],
}

ticket_or = {
    "violation_type": "code_table_mismatch",
    "severity": "medium",
    "title": "Table 1 outcome-regression biases in DGP3 and DGP4 are about a third smaller in magnitude than the stated designs imply",
    "summary": "When the outcome model is misspecified (designs 3 and 4), Table 1 reports that the outcome-regression-only estimator has average bias -1.384 in design 3 and -5.204 in design 4. Under the designs as described, with the outcome change modelled by linear regression on the observed covariates fitted among comparison units, the long-run biases are -2.13 and -7.31: the reported values understate the magnitude of this estimator's failure by roughly 35 percent in design 3 and 29 percent in design 4. The gaps are about 59 and 162 Monte Carlo standard errors over 10,000 replications, using the standard errors implied by Table 1's own root mean square errors. The same calculation correctly returns zero bias in designs 1 and 2, where the outcome model is correctly specified, as Table 1 reports. This does not overturn the qualitative conclusion that the outcome-only estimator fails when its model is wrong - the corrected biases are larger, so that conclusion is strengthened - but the printed magnitudes, and every comparison of bias sizes built on them in the discussion of the both-models-wrong design, are not the magnitudes the stated designs produce. My own replications from the stated design (1,000-2,000 draws) give -2.10 and -7.27, confirming the exact-integration values, so this is not a finite-sample artefact.",
    "headline": "When both working models are wrong, one estimator's bias is understated by about a third",
    "impact_tier": "major",
    "claim_ids": ["C1", "C4"],
    "direction": "neutral",
    "anchors": [
        anchor("$\\widehat{\\tau}^{reg}$ | -1.384 | -1.365 | 1.868 | 1514.4 | 0.800 | 4.816 |",
               "Table 1, outcome regression row, DGP3 and DGP4 columns", "table"),
        anchor("-5.204 | -5.171 | 5.364 | 1666.6 | 0.015 | 5.053 |",
               "Table 1, outcome regression row, DGP4 columns", "table"),
        anchor("DGP3. \\ Y_{0}\\left( 0\\right) & =f_{reg}\\left( X\\right) +v\\left( X,D\\right)",
               "Simulation 1, definition of DGP3", "text"),
        anchor("consider OR models for $\\Delta Y\\,$ instead of OR models for $Y_{0}$ and $",
               "Simulation 1, description of estimator implementation", "text"),
        anchor("working models are misspecified. The simulation results are presented in",
               "Simulation 1, paragraph after the four designs", "text"),
    ],
    "math_or_logic_trace": "The panel outcome-regression estimator averages, over treated units, the observed change minus a linear model for the change fitted by OLS among comparison units on the observed covariates (the paper states it uses models for the change rather than separate period models; with separate period models on the same comparison sample the fitted change model is algebraically identical). Its probability limit is E[p(Xps) * (f_reg(Wreg) - Z'beta*)]/E[p(Xps)], where beta* is the population OLS coefficient from regressing the change (conditional mean f_reg(Wreg); the time-invariant term cancels and the true ATT is 0) on (1,Z) under the comparison-unit distribution, i.e. weighted by (1-p). Exact Gauss-Hermite integration over the stated X~N(0,I4) distribution, with the transformed covariates standardized by their population moments, gives probability limits 0.000 (DGP1), 0.000 (DGP2), -2.131 (DGP3) and -7.315 (DGP4), versus Table 1 average biases -0.001, -0.001, -1.384 and -5.204. Monte Carlo standard errors from Table 1's own RMSE/bias pairs are 0.013 (DGP3) and 0.013 (DGP4), so the gaps of +0.747 and +2.111 are roughly 59 and 162 Monte Carlo standard errors; they cannot be simulation noise over 10,000 replications, and direct replications from the stated design give -2.10 (2,000 reps) and -7.27 (1,000 reps). Fitting the change model on all units instead of comparison units would give -0.30 and -2.22, so the printed values match neither the estimator as defined nor that variant either. As with the TWFE row, the printed Table 1 outcome-regression row in the misspecified designs is not reproducible from the design and estimator as described; the correction enlarges, rather than overturns, the reported failure of the outcome-only estimator under misspecification.",
    "verification_script": script_or,
    "verification_stdout": out_or,
    "related_flag_ids": [],
}

submission = {
    "new_tickets": [ticket_twfe, ticket_or],
    "clean_audit_summary": "Apart from the two tickets above, the panel simulation evidence checked out on every dimension that can be verified from the printed numbers and the stated designs. An independent replication from the stated designs (1,000-2,000 replications per design, in analysis during the audit) reproduced the Table 1 biases and root mean square errors of the outcome-regression, inverse-probability-weighted (both versions) and doubly robust estimators in DGP1 and DGP2 closely (for example DGP1 doubly robust bias 0.001 and RMSE 0.100 against -0.001 and 0.106 printed; DGP2 doubly robust bias 0.001 against -0.001 printed), and reproduced the pattern in DGP3 for the weighted and doubly robust estimators (biases near zero, as printed). Internal table arithmetic for those estimators is consistent: confidence interval lengths match 3.92*sqrt(Asy.V/1000) to within Monte Carlo variation in the estimated variance (ratios 0.94-1.00 for the weighted estimators, essentially 1.00 elsewhere), reported coverage is close to the normal-theory coverage predicted from each row's own bias, empirical standard deviation and reported variance, and root mean square errors are consistent with bias plus empirical variance in every row. The reported improved-estimator coverage values (0.945, 0.945, 0.942 in DGP1-DGP3) are within about 2-4 Monte Carlo standard errors of the 0.95 nominal level once the small printed biases are accounted for, so no ticket was opened on coverage. The semiparametric efficiency bound comparisons in the text are qualitatively supported: in DGP1 the generic doubly robust reported variance equals the bound (11.1) and its empirical variance from the printed RMSE is about 11.2, while the improved estimator's reported 10.9 is a plug-in average estimating that same quantity rather than a demonstrated violation. The deterministic forensics file reports zero flags across all nine checks, and no replication code or data are present in the workspace, so the audit proceeded by exact integration over the stated designs and by independent re-implementation; the two tickets document the entries that this process could not reproduce.",
    "checks_performed": [
        "Computed the exact probability limit of the two-way fixed effects estimator under each stated design by 4-dimensional Gauss-Hermite integration (standardizing the transformed covariates by their population moments): -12.177, -9.886, -12.787, -16.362 for DGP1-DGP4, against Table 1 average biases -20.952, -19.286, -13.170, -16.385; converted gaps to Monte Carlo standard errors using each row's own RMSE/bias (about 330, 350, 17 and 1 standard errors). See the TWFE ticket and its standalone script.",
        "Computed the exact large-sample variance (times n) of the two-way fixed effects estimator under the stated designs (6222, 6236, 5117, 4996) and compared with Table 1 Asy.V (6392.2, 6640.3, 12687.9, 13160.7) and with empirical Var*n implied by Table 1 RMSE/bias (7194.8, 7053.2, 5147.6, 5037.2): the reported variance is 2.48 and 2.63 times the true value in DGP3/DGP4.",
        "Computed the exact probability limit of the outcome-regression estimator (population OLS change model among comparison units) under the stated designs: 0.000, 0.000, -2.131, -7.315 against Table 1 -0.001, -0.001, -1.384, -5.204; gaps in DGP3/DGP4 are about 59 and 162 Monte Carlo standard errors. Also computed the variant fitted on all units (-0.30, -2.22), which the printed values do not match either. See the outcome-regression ticket and its standalone script.",
        "Re-implemented the stated designs and all panel estimators independently (logistic maximum likelihood, inverse-probability tilting and weighted least squares for the improved estimator; 1,000-2,000 replications per design): TWFE raw biases -12.19, -9.90, -12.73, -16.34 and outcome-regression biases -0.00, 0.00, -2.10, -7.27 confirm the exact-integration limits and exclude finite-sample-at-n=1000 explanations; non-TWFE estimators in DGP1/DGP2 and weighted/doubly robust estimators in DGP3 match Table 1 closely, so no further tickets were opened for them.",
        "Checked Table 1 internal arithmetic for every row: empirical Var*n from RMSE^2-bias^2 versus reported Asy.V (ratios 0.95-1.05 for all non-TWFE rows; TWFE ratios 0.89, 0.94, 2.47, 2.61), confidence interval length versus 3.92*sqrt(Asy.V/1000) (ratios 0.94-1.00, consistent with averaging estimated standard errors), and normal-theory predicted coverage from each row's bias, empirical standard deviation and reported variance versus printed coverage (agreement within about 0.01-0.05, with the weighted estimator in DGP2 the largest deviation, attributable to variation in its estimated variance).",
        "Checked the Monte Carlo significance of printed biases and coverages at 10,000 replications: the improved doubly robust estimator's DGP3 average bias (-0.071) is about 7 Monte Carlo standard errors from zero given its standard deviation of about 1.01, and its coverage (0.942) is about 3.7 Monte Carlo standard errors below 0.95, but both are small relative to its standard deviation and to the correctly specified designs it is contrasted with in the text, and the generic estimator shows the same pattern (-0.051, coverage 0.942); judged a finite-sample feature rather than a contradiction of the stated asymptotic results, so no ticket opened.",
        "Triaged the deterministic forensics summary (zero flags across statcheck, grim, table_math, sample_drift, p_density, retractions, prompt_injection, seeded_rng and matrix_sem) and read the full Simulation 1 section, the four design definitions and Table 1 in the paper; confirmed every number in the extracted claims C1-C4 against the table (all match as printed), and confirmed that no replication files are present in the workspace, which is why the audit used exact integration over the stated designs plus independent re-implementation rather than the authors' code.",
    ],
}

out = root / "analysis/pkt_cd28cf97994d_submission.json"
out.write_text(json.dumps(submission, indent=2))
print(f"wrote {out}")
