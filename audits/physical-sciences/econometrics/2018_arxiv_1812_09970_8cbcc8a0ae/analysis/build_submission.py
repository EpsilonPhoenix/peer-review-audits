import json, subprocess, sys, pathlib

root = pathlib.Path("/tmp/apr-swarm-work/paper_25fb763c5313/data/papers/arxiv_1812_09970_8cbcc8a0ae")
paper_text = (root / "parsed/paper.md").read_text()

def anchor(quote, location, kind="text"):
    assert quote in paper_text, f"ANCHOR NOT FOUND: {quote!r}"
    return {"exact_quote": quote, "location": location, "source_kind": kind, "file_path": "parsed/paper.md"}

def run_script(code):
    p = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(f"script failed:\n{p.stderr}\nCODE:\n{code}")
    return p.stdout

script_caption = '''# Table 4 coverage table: caption order vs printed header order (values hardcoded from the paper).
caption_order = ["Placebo", "Jackknife", "Bootstrap"]   # caption: first=Placebo, second=Jackknife, last=Bootstrap
header_order = ["Bootstrap", "Jackknife", "Placebo"]    # printed column headings, left to right
print("caption_order:", caption_order)
print("header_order: ", header_order)
for pos, (c, h) in enumerate(zip(caption_order, header_order), 1):
    print(f"block {pos}: caption={c} header={h} match={c == h}")
print("one-treated-unit rows: only block 3 is filled (0.97, 0.95, 0.96); blocks 1-2 are ---")
print("header label for the filled block:", header_order[2])
print("caption label for the filled block:", caption_order[2])
print("caption footnote says bootstrap is not reported for one treated unit; that fits only the header label Placebo:", header_order[2] == "Placebo")
print("Education-assignment DID coverage by printed header block (Bootstrap, Jackknife, Placebo): [0.30, 0.34, 0.94]")
print("A reader following the caption would instead call 0.30 Placebo and 0.94 Bootstrap (reversed).")
'''

script_coverage = '''from scipy.stats import binomtest
# Table 4 SDID coverage cells, 400 simulation replications each; rates hardcoded, rounded to two decimals in the paper.
cells = [
    ("Urate jackknife", 0.86),
    ("Urate placebo", 0.88),
    ("Urate bootstrap", 0.91),
    ("Hours jackknife", 0.89),
    ("Hours placebo", 0.91),
    ("Education placebo (Penn World Table)", 0.99),
]
n = 400
p0 = 0.95
bonf = 0.05 / 38
print(f"nominal={p0} reps={n} Bonferroni threshold over 38 SDID cells={bonf:.6f}")
for name, rate in cells:
    cand = [k for k in range(n + 1) if round(k / n, 2) == rate]
    fav = min(cand, key=lambda k: abs(k / n - p0))  # count closest to nominal consistent with rounding: most favourable to the paper
    pval = binomtest(fav, n, p0).pvalue
    print(f"{name}: reported={rate:.2f} favourable_count={fav}/400={fav/n:.4f} two-sided binomial p={pval:.3e} survives_Bonferroni={pval < bonf}")
'''

script_zeta = '''import math
# Main theorem requires (N_treated*T_post)^(1/2) * log(N_control) = o(zeta^2),
# i.e. zeta^2 / ((N_treated*T_post)^(1/2) * log(N_control)) -> infinity.
# Implemented zeta = (N_treated*T_post)^(1/4) * sigma_hat, so that ratio equals sigma_hat^2 / log(N_control).
# Normalise the noise scale to 1. With bounded covariance eigenvalues, sigma_hat^2 (one-period change scale)
# is O(1); here use its iid-error limit value 2 (Var of a difference of two unit-variance errors).
sigma_hat2 = 2.0
for k in [2, 5, 10, 20, 40, 80]:
    ratio = sigma_hat2 / math.log(math.exp(k))
    print(f"log(N_control)={k}: implemented/required ratio = sigma_hat^2/log(N_control) = {ratio:.4f}")
print(f"At N_control=40 the ratio is {sigma_hat2 / math.log(40):.4f}; theorem needs it to diverge, implemented choice sends it to 0 as log(N_control) grows.")
'''

script_oracle = '''import numpy as np
# One pre and one post period illustration. Sigma = [[2, 0.5], [0.5, 1]], lambda_post = 1, lambda_pre = v.
Sigma = np.array([[2.0, 0.5], [0.5, 1.0]])
D = np.diag([1.0, -1.0])
tilde = D @ Sigma @ D
Nc = 40
def paper_term(v):
    lam = np.array([v, 1.0])
    return float(np.linalg.norm(tilde @ lam) ** 2)
def true_expected_term(v):
    star = np.array([v, -1.0])
    return Nc * float(star @ Sigma @ star)
Mpaper = tilde.T @ tilde
v_paper = -Mpaper[0, 1] / Mpaper[0, 0]
v_true = Sigma[0, 1] / Sigma[0, 0]
print(f"paper term ||tildeSigma lambda||^2 at v=0: {paper_term(0.0):.3f}")
print(f"true expected noise term (sum over {Nc} control units) at v=0: {true_expected_term(0.0):.3f}")
print(f"paper-form minimiser v={v_paper:.6f}")
print(f"true minimiser psi v={v_true:.6f}")
for v in [0.0, 0.25, 0.5]:
    print(f"v={v:.2f} paper={paper_term(v):.3f} true_total={true_expected_term(v):.3f}")
'''

script_jackknife = '''import numpy as np
# Printed Algorithm 3 sums over remaining units j and periods t but uses W_it (left-out unit i, period t).
# Build the design for remaining units j=0,1 (control) and j=2 (treated), periods t=0..3 with post = t>=2.
rows = [(j, t) for j in range(3) for t in range(4)]
def design(use_printed, left_out_treated):
    # columns: alpha_0, alpha_1, alpha_2, beta_0..beta_3, tau
    M = np.zeros((len(rows), 8))
    for r, (j, t) in enumerate(rows):
        M[r, j] = 1.0
        M[r, 3 + t] = 1.0
        if use_printed:
            M[r, 7] = 1.0 if (left_out_treated and t >= 2) else 0.0
        else:
            M[r, 7] = 1.0 if (j == 2 and t >= 2) else 0.0
    return M
for label, treated in [("left-out treated", True), ("left-out control", False)]:
    Mp = design(True, treated)
    Mi = design(False, treated)
    print(label + ": rank(alpha,beta,tau_printed) =", np.linalg.matrix_rank(Mp[:, :7]), "-> with printed tau:", np.linalg.matrix_rank(Mp), "; rank with intended W_jt tau:", np.linalg.matrix_rank(Mi))
print("Printed tau column adds no rank (it is zero for a control left-out unit, and equals beta_2+beta_3 for a treated left-out unit), so tau is unidentified as printed.")
'''

tickets = []

tickets.append({
    "violation_type": "other",
    "severity": "high",
    "title": "Table 4 caption mislabels the bootstrap and placebo column blocks",
    "headline": "Table 4's caption swaps the bootstrap and placebo columns, reversing which method gets which coverage rate.",
    "impact_tier": "major",
    "claim_ids": ["C5"],
    "direction": "weakens",
    "summary": (
        "The caption for the coverage table states that the first column block is the placebo method and the last block is the clustered bootstrap, "
        "but the printed headings run Bootstrap, Jackknife, Placebo from left to right. The rows with a single treated unit settle which labelling is "
        "internally consistent: only the last block is filled there, and the caption itself says bootstrap and jackknife are not reported for a single "
        "treated unit, so the filled block must be placebo, as the headings say. A reader who follows the caption sentences swaps the bootstrap and "
        "placebo results throughout the table, for example reversing the DID coverage of 0.30 and 0.94 in the education-assignment setting."
    ),
    "anchors": [
        anchor("The first three columns show coverage of confidence intervals obtained via the Placebo method.", "Table 4 caption, first sentence on column order", "table"),
        anchor("The last set of columns show coverage from the clustered bootstrap.", "Table 4 caption, sentence on the last column block", "table"),
        anchor("|  | Bootstrap |  |  | Jackknife |  |  | Placebo |  |  |", "Table 4 printed column headings", "table"),
        anchor("We do not report jackknife and bootstrap coverage rates for $N_\\ttt = 1$ because the estimators are not well-defined.", "Table 4 caption, note on unreported methods", "table"),
        anchor("| $N_{tr} = 1$ | --- | --- | --- | --- | --- | --- | 0.97 | 0.95 | 0.96 |", "Table 4, single-treated-unit row (only the last block filled)", "table"),
    ],
    "math_or_logic_trace": (
        "Caption order is [Placebo, Jackknife, Bootstrap]; heading order is [Bootstrap, Jackknife, Placebo]. Blocks 1 and 3 disagree. "
        "In the $N_{tr}=1$ rows blocks 1-2 are '---' and block 3 contains 0.97/0.95/0.96. The caption note says bootstrap is not reported "
        "in those rows, so block 3 cannot be bootstrap as the caption sentences claim; it is placebo, matching the headings. Hence the two "
        "caption sentences are swapped relative to the headings. Consequence: every bootstrap/placebo attribution from the caption is reversed, "
        "e.g. Education DID 0.30 (first block) is bootstrap by heading but would be read as placebo from the caption, and 0.94 (last block) is "
        "placebo by heading but would be read as bootstrap."
    ),
    "verification_script": script_caption,
    "verification_stdout": run_script(script_caption),
})

tickets.append({
    "violation_type": "other",
    "severity": "high",
    "title": "Blanket 'close to nominal' SDID coverage claim contradicted by several Table 4 settings",
    "headline": "Some SDID intervals miss the claimed 95% coverage by a wide, statistically clear margin in Table 4.",
    "impact_tier": "major",
    "claim_ids": ["C5"],
    "direction": "weakens",
    "summary": (
        "The text states that SDID bootstrap intervals yield nearly nominal 95% coverage and that placebo and jackknife variance estimates also "
        "deliver results close to the nominal level. Table 4 (400 replications per cell) reports SDID jackknife coverage of 0.86 and placebo "
        "coverage of 0.88 for the unemployment-rate outcome, jackknife coverage of 0.89 for hours, and placebo coverage of 0.99 for the Penn World "
        "Table education setting. With 400 replications the Monte Carlo standard error at 95% is about 0.011, so these entries are many standard "
        "errors from nominal and remain significant after a Bonferroni adjustment across the 38 reported SDID cells, even when the replication count "
        "most favourable to the paper within rounding is used. The blanket sentence needs the same setting-specific qualification the paper gives "
        "for DID and SC in high-bias settings."
    ),
    "anchors": [
        anchor("In the case of the SDID estimation, the bootstrap estimator performs particularly well, yielding nearly nominal $95%$ coverage,", "Large-Sample Inference, discussion of Table 4", "text"),
        anchor("while both placebo and jackknife variance estimates also deliver results that are close to the nominal $95%$ level.", "Large-Sample Inference, discussion of Table 4", "text"),
        anchor("All results are based on 400 simulation replications.", "Table 4 caption, replication count", "table"),
        anchor("| Hours | 0.92 | 0.96 | 0.94 | 0.89 | --- | 0.95 | 0.91 | 0.89 | 0.96 |", "Table 4, Hours row (SDID jackknife 0.89)", "table"),
        anchor("| Urate | 0.91 | 0.90 | 0.57 | 0.86 | --- | 0.64 | 0.88 | 0.89 | 0.62 |", "Table 4, Urate row (SDID jackknife 0.86, placebo 0.88)", "table"),
    ],
    "math_or_logic_trace": (
        "At nominal 0.95 with n=400, the standard error is sqrt(0.95*0.05/400)=0.0109. Reported 0.86 (jackknife, Urate) is 8.3 standard errors "
        "below nominal; even taking the count closest to 0.95 compatible with two-decimal rounding (345/400=0.8625) the two-sided binomial p-value "
        "is 1.8e-11. Urate placebo 0.88 (favourable count 353/400) gives p=9.9e-8, Hours jackknife 0.89 (357/400) gives p=3.0e-6, and Education "
        "placebo 0.99 (favourable count 394/400) gives p=3.4e-4. All are below the Bonferroni threshold 0.05/38=0.00132 for the 38 SDID cells "
        "(12 fully reported rows x 3 methods + 2 placebo-only rows). The script reproduces these favourable-count tests."
    ),
    "verification_script": script_coverage,
    "verification_stdout": run_script(script_coverage),
})

tickets.append({
    "violation_type": "math_derivation_error",
    "severity": "high",
    "title": "Implemented regularization does not meet the main theorem's growth condition",
    "headline": "The implemented penalty is smaller than the theorem requires, so the stated guarantee does not cover the implemented estimator.",
    "impact_tier": "major",
    "claim_ids": ["C1"],
    "direction": "weakens",
    "summary": (
        "The main asymptotic-normality theorem assumes the regularization parameter grows so fast that (treated units x post periods)^{1/2} "
        "times log(control units) is little-o of zeta squared. The implemented estimator instead sets zeta equal to (treated units x post "
        "periods)^{1/4} times sigma-hat, the estimated scale of a typical one-period change. Substituting the implemented choice, the theorem's "
        "required ratio becomes sigma-hat squared divided by log(control units). Once the noise scale is normalized, sigma-hat is of constant "
        "order under the theorem's bounded-eigenvalue error assumption, so this ratio tends to zero rather than diverging: the implemented "
        "formula omits the required log factor. This does not show the implemented estimator performs badly (it may be justified by a sharper "
        "spectral argument alluded to in the proof appendix), but the theorem as stated covers a different, larger penalty sequence than the "
        "one used in Algorithm 1 and in the empirical work."
    ),
    "anchors": [
        anchor("$(N_{\\ttt}T_{\\post})^{1/2}", "Asymptotic Properties, main theorem hypothesis on the regularization parameter (first factor)", "text"),
        anchor("\\log(N_\\ccc) = o(\\zeta^2)$.", "Asymptotic Properties, main theorem hypothesis on the regularization parameter (growth condition)", "text"),
        anchor("&\\zeta= (N_\\ttt T_\\post)^{1/4} \\ \\hat \\sigma", "Implementing SDID, implemented choice of the regularization parameter", "text"),
        anchor("Compute regularization parameter $\\zeta$ using \\eqref{eq:zeta_calif}\\;", "Algorithm 1 (SDID implementation steps)", "text"),
        anchor("to match the size of a typical one-period outcome change", "Implementing SDID, interpretation of sigma-hat as a one-period change scale", "text"),
    ],
    "math_or_logic_trace": (
        "Theorem: (N_tr*T_post)^{1/2} log(N_c) = o(zeta^2), i.e. zeta^2 / [(N_tr*T_post)^{1/2} log(N_c)] -> infinity. "
        "Implementation: zeta = (N_tr*T_post)^{1/4} sigma_hat, so zeta^2 = (N_tr*T_post)^{1/2} sigma_hat^2 and the ratio collapses to "
        "sigma_hat^2 / log(N_c). After normalizing the error scale (the theorem's eigenvalues are bounded and bounded away from zero, and "
        "sigma-hat estimates the one-period change scale, Var of a one-period error difference lies between twice the smallest and twice the "
        "largest eigenvalue), sigma_hat^2 is O_p(1), hence the ratio -> 0, the opposite direction from the hypothesis. The script evaluates "
        "sigma_hat^2/log(N_c) with the iid-error limit sigma_hat^2=2 at growing log(N_c)."
    ),
    "verification_script": script_zeta,
    "verification_stdout": run_script(script_zeta),
})

tickets.append({
    "violation_type": "math_derivation_error",
    "severity": "medium",
    "title": "Oracle time-weight characterization uses Sigma-squared instead of Sigma and drops the control-unit count",
    "headline": "The printed oracle time-weight penalty uses the wrong power of the error covariance and drops a factor of the number of control units.",
    "impact_tier": "minor",
    "claim_ids": ["C1"],
    "direction": "weakens",
    "summary": (
        "The time-weight loss sums squared deviations over all control units, so its expectation contains a noise term equal to the number of "
        "control units times lambda' Sigma lambda for the signed pre/post weight vector. The simplified characterization printed for the oracle "
        "time weights instead adds the squared norm of tilde-Sigma times lambda, which equals lambda' Sigma squared lambda, with no "
        "control-unit factor. In a one-pre/one-post-period example with Sigma=[[2,0.5],[0.5,1]] and 40 control units, the printed form is "
        "minimized at a pre-weight of 0.353 whereas the correct expected loss is minimized at the stated shrinkage target psi=0.25, and the "
        "printed noise value at zero is 1.25 versus the correct total of 40. The appendix's condensed-form oracle weights use the correct "
        "control-count times Sigma^{1/2} form, so the error is localized to the main-text characterization rather than the proof setup."
    ),
    "anchors": [
        anchor("\\ell_{time}(\\lambda_0, \\lambda) = \\sum_{i=1}^{N_\\ccc}", "Implementing SDID, definition of the time-weight loss (sum over control units)", "text"),
        anchor("+ \\Norm{\\tilde\\Sigma \\lambda}_2^2,", "Oracle and Adaptive Synthetic Control Weights, printed oracle time-weight characterization", "text"),
        anchor("\\tilde\\Sigma=\\begin{pmatrix}\\ \\Sigma_{\\pre,\\pre} & -\\Sigma_{\\pre,\\post}", "Oracle and Adaptive Synthetic Control Weights, definition of the tilde-Sigma matrix", "text"),
        anchor("&\\slambda_0, \\slambda = \\argmin_{\\lambda_0, \\lambda \\in \\R \\times \\Lambda} \\norm{\\lambda_0 + L_{::}\\lambda - L_{:T}}^2 + N_0 \\norm{\\Sigma_{::}^{1/2}(\\lambda - \\psi)}^2.", "Formal Results appendix, condensed-form oracle time weights (correct form used in the proof)", "text"),
    ],
    "math_or_logic_trace": (
        "For one control unit the noise part of the time loss is eps_i,pre lambda_pre - eps_i,post lambda_post = eps_i . [lambda_pre; -lambda_post], "
        "with expectation lambda*' Sigma lambda*; summing over N_c independent control units gives N_c lambda*' Sigma lambda*. The printed term is "
        "||tildeSigma lambda||^2 with tildeSigma = D Sigma D (D=diag(I,-I)), which equals lambda*' Sigma^2 lambda* and has no N_c factor. "
        "Numerically (Sigma=[[2,0.5],[0.5,1]], lambda_post=1, N_c=40): printed term at pre-weight 0 is 1.25, correct expected total is 40; printed "
        "minimizer 0.353 vs correct psi = Sigma_pre,pre^{-1} Sigma_pre,post lambda_post = 0.25. The script reproduces both values."
    ),
    "verification_script": script_oracle,
    "verification_stdout": run_script(script_oracle),
})

tickets.append({
    "violation_type": "math_derivation_error",
    "severity": "low",
    "title": "Jackknife Algorithm 3 uses the left-out unit's treatment status, leaving tau unidentified as printed",
    "headline": "The printed jackknife steps cannot identify the effect because they use the left-out unit's treatment status for every remaining unit.",
    "impact_tier": "minor",
    "claim_ids": ["C5"],
    "direction": "weakens",
    "summary": (
        "Algorithm 3 defines each leave-one-out estimate by minimizing a sum over the remaining units j and periods t, but the treatment term is "
        "written with the left-out unit's index i instead of the summed unit j. For a fixed left-out unit that term depends only on the period: "
        "it is the post-period indicator when the left-out unit is treated (exactly spanned by the post-period time effects, so tau is not "
        "separately identified) and identically zero when the left-out unit is a control (so tau drops out of the objective entirely). The main "
        "regression pairs each unit's outcome with its own treatment status, so the intended regressor is W_jt, and the jackknife proof's "
        "leave-one-out formulas use the corresponding unit-specific quantities; as a printed algorithm, however, the steps do not compute the "
        "claimed estimates."
    ),
    "anchors": [
        anchor("$\\hat \\tau^{(-i)}:\\argmin_{\\tau, \\{\\alpha_j,\\beta_t\\}_{j \\ne i, t}}\\sum_{j\\ne i,t}\\left(\\mathbf{Y}_{jt} - \\alpha_j - \\beta_t - \\tau \\mathbf{W}_{it}\\right)^2\\hat\\omega_j\\hat \\lambda_t$", "Large-Sample Inference, Algorithm 3 (jackknife variance estimation), leave-one-out objective", "text"),
        anchor("\\argmin_{\\tau,\\mu,\\alpha,\\beta} \\cb{ \\sumit \\Bigl( Y_{it}-\\mu-\\alpha_i-\\beta_t-W_{it}\\tau\\Bigr)^2\\homega_i^\\sdid\\hlambda_t^\\sdid};", "Implementing SDID, main SDID regression (each unit paired with its own treatment status)", "text"),
    ],
    "math_or_logic_trace": (
        "In the printed objective the sum runs over j != i and t while tau multiplies W_it. Fixing the left-out i, W_it is a function of t only. "
        "Design check with 3 remaining units (2 control, 1 treated) and 4 periods (post = last 2): columns are unit effects, period effects, and "
        "the tau column. With the printed regressor the tau column lies in the span of the period-effect columns for a treated left-out unit and "
        "is the zero column for a control left-out unit, so adding it does not increase rank; with the intended W_jt (treated-unit x post "
        "interaction) rank increases by one. The argmin over tau is therefore not uniquely defined as printed in either case. The script builds "
        "both designs and prints the ranks."
    ),
    "verification_script": script_jackknife,
    "verification_stdout": run_script(script_jackknife),
})

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Read forensics.json (0 deterministic flags) and claims C1/C5; no flag was taken at face value without independent recomputation.",
        "Compared Table 4 caption column-order sentences against the printed Bootstrap/Jackknife/Placebo headings and against the single-treated-unit rows and unreported-methods note; confirmed the caption swaps the first and last blocks.",
        "Recomputed Table 4 SDID coverage deviations from nominal 95% with exact two-sided binomial tests at 400 replications, using the rounding-favourable count for each two-decimal rate and a Bonferroni threshold over the 38 SDID cells.",
        "Checked the main theorem's regularization growth condition against the implemented zeta formula in Implementing SDID and Algorithm 1 by symbolic substitution (ratio = sigma-hat^2/log(N_control)).",
        "Re-derived the expected time-weight (oracle) loss from its definition as a sum over control units and compared it term-by-term with the printed tilde-Sigma characterization and with the condensed-form version in the proof appendix, including a numeric two-period counterexample.",
        "Checked Algorithm 3 (jackknife) index-by-index against the main SDID regression and verified identification of the leave-one-out tau column by explicit design-matrix rank calculations for treated and control left-out units.",
        "Reviewed the oracle-weight/double-robustness assumptions (both unit and time training fits plus joint oracle bias): the formal claim is explicitly conditional on both fits, and the either/or language is tied to the oracle bias decomposition, so no separate ticket was opened for that disclosed qualification.",
        "Checked the sample-size and Gaussian-error assumptions against the simulation designs and found the paper presents Table 4 as finite-sample simulation evidence rather than as instantiations of the asymptotic theorem, so no ticket was opened on that basis alone.",
    ],
}

out = root / "analysis/pkt_7c0f0a601439_submission.json"
out.write_text(json.dumps(submission, indent=2))
print(f"wrote {out} with {len(tickets)} tickets")
for t in tickets:
    print(t["title"])
