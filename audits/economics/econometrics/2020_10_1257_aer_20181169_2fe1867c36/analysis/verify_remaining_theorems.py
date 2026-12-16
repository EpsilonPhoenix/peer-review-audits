import numpy as np
from scipy.stats import norm

rng = np.random.default_rng(777)

def wls(y, X, w):
    W = np.diag(w)
    return np.linalg.lstsq(X.T @ W @ X, X.T @ W @ y, rcond=None)[0]

def fe_design(G, T):
    rows = []
    for g in range(G):
        for t in range(T):
            row = [1.0] + [1.0 if g == gg else 0.0 for gg in range(1, G)] + [1.0 if t == tt else 0.0 for tt in range(1, T)]
            rows.append(row)
    return np.array(rows)

print("=== 1. Theorem S3 (Ordered treatments) ===")
G, T = 6, 5
N = rng.integers(1, 15, size=(G, T)).astype(float)
D = rng.integers(0, 4, size=(G, T)).astype(float)
alpha = rng.normal(size=G)
lam = rng.normal(size=T)
# Potential outcomes Y(d): arbitrary nonlinear effects
eff = rng.normal(loc=1.5, scale=1.0, size=(G, T, 4))
eff[:, :, 0] = 0.0
EY = np.array([[alpha[g] + lam[t] + eff[g, t, int(D[g, t])] for t in range(T)] for g in range(G)])
Delta_ACR = np.zeros((G, T))
for g in range(G):
    for t in range(T):
        if D[g, t] != 0:
            Delta_ACR[g, t] = eff[g, t, int(D[g, t])] / D[g, t]

X_fe = fe_design(G, T)
beta_fe = wls(EY.ravel(), np.column_stack([X_fe, D.ravel()]), N.ravel())[-1]
eps = (D.ravel() - X_fe @ wls(D.ravel(), X_fe, N.ravel())).reshape(G, T)
N1 = np.sum(N * D)
w_O = eps / np.sum((N * D / N1) * eps)
beta_S3 = np.sum((N * D / N1) * w_O * Delta_ACR)
print(f"Theorem S3 check: beta_fe={beta_fe:.8f}, ThmS3={beta_S3:.8f}, diff={abs(beta_fe-beta_S3):.2e}")
assert np.allclose(beta_fe, beta_S3)

print("\n=== 2. Theorem S2 positivity of w^S_{g,t} in 100 staggered designs ===")
min_wS = np.inf
for _ in range(100):
    G, T = 7, 5
    a_g = rng.uniform(1, 10, size=G)
    b_t = rng.uniform(1, 10, size=T)
    N_p = np.outer(a_g, b_t)
    ag = rng.integers(0, T + 1, size=G)
    D_s = np.array([[1.0 if t >= ag[g] else 0.0 for t in range(T)] for g in range(G)])
    X_fe_s = fe_design(G, T)
    eps_s = (D_s.ravel() - X_fe_s @ wls(D_s.ravel(), X_fe_s, N_p.ravel())).reshape(G, T)
    if np.allclose(eps_s, 0):
        continue
    NS = np.sum(N_p[:, 1:] * (D_s[:, 1:] != D_s[:, :-1]))
    if NS == 0:
        continue
    raw = np.zeros((G, T))
    for g in range(G):
        for t in range(1, T):
            raw[g, t] = (D_s[g, t] - D_s[g, t - 1]) * np.sum((N_p[g, t:] / N_p[g, t]) * eps_s[g, t:])
    denom = np.sum((N_p[:, 1:] / NS) * raw[:, 1:])
    wS = raw[:, 1:] / denom
    min_wS = min(min_wS, np.min(wS))
print(f"Min w^S_{{g,t}} across 100 staggered designs: {min_wS:.2e}")
assert min_wS >= -1e-12

print("\n=== 3. Theorem 3 & Theorem 4 (DID_M and DID_M^pl) ===")
G, T = 12, 5
N = rng.integers(1, 10, size=(G, T)).astype(float)
# Ensure stable groups for both Theorem 3 and Theorem 4
D = rng.integers(0, 2, size=(G, T)).astype(float)
D[0, :] = 0.0
D[1, :] = 1.0
alpha0 = rng.normal(size=G)
lam0 = rng.normal(size=T)
alpha1 = rng.normal(size=G)
lam1 = rng.normal(size=T)
EY0 = alpha0[:, None] + lam0[None, :]
EY1 = alpha1[:, None] + lam1[None, :]
Delta = EY1 - EY0
EY = np.where(D == 1, EY1, EY0)

# Theorem 3: DID_M vs delta_S
NS = np.sum(N[:, 1:] * (D[:, 1:] != D[:, :-1]))
delta_S = np.sum(N[:, 1:] * (D[:, 1:] != D[:, :-1]) * Delta[:, 1:]) / NS
did_m = 0.0
for t in range(1, T):
    m10 = (D[:, t] == 1) & (D[:, t - 1] == 0)
    m00 = (D[:, t] == 0) & (D[:, t - 1] == 0)
    m11 = (D[:, t] == 1) & (D[:, t - 1] == 1)
    m01 = (D[:, t] == 0) & (D[:, t - 1] == 1)
    N10, N00, N11, N01 = np.sum(N[m10, t]), np.sum(N[m00, t]), np.sum(N[m11, t]), np.sum(N[m01, t])
    dY = EY[:, t] - EY[:, t - 1]
    if N10 > 0 and N00 > 0:
        did_p = np.sum(N[m10, t] * dY[m10]) / N10 - np.sum(N[m00, t] * dY[m00]) / N00
        did_m += (N10 / NS) * did_p
    if N01 > 0 and N11 > 0:
        did_n = np.sum(N[m11, t] * dY[m11]) / N11 - np.sum(N[m01, t] * dY[m01]) / N01
        did_m += (N01 / NS) * did_n
print(f"Theorem 3 check: delta_S={delta_S:.8f}, E[DID_M]={did_m:.8f}, diff={abs(delta_S-did_m):.2e}")
assert np.allclose(delta_S, did_m)

# Theorem 4: DID_M^pl == 0
N_pl_S = np.sum(N[:, 2:] * ((D[:, 2:] != D[:, 1:-1]) & (D[:, 1:-1] == D[:, :-2])))
did_pl = 0.0
for t in range(2, T):
    m100 = (D[:, t] == 1) & (D[:, t - 1] == 0) & (D[:, t - 2] == 0)
    m000 = (D[:, t] == 0) & (D[:, t - 1] == 0) & (D[:, t - 2] == 0)
    m111 = (D[:, t] == 1) & (D[:, t - 1] == 1) & (D[:, t - 2] == 1)
    m011 = (D[:, t] == 0) & (D[:, t - 1] == 1) & (D[:, t - 2] == 1)
    N100, N000, N111, N011 = np.sum(N[m100, t]), np.sum(N[m000, t]), np.sum(N[m111, t]), np.sum(N[m011, t])
    dY_prev = EY[:, t - 1] - EY[:, t - 2]
    if N100 > 0 and N000 > 0:
        did_p = np.sum(N[m100, t] * dY_prev[m100]) / N100 - np.sum(N[m000, t] * dY_prev[m000]) / N000
        did_pl += (N100 / N_pl_S) * did_p
    if N011 > 0 and N111 > 0:
        did_n = np.sum(N[m111, t] * dY_prev[m111]) / N111 - np.sum(N[m011, t] * dY_prev[m011]) / N011
        did_pl += (N011 / N_pl_S) * did_n
print(f"Theorem 4 check: E[DID_M^pl]={did_pl:.2e}")
assert np.allclose(did_pl, 0.0)

print("\n=== 4. Fixed DGP C for Theorem S6 (T=2, pure leavers, delta=2.0, common trend=3.0) ===")
G, n_reps = 1000, 3000
z95 = norm.ppf(0.975)
did_vals, s2p_vals, s2c_vals = np.zeros(n_reps), np.zeros(n_reps), np.zeros(n_reps)
cov_p, cov_c = 0, 0
for rep in range(n_reps):
    is_leaver = rng.random(G) < 0.5
    eta = rng.normal(0.0, 1.0, size=(G, 2))
    # Common trend = 3.0 for BOTH Y(0) and Y(1), constant treatment effect delta = 2.0
    Y0 = np.column_stack([eta[:, 0], 3.0 + eta[:, 1]])
    Y1 = np.column_stack([2.0 + eta[:, 0], 5.0 + eta[:, 1]])
    D1 = np.ones(G)
    D2 = np.where(is_leaver, 0.0, 1.0)
    Y1_obs = Y1[:, 0]
    Y2_obs = np.where(is_leaver, Y0[:, 1], Y1[:, 1])
    dY = Y2_obs - Y1_obs
    I11 = (~is_leaver).astype(float)
    I01 = is_leaver.astype(float)
    P11, P01 = np.mean(I11), np.mean(I01)
    Q11, Q01 = np.mean(I11 * dY), np.mean(I01 * dY)
    PS = P01
    did_m = (-Q01 + (P01 / P11) * Q11) / PS
    did_vals[rep] = did_m
    B1 = (1.0 / P11) * (I01 * Q11 + P01 * I11 * (dY - Q11 / P11))
    psi_paper = (I01 * (dY - did_m) - B1) / PS
    psi_corr = (-I01 * dY - I01 * did_m + B1) / PS
    s2p = np.mean(psi_paper**2)
    s2c = np.mean(psi_corr**2)
    s2p_vals[rep] = s2p
    s2c_vals[rep] = s2c
    if abs(did_m - 2.0) <= z95 * np.sqrt(s2p / G):
        cov_p += 1
    if abs(did_m - 2.0) <= z95 * np.sqrt(s2c / G):
        cov_c += 1
print(f"  Empirical G*Var(DID_M)  = {G*np.var(did_vals, ddof=1):.4f} (theoretical: 8.0000)")
print(f"  Mean paper b_sigma^2    = {np.mean(s2p_vals):.4f} (theoretical: 40.0000 = 5x true var!)")
print(f"  Mean corrected b_sig^2  = {np.mean(s2c_vals):.4f} (theoretical: 8.0000)")
print(f"  Paper 95% CI coverage   = {100*cov_p/n_reps:.2f}% (overly conservative in T=2, but anti-conservative in T>=3!)")
print(f"  Correct 95% CI coverage = {100*cov_c/n_reps:.2f}%")
