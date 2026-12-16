"""Verify Appendix B Theorem B.1(ii) counterexamples for w^{comp}_{ny}(a,b,s) and missing t < g_bar - delta."""
from __future__ import annotations

import sympy as sp


def main() -> None:
    # Exact population counterexample for Appendix B (no covariates X, delta = 0, T = 3):
    # Groups G in {2, 3, inf} with equal probabilities (1/3, 1/3, 1/3) and uniform time T in {1, 2, 3}.
    # Untreated potential outcomes:
    #   E[Y_t(0) | G=2] = mu2, E[Y_t(0) | G=3] = mu3, E[Y_t(0) | G=inf] = mu_inf (constant over t => parallel trends holds!)
    # Treated potential outcomes:
    #   E[Y_t(2) | G=2] = mu2 + tau for t >= 2; E[Y_3(3) | G=3] = mu3 + tau3.
    # Target parameter: ATT(g=2, t=3) = tau.
    mu2, mu3, mu_inf, tau = sp.symbols("mu2 mu3 mu_inf tau", real=True)
    # p_{g,s} = P(G_2=1 | G_2 + (1-D_3)(1-G_2) = 1) = (1/3) / (1/3 + 1/3) = 1/2
    p23 = sp.Rational(1, 2)
    odds = p23 / (1 - p23)  # = 1

    # Treated terms (exact under both paper and corrected definitions):
    # E_M[w^{treat}(2, 3) Y] - E_M[w^{treat}(2, 1) Y] = (mu2 + tau) - mu2 = tau
    treat_diff = (mu2 + tau) - mu2

    # --- PAPER'S DEFINITION: w^{comp}_{ny}(a, b, s) uses (1 - D_b) instead of (1 - D_s) ---
    # At (a=2, b=3, s=3): (1 - D_3)(1 - G_2) = 1{G = inf}
    #   E_M[w^{comp}_{ny}(2, 3, 3) Y] = mu_inf
    comp_t3_paper = mu_inf
    # At (a=2, b=1, s=3): D_1 = 0 a.s. (Assumption 1), so (1 - D_1)(1 - G_2) = 1{G in {3, inf}}!
    #   Numerator E_M[T_1 * odds * 1{G in {3, inf}} * Y] = (1/3) * 1 * ((1/3)*mu3 + (1/3)*mu_inf)
    #   Denominator E_M[T_1 * odds * 1{G in {3, inf}}]   = (1/3) * 1 * (2/3)
    comp_t1_paper = (mu3 + mu_inf) / 2

    att_ipw_rc_paper = sp.simplify(treat_diff - (comp_t3_paper - comp_t1_paper))

    # Even for DR with TRUE outcome regressions:
    # m^{rc,treat}_{2,3} = mu2 + tau, m^{rc,treat}_{2,1} = mu2
    # m^{rc,ny}_{3,3} = E[Y | D_3=0, G_2=0, T=3] = mu_inf
    # m^{rc,ny}_{3,1} = E[Y | D_3=0, G_2=0, T=1] = mu_inf
    m_tr_3, m_tr_1 = mu2 + tau, mu2
    m_ny_3, m_ny_1 = mu_inf, mu_inf
    or_part = (m_tr_3 - m_tr_1) - (m_ny_3 - m_ny_1)  # = tau
    treat_resid = 0  # exact on G=2
    comp_resid_t3_paper = mu_inf - m_ny_3  # = 0
    comp_resid_t1_paper = (mu3 + mu_inf) / 2 - m_ny_1  # = (mu3 - mu_inf)/2 != 0!
    att_dr_rc_paper = sp.simplify(or_part + treat_resid - (comp_resid_t3_paper - comp_resid_t1_paper))

    # --- CORRECTED DEFINITION: (1 - D_s) instead of (1 - D_b) ---
    # At (a=2, b=1, s=3): (1 - D_3)(1 - G_2) = 1{G = inf}, so comp_t1_corr = mu_inf
    att_ipw_rc_corr = sp.simplify(treat_diff - (mu_inf - mu_inf))
    att_dr_rc_corr = sp.simplify(or_part - ((mu_inf - m_ny_3) - (mu_inf - m_ny_1)))

    print("=== Appendix B Counterexample 1: w^{comp}_{ny}(a,b,s) with (1-D_b) vs (1-D_s) ===")
    print(f"True ATT(2, 3)         = {tau}")
    print(f"Paper ATT^{{ny}}_{{ipw,rc}}  = {att_ipw_rc_paper}  (BIAS = {sp.simplify(att_ipw_rc_paper - tau)})")
    print(f"Paper ATT^{{ny}}_{{dr,rc}}   = {att_dr_rc_paper}  (BIAS = {sp.simplify(att_dr_rc_paper - tau)})")
    print(f"Fixed ATT^{{ny}}_{{ipw,rc}}  = {att_ipw_rc_corr}")
    print(f"Fixed ATT^{{ny}}_{{dr,rc}}   = {att_dr_rc_corr}")

    assert sp.simplify(att_ipw_rc_paper - tau) == (mu3 - mu_inf) / 2
    assert sp.simplify(att_dr_rc_paper - tau) == (mu3 - mu_inf) / 2
    assert att_ipw_rc_corr == tau and att_dr_rc_corr == tau

    # Numerical check with mu2=0, mu3=10, mu_inf=0, tau=1
    val_ipw = att_ipw_rc_paper.subs({mu2: 0, mu3: 10, mu_inf: 0, tau: 1})
    val_dr = att_dr_rc_paper.subs({mu2: 0, mu3: 10, mu_inf: 0, tau: 1})
    assert val_ipw == 6 and val_dr == 6
    print(f"Numerical example (mu3=10, mu_inf=0, tau=1): IPW_rc={val_ipw}, DR_rc={val_dr} (true ATT=1)")

    # Counterexample 2: Missing t < g_bar - delta in Theorem B.1(ii)
    # When G in {2, 3} (no never-treated group, g_bar = T = 3, delta = 0), G_0 = {2}.
    # Theorem B.1(ii) claims identification for all t in {2, 3} with t >= 2, including t = 3.
    # Yet at t = 3, D_{t+delta} = D_3 = 1 a.s., so (1 - D_3) = 0 a.s. (denominator E_M[...] = 0)!
    print("\n=== Appendix B Counterexample 2: Missing t < g_bar - delta in Theorem B.1(ii) ===")
    print("With G in {2, 3} (g_bar=3, delta=0): t=3 satisfies Theorem B.1(ii) conditions (g=2 in G_0, t=3 in {2,3}, t>=g),")
    print("yet D_3 = 1 a.s. => 1 - D_3 = 0 a.s. => conditioning event {D_3=0, G_2=0} has probability 0 (0/0 undefined).")
    print("CONFIRMED: Theorem B.1(ii) is false as stated due to (1-D_b) in w^{comp}_{ny} and missing t < g_bar - delta.")


if __name__ == "__main__":
    main()
