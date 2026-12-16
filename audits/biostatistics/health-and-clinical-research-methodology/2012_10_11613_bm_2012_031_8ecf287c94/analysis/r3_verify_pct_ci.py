"""Independent Round 3 verification for ticket tkt_c302deaa614b.

Verifies:
1. Symbolic identity relating McHugh's p. 281 SE_kappa formula to the binomial
   standard error of observed percent agreement p_hat_o.
2. Exact numerical decomposition of McHugh's Figure 3 worked example (p. 281).
3. Sampling uncertainty (SE, Clopper-Pearson exact 95% CI, Wilson 95% CI) of
   observed percent agreement across the paper's own sample sizes (n=5, n=10
   Table 1, n=30 minimum heuristic, n=222 Figure 3).
"""

import math
import sympy as sp
from scipy import stats


def main() -> None:
    # 1. Symbolic check of McHugh's p. 281 SE_kappa formula
    p, pe = sp.symbols("p pe", positive=True)
    n = sp.symbols("n", positive=True)

    # Under 0 < p < 1 and 0 < pe < 1, (1 - pe) > 0
    var_p_o = p * (1 - p) / n
    se_p_o = sp.sqrt(var_p_o)

    # McHugh p. 281: SE_kappa = sqrt(p*(1-p) / (n*(1-pe)^2))
    var_kappa_mchugh = p * (1 - p) / (n * (1 - pe) ** 2)
    se_kappa_mchugh = sp.sqrt(var_kappa_mchugh)

    # Verify variance identity
    diff_var = sp.simplify(var_kappa_mchugh - var_p_o / (1 - pe) ** 2)
    assert diff_var == 0, f"Variance identity failed: {diff_var}"

    # Verify SE ratio for 1 - pe > 0
    one_minus_pe = sp.Symbol("q", positive=True)
    se_ratio = sp.simplify(
        (se_kappa_mchugh / se_p_o).subs(1 - pe, one_minus_pe)
    )
    assert sp.simplify(se_ratio - 1 / one_minus_pe) == 0, (
        f"SE ratio failed: {se_ratio}"
    )

    # Also verify that setting Var(p_o) = 0 makes Var_kappa_McHugh = 0 identically
    v_po = sp.Symbol("V_po", nonnegative=True)
    var_kappa_from_vpo = v_po / (1 - pe) ** 2
    assert var_kappa_from_vpo.subs(v_po, 0) == 0

    print(
        "[PASS] Symbolic identity: Var_kappa_McHugh == Var(p_hat_o) / (1 - pe)^2 "
        "and SE_kappa_McHugh == SE(p_hat_o) / (1 - pe) for pe < 1."
    )

    # 2. Exact numerical check of Figure 3 worked example on p. 281
    p_fig3_paper = 0.94
    pe_fig3_paper = 0.57
    n_fig3 = 222
    se_po_paper = math.sqrt(p_fig3_paper * (1 - p_fig3_paper) / n_fig3)
    se_kappa_paper = se_po_paper / (1 - pe_fig3_paper)
    print(
        f"[FIG3 Paper rounded inputs] P={p_fig3_paper}, pe={pe_fig3_paper}, n={n_fig3}: "
        f"SE(p_hat_o)={se_po_paper:.6f}, SE_kappa = SE(p_hat_o)/(1-pe) = {se_kappa_paper:.6f} "
        f"(paper reports 0.037)"
    )
    assert round(se_kappa_paper, 3) == 0.037

    # Unrounded Figure 3 inputs from Table 4 / Figure 3 (147, 3, 10, 62; n=222)
    x_fig3 = 147 + 62  # 209
    p_fig3_exact = x_fig3 / n_fig3
    pe_fig3_exact = (157 * 150 + 65 * 72) / (n_fig3**2)
    se_po_exact = math.sqrt(p_fig3_exact * (1 - p_fig3_exact) / n_fig3)
    se_kappa_exact = se_po_exact / (1 - pe_fig3_exact)
    print(
        f"[FIG3 Exact inputs] x={x_fig3}/{n_fig3} (p_o={p_fig3_exact:.6f}), "
        f"pe={pe_fig3_exact:.6f}: SE(p_hat_o)={se_po_exact:.6f}, "
        f"SE_kappa={se_kappa_exact:.6f}"
    )

    # 3. Exact Clopper-Pearson & Wilson 95% CIs for percent agreement across paper cases
    cases = [
        ("Small sample example (p. 281, n=5, 80%)", 4, 5),
        ("Table 1 (p. 278, n=10, 80%)", 8, 10),
        ("Minimum heuristic (p. 281, n=30, 80%)", 24, 30),
        ("Figure 3 (p. 280, n=222, 94.14%)", 209, 222),
    ]
    for label, k, m in cases:
        phat = k / m
        se = math.sqrt(phat * (1 - phat) / m)
        res = stats.binomtest(k, m)
        ci_exact = res.proportion_ci(confidence_level=0.95, method="exact")
        ci_wilson = res.proportion_ci(confidence_level=0.95, method="wilson")
        print(
            f"  {label}: p_hat={phat:.4f}, SE={se:.4f}, "
            f"exact 95% CI=[{ci_exact.low:.4f}, {ci_exact.high:.4f}], "
            f"Wilson 95% CI=[{ci_wilson.low:.4f}, {ci_wilson.high:.4f}]"
        )


if __name__ == "__main__":
    main()
