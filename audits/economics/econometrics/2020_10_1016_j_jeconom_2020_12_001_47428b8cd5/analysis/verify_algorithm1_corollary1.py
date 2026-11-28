"""Independent verification of Algorithm 1 Step 6 and Corollary 1 (Section 4.1, p. 24).

Checks:
1. Symbolic / dimensional analysis of Algorithm 1 Steps 4-6 and Corollary 1.
2. Exact asymptotic coverage of the paper's stated band C_hat(g,t) = [ATT_hat +/- c_hat_{1-alpha} * Sigma_hat(g,t)^{-1/2} / sqrt(n)]
   vs the corrected band [ATT_hat +/- c_hat_{1-alpha} * Sigma_hat(g,t)^{+1/2} / sqrt(n)].
3. Finite-sample Monte Carlo verification implementing Algorithm 1 verbatim vs corrected
   under two outcome scales (sigma = 2.0 -> Sigma = 4.0, and sigma = 0.5 -> Sigma = 0.25)
   with 2-dimensional correlated normal estimators (K = 2 cells).
"""

import numpy as np
import sympy as sp
from scipy.stats import norm


def symbolic_check():
    print("=== 1. Symbolic Inversion & Scale Equivariance Check ===")
    n, s, sig, c = sp.symbols("n s sigma c", positive=True)
    # Under Theorem 2, R = sqrt(n)*(ATT_hat - ATT) ~ N(0, sigma^2), so Sigma(g,t) = sigma^2.
    # Step 4 estimates Sigma^{1/2}(g,t) = sigma.
    # Step 5 studentizes: T = |R| * Sigma^{-1/2} = |R| / sigma ~ |N(0, 1)|.
    # Correct inversion of |R| / sigma <= c:
    hw_true = c * sig / sp.sqrt(n)
    # Paper Step 6 (p. 24) writes +/- c_{1-alpha} * Sigma(g,t)^{-1/2} / sqrt(n):
    hw_paper = c * (sig**2) ** sp.Rational(-1, 2) / sp.sqrt(n)  # = c / (sigma * sqrt(n))

    # Rescale outcome Y -> s * Y: ATT -> s * ATT, sigma -> s * sigma, c unchanged.
    # Scale equivariance requires half-width(s * sigma) / (s * half-width(sigma)) == 1.
    ratio_true = sp.simplify(hw_true.subs(sig, s * sig) / (s * hw_true))
    ratio_paper = sp.simplify(hw_paper.subs(sig, s * sig) / (s * hw_paper))
    print(f"True half-width:  {hw_true}, rescaling ratio hw(s*Y)/(s*hw(Y)) = {ratio_true}")
    print(f"Paper half-width: {hw_paper}, rescaling ratio hw(s*Y)/(s*hw(Y)) = {ratio_paper}")
    assert ratio_true == 1
    assert ratio_paper == 1 / s**2

    # For K=1 cell, asymptotic coverage of paper's band at alpha=0.05:
    z95 = norm.ppf(0.975)
    for Sigma_val in [0.25, 1.0, 4.0, 100.0]:
        cov_paper = 2 * norm.cdf(z95 / Sigma_val) - 1
        print(f"  K=1 exact asymptotic coverage (alpha=0.05) at Sigma={Sigma_val:6.2f}: paper={cov_paper:.6f}, true=0.950000")
    assert abs((2 * norm.cdf(z95 / 4.0) - 1) - 0.95) > 0.50
    assert abs((2 * norm.cdf(z95 / 0.25) - 1) - 0.95) > 0.049


def mc_algorithm1_check():
    print("\n=== 2. Monte Carlo Verification of Algorithm 1 (K=2 cells, n=500, B=400, R=1000, alpha=0.05) ===")
    rng = np.random.default_rng(2025)
    n = 500
    B = 400
    R = 1000
    alpha = 0.05
    z_iqr = norm.ppf(0.75) - norm.ppf(0.25)

    # Correlated K=2 estimator with correlation rho=0.5, scaling outcome by s in {0.5, 1.0, 2.0}
    rho = 0.5
    base_cov = np.array([[1.0, rho], [rho, 1.0]])

    for scale in [0.5, 1.0, 2.0]:
        Sigma = (scale**2) * base_cov
        L = np.linalg.cholesky(Sigma)
        covered_paper = 0
        covered_true = 0
        for _ in range(R):
            # Sample iid influence-function draws psi_i ~ N(0, Sigma) with true ATT = [0, 0]
            psi = rng.standard_normal((n, 2)) @ L.T
            att_hat = psi.mean(axis=0)
            # Centered empirical influence function
            psi_hat = psi - att_hat[None, :]

            # Algorithm 1 Steps 1-3: Mammen/Rademacher multiplier bootstrap (zero mean, unit var)
            V = rng.choice([-1.0, 1.0], size=(B, n))
            # R^* = sqrt(n) * E_n[V * psi_hat]
            R_star = (V @ psi_hat) / np.sqrt(n)  # shape (B, 2)

            # Step 4: normalized IQR estimator of main diagonal of Sigma^{1/2}
            q75 = np.quantile(R_star, 0.75, axis=0)
            q25 = np.quantile(R_star, 0.25, axis=0)
            sig_half_hat = (q75 - q25) / z_iqr  # Sigma_hat^{1/2}

            # Step 5: t-test = max_{(g,t)} |R^*(g,t)| * Sigma_hat(g,t)^{-1/2}
            t_draws = np.max(np.abs(R_star) / sig_half_hat[None, :], axis=1)
            c_hat = np.quantile(t_draws, 1.0 - alpha)

            # Step 6 (paper verbatim): ATT_hat +/- c_hat * Sigma_hat^{-1/2} / sqrt(n)
            hw_paper = c_hat * (1.0 / sig_half_hat) / np.sqrt(n)
            # Step 6 (corrected):      ATT_hat +/- c_hat * Sigma_hat^{+1/2} / sqrt(n)
            hw_true = c_hat * sig_half_hat / np.sqrt(n)

            if np.all(np.abs(att_hat) <= hw_paper):
                covered_paper += 1
            if np.all(np.abs(att_hat) <= hw_true):
                covered_true += 1

        cov_p = covered_paper / R
        cov_t = covered_true / R
        print(f"  scale={scale:.1f} (diag Sigma={scale**2:.2f}): paper coverage={cov_p:.4f}, corrected coverage={cov_t:.4f} (nominal 0.9500)")
        assert abs(cov_t - 0.95) < 0.03
        if scale == 2.0:
            assert cov_p < 0.30
        if scale == 0.5:
            assert cov_p > 0.995


if __name__ == "__main__":
    symbolic_check()
    mc_algorithm1_check()
    print("\nCONFIRMED: Algorithm 1 Step 6 uses Sigma_hat(g,t)^{-1/2} instead of Sigma_hat(g,t)^{1/2}, violating scale equivariance and invalidating Corollary 1 whenever Sigma(g,t) != 1.")
