"""Reproducible verification scripts for McHugh (2012) Biochemia Medica 22(3):276-282."""
import argparse
import math
from fractions import Fraction
import numpy as np
import sympy as sp


def check_fig4_arithmetic():
    """Verify Figure 3 / Figure 4 / p. 280-282 worked Cohen's kappa and 95% CI arithmetic."""
    a, b, c, d = 147, 3, 10, 62
    rm1, rm2 = a + b, c + d
    cm1, cm2 = a + c, b + d
    n = rm1 + rm2
    assert (rm1, rm2, cm1, cm2, n) == (150, 72, 157, 65, 222)

    po_exact = Fraction(a + d, n)
    term1_exact = Fraction(cm1 * rm1, n)
    term2_exact = Fraction(cm2 * rm2, n)
    pe_exact = (term1_exact + term2_exact) / n
    kappa_exact = (po_exact - pe_exact) / (1 - pe_exact)

    # Paper's printed intermediate values in Figure 4
    pe_from_printed_terms = (108.08 + 21.08) / 222
    kappa_from_printed_inputs = (0.94 - 0.57) / (1 - 0.57)

    # Fleiss-Cohen-Everitt (1969) exact asymptotic SE on Figure 3
    P = np.array([[a, b], [c, d]], dtype=float) / n
    rp, cp = P.sum(axis=1), P.sum(axis=0)
    po_f, pe_f, k_f = float(po_exact), float(pe_exact), float(kappa_exact)
    A = sum(P[i, i] * (1 - (rp[i] + cp[i]) * (1 - k_f)) ** 2 for i in range(2))
    B = (1 - k_f) ** 2 * sum(P[i, j] * (cp[i] + rp[j]) ** 2 for i in range(2) for j in range(2) if i != j)
    C = (k_f - pe_f * (1 - k_f)) ** 2
    se_fce = math.sqrt((A + B - C) / (n * (1 - pe_f) ** 2))
    ci_fce = (k_f - 1.96 * se_fce, k_f + 1.96 * se_fce)
    ci_rounded_k = (0.86 - 1.96 * 0.037, 0.86 + 1.96 * 0.037)

    # Verify denominator truncation in p. 281 SE_k calculation
    den_exact = 222 * (1 - 0.57) ** 2

    print(f"Term 1: (157*150)/222 = {float(term1_exact):.6f} (paper Fig. 4 prints 108.08; error = +{108.08 - float(term1_exact):.4f})")
    print(f"Term 2: (65*72)/222   = {float(term2_exact):.6f} (paper Fig. 4 prints 21.08)")
    print(f"Exact Pr(e)           = {float(pe_exact):.6f} -> rounds to 0.57")
    print(f"Paper's (108.08+21.08)/222 = {pe_from_printed_terms:.6f} -> rounds to 0.58 (paper Fig. 4 prints .57)")
    print(f"Exact Po              = {float(po_exact):.6f} -> rounds to 0.94")
    print(f"Exact kappa           = {k_f:.6f} -> rounds to 0.86 (paper prints .85)")
    print(f"Paper's (.94-.57)/(1-.57)  = {kappa_from_printed_inputs:.6f} -> rounds to 0.86 (paper prints .85)")
    print(f"p. 281 SE denom 222*(1-.57)^2 = {den_exact:.4f} (paper truncates to 41.04)")
    print(f"Exact FCE SE_kappa    = {se_fce:.6f}; 95% CI = [{ci_fce[0]:.4f}, {ci_fce[1]:.4f}] (rounds to 0.79 to 0.94; with k=0.86, SE=0.037: [{ci_rounded_k[0]:.4f}, {ci_rounded_k[1]:.4f}] -> 0.79 to 0.93; paper reports 0.78 to 0.92)")

    assert abs(float(term1_exact) - 106.081081) < 1e-5
    assert abs(pe_from_printed_terms - 0.581802) < 1e-5
    assert abs(kappa_from_printed_inputs - 0.860465) < 1e-5
    assert abs(k_f - 0.862924) < 1e-5


def check_squared_kappa():
    """Verify mathematical invalidity of kappa^2 as '% of reliable data' and internal contradictions."""
    # 1. Show kappa != Pearson phi for Fig. 3 (unequal marginals)
    a, b, c, d = 147, 3, 10, 62
    n = a + b + c + d
    po = (a + d) / n
    pe = ((a + b) * (a + c) + (c + d) * (b + d)) / (n ** 2)
    kappa = (po - pe) / (1 - pe)
    phi = (a * d - b * c) / math.sqrt((a + b) * (c + d) * (a + c) * (b + d))

    # 2. Gold-standard counterexample: 2 independent raters each with 95% sens & 95% spec at 95% prevalence
    prev = 0.95
    sens, spec = 0.95, 0.95
    p11 = prev * (sens ** 2) + (1 - prev) * ((1 - spec) ** 2)
    p10 = prev * sens * (1 - sens) + (1 - prev) * (1 - spec) * spec
    p01 = p10
    p00 = prev * ((1 - sens) ** 2) + (1 - prev) * (spec ** 2)
    po_gs = p11 + p00
    marg1 = p11 + p10
    pe_gs = marg1 ** 2 + (1 - marg1) ** 2
    kappa_gs = (po_gs - pe_gs) / (1 - pe_gs)

    # 3. Classical Test Theory symbolic check: X1 = T + E1, X2 = T + E2
    var_T, var_E = sp.symbols("var_T var_E", positive=True)
    reliability = var_T / (var_T + var_E)
    corr_X1_X2 = var_T / sp.sqrt((var_T + var_E) * (var_T + var_E))
    assert sp.simplify(corr_X1_X2 - reliability) == 0

    # 4. Table 3 boundary squaring checks
    t3_checks = [
        (".40-.59", 0.40 ** 2 * 100, 0.59 ** 2 * 100, "15-35%"),
        (".60-.79", 0.60 ** 2 * 100, 0.79 ** 2 * 100, "35-63%"),
    ]

    print(f"Fig. 3: kappa = {kappa:.6f} != Pearson phi = {phi:.6f}")
    print(f"CTT proof: Corr(X1, X2) = {sp.simplify(corr_X1_X2)} == Var(T)/Var(X) (not sqrt(reliability)); squaring gives (Var(T)/Var(X))^2")
    print(f"Gold-standard counterexample (prev=0.95, each rater 95% sens & 95% spec): individual accuracy=95.0%, raw agreement={po_gs*100:.2f}%, kappa={kappa_gs:.4f}, kappa^2={kappa_gs**2*100:.2f}%")
    print(f"Simundic et al. (p. 281): raw agreement=94.2%, kappa=0.555 -> kappa^2={0.555**2*100:.2f}% (Table 3: 15-35% reliable -> 65-85% erroneous)")
    print(f"Internal contradiction (p. 279-280 vs Table 3): text says kappa 0.50-0.60 => 40%-50% erroneous (1-k), whereas Table 3 gives 1-k^2 = 75% erroneous at k=0.50 and 64% at k=0.60")
    for rng, lo2, hi2, rep in t3_checks:
        print(f"Table 3 boundary {rng}: exact squared = {lo2:.2f}%-{hi2:.2f}% vs reported {rep}")

    assert abs(kappa - phi) > 1e-3
    assert abs(kappa_gs - 0.4475) < 1e-3


def check_se_formula():
    """Verify symbolically and by Monte Carlo that Cohen (1960) SE formula in p. 281 is invalid vs Fleiss-Cohen-Everitt (1969)."""
    # Symbolic proof for 2x2 independent raters (kappa = 0) with symmetric marginals (q, 1-q)
    q, n_sym = sp.symbols("q n", positive=True)
    # P = [[q^2, q(1-q)], [q(1-q), (1-q)^2]]
    po = q ** 2 + (1 - q) ** 2
    pe = po  # independence => kappa = 0
    var_mchugh = sp.simplify(po * (1 - po) / (n_sym * (1 - pe) ** 2))
    # Fleiss-Cohen-Everitt (1969) at kappa = 0:
    # A = sum_i p_ii*(1 - 2*p_i)^2; B = sum_{i!=j} p_ij*(p_i + p_j)^2; C = (-pe)^2
    p = [q, 1 - q]
    P_ind = [[p[i] * p[j] for j in range(2)] for i in range(2)]
    A = sum(P_ind[i][i] * (1 - 2 * p[i]) ** 2 for i in range(2))
    B = sum(P_ind[i][j] * (p[i] + p[j]) ** 2 for i in range(2) for j in range(2) if i != j)
    C = pe ** 2
    var_fce = sp.simplify((A + B - C) / (n_sym * (1 - pe) ** 2))
    ratio_sq = sp.simplify(var_mchugh / var_fce)

    print(f"Symbolic (2x2 independent, symmetric marginals q, 1-q, kappa=0):")
    print(f"  Var_McHugh = {var_mchugh}")
    print(f"  Var_FCE    = {var_fce}")
    print(f"  Var ratio  = {ratio_sq} -> diverges to +inf as q -> 0 or 1")
    assert sp.simplify(var_fce - 1 / n_sym) == 0

    # Numerical + Monte Carlo check (50,000 replicates, fixed seed)
    rng = np.random.default_rng(2012)
    for label, probs, n_obs in [
        ("Independent 90/10 (k=0, n=200)", [0.81, 0.09, 0.09, 0.01], 200),
        ("Skewed moderate (k=0.444, n=200)", [0.85, 0.05, 0.05, 0.05], 200),
        ("Fig. 3 proportions (k=0.863, n=222)", [147/222, 3/222, 10/222, 62/222], 222),
    ]:
        P = np.array(probs).reshape(2, 2)
        rp, cp = P.sum(axis=1), P.sum(axis=0)
        po_v, pe_v = np.trace(P), float(np.sum(rp * cp))
        k_v = (po_v - pe_v) / (1 - pe_v)
        se_mc_formula = math.sqrt(po_v * (1 - po_v) / (n_obs * (1 - pe_v) ** 2))
        A_v = sum(P[i, i] * (1 - (rp[i] + cp[i]) * (1 - k_v)) ** 2 for i in range(2))
        B_v = (1 - k_v) ** 2 * sum(P[i, j] * (cp[i] + rp[j]) ** 2 for i in range(2) for j in range(2) if i != j)
        C_v = (k_v - pe_v * (1 - k_v)) ** 2
        se_fce_v = math.sqrt((A_v + B_v - C_v) / (n_obs * (1 - pe_v) ** 2))

        samples = rng.multinomial(n_obs, probs, size=50000) / n_obs
        po_s = samples[:, 0] + samples[:, 3]
        r1_s, c1_s = samples[:, 0] + samples[:, 1], samples[:, 0] + samples[:, 2]
        pe_s = r1_s * c1_s + (1 - r1_s) * (1 - c1_s)
        valid = (1 - pe_s) > 1e-12
        k_s = (po_s[valid] - pe_s[valid]) / (1 - pe_s[valid])
        emp_sd = float(np.std(k_s, ddof=1))
        print(f"{label}: SE_McHugh={se_mc_formula:.4f}, SE_FCE={se_fce_v:.4f}, MC_empirical_SD={emp_sd:.4f}, inflation={se_mc_formula/se_fce_v:.2f}x")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", choices=["fig4", "squared_kappa", "se_formula", "all"], default="all")
    args = parser.parse_args()
    if args.check in ("fig4", "all"):
        check_fig4_arithmetic()
    if args.check in ("squared_kappa", "all"):
        check_squared_kappa()
    if args.check in ("se_formula", "all"):
        check_se_formula()


if __name__ == "__main__":
    main()
