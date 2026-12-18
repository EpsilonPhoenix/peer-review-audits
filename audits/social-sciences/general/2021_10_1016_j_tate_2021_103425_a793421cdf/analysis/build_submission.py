import json, subprocess, sys

ROOT = "/tmp/apr-swarm-work/paper_1d5bc6672869/data/papers/10_1016_j_tate_2021_103425_a793421cdf"
text = open(ROOT + "/parsed/paper.md", encoding="utf-8").read()
lines = text.splitlines()

def line_contains(marker, startswith=None):
    for ln in lines:
        if marker in ln and (startswith is None or ln.strip().startswith(startswith)):
            return ln.strip()
    raise AssertionError(f"line not found: {marker!r}")

def slice_between(start_marker, end_marker, from_idx=0):
    s = text.find(start_marker, from_idx)
    assert s >= 0, start_marker
    e = text.find(end_marker, s) + len(end_marker)
    assert e > s, end_marker
    return text[s:e]

# --- exact anchors extracted verbatim from paper.md ---
a_r2 = "Overall, the model explained 27% of the variance in intentions to quit."
assert text.count(a_r2) == 1
a_63 = "burnout explained 63% of the explained variance"
assert text.count(a_63) == 1
a_tonidandel = "conducted relative weights analyses using the R code provided by Tonidandel and LeBreton"
assert text.count(a_tonidandel) == 1
a_exh_y = "(r+ = .41; 95% CI = .32, .50; N = 3,842)."
assert text.count(a_exh_y) == 1
a_over_quarter = "they explain over a quarter of the variance in intentions to quit"
assert text.count(a_over_quarter) == 1

row_exh = line_contains("36.46", "| Exhaustion")
row_dep = line_contains("16.60", "| Depersonalization")
row_red = line_contains("9.80", "| Reduced accomplishment")
row_js = line_contains("37.14", "| Job satisfaction")
print("Table5 rows:", row_exh, "|", row_dep, "|", row_red, "|", row_js)

abs_idx = text.find("Burnout dimensions also showed significant negative")
a_abs_dep = slice_between("depersonalization [r+", "]", abs_idx)
res_idx = text.find("Depersonalization showed a medium negative relationship with job satisfaction")
a_res_dep = slice_between("(r+", "N = 6,340)", res_idx)
print("abstract dep:", repr(a_abs_dep))
print("results dep:", repr(a_res_dep))
assert "\n" not in a_abs_dep and "\n" not in a_res_dep

# --- verification scripts (100% standalone, hardcoded numbers) ---
script_r2 = '''# Standalone check of the reported 27% variance explained.
# Inputs hardcoded from the paper:
#  - Correlations with intentions to quit (Results / Table 3): exhaustion .41,
#    depersonalization .32, reduced accomplishment .21, job satisfaction -.40.
#  - Standardized regression coefficients in Table 5: .24, .10, .04, -.25.
#  - Reported model R^2 in Results (Comparison): 27%.
# For standardized regression coefficients from a correlation matrix,
# R^2 = sum_i beta_i * r_i exactly.
beta = [0.24, 0.10, 0.04, -0.25]
r = [0.41, 0.32, 0.21, -0.40]
terms = [b * x for b, x in zip(beta, r)]
r2 = sum(terms)
print("beta*r terms:", [round(t, 4) for t in terms])
print(f"R2 implied by printed beta and r values = {r2:.4f} ({r2 * 100:.1f}%)")
# Every printed value is rounded to 2 decimal places, so each true value lies
# within +/-0.005 of the printed one. All four products beta_i*r_i are positive.
lo = sum((abs(b) - 0.005) * (abs(x) - 0.005) for b, x in zip(beta, r))
hi = sum((abs(b) + 0.005) * (abs(x) + 0.005) for b, x in zip(beta, r))
print(f"R2 range allowing 2dp rounding of every beta and r: {lo:.4f} to {hi:.4f}")
print(f"Reported R2 = 0.27; 0.27 would require R2 >= 0.265")
print(f"Reachable under rounding (hi >= 0.265): {hi >= 0.265}")
print(f"Overstatement vs point estimate: {(0.27 - r2) * 100:.1f} percentage points")
'''

script_rw = '''# Standalone check of the Table 5 relative weights.
# Inputs hardcoded from the paper:
#  - Correlations with intentions to quit: .41, .32, .21, -.40 (Table 3 / Results).
#  - Burnout-job satisfaction correlations (Results, Comparison):
#    exhaustion -.42, depersonalization -.33 (Abstract says -.38), reduced accomplishment -.30.
#  - Table 5 standardized betas: .24, .10, .04, -.25.
#  - Table 5 relative weights (%): 36.46, 16.60, 9.80, 37.14.
#  - Burnout intercorrelations were taken from Lee and Ashforth (1996) but are
#    never printed in the paper, so they are recovered here from Table 5 itself:
#    the betas must satisfy Rxx @ beta = r_xy.
# Relative weights use the Johnson/Tonidandel-LeBreton algorithm: with the
# eigendecomposition Rxx = V D V^T, let Lambda = V D^0.5 V^T (symmetric square
# root), gamma = Lambda^-1 r_xy, raw weight_j = sum_k Lambda_jk^2 * gamma_k^2,
# rescaled weight = raw / R^2 * 100.
import numpy as np

rxy = np.array([0.41, 0.32, 0.21, -0.40])
beta_rep = np.array([0.24, 0.10, 0.04, -0.25])
rw_rep = np.array([36.46, 16.60, 9.80, 37.14])
r_ex_js, r_red_js = -0.42, -0.30

def johnson_rw_pct(Rxx):
    vals, vecs = np.linalg.eigh(Rxx)
    if vals.min() <= 0:
        return None
    lam = vecs @ np.diag(np.sqrt(vals)) @ vecs.T
    gamma = np.linalg.solve(lam, rxy)
    raw = (lam ** 2) @ (gamma ** 2)
    return raw / raw.sum() * 100

def implied_intercorrelations(dep_js):
    # Unknowns a = r(exh,dep), b = r(exh,red), c = r(dep,red).
    # Rows 1-3 of Rxx @ beta = r_xy give a 3x3 linear system for (a, b, c).
    be, bd, br, bj = beta_rep
    M = np.array([[bd, br, 0.0], [be, 0.0, br], [0.0, be, bd]])
    rhs = np.array([rxy[0] - be - r_ex_js * bj,
                    rxy[1] - bd - dep_js * bj,
                    rxy[2] - br - r_red_js * bj])
    return np.linalg.solve(M, rhs)

for dep_js in (-0.33, -0.38):
    a, b, c = implied_intercorrelations(dep_js)
    Rxx = np.array([[1, a, b, r_ex_js], [a, 1, c, dep_js],
                    [b, c, 1, r_red_js], [r_ex_js, dep_js, r_red_js, 1.0]])
    beta = np.linalg.solve(Rxx, rxy)
    rw = johnson_rw_pct(Rxx)
    print(f"dep_js={dep_js}: implied intercorrelations a={a:.3f} b={b:.3f} c={c:.3f}")
    print(f"  recomputed betas={np.round(beta, 3)}  R2={float(beta @ rxy):.4f}")
    print(f"  recomputed relative weights (%): {np.round(rw, 2)}")
    print(f"  reported relative weights (%):   {rw_rep}")
    print(f"  difference (recomputed-reported): {np.round(rw - rw_rep, 2)}")

# Grid search: every burnout intercorrelation triple (0.01 steps) that
# reproduces the printed Table 5 betas to 2 decimal places, for both
# depersonalization-job-satisfaction values. Report the closest achievable
# match to the four printed relative weights.
best_err, best = 1e9, None
for dep_js in (-0.33, -0.38):
    for a in np.arange(0.30, 0.751, 0.01):
        for b in np.arange(0.0, 0.601, 0.01):
            for c in np.arange(0.0, 0.601, 0.01):
                Rxx = np.array([[1, a, b, r_ex_js], [a, 1, c, dep_js],
                                [b, c, 1, r_red_js], [r_ex_js, dep_js, r_red_js, 1.0]])
                try:
                    beta = np.linalg.solve(Rxx, rxy)
                except np.linalg.LinAlgError:
                    continue
                if not np.all(np.round(beta, 2) == beta_rep):
                    continue
                rw = johnson_rw_pct(Rxx)
                if rw is None:
                    continue
                err = float(np.max(np.abs(rw - rw_rep)))
                if err < best_err:
                    best_err, best = err, (dep_js, round(float(a), 2), round(float(b), 2),
                                            round(float(c), 2), np.round(rw, 2))
print(f"Closest grid match to printed relative weights: max abs error = {best_err:.2f} points")
print(f"at dep_js={best[0]}, a={best[1]}, b={best[2]}, c={best[3]}, weights={best[4]}")
print(f"reported weights: {rw_rep}")
'''

script_abs = '''# Standalone check of the depersonalization-job satisfaction correlation.
# Hardcoded values from the paper:
#  - Abstract: depersonalization [r+ = -0.38] with job satisfaction.
#  - Results (Comparison): r+ = -0.33, 95% CI [-0.38, -0.28], N = 6,340.
#  - Table 5 depersonalization beta = 0.10.
import numpy as np

abstract_dep_js = -0.38
results_dep_js = -0.33
ci_low, ci_high = -0.38, -0.28
print(f"Abstract value: {abstract_dep_js}")
print(f"Results value: {results_dep_js} (95% CI {ci_low} to {ci_high})")
print(f"Difference: {abs(abstract_dep_js - results_dep_js):.2f}")
print(f"Abstract value equals Results CI lower bound: {abstract_dep_js == ci_low}")
# Sensitivity: burnout intercorrelations implied by Table 5 betas under the
# Results value (exh-dep 0.532, exh-red 0.294, dep-red 0.244); other printed
# correlations held fixed. Which dep_js reproduces the printed beta of 0.10?
rxy = np.array([0.41, 0.32, 0.21, -0.40])
for dep_js in (-0.33, -0.38):
    Rxx = np.array([[1, 0.532, 0.294, -0.42], [0.532, 1, 0.244, dep_js],
                    [0.294, 0.244, 1, -0.30], [-0.42, dep_js, -0.30, 1.0]])
    beta = np.linalg.solve(Rxx, rxy)
    print(f"dep_js={dep_js}: depersonalization beta = {beta[1]:.3f} (rounds to {round(float(beta[1]), 2)}, Table 5 prints 0.10)")
'''

def run(script):
    p = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True, timeout=180)
    assert p.returncode == 0, p.stderr
    return p.stdout.strip()

for name, s in [("r2", script_r2), ("rw", script_rw), ("abs", script_abs)]:
    out = run(s)
    print(f"===== {name} stdout =====\n{out}\n")

tickets = [
    {
        "violation_type": "math_derivation_error",
        "severity": "high",
        "title": "Reported 27% variance explained is incompatible with Table 5 coefficients",
        "summary": "The model in Table 5 has coefficients of .24 for exhaustion, .10 for depersonalization, .04 for reduced accomplishment and -.25 for job satisfaction, while the four predictors correlate .41, .32, .21 and -.40 with intentions to quit. For a regression like this, the share of variance explained must equal the sum of each coefficient multiplied by its predictor's correlation, which comes to 23.9% from the printed numbers. Even allowing every printed number to be rounded to two decimal places, the value cannot exceed 24.9%, so the reported 27% is unreachable. The Discussion also describes the model as explaining 'over a quarter' of the variance, but the paper's own numbers imply just under a quarter. The relative ordering of predictors is unaffected, but the amount of variance supposedly explained is overstated by about 3 percentage points.",
        "headline": "The model explains about 24% of the variance, not the reported 27%.",
        "impact_tier": "major",
        "claim_ids": ["C5"],
        "direction": "weakens",
        "anchors": [
            {"exact_quote": a_r2, "location": "Results: Comparison", "source_kind": "text"},
            {"exact_quote": row_exh, "location": "Table 5", "source_kind": "table"},
            {"exact_quote": row_js, "location": "Table 5", "source_kind": "table"},
            {"exact_quote": a_exh_y, "location": "Results: Overall Meta-Analytic Effect Sizes (Burnout)", "source_kind": "text"},
            {"exact_quote": a_over_quarter, "location": "Discussion: Burnout or Job Satisfaction?", "source_kind": "text"},
        ],
        "math_or_logic_trace": "For standardized coefficients beta = Rxx^-1 r_xy from a correlation-matrix regression (the Method states all four predictors were entered simultaneously on a matrix of meta-analytic correlations), R^2 = r_xy^T Rxx^-1 r_xy = sum_i beta_i * r_i exactly. Printed products: .24*.41=.0984, .10*.32=.0320, .04*.21=.0084, (-.25)(-.40)=.1000; sum=.2388 (23.9%). Rounding bounds: all values printed to 2dp, so each true beta and r lies within +/-.005; all four products are positive, giving min sum (|beta|-.005)(|r|-.005)=.2291 and max sum (|beta|+.005)(|r|+.005)=.2488. Reporting 27% would require R^2>=.265, outside the reachable range. Hence the printed betas, printed correlations and printed 27% cannot all come from the same regression.",
        "verification_script": script_r2,
        "verification_stdout": run(script_r2),
        "related_flag_ids": [],
    },
    {
        "violation_type": "code_table_mismatch",
        "severity": "high",
        "title": "Table 5 relative weights cannot be reproduced from the reported correlation matrix",
        "summary": "Table 5 gives relative weights of 36.46% (exhaustion), 16.60% (depersonalization), 9.80% (reduced accomplishment) and 37.14% (job satisfaction). These were computed with Tonidandel and LeBreton relative-weights code from a correlation matrix combining this meta-analysis with Lee and Ashforth (1996) burnout intercorrelations, which are never printed in the paper. Recovering the intercorrelations implied by Table 5's own coefficients (about .53, .29 and .24) and re-running the standard Johnson/Tonidandel calculation gives about 36.4%, 17.9%, 6.6% and 39.1% instead: reduced accomplishment is overstated by over 3 percentage points and job satisfaction understated by about 2. Searching every intercorrelation combination that reproduces the printed coefficients still cannot match all four printed weights within 2.1 percentage points. The predictor ordering survives, but the published weights behind the '63% versus 37%' headline split are not the weights implied by the paper's own numbers.",
        "headline": "The reported relative-importance percentages cannot be reproduced from the paper's own numbers.",
        "impact_tier": "major",
        "claim_ids": ["C5"],
        "direction": "weakens",
        "anchors": [
            {"exact_quote": a_tonidandel, "location": "Method: Meta-Analytic Procedure", "source_kind": "text"},
            {"exact_quote": row_dep, "location": "Table 5", "source_kind": "table"},
            {"exact_quote": row_red, "location": "Table 5", "source_kind": "table"},
            {"exact_quote": row_js, "location": "Table 5", "source_kind": "table"},
            {"exact_quote": a_63, "location": "Results: Comparison", "source_kind": "text"},
        ],
        "math_or_logic_trace": "Matrix order: exhaustion, depersonalization, reduced accomplishment, job satisfaction; r_xy=(.41,.32,.21,-.40); burnout-job-satisfaction entries (-.42,-.33,-.30) per Results. Unknown Lee-and-Ashforth entries a=r(exh,dep), b=r(exh,red), c=r(dep,red) are recovered from Rxx*beta=r_xy using printed betas (.24,.10,.04,-.25): solving rows 1-3 gives a=.532, b=.294, c=.244, which reproduces betas (.238,.099,.039,-.255) and R^2=.240. Johnson/Tonidandel weights via symmetric square root Lambda=V D^1/2 V^T, gamma=Lambda^-1 r_xy, raw_j=sum_k Lambda_jk^2 gamma_k^2, rescaled by R^2: 36.44/17.91/6.56/39.08% vs printed 36.46/16.60/9.80/37.14% (largest gap: reduced accomplishment, -3.24 points recomputed-minus-printed). Exhaustive 0.01-step grid a in [.30,.75], b,c in [0,.60], for dep-JS=-.33 and -.38, keeping only matrices whose betas round to Table 5 values: closest achievable weight vector still differs by 2.16 points on some predictor (at dep-JS=-.38, a=.53,b=.36,c=.05: 35.55/18.74/7.64/38.07). So no single correlation matrix consistent with the printed coefficients generates the printed weights under this algorithm.",
        "verification_script": script_rw,
        "verification_stdout": run(script_rw),
        "related_flag_ids": [],
    },
    {
        "violation_type": "other",
        "severity": "low",
        "title": "Abstract and Results report different depersonalization-job satisfaction correlations",
        "summary": "The Abstract reports depersonalization's relationship with job satisfaction as r+ = -.38, but the Results comparison reports the same relationship as r+ = -.33 with a 95% confidence interval from -.38 to -.28. The abstract value is exactly the lower confidence limit from Results, suggesting the confidence bound was copied in place of the estimate. Only the Results value (-.33) is consistent with Table 5: using -.33 in the correlation matrix reproduces Table 5's depersonalization coefficient of .10, whereas using -.38 gives .08. Readers therefore encounter two different headline values for one effect, although the sign and conclusion (a medium negative relationship) are unchanged either way.",
        "headline": "The abstract and the results give different values for the same correlation.",
        "impact_tier": "minor",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "anchors": [
            {"exact_quote": a_abs_dep, "location": "Abstract", "source_kind": "text"},
            {"exact_quote": a_res_dep, "location": "Results: Comparison", "source_kind": "text"},
            {"exact_quote": row_dep, "location": "Table 5", "source_kind": "table"},
        ],
        "math_or_logic_trace": "Abstract depersonalization-job-satisfaction r+=-.38 vs Results r+=-.33 (95% CI -.38,-.28; N=6,340): discrepancy of .05, and -.38 equals the CI lower bound exactly. Sensitivity: with the remaining matrix entries at the values implied by Table 5 betas (a=.532,b=.294,c=.244, exhaustion-JS=-.42, reduced-JS=-.30, r_xy as printed), dep-JS=-.33 yields depersonalization beta=.099 (rounds to printed .10) while dep-JS=-.38 yields beta=.082 (rounds to .08, contradicting Table 5). The Results value, not the Abstract value, is the one consistent with the published regression.",
        "verification_script": script_abs,
        "verification_stdout": run(script_abs),
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Compared the Abstract depersonalization-job satisfaction correlation against the Results Comparison estimate and its confidence interval, and tested which value reproduces the Table 5 depersonalization coefficient.",
        "Recomputed the multiple-regression R-squared as the sum of coefficient-times-correlation products from Table 5 coefficients and the Table 3 / Results correlations, including best-case and worst-case bounds for two-decimal rounding of every input.",
        "Recovered the three Lee and Ashforth burnout intercorrelations implied by the Table 5 coefficients, recomputed Johnson/Tonidandel relative weights with the symmetric square-root algorithm, and grid-searched all intercorrelation combinations (0.01 steps) that reproduce the printed coefficients to check whether any matrix yields the printed weights.",
        "Verified Table 5 relative weights sum to exactly 100.00 and that the three burnout weights sum to 62.86 (printed as 63%); this arithmetic is correct and was not ticketed.",
        "Checked the deterministic forensics flags for this paper (none reported) and confirmed no replication code or data are provided, so the Table 5 analysis could only be audited by reconstructing it from the printed correlations and coefficients.",
        "Attempted to re-derive the pooled burnout-job satisfaction correlations from the main tables and confirmed the underlying studies for those three correlations are not tabulated in the main paper (they are relegated to supplementary coding), so those pooled values themselves could not be independently re-meta-analysed here; only their internal consistency with the Abstract, Results and Table 5 was audited.",
    ],
}

out = ROOT + "/analysis/pkt_d38b4ded2e3f_submission.json"
with open(out, "w", encoding="utf-8") as f:
    json.dump(submission, f, indent=2, ensure_ascii=False)
print("wrote", out)
