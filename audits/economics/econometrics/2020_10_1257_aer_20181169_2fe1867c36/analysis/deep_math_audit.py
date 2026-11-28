import numpy as np
from scipy.optimize import minimize
from scipy.stats import norm

rng = np.random.default_rng(2026)

print("=================================================================")
print("1. COROLLARY 1 PART 2 EDGE-CASE STRESS TEST (TIES, EXTREME N)")
print("=================================================================")
def cor1_p2_formula(w_vals, p_vals, beta_val):
    idx = np.argsort(-w_vals, kind="mergesort")
    w_s = w_vals[idx]
    p_s = p_vals[idx]
    n = len(w_s)
    P = np.array([np.sum(p_s[k:]) for k in range(n)])
    S = np.array([np.sum(p_s[k:] * w_s[k:]) for k in range(n)])
    T = np.array([np.sum(p_s[k:] * (w_s[k:]**2)) for k in range(n)])
    s = None
    for k in range(1, n):
        if 1.0 - P[k] > 1e-15 and w_s[k] < -S[k] / (1.0 - P[k]):
            s = k
            break
    assert s is not None
    return abs(beta_val) / np.sqrt(T[s] + S[s]**2 / (1.0 - P[s])), s

def solve_qp_p2(w_vals, p_vals, beta_val):
    idx = np.argsort(-w_vals, kind="mergesort")
    w_s = w_vals[idx]
    p_s = p_vals[idx]
    n = len(w_s)
    b = abs(beta_val)
    d0 = np.zeros(n)
    d0[-1] = b / (p_s[-1] * w_s[-1])
    res = minimize(
        lambda d: np.sum(p_s * (d - np.sum(p_s * d))**2),
        d0,
        bounds=[(None, 0.0)] * n,
        constraints=[{"type": "eq", "fun": lambda d: np.sum(p_s * w_s * d) - b}],
        method="SLSQP",
        options={"ftol": 1e-15, "maxiter": 3000},
    )
    return np.sqrt(max(res.fun, 0.0)), res.x

# Test with ties in w!
tie_cases = [
    # Two tied negative weights, two tied positive weights
    (np.array([2.0, 2.0, -0.5, -0.5]), np.array([0.3, 0.2, 0.25, 0.25]), 1.0),
    # Tied weights right around the threshold!
    (np.array([3.0, 0.0, 0.0, -1.0]), np.array([0.4, 0.2, 0.2, 0.2]), 1.0),
    # Wait: what if w_(k) == w_(k+1) and k is right at the boundary of w_(i) < -S_i/(1-P_i)?
    (np.array([2.0, 0.5, 0.5, -1.0]), np.array([0.5, 0.15, 0.15, 0.2]), 1.0),
    # Wait: test a case where S_k / (1 - P_k) is POSITIVE vs NEGATIVE
    (np.array([5.0, 0.2, 0.2, 0.2, -2.0]), np.array([0.3, 0.1, 0.1, 0.1, 0.4]), 1.0),
]
# Normalize each to have sum p_i w_i = 1
for ci, (w_raw, p, b) in enumerate(tie_cases):
    w = w_raw - np.sum(p * w_raw) + 1.0
    if np.min(w) >= 0:
        continue
    val_f, s_f = cor1_p2_formula(w, p, b)
    val_q, d_opt = solve_qp_p2(w, p, b)
    print(f"Tie case {ci}: formula={val_f:.10f} (s={s_f}), QP={val_q:.10f}, diff={abs(val_f-val_q):.2e}")

# Also test 500 random cases including heavy ties (discrete w in {-3,-2,-1,0,1,2,3})
max_tie_err = 0.0
for trial in range(500):
    n = rng.integers(3, 12)
    p = rng.dirichlet(np.ones(n) * 0.5)
    w_raw = rng.integers(-3, 5, size=n).astype(float)
    w = w_raw - np.sum(p * w_raw) + 1.0
    if np.min(w) >= -1e-4 or np.max(w) <= 1e-4:
        continue
    val_f, s_f = cor1_p2_formula(w, p, 1.0)
    val_q, _ = solve_qp_p2(w, p, 1.0)
    err = abs(val_f - val_q)
    max_tie_err = max(max_tie_err, err)
    if err > 1e-5:
        print(f"  DISCREPANCY trial {trial}: w={np.round(w,4)}, p={np.round(p,4)}, formula={val_f:.8f}, QP={val_q:.8f}")
print(f"Corollary 1 Part 2 max error across 500 discrete/tie cases: {max_tie_err:.2e}")

print("\n=================================================================")
print("2. THEOREM S4 (COVARIATES) NUMERICAL CHECK")
print("=================================================================")
G, T = 6, 5
N = rng.integers(1, 15, size=(G, T)).astype(float)
D = rng.integers(0, 2, size=(G, T)).astype(float)
X_cov = rng.normal(size=(G, T, 2))
gamma = np.array([1.5, -0.7])
alpha = rng.normal(size=G)
lam = rng.normal(size=T)
Delta = rng.normal(loc=1.0, scale=1.2, size=(G, T))
# Y(0)_{g,t} = alpha_g + lam_t + X_{g,t}' gamma (satisfies Assumption S4)
EY = alpha[:, None] + lam[None, :] + np.einsum("gtk,k->gt", X_cov, gamma) + D * Delta

# Build FE + X design matrix
rows = []
for g in range(G):
    for t in range(T):
        row = [1.0] + [1.0 if g == gg else 0.0 for gg in range(1, G)] + [1.0 if t == tt else 0.0 for tt in range(1, T)] + list(X_cov[g, t])
        rows.append(row)
Z = np.array(rows)
W = np.diag(N.ravel())
Z_full = np.column_stack([Z, D.ravel()])
beta_X_fe = np.linalg.lstsq(Z_full.T @ W @ Z_full, Z_full.T @ W @ EY.ravel(), rcond=None)[0][-1]
coef_d = np.linalg.lstsq(Z.T @ W @ Z, Z.T @ W @ D.ravel(), rcond=None)[0]
eps_X = (D.ravel() - Z @ coef_d).reshape(G, T)
N1 = np.sum(N[D == 1])
w_X = eps_X / np.sum((N[D == 1] / N1) * eps_X[D == 1])
beta_X_thmS4 = np.sum((N[D == 1] / N1) * w_X[D == 1] * Delta[D == 1])
print(f"Theorem S4 check: beta_X_fe={beta_X_fe:.8f}, ThmS4={beta_X_thmS4:.8f}, diff={abs(beta_X_fe - beta_X_thmS4):.2e}")
assert np.allclose(beta_X_fe, beta_X_thmS4)

print("\n=================================================================")
print("3. THEOREM S6 MONTE CARLO: PAPER'S b_sigma vs TRUE ASYMPTOTIC VAR")
print("=================================================================")
def run_theorem_s6_mc(p_paths, T, G=1000, n_reps=4000, delta_true=0.0, trend0=0.0, trend1=0.0):
    """
    Simulate i.i.d. groups with N_{g,t} = 1, Y_{g,t}(0) = trend0*t + eta_{g,t},
    Y_{g,t}(1) = trend1*t + delta_true + eta_{g,t}, eta_{g,t} ~ i.i.d. N(0, 1).
    All Assumptions 1-5, 9-10, and S9-S10 hold strictly!
    Compare:
      - Empirical variance of sqrt(G) * (DID_M - delta_true)
      - Paper's variance estimator b_sigma^2 (Web Appendix Section 5, p. 12)
      - Corrected Jacobian variance estimator b_sigma_corr^2 = (1/G) sum (J_f(U)*lambda_g)^2
      - Empirical 95% CI coverage for both!
    """
    paths = list(p_paths.keys())
    probs = np.array(list(p_paths.values()), dtype=float)
    assert np.isclose(np.sum(probs), 1.0)
    z95 = norm.ppf(0.975)

    did_m_vals = np.zeros(n_reps)
    sig2_paper = np.zeros(n_reps)
    sig2_corr = np.zeros(n_reps)
    cov_paper = 0
    cov_corr = 0

    for rep in range(n_reps):
        idx = rng.choice(len(paths), size=G, p=probs)
        D = np.array([paths[i] for i in idx], dtype=int)  # (G, T)
        eta = rng.normal(0.0, 1.0, size=(G, T))
        t_grid = np.arange(1, T + 1)[None, :]
        Y0 = trend0 * t_grid + eta
        Y1 = trend1 * t_grid + delta_true + eta
        Y = np.where(D == 1, Y1, Y0)
        dY = Y[:, 1:] - Y[:, :-1]  # (G, T-1), col j corresponds to t = j+2

        # Compute P_{d,d',t}, Q_{d,d',t} for t=2..T
        P00 = np.mean((D[:, 1:] == 0) & (D[:, :-1] == 0), axis=0)
        P10 = np.mean((D[:, 1:] == 1) & (D[:, :-1] == 0), axis=0)
        P11 = np.mean((D[:, 1:] == 1) & (D[:, :-1] == 1), axis=0)
        P01 = np.mean((D[:, 1:] == 0) & (D[:, :-1] == 1), axis=0)

        Q00 = np.mean(((D[:, 1:] == 0) & (D[:, :-1] == 0)) * dY, axis=0)
        Q10 = np.mean(((D[:, 1:] == 1) & (D[:, :-1] == 0)) * dY, axis=0)
        Q11 = np.mean(((D[:, 1:] == 1) & (D[:, :-1] == 1)) * dY, axis=0)
        Q01 = np.mean(((D[:, 1:] == 0) & (D[:, :-1] == 1)) * dY, axis=0)

        PS = np.sum(P10 + P01)
        # DID_M
        num = 0.0
        for j in range(T - 1):
            if P10[j] > 0 and P00[j] > 0:
                num += Q10[j] - (P10[j] / P00[j]) * Q00[j]
            if P01[j] > 0 and P11[j] > 0:
                num -= Q01[j] - (P01[j] / P11[j]) * Q11[j]
        did_m = num / PS
        did_m_vals[rep] = did_m

        # Compute psi_g (paper) and psi_g (corrected Jacobian)
        psi_paper = np.zeros(G)
        psi_corr = np.zeros(G)
        for j in range(T - 1):
            I00 = ((D[:, j + 1] == 0) & (D[:, j] == 0)).astype(float)
            I10 = ((D[:, j + 1] == 1) & (D[:, j] == 0)).astype(float)
            I11 = ((D[:, j + 1] == 1) & (D[:, j] == 1)).astype(float)
            I01 = ((D[:, j + 1] == 0) & (D[:, j] == 1)).astype(float)
            Isw = I10 + I01
            sgn_sw = I10 - I01  # D_{g,t} - D_{g,t-1}

            B0 = np.zeros(G)
            if P00[j] > 0 and P10[j] > 0:
                B0 = (1.0 / P00[j]) * (I10 * Q00[j] + P10[j] * I00 * (dY[:, j] - Q00[j] / P00[j]))
            B1 = np.zeros(G)
            if P11[j] > 0 and P01[j] > 0:
                B1 = (1.0 / P11[j]) * (I01 * Q11[j] + P01[j] * I11 * (dY[:, j] - Q11[j] / P11[j]))

            # Paper formula (Web Appendix p. 12):
            # Isw * (dY - DID_M) - (B0 + B1)
            psi_paper += Isw * (dY[:, j] - did_m) - (B0 + B1)

            # Exact Jacobian J_f(U) * lambda_g:
            # sgn_sw * dY - Isw * DID_M - (B0 - B1)
            psi_corr += sgn_sw * dY[:, j] - Isw * did_m - (B0 - B1)

        psi_paper /= PS
        psi_corr /= PS

        s2_p = np.mean(psi_paper**2)
        s2_c = np.mean(psi_corr**2)
        sig2_paper[rep] = s2_p
        sig2_corr[rep] = s2_c

        if abs(did_m - delta_true) <= z95 * np.sqrt(s2_p / G):
            cov_paper += 1
        if abs(did_m - delta_true) <= z95 * np.sqrt(s2_c / G):
            cov_corr += 1

    emp_var = G * np.var(did_m_vals, ddof=1)
    mean_s2_p = np.mean(sig2_paper)
    mean_s2_c = np.mean(sig2_corr)
    print(f"  Empirical G*Var(DID_M)  = {emp_var:.4f}")
    print(f"  Mean paper b_sigma^2    = {mean_s2_p:.4f} (ratio to true = {mean_s2_p/emp_var:.4f})")
    print(f"  Mean corrected b_sig^2  = {mean_s2_c:.4f} (ratio to true = {mean_s2_c/emp_var:.4f})")
    print(f"  Paper 95% CI coverage   = {100*cov_paper/n_reps:.2f}% (nominal 95.00%)")
    print(f"  Correct 95% CI coverage = {100*cov_corr/n_reps:.2f}% (nominal 95.00%)")

print("\nDGP A: T=3, equal weights (0,0,0), (1,1,1), (1,0,1), delta=0, white noise Y")
# Analytical: P_S = 2/3, true sigma^2 = (1/3)*(2+2+6)/(2/3)^2 = 10/3 / (4/9) = 7.5
# Paper limit: (1/3)*(2+2+2)/(2/3)^2 = 2 / (4/9) = 4.5
# Theoretical coverage: 2*Phi(1.96*sqrt(4.5/7.5)) - 1 = 87.11%
print(f"  Theoretical: true_sig2=7.5000, paper_sig2=4.5000, paper_95%_cov={100*(2*norm.cdf(norm.ppf(0.975)*np.sqrt(4.5/7.5))-1):.2f}%")
run_theorem_s6_mc({(0,0,0): 1/3, (1,1,1): 1/3, (1,0,1): 1/3}, T=3, G=1000, n_reps=4000)

print("\nDGP B: T=3, probs (0,0,0):0.4, (1,1,1):0.4, (1,0,1):0.2, delta=0, white noise Y")
# Analytical: P_S = 0.4.
# For (0,0,0): P10/P00 = 0.2/0.4 = 0.5, var = 0.25 * 2 = 0.5
# For (1,1,1): P01/P11 = 0.2/0.4 = 0.5, var = 0.25 * 2 = 0.5
# For (1,0,1): true var = 6, paper var = 2
# True sigma^2 = (0.4*0.5 + 0.4*0.5 + 0.2*6) / 0.16 = 1.6 / 0.16 = 10.0
# Paper sigma^2 = (0.4*0.5 + 0.4*0.5 + 0.2*2) / 0.16 = 0.8 / 0.16 = 5.0
# Ratio = 0.5! Theoretical coverage = 2*Phi(1.96*sqrt(0.5)) - 1 = 83.42%!
print(f"  Theoretical: true_sig2=10.0000, paper_sig2=5.0000, paper_95%_cov={100*(2*norm.cdf(norm.ppf(0.975)*np.sqrt(0.5))-1):.2f}%")
run_theorem_s6_mc({(0,0,0): 0.4, (1,1,1): 0.4, (1,0,1): 0.2}, T=3, G=1000, n_reps=4000)

print("\nDGP C: T=2 (single transition!), (1,1):0.5, (1,0):0.5, delta=2.0, trend1=3.0 (pure leavers!)")
# Analytical: P_S = 0.5, P01=0.5, P11=0.5, Q11/P11 = 3.0, E[dY|1->0] = 3.0 - 2.0 = 1.0, DID_M = 2.0
# True psi for (1,1): +(dY - 3)/0.5, var = 2/0.25 = 8
# True psi for (1,0): (-(dY - 3) - 2)/0.5 = (-dY + 1)/0.5, mean=0, var = 2/0.25 = 8 -> true sigma^2 = 8
# Paper psi for (1,1): -(dY - 3)/0.5, mean=0, E[psi^2] = 8
# Paper psi for (1,0): (dY - 2 - 3)/0.5 = (dY - 5)/0.5, mean = (1 - 5)/0.5 = -8, E[psi^2] = 8 + 64 = 72!
# Paper limit = 0.5*8 + 0.5*72 = 40.0 (5x too large!)
print("  Theoretical: true_sig2=8.0000, paper_sig2=40.0000 (5x inflated!)")
run_theorem_s6_mc({(1,1): 0.5, (1,0): 0.5}, T=2, G=1000, n_reps=4000, delta_true=2.0, trend1=3.0)

print("\n=================================================================")
print("4. THEOREM S5 COARSENING EXAMPLE (D_tilde = min(D, 2)) CHECK")
print("=================================================================")
# Paper's exact example (Web Appendix p. 11):
# D in {0, 1, 2, 3}, T = 2.
# Group 1 switches 2 -> 3.
# Group 2 stays 3 -> 3.
# Group 3 switches 2 -> 1.
# Potential outcomes satisfy Y_{g,t}(d) = d * tau + lam_t (constant linear effect tau = 5, common trend lam_t = 1 for all d, so E[Y_{g,t}(d) - Y_{g,t-1}(d)] = 1 depends only on t and h(d)!)
tau = 5.0
D_ex = np.array([[2, 3], [3, 3], [2, 1]])
Y_ex = np.array([
    [2 * tau + 0.0, 3 * tau + 1.0],  # g=1: 2->3, dY = tau + 1 = 6
    [3 * tau + 0.0, 3 * tau + 1.0],  # g=2: 3->3, dY = 1
    [2 * tau + 0.0, 1 * tau + 1.0],  # g=3: 2->1, dY = -tau + 1 = -4
])
# True delta^{SCR}:
# Switchers: g=1 (|3-2|=1, effect Y(3)-Y(2)=5), g=3 (|1-2|=1, effect Y(2)-Y(1)=5) -> delta^{SCR} = (5+5)/2 = 5.0
delta_SCR_true = ((3*tau - 2*tau) + (2*tau - 1*tau)) / (1 + 1)

# Replacing D by D_tilde = min(D, 2) in DID_{d,d',t}:
D_tilde = np.minimum(D_ex, 2)
# D_tilde = [[2, 2], [2, 2], [2, 1]]
# Only switcher in D_tilde is g=3 (2 -> 1)!
# Stable groups with D_tilde = 2 at both periods are g=1 AND g=2!
dY_ex = Y_ex[:, 1] - Y_ex[:, 0]  # [6, 1, -4]
# DID_{2,1,2} = (-1) * [ dY[2] - mean(dY[0], dY[1]) ] = -( -4 - (6+1)/2 ) = -(-7.5) = 7.5 != 5.0!
did_m_coarsened = -1.0 * (dY_ex[2] - np.mean(dY_ex[[0, 1]]))
print(f"Coarsening example (3 groups: 2->3, 3->3, 2->1; tau={tau}):")
print(f"  True delta^SCR = {delta_SCR_true:.4f}")
print(f"  DID_M with D_tilde=min(D,2) = {did_m_coarsened:.4f} (BIAS = {did_m_coarsened - delta_SCR_true:+.4f}, 50% upward bias!)")

# Even with just the 2 groups mentioned in the paper (g=1: 2->3, g=2: 3->3):
# D_tilde = [[2, 2], [2, 2]] -> ZERO switchers in D_tilde, N_{D_tilde,S} = 0 (undefined / 0/0)!
print(f"  With only the 2 groups in the example (2->3 and 3->3): D_tilde = [[2,2],[2,2]], so NO switchers remain!")
