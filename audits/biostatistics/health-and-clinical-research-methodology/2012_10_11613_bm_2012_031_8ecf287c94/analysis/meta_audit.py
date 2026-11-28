"""Independent Round 2 Meta-Reviewer verification for McHugh (2012), Biochemia Medica 22(3):276-282."""
import argparse
import math
from fractions import Fraction
import numpy as np
import scipy.stats as stats
import sympy as sp


def delta_method_se_2x2(p_vec, n):
    """Derive asymptotic SE of kappa for a 2x2 table from first principles via Jacobian * Sigma * Jacobian^T."""
    p11, p12, p21, p22 = sp.symbols("p11 p12 p21 p22")
    po = p11 + p22
    pe = (p11 + p12) * (p11 + p21) + (p21 + p22) * (p12 + p22)
    kappa = (po - pe) / (1 - pe)
    vars_ = [p11, p12, p21, p22]
    grad = sp.Matrix([sp.diff(kappa, v) for v in vars_])
    subs = dict(zip(vars_, p_vec))
    g = np.array([float(x.subs(subs)) for x in grad])
    Sigma = (np.diag(p_vec) - np.outer(p_vec, p_vec)) / n
    return math.sqrt(float(g @ Sigma @ g))


def check_ticket1():
    """Independently verify Figure 3, Figure 4, and p. 281 SE/CI calculations."""
    a, b, c, d = 147, 3, 10, 62
    rm1, rm2 = a + b, c + d
    cm1, cm2 = a + c, b + d
    n = a + b + c + d
    assert (rm1, rm2, cm1, cm2, n) == (150, 72, 157, 65, 222)

    po = Fraction(a + d, n)
    t1 = Fraction(cm1 * rm1, n)
    t2 = Fraction(cm2 * rm2, n)
    pe = (t1 + t2) / n
    kappa = (po - pe) / (1 - pe)

    pe_printed_terms = (108.08 + 21.08) / 222
    k_printed_rounded = (0.94 - 0.57) / (1 - 0.57)
    k_printed_pe58 = (0.94 - 0.58) / (1 - 0.58)
    k_exact_po_printed_pe = (float(po) - pe_printed_terms) / (1 - pe_printed_terms)

    se_delta = delta_method_se_2x2(np.array([a, b, c, d], dtype=float) / n, n)
    k_val = float(kappa)
    ci_exact = (k_val - 1.96 * se_delta, k_val + 1.96 * se_delta)
    ci_rounded = (0.86 - 1.96 * 0.037, 0.86 + 1.96 * 0.037)
    denom_p281 = 222 * (1 - 0.57) ** 2

    print(f"Term 1 = {t1} = {float(t1):.6f} (Fig. 4 prints 108.08)")
    print(f"Term 2 = {t2} = {float(t2):.6f} (Fig. 4 prints 21.08)")
    print(f"Exact Pe = {float(pe):.6f} (rounds to 0.57); from printed terms (108.08+21.08)/222 = {pe_printed_terms:.6f} (rounds to 0.58)")
    print(f"Exact kappa = {k_val:.6f}; (.94-.57)/(1-.57) = {k_printed_rounded:.6f}; (.94-.58)/(1-.58) = {k_printed_pe58:.6f}; exact Po with printed terms Pe = {k_exact_po_printed_pe:.6f} (all round to 0.86, never 0.85)")
    print(f"p. 281 denom 222*(1-.57)^2 = {denom_p281:.4f} (truncated to 41.04); exact delta SE = {se_delta:.6f}")
    print(f"Exact 95% CI = [{ci_exact[0]:.4f}, {ci_exact[1]:.4f}] (0.79 to 0.94); rounded (0.86, 0.037) = [{ci_rounded[0]:.4f}, {ci_rounded[1]:.4f}] (0.79 to 0.93); paper reports 0.78 to 0.92")

    assert round(k_val, 2) == 0.86
    assert round(k_printed_rounded, 2) == 0.86
    assert round(k_printed_pe58, 2) == 0.86
    assert round(k_exact_po_printed_pe, 2) == 0.86


def check_ticket2():
    """Independently verify kappa != phi, CTT reliability = r (not r^2), prevalence counterexample, and Table 3 boundaries."""
    a, b, c, d = 147, 3, 10, 62
    n = a + b + c + d
    po = (a + d) / n
    pe = ((a + b) * (a + c) + (c + d) * (b + d)) / (n ** 2)
    k = (po - pe) / (1 - pe)
    phi = (a * d - b * c) / math.sqrt((a + b) * (c + d) * (a + c) * (b + d))

    # CTT symbolic proof
    sT2, sE2 = sp.symbols("sigma_T2 sigma_E2", positive=True)
    corr_X1_X2 = sT2 / (sT2 + sE2)
    corr_X1_T = sT2 / sp.sqrt((sT2 + sE2) * sT2)
    assert sp.simplify(corr_X1_T ** 2 - corr_X1_X2) == 0

    # Gold-standard accuracy counterexample
    prev, sens, spec = 0.95, 0.95, 0.95
    p11 = prev * sens ** 2 + (1 - prev) * (1 - spec) ** 2
    p00 = prev * (1 - sens) ** 2 + (1 - prev) * spec ** 2
    p10 = prev * sens * (1 - sens) + (1 - prev) * (1 - spec) * spec
    po_a = p11 + p00
    m1 = p11 + p10
    pe_a = m1 ** 2 + (1 - m1) ** 2
    k_a = (po_a - pe_a) / (1 - pe_a)

    print(f"Fig. 3: kappa = {k:.6f} != phi = {phi:.6f}")
    print(f"CTT proof: Corr(X1, T)^2 = {sp.simplify(corr_X1_T**2)} == Corr(X1, X2) == Var(T)/Var(X); squaring r_XX' yields (Var(T)/Var(X))^2")
    print(f"95%-accurate raters at 95% prevalence: raw agreement = {po_a*100:.2f}%, kappa = {k_a:.4f}, kappa^2 = {k_a**2*100:.2f}%")
    print(f"Table 3 exact squared endpoints: .40^2={0.40**2*100:.2f}% (printed 15%), .60^2={0.60**2*100:.2f}% (printed 35%), .79^2={0.79**2*100:.2f}% (printed 63%)")
    assert abs(k - phi) > 1e-3
    assert abs(k_a - 0.4475) < 1e-3


def check_ticket3():
    """Independently derive asymptotic variance of kappa via first-principles multinomial delta method."""
    p11, p12, p21, p22, n_sym, q = sp.symbols("p11 p12 p21 p22 n q", positive=True)
    po = p11 + p22
    pe = (p11 + p12) * (p11 + p21) + (p21 + p22) * (p12 + p22)
    kappa = (po - pe) / (1 - pe)
    vars_ = [p11, p12, p21, p22]
    p_col = sp.Matrix(vars_)
    grad = sp.Matrix([sp.diff(kappa, v) for v in vars_])
    Sigma = (sp.diag(*vars_) - p_col * p_col.T) / n_sym

    subs_ind = {p11: q ** 2, p12: q * (1 - q), p21: q * (1 - q), p22: (1 - q) ** 2}
    g_ind = grad.subs(subs_ind)
    S_ind = Sigma.subs(subs_ind)
    var_delta_ind = sp.simplify((g_ind.T * S_ind * g_ind)[0, 0])
    var_mchugh_ind = sp.simplify((po * (1 - po) / (n_sym * (1 - pe) ** 2)).subs(subs_ind))
    assert sp.simplify(var_delta_ind - 1 / n_sym) == 0

    print(f"1st-principles Delta Method Var (2x2 indep symmetric q): {var_delta_ind}")
    print(f"McHugh/Cohen(1960) Var (2x2 indep symmetric q):          {var_mchugh_ind}")
    for label, probs, n_obs in [
        ("Indep 90/10 (k=0, n=200)", [0.81, 0.09, 0.09, 0.01], 200),
        ("Indep 95/5 (k=0, n=200)", [0.9025, 0.0475, 0.0475, 0.0025], 200),
        ("Skewed moderate (k=0.444, n=200)", [0.85, 0.05, 0.05, 0.05], 200),
        ("Fig. 3 (k=0.863, n=222)", [147 / 222, 3 / 222, 10 / 222, 62 / 222], 222),
    ]:
        p_arr = np.array(probs)
        po_v = p_arr[0] + p_arr[3]
        pe_v = (p_arr[0] + p_arr[1]) * (p_arr[0] + p_arr[2]) + (p_arr[2] + p_arr[3]) * (p_arr[1] + p_arr[3])
        se_mc = math.sqrt(po_v * (1 - po_v) / (n_obs * (1 - pe_v) ** 2))
        se_dm = delta_method_se_2x2(p_arr, n_obs)
        print(f"  {label}: SE_McHugh={se_mc:.4f}, SE_Delta={se_dm:.4f}, inflation={se_mc/se_dm:.2f}x")


def check_percent_agreement_ci():
    """Verify binomial sampling uncertainty of percent agreement and internal contradiction with p. 281 SE_kappa."""
    p_sym, pe_sym, n_sym = sp.symbols("p pe n", positive=True)
    var_po = p_sym * (1 - p_sym) / n_sym
    var_kappa_mchugh = p_sym * (1 - p_sym) / (n_sym * (1 - pe_sym) ** 2)
    assert sp.simplify(var_kappa_mchugh - var_po / (1 - pe_sym) ** 2) == 0
    print(f"Algebraic identity (for 0 < p, pe < 1): Var_kappa_McHugh == Var(p_o) / (1 - p_e)^2 = {var_po / (1 - pe_sym) ** 2}")

    for label, k, n in [
        ("Table 1 (8/10 = 80%)", 8, 10),
        ("Min heuristic (24/30 = 80%)", 24, 30),
        ("Figure 3 (209/222 = 94.1%)", 209, 222),
    ]:
        res = stats.binomtest(k, n)
        ci_cp = res.proportion_ci(confidence_level=0.95, method="exact")
        ci_w = res.proportion_ci(confidence_level=0.95, method="wilson")
        se_p = math.sqrt((k / n) * (1 - k / n) / n)
        print(
            f"  {label}: p_hat={k/n:.4f}, SE={se_p:.4f}, "
            f"exact 95% CI=[{ci_cp.low:.4f}, {ci_cp.high:.4f}], "
            f"Wilson 95% CI=[{ci_w.low:.4f}, {ci_w.high:.4f}]"
        )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--check",
        choices=["ticket1", "ticket2", "ticket3", "pct_ci", "all"],
        default="all",
    )
    args = parser.parse_args()
    if args.check in ("ticket1", "all"):
        check_ticket1()
    if args.check in ("ticket2", "all"):
        check_ticket2()
    if args.check in ("ticket3", "all"):
        check_ticket3()
    if args.check in ("pct_ci", "all"):
        check_percent_agreement_ci()


if __name__ == "__main__":
    main()
