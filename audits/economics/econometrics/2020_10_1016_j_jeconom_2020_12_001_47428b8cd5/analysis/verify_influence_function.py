"""Verify the quotient-rule error in M^{dr,nev,2}_{g,t,delta} (p. 22) and M_hat^{dr,nev,2}_{g,t,delta} (p. 37)."""
from __future__ import annotations

import numpy as np
import sympy as sp
from scipy.optimize import minimize


def symbolic_proof() -> None:
    # Discrete two-state covariate X in {0, 1} to verify exact quotient-rule derivative
    # and constant-shift invariance symbolically.
    pi = sp.Symbol("pi", real=True)
    p0, p1 = sp.Function("p0")(pi), sp.Function("p1")(pi)
    q0, q1 = sp.symbols("q0 q1", positive=True)  # P(C=1, X=x)
    d0, d1, c = sp.symbols("d0 d1 c", real=True)  # E[Delta | C=1, X=x] and constant shift c

    A0 = p0 / (1 - p0)
    A1 = p1 / (1 - p1)
    EA = q0 * A0 + q1 * A1
    EAD = q0 * A0 * (d0 + c) + q1 * A1 * (d1 + c)

    # True derivative of E[w_comp(pi) * (Delta + c)] = EAD / EA w.r.t. pi
    d_true = sp.simplify(sp.diff(EAD / EA, pi))

    # Construct true M2 and paper's M2
    alpha0 = (1 / (1 - p0) ** 2) / EA
    alpha1 = (1 / (1 - p1) ** 2) / EA
    w0 = A0 / EA
    w1 = A1 / EA
    dp0, dp1 = sp.diff(p0, pi), sp.diff(p1, pi)

    M2_true = sp.simplify(
        (q0 * alpha0 * (d0 + c) * dp0 + q1 * alpha1 * (d1 + c) * dp1)
        - (q0 * w0 * (d0 + c) + q1 * w1 * (d1 + c)) * (q0 * alpha0 * dp0 + q1 * alpha1 * dp1)
    )
    M2_paper = sp.simplify(
        (q0 * alpha0 * (d0 + c) * dp0 + q1 * alpha1 * (d1 + c) * dp1)
        - (q0 * alpha0 * w0 * (d0 + c) * dp0 + q1 * alpha1 * w1 * (d1 + c) * dp1)
    )

    assert sp.simplify(d_true - M2_true) == 0, "M2_true does not match exact quotient-rule derivative!"
    assert sp.simplify(sp.diff(M2_true, c)) == 0, "M2_true should be shift-invariant in c!"
    paper_c_deriv = sp.simplify(sp.diff(M2_paper, c))
    assert paper_c_deriv != 0, "Expected M2_paper to violate shift-invariance!"

    # Specialize to no covariates (p0=p1=p, d0=d1=0, c != 0, P(C=1) = q0+q1 = q < 1)
    q = sp.Symbol("q", positive=True)
    p = sp.Symbol("p", positive=True)
    dp = sp.Symbol("dp", positive=True)
    # On C=1, w_comp = 1/q, alpha_ps = 1/(q*p*(1-p))
    # Paper M2 for constant Delta = c is: q * alpha_ps * (1 - 1/q) * c * dp = c * dp * (q - 1) / (q * p * (1-p)) != 0
    M2_paper_const = sp.simplify(
        M2_paper.subs({p0: p, p1: p, d0: 0, d1: 0, sp.diff(p0, pi): dp, sp.diff(p1, pi): dp, q1: q - q0})
    )
    print("=== Symbolic Verification ===")
    print("Exact derivative - M2_true   = 0 (EXACT)")
    print("d(M2_true)/dc                = 0 (EXACT shift-invariance)")
    print(f"M2_paper (constant Delta=c)  = {M2_paper_const} (NONZERO for q < 1; violates shift-invariance!)")


def expit(z: np.ndarray) -> np.ndarray:
    return 1.0 / (1.0 + np.exp(-z))


def monte_carlo_verification() -> None:
    # Bounded X ~ Uniform[-1, 1] strictly satisfies Assumptions 1-4, 6-8 (bounded overlap & moments)
    # and Claim (4.5): logit propensity score is CORRECTLY specified; linear OLS outcome regression is MISSPECIFIED.
    rng = np.random.default_rng(2020)
    pi_true = np.array([-0.6, 1.0])
    n = 3000
    R = 800

    atts = np.empty(R)
    var_true = np.empty(R)
    var_paper = np.empty(R)
    m2_true_all = np.empty((R, 2))
    m2_paper_all = np.empty((R, 2))

    for r in range(R):
        X = rng.uniform(-1.0, 1.0, size=n)
        Z = np.column_stack([np.ones(n), X])
        p_true = expit(Z @ pi_true)
        G = rng.binomial(1, p_true)
        C = 1 - G
        dY = 1.0 + 0.5 * X + 2.5 * (X**2) + rng.normal(0.0, 1.0, size=n) + 1.5 * G

        # 1. Correctly specified logit propensity score MLE
        def neg_ll(pi: np.ndarray) -> float:
            eta = Z @ pi
            return float(np.mean(np.logaddexp(0.0, eta) - G * eta))

        def grad_ll(pi: np.ndarray) -> np.ndarray:
            return Z.T @ (expit(Z @ pi) - G) / n

        pi_hat = minimize(neg_ll, np.zeros(2), jac=grad_ll, method="BFGS").x
        p_hat = expit(Z @ pi_hat)

        # 2. Misspecified linear OLS outcome regression on C=1
        beta_hat = np.linalg.lstsq(Z[C == 1], dY[C == 1], rcond=None)[0]
        Delta = dY - Z @ beta_hat

        # 3. DR estimator (Eq. 4.1)
        w_treat = G / np.mean(G)
        raw_comp = p_hat * C / (1.0 - p_hat)
        w_comp = raw_comp / np.mean(raw_comp)
        atts[r] = float(np.mean((w_treat - w_comp) * Delta))

        # 4. Influence function components
        H_or = (Z.T * C) @ Z / n
        l_or = np.linalg.solve(H_or, (Z * (C * Delta)[:, None]).T).T
        H_ps = (Z.T * (p_hat * (1.0 - p_hat))) @ Z / n
        l_ps = np.linalg.solve(H_ps, (Z * (G - p_hat)[:, None]).T).T

        psi_treat = w_treat * Delta - w_treat * np.mean(w_treat * Delta)
        psi_comp = w_comp * Delta - w_comp * np.mean(w_comp * Delta)
        M1 = np.mean((w_treat - w_comp)[:, None] * Z, axis=0)

        alpha_ps = (C / ((1.0 - p_hat) ** 2)) / np.mean(raw_comp)
        dot_p = (p_hat * (1.0 - p_hat))[:, None] * Z

        M2_true = np.mean((alpha_ps * Delta)[:, None] * dot_p, axis=0) - np.mean(w_comp * Delta) * np.mean(alpha_ps[:, None] * dot_p, axis=0)
        M2_paper = np.mean((alpha_ps * Delta)[:, None] * dot_p, axis=0) - np.mean((alpha_ps * w_comp * Delta)[:, None] * dot_p, axis=0)

        psi_true = psi_treat - psi_comp - (l_or @ M1 + l_ps @ M2_true)
        psi_paper = psi_treat - psi_comp - (l_or @ M1 + l_ps @ M2_paper)

        var_true[r] = float(np.var(psi_true))
        var_paper[r] = float(np.var(psi_paper))
        m2_true_all[r] = M2_true
        m2_paper_all[r] = M2_paper

    emp_avar = float(n * np.var(atts, ddof=1))
    mean_v_true = float(np.mean(var_true))
    mean_v_paper = float(np.mean(var_paper))
    mean_m2_true = np.mean(m2_true_all, axis=0)
    mean_m2_paper = np.mean(m2_paper_all, axis=0)

    print("\n=== Bounded-X Monte Carlo Verification (n=3000, R=800; correct logit PS, misspecified linear OR) ===")
    print(f"True ATT = 1.5000, MC mean ATT_hat = {atts.mean():.4f}")
    print(f"Empirical n * Var(ATT_hat)   = {emp_avar:.4f} (SE = {np.sqrt(emp_avar / n):.5f})")
    print(f"TRUE IF   mean Var(psi_true) = {mean_v_true:.4f} (SE = {np.sqrt(mean_v_true / n):.5f})")
    print(f"PAPER IF  mean Var(psi_pap)  = {mean_v_paper:.4f} (SE = {np.sqrt(mean_v_paper / n):.5f})")
    print(f"Variance ratio PAPER / EMP   = {mean_v_paper / emp_avar:.2f}x")
    print(f"Mean M2_true  = [{mean_m2_true[0]:+.6f}, {mean_m2_true[1]:+.6f}]")
    print(f"Mean M2_paper = [{mean_m2_paper[0]:+.6f}, {mean_m2_paper[1]:+.6f}]")

    assert abs(mean_v_true - emp_avar) / emp_avar < 0.10, "True IF variance should match empirical variance!"
    assert mean_v_paper / emp_avar > 1.5, "Paper IF variance should be severely miscalibrated!"
    assert abs(mean_m2_true[0]) < 1e-12, "Logit intercept entry of M2_true must be identically 0!"
    assert abs(mean_m2_paper[0]) > 0.1, "Paper M2 intercept entry is erroneously nonzero!"
    print("CONFIRMED: Paper's M^{dr,nev,2} and M_hat^{dr,nev,2} fail under Claim (4.5) OR-misspecification.")


def main() -> None:
    symbolic_proof()
    monte_carlo_verification()


if __name__ == "__main__":
    main()
