"""Verify Theorem S6 variance estimator (b_psi_g / psi_g) sign errors and CI anti-conservativeness."""
import numpy as np
from scipy.stats import norm
import sympy as sp

# ---------------------------------------------------------------------
# Part 1: Symbolic Jacobian J_f(U) * lambda_g vs Paper's psi_g (T = 2)
# ---------------------------------------------------------------------
p00, p10, p11, p01 = sp.symbols("P00 P10 P11 P01", positive=True)
q00, q10, q11, q01 = sp.symbols("Q00 Q10 Q11 Q01", real=True)
Ng, dY_g = sp.symbols("N_g dY_g", real=True)
I00, I10, I11, I01 = sp.symbols("I00 I10 I11 I01", real=True)

U = [p00, q00, p10, q10, p11, q11, p01, q01]
lam_g = [
    Ng * I00, Ng * I00 * dY_g,
    Ng * I10, Ng * I10 * dY_g,
    Ng * I11, Ng * I11 * dY_g,
    Ng * I01, Ng * I01 * dY_g,
]

# Equation (36), Web Appendix p. 28:
PS = p10 + p01
f_U = ((q10 - (p10 / p00) * q00) - (q01 - (p01 / p11) * q11)) / PS

# Exact Jacobian product J_f(U) * lambda_g:
psi_exact = sp.simplify(sum(sp.diff(f_U, u) * l for u, l in zip(U, lam_g)))

# Paper's formula (Web Appendix Section 5, p. 12 & Proof of Theorem S6, p. 31):
psi_B_paper = (
    (1 / p00) * (I10 * q00 + p10 * I00 * (dY_g - q00 / p00))
    + (1 / p11) * (I01 * q11 + p01 * I11 * (dY_g - q11 / p11))
)
psi_paper = (1 / PS) * Ng * ((I10 + I01) * (dY_g - f_U) - psi_B_paper)

# Corrected formula (fixing the sign of d=1 terms):
psi_B_corr = (
    (1 / p00) * (I10 * q00 + p10 * I00 * (dY_g - q00 / p00))
    - (1 / p11) * (I01 * q11 + p01 * I11 * (dY_g - q11 / p11))
)
psi_corr = (1 / PS) * Ng * ((I10 - I01) * dY_g - (I10 + I01) * f_U - psi_B_corr)

assert sp.simplify(psi_exact - psi_corr) == 0, "Corrected formula must match exact Jacobian"

diff_00 = sp.simplify((psi_exact - psi_paper).subs({I00: 1, I10: 0, I11: 0, I01: 0}))
diff_10 = sp.simplify((psi_exact - psi_paper).subs({I00: 0, I10: 1, I11: 0, I01: 0}))
diff_11 = sp.simplify((psi_exact - psi_paper).subs({I00: 0, I10: 0, I11: 1, I01: 0}))
diff_01 = sp.simplify((psi_exact - psi_paper).subs({I00: 0, I10: 0, I11: 0, I01: 1}))

assert diff_00 == 0 and diff_10 == 0
assert diff_11 != 0 and diff_01 != 0

print("SYMBOLIC CHECK (J_f(U)*lambda_g - psi_paper):")
print(f"  0->0 (stable untreated): {diff_00}")
print(f"  0->1 (joiner):           {diff_10}")
print(f"  1->1 (stable treated):   {diff_11}")
print(f"  1->0 (leaver):           {diff_01}")

# ---------------------------------------------------------------------
# Part 2: Closed-form & Monte Carlo counterexample to Theorem S6 (T = 3)
# ---------------------------------------------------------------------
# DGP: T=3, N_{g,t}=1, Y_{g,t}(0) = Y_{g,t}(1) = eta_{g,t} ~ iid N(0,1) => delta^S = 0.
# All Assumptions 1-5, 9-10, S9-S10 hold strictly.
# Groups are iid with paths (0,0,0) w.p. 0.4, (1,1,1) w.p. 0.4, (1,0,1) w.p. 0.2.
# Analytical limits:
#   P_S^inf = P_{0,1,2}^inf + P_{1,0,3}^inf = 0.2 + 0.2 = 0.4
#   True sigma^2      = (0.4*(0.5^2*2) + 0.4*(0.5^2*2) + 0.2*6) / 0.4^2 = 1.6 / 0.16 = 10.0
#   Paper b_sigma^2 ->  (0.4*(0.5^2*2) + 0.4*(0.5^2*2) + 0.2*2) / 0.4^2 = 0.8 / 0.16 =  5.0
#   Asymptotic 95% CI coverage under paper's formula = 2*Phi(z_0.975 * sqrt(5/10)) - 1 = 83.42%
z95 = norm.ppf(0.975)
asymp_cov_paper = 2.0 * norm.cdf(z95 * np.sqrt(5.0 / 10.0)) - 1.0

rng = np.random.default_rng(202601)
G, n_reps = 1000, 4000
paths = np.array([[0, 0, 0], [1, 1, 1], [1, 0, 1]])
probs = np.array([0.4, 0.4, 0.2])

did_vals = np.empty(n_reps)
s2_paper = np.empty(n_reps)
s2_corr = np.empty(n_reps)
cov_paper = 0
cov_corr = 0

for r in range(n_reps):
    D = paths[rng.choice(3, size=G, p=probs)]
    Y = rng.normal(0.0, 1.0, size=(G, 3))
    dY = Y[:, 1:] - Y[:, :-1]  # col 0 is t=2, col 1 is t=3

    P00 = np.mean((D[:, 1:] == 0) & (D[:, :-1] == 0), axis=0)
    P10 = np.mean((D[:, 1:] == 1) & (D[:, :-1] == 0), axis=0)
    P11 = np.mean((D[:, 1:] == 1) & (D[:, :-1] == 1), axis=0)
    P01 = np.mean((D[:, 1:] == 0) & (D[:, :-1] == 1), axis=0)
    Q00 = np.mean(((D[:, 1:] == 0) & (D[:, :-1] == 0)) * dY, axis=0)
    Q10 = np.mean(((D[:, 1:] == 1) & (D[:, :-1] == 0)) * dY, axis=0)
    Q11 = np.mean(((D[:, 1:] == 1) & (D[:, :-1] == 1)) * dY, axis=0)
    Q01 = np.mean(((D[:, 1:] == 0) & (D[:, :-1] == 1)) * dY, axis=0)
    PS_hat = np.sum(P10 + P01)

    num = 0.0
    for j in range(2):
        if P10[j] > 0 and P00[j] > 0:
            num += Q10[j] - (P10[j] / P00[j]) * Q00[j]
        if P01[j] > 0 and P11[j] > 0:
            num -= Q01[j] - (P01[j] / P11[j]) * Q11[j]
    did_m = num / PS_hat
    did_vals[r] = did_m

    psi_p = np.zeros(G)
    psi_c = np.zeros(G)
    for j in range(2):
        I00_v = ((D[:, j + 1] == 0) & (D[:, j] == 0)).astype(float)
        I10_v = ((D[:, j + 1] == 1) & (D[:, j] == 0)).astype(float)
        I11_v = ((D[:, j + 1] == 1) & (D[:, j] == 1)).astype(float)
        I01_v = ((D[:, j + 1] == 0) & (D[:, j] == 1)).astype(float)
        Isw = I10_v + I01_v
        B0 = (1.0 / P00[j]) * (I10_v * Q00[j] + P10[j] * I00_v * (dY[:, j] - Q00[j] / P00[j])) if P00[j] > 0 and P10[j] > 0 else 0.0
        B1 = (1.0 / P11[j]) * (I01_v * Q11[j] + P01[j] * I11_v * (dY[:, j] - Q11[j] / P11[j])) if P11[j] > 0 and P01[j] > 0 else 0.0
        psi_p += Isw * (dY[:, j] - did_m) - (B0 + B1)
        psi_c += (I10_v - I01_v) * dY[:, j] - Isw * did_m - (B0 - B1)

    s2p = np.mean((psi_p / PS_hat) ** 2)
    s2c = np.mean((psi_c / PS_hat) ** 2)
    s2_paper[r] = s2p
    s2_corr[r] = s2c
    if abs(did_m) <= z95 * np.sqrt(s2p / G):
        cov_paper += 1
    if abs(did_m) <= z95 * np.sqrt(s2c / G):
        cov_corr += 1

emp_var = G * np.var(did_vals, ddof=1)
print("\nMONTE CARLO COUNTEREXAMPLE (T=3, G=1000, 4000 reps, delta^S=0):")
print(f"  Analytical true sigma^2 = 10.0000 | Empirical G*Var(DID_M) = {emp_var:.4f}")
print(f"  Analytical paper limit  =  5.0000 | Mean paper b_sigma^2   = {np.mean(s2_paper):.4f}")
print(f"  Corrected Jacobian lim  = 10.0000 | Mean corr  b_sigma^2   = {np.mean(s2_corr):.4f}")
print(f"  Analytical paper 95% CI cov = {100*asymp_cov_paper:.2f}% | Empirical = {100*cov_paper/n_reps:.2f}%")
print(f"  Corrected 95% CI coverage   = {100*cov_corr/n_reps:.2f}% (nominal 95.00%)")

assert np.mean(s2_paper) < 0.55 * emp_var
assert cov_paper / n_reps < 0.86
assert 0.94 <= cov_corr / n_reps <= 0.96
print("VERIFICATION CONFIRMED: Paper's b_sigma^2 underestimates sigma^2 by 50% and yields ~83.4% coverage for a nominal 95% CI.")
