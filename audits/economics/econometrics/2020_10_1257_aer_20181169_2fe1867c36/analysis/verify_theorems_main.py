import numpy as np
from scipy.optimize import minimize
import sympy as sp

print("==========================================================")
print("MAIN TEXT THEOREMS & PROPOSITIONS VERIFICATION")
print("==========================================================")

rng = np.random.default_rng(42)

# Helper: weighted OLS regression of y on X with weights w
def wls(y, X, w):
    W = np.diag(w)
    return np.linalg.lstsq(X.T @ W @ X, X.T @ W @ y, rcond=None)[0]

# Helper: build FE design matrix (group FE + period FE, dropping one redundant column)
def fe_design(G, T):
    # cells indexed (g, t) for g in 0..G-1, t in 0..T-1
    rows = []
    for g in range(G):
        for t in range(T):
            row = [1.0]
            # group dummies g=1..G-1
            for gg in range(1, G):
                row.append(1.0 if g == gg else 0.0)
            # period dummies t=1..T-1
            for tt in range(1, T):
                row.append(1.0 if t == tt else 0.0)
            rows.append(row)
    return np.array(rows)

print("\n--- 1. Theorem 1 & 2-group, 3-period Example & Proposition 1 ---")
# Check 2-group, 3-period example (Section 3.1):
# D = [[0, 0, 1], [0, 1, 1]], balanced N_{g,t} = 1
G, T = 2, 3
D_ex = np.array([[0, 0, 1], [0, 1, 1]], dtype=float)
N_ex = np.ones((G, T), dtype=float)
X_fe = fe_design(G, T)
d_vec = D_ex.ravel()
n_vec = N_ex.ravel()
coef_d = wls(d_vec, X_fe, n_vec)
eps_ex = (d_vec - X_fe @ coef_d).reshape(G, T)
N1_ex = np.sum(N_ex * D_ex)
denom_ex = np.sum((N_ex * D_ex / N1_ex) * eps_ex)
w_ex = eps_ex / denom_ex
W_ex = (N_ex / N1_ex) * w_ex * D_ex
print("2x3 Example eps:\n", np.round(eps_ex, 6))
print("2x3 Example W_{g,t} = (N_{g,t}/N_1)*w_{g,t} for treated:\n", np.round(W_ex, 6))
assert np.allclose(eps_ex[0, 2], 1/6)
assert np.allclose(eps_ex[1, 1], 1/3)
assert np.allclose(eps_ex[1, 2], -1/6)
assert np.allclose([W_ex[0, 2], W_ex[1, 1], W_ex[1, 2]], [0.5, 1.0, -0.5])
print("2x3 example PASS: eps=(1/6, 1/3, -1/6), W=(1/2, 1, -1/2), sum=1.")

# Verify Theorem 1 numerically with unbalanced N_{g,t}, arbitrary D_{g,t} in {0,1}, arbitrary Delta_{g,t}, common trends
G, T = 6, 5
N = rng.integers(1, 20, size=(G, T)).astype(float)
D = rng.integers(0, 2, size=(G, T)).astype(float)
# Y(0)_{g,t} = alpha_g + lambda_t (satisfies common trends in expectation)
alpha = rng.normal(size=G)
lam = rng.normal(size=T)
Delta = rng.normal(loc=2.0, scale=1.5, size=(G, T))
EY = alpha[:, None] + lam[None, :] + D * Delta

X_full = np.column_stack([fe_design(G, T), D.ravel()])
beta_fe = wls(EY.ravel(), X_full, N.ravel())[-1]

# Theorem 1 formula
coef_d = wls(D.ravel(), fe_design(G, T), N.ravel())
eps = (D.ravel() - fe_design(G, T) @ coef_d).reshape(G, T)
N1 = np.sum(N[D == 1])
w_gt = eps / np.sum((N[D == 1] / N1) * eps[D == 1])
beta_fe_thm1 = np.sum((N[D == 1] / N1) * w_gt[D == 1] * Delta[D == 1])
assert np.allclose(beta_fe, beta_fe_thm1)
print(f"Theorem 1 numerical check PASS: beta_fe={beta_fe:.8f}, Thm1={beta_fe_thm1:.8f}")

# Check Proposition 1: when N_{g,t}/N_{g,t-1} does not vary across g (i.e. N_{g,t} = a_g * b_t),
# does eps_{g,t} == D_{g,t} - D_{g,.} - D_{.,t} + D_{.,.} ALWAYS?
a_g = rng.uniform(1, 10, size=G)
b_t = rng.uniform(1, 10, size=T)
N_prod = np.outer(a_g, b_t)
coef_d_p = wls(D.ravel(), fe_design(G, T), N_prod.ravel())
eps_p = (D.ravel() - fe_design(G, T) @ coef_d_p).reshape(G, T)
D_gdot = np.sum(N_prod * D, axis=1, keepdims=True) / np.sum(N_prod, axis=1, keepdims=True)
D_dott = np.sum(N_prod * D, axis=0, keepdims=True) / np.sum(N_prod, axis=0, keepdims=True)
D_dotdot = np.sum(N_prod * D) / np.sum(N_prod)
eps_formula = D - D_gdot - D_dott + D_dotdot
assert np.allclose(eps_p, eps_formula)
# Check that denominator sum_{D=1} (N_{g,t}/N_1) eps_{g,t} > 0 so sign of proportionality is positive!
denom_p = np.sum(N_prod[D == 1] * eps_p[D == 1]) / np.sum(N_prod[D == 1])
assert denom_p > 0
print(f"Proposition 1 PASS: eps == D - D_g. - D_.t + D_.., denom={denom_p:.6f} > 0")

print("\n--- 2. Corollary 1 (Parts 1 and 2: sigma_underline and sigma_double_underline) ---")
def compute_cor1_part2_paper(w_vals, p_vals, beta_fe_val):
    """Implements Corollary 1, part 2 as stated in the paper."""
    # Sort descending by w
    idx = np.argsort(-w_vals)
    w_s = w_vals[idx]
    p_s = p_vals[idx]
    n = len(w_s)
    # P_k = sum_{i>=k} p_i, S_k = sum_{i>=k} p_i w_i, T_k = sum_{i>=k} p_i w_i^2 (1-indexed k=1..n)
    P = np.array([np.sum(p_s[k:]) for k in range(n)])
    S = np.array([np.sum(p_s[k:] * w_s[k:]) for k in range(n)])
    T = np.array([np.sum(p_s[k:] * (w_s[k:]**2)) for k in range(n)])
    # s = min{i in {1..n} : w_(i) < -S_i / (1 - P_i)} (Note: for i=1, P_1 = 1, 1-P_1 = 0!)
    # Wait! What happens at i=1 (index 0)?! 1 - P_1 = 0!
    candidates = []
    for k in range(n):
        if 1.0 - P[k] > 1e-15:
            if w_s[k] < -S[k] / (1.0 - P[k]):
                candidates.append(k)
    s = candidates[0]
    sigma_val = abs(beta_fe_val) / np.sqrt(T[s] + (S[s]**2) / (1.0 - P[s]))
    return sigma_val, s, w_s, p_s, P, S, T

# Test against numerical QP across 200 random instances with at least one negative weight!
max_err_p1 = 0.0
max_err_p2 = 0.0
mismatches_p2 = 0
for trial in range(200):
    n = rng.integers(3, 15)
    p = rng.dirichlet(np.ones(n))
    # Generate weights with mean 1 and at least one negative weight
    raw_w = rng.normal(loc=1.0, scale=2.0, size=n)
    w = raw_w - np.sum(p * raw_w) + 1.0
    if np.min(w) >= -0.05:
        continue
    beta_val = rng.uniform(0.2, 3.0) * rng.choice([-1.0, 1.0])

    # Part 1: min std(Delta) s.t. sum p_i w_i Delta_i = beta_val, sum p_i Delta_i = 0
    sigma_w = np.sqrt(np.sum(p * (w - 1.0)**2))
    cor1_p1 = abs(beta_val) / sigma_w
    res1 = minimize(
        lambda d: np.sum(p * (d - np.sum(p * d))**2),
        np.zeros(n),
        constraints=[
            {"type": "eq", "fun": lambda d: np.sum(p * w * d) - beta_val},
            {"type": "eq", "fun": lambda d: np.sum(p * d)},
        ],
        method="SLSQP",
        options={"ftol": 1e-14, "maxiter": 1000},
    )
    err1 = abs(np.sqrt(max(res1.fun, 0.0)) - cor1_p1)
    max_err_p1 = max(max_err_p1, err1)

    # Part 2: min std(Delta) s.t. sum p_i w_i Delta_i = beta_val, Delta_i <= 0 (if beta_val > 0) else >= 0
    cor1_p2, s_idx, w_s, p_s, P, S, T = compute_cor1_part2_paper(w, p, beta_val)
    # Solve QP on sorted arrays with beta > 0 (by symmetry)
    b_pos = abs(beta_val)
    # feasible start: (0,...,0, b_pos/(p_s[-1]*w_s[-1]))
    d0 = np.zeros(n)
    d0[-1] = b_pos / (p_s[-1] * w_s[-1])
    res2 = minimize(
        lambda d: np.sum(p_s * (d - np.sum(p_s * d))**2),
        d0,
        bounds=[(None, 0.0)] * n,
        constraints=[{"type": "eq", "fun": lambda d: np.sum(p_s * w_s * d) - b_pos}],
        method="SLSQP",
        options={"ftol": 1e-14, "maxiter": 2000},
    )
    opt_std = np.sqrt(max(res2.fun, 0.0))
    err2 = abs(opt_std - cor1_p2)
    max_err_p2 = max(max_err_p2, err2)
    if err2 > 1e-5:
        mismatches_p2 += 1
        print(f"  MISMATCH trial {trial}: QP={opt_std:.8f}, Cor1={cor1_p2:.8f}, s={s_idx}, w_s={np.round(w_s,3)}")

print(f"Corollary 1 Part 1 max_err={max_err_p1:.2e}")
print(f"Corollary 1 Part 2 max_err={max_err_p2:.2e}, mismatches={mismatches_p2}")

print("\n--- 3. Theorem 2 & Proposition 2 (First-Difference Regression) ---")
# Check Theorem 2 numerically with unbalanced N_{g,t}
G, T = 6, 5
N = rng.integers(1, 20, size=(G, T)).astype(float)
D = rng.integers(0, 2, size=(G, T)).astype(float)
alpha = rng.normal(size=G)
lam = rng.normal(size=T)
Delta = rng.normal(loc=2.0, scale=1.5, size=(G, T))
EY = alpha[:, None] + lam[None, :] + D * Delta

# Regression 2: for t >= 2 (index 1..T-1), regress Y_{g,t} - Y_{g,t-1} on period FE and D_{g,t} - D_{g,t-1} weighted by N_{g,t}
dY = (EY[:, 1:] - EY[:, :-1]).ravel()
dD = (D[:, 1:] - D[:, :-1]).ravel()
N_fd = N[:, 1:].ravel()
# period dummies for t=1..T-1
X_t = np.zeros((G * (T - 1), T - 1))
for g in range(G):
    for ti in range(T - 1):
        X_t[g * (T - 1) + ti, ti] = 1.0
X_fd_full = np.column_stack([X_t, dD])
beta_fd = wls(dY, X_fd_full, N_fd)[-1]

# Compute eps_{fd,g,t}
coef_fd = wls(dD, X_t, N_fd)
eps_fd = np.zeros((G, T + 2)) # 1-indexed t=1..T, with t=0 (unused), t=1 -> 0, t=T+1 -> 0
eps_fd_inner = (dD - X_t @ coef_fd).reshape(G, T - 1)
# Put into (G, T) array for t=0..T-1 (where col 0 is t=1 so 0, col 1..T-1 are t=2..T)
eps_fd_mat = np.zeros((G, T + 1)) # cols 0..T-1 correspond to t=1..T, col T is t=T+1
eps_fd_mat[:, 1:T] = eps_fd_inner
# Weight formula in Theorem 2:
# raw_fd_{g,t} = eps_fd_{g,t} - (N_{g,t+1}/N_{g,t}) eps_fd_{g,t+1}
N_pad = np.hstack([N, np.zeros((G, 1))])
raw_fd = eps_fd_mat[:, :T] - (N_pad[:, 1:T+1] / N) * eps_fd_mat[:, 1:T+1]
N1 = np.sum(N[D == 1])
denom_fd = np.sum((N[D == 1] / N1) * raw_fd[D == 1])
w_fd = raw_fd / denom_fd
beta_fd_thm2 = np.sum((N[D == 1] / N1) * w_fd[D == 1] * Delta[D == 1])
assert np.allclose(beta_fd, beta_fd_thm2)
print(f"Theorem 2 numerical check PASS: beta_fd={beta_fd:.8f}, Thm2={beta_fd_thm2:.8f}")

# WAIT A SECOND! Check line 576 in Section 3.3:
# "Our characterization relies on the fact that for every t in {2,...,T}, eps_{fd,g,t} = D_{g,t} - D_{g,t-1} - (D_{.,t} - D_{.,t-1})."
# Let's check if that's true when N_{g,t} varies across t vs constant across t!
D_dott = np.sum(N * D, axis=0) / np.sum(N, axis=0)
eps_fd_claimed = (D[:, 1:] - D[:, :-1]) - (D_dott[1:] - D_dott[:-1])[None, :]
max_diff_unbal = np.max(np.abs(eps_fd_inner - eps_fd_claimed))
print(f"eps_fd_inner vs D_gt - D_gt-1 - (D_.t - D_.t-1) when N_gt varies across t: max_diff={max_diff_unbal:.6f}")

# Check when N_gt does NOT depend on t (Proposition 2 hypothesis):
N_const_t = np.repeat(rng.integers(1, 20, size=(G, 1)).astype(float), T, axis=1)
coef_fd_c = wls(dD, X_t, N_const_t[:, 1:].ravel())
eps_fd_c = (dD - X_t @ coef_fd_c).reshape(G, T - 1)
D_dott_c = np.sum(N_const_t * D, axis=0) / np.sum(N_const_t, axis=0)
eps_fd_claimed_c = (D[:, 1:] - D[:, :-1]) - (D_dott_c[1:] - D_dott_c[:-1])[None, :]
print(f"eps_fd_inner vs claimed when N_gt constant in t: max_diff={np.max(np.abs(eps_fd_c - eps_fd_claimed_c)):.2e}")

# Check Proposition 2 on 100 random staggered adoption designs with N_{g,t} constant in t:
prop2_violations = 0
for trial in range(100):
    G, T = 8, 6
    N_c = np.repeat(rng.integers(1, 15, size=(G, 1)).astype(float), T, axis=1)
    # Staggered adoption: each group adopts at a_g in {0, 1, ..., T} (0 means treated at t=1)
    a_g = rng.integers(0, T + 1, size=G)
    D_s = np.array([[1.0 if t >= a_g[g] else 0.0 for t in range(T)] for g in range(G)])
    dD_s = (D_s[:, 1:] - D_s[:, :-1]).ravel()
    X_t_s = np.zeros((G * (T - 1), T - 1))
    for g in range(G):
        for ti in range(T - 1):
            X_t_s[g * (T - 1) + ti, ti] = 1.0
    if np.allclose(dD_s - X_t_s @ wls(dD_s, X_t_s, N_c[:, 1:].ravel()), 0):
        continue
    eps_s = np.zeros((G, T + 1))
    eps_s[:, 1:T] = (dD_s - X_t_s @ wls(dD_s, X_t_s, N_c[:, 1:].ravel())).reshape(G, T - 1)
    raw_s = eps_s[:, :T] - eps_s[:, 1:T+1]
    N1_s = np.sum(N_c[D_s == 1])
    denom_s = np.sum((N_c[D_s == 1] / N1_s) * raw_s[D_s == 1])
    w_s = raw_s / denom_s
    D_dt = np.sum(N_c * D_s, axis=0) / np.sum(N_c, axis=0)
    D_dt_ext = np.append(D_dt, D_dt[-1]) # D_{.,T+1} = D_{.,T}
    for g in range(G):
        for t in range(T):
            if D_s[g, t] == 1:
                actual_neg = w_s[g, t] < -1e-12
                if t == 0:
                    # Wait: at t=1 (index 0), D_{g,0} doesn't exist; proof says w_{fd,g,1} >= 0
                    pred_neg = False
                else:
                    pred_neg = (D_s[g, t - 1] == 1) and ((D_dt[t] - D_dt[t - 1]) > (D_dt_ext[t + 1] - D_dt[t]) + 1e-12)
                if actual_neg != pred_neg:
                    prop2_violations += 1
                    print(f"  Prop2 violation: trial {trial}, g={g}, t={t+1}, w={w_s[g,t]:.6f}")
print(f"Proposition 2 violations across 100 staggered designs: {prop2_violations}")
