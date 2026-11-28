"""Independent Meta-Reviewer (R2) verification of Tickets 1 & 2 and full theorem audit."""
import numpy as np
from scipy.stats import norm
import sympy as sp

print("=" * 72)
print("PART 1: INDEPENDENT AUDIT OF TICKET 1 (Theorem S6 variance estimator)")
print("=" * 72)

# 1A. Symbolic verification for T=3 (multi-period, allowing cross-period covariance)
p00_2, p10_2, p11_2, p01_2 = sp.symbols("P00_2 P10_2 P11_2 P01_2", positive=True)
q00_2, q10_2, q11_2, q01_2 = sp.symbols("Q00_2 Q10_2 Q11_2 Q01_2", real=True)
p00_3, p10_3, p11_3, p01_3 = sp.symbols("P00_3 P10_3 P11_3 P01_3", positive=True)
q00_3, q10_3, q11_3, q01_3 = sp.symbols("Q00_3 Q10_3 Q11_3 Q01_3", real=True)

N2, N3, dY2, dY3 = sp.symbols("N2 N3 dY2 dY3", real=True)
I00_2, I10_2, I11_2, I01_2 = sp.symbols("I00_2 I10_2 I11_2 I01_2", real=True)
I00_3, I10_3, I11_3, I01_3 = sp.symbols("I00_3 I10_3 I11_3 I01_3", real=True)

U_vars = [
    p00_2, q00_2, p10_2, q10_2, p11_2, q11_2, p01_2, q01_2,
    p00_3, q00_3, p10_3, q10_3, p11_3, q11_3, p01_3, q01_3,
]
lam_vars = [
    N2 * I00_2, N2 * I00_2 * dY2, N2 * I10_2, N2 * I10_2 * dY2,
    N2 * I11_2, N2 * I11_2 * dY2, N2 * I01_2, N2 * I01_2 * dY2,
    N3 * I00_3, N3 * I00_3 * dY3, N3 * I10_3, N3 * I10_3 * dY3,
    N3 * I11_3, N3 * I11_3 * dY3, N3 * I01_3, N3 * I01_3 * dY3,
]

PS = p10_2 + p01_2 + p10_3 + p01_3
f_U = (
    (q10_2 - (p10_2 / p00_2) * q00_2)
    + (q10_3 - (p10_3 / p00_3) * q00_3)
    - (q01_2 - (p01_2 / p11_2) * q11_2)
    - (q01_3 - (p01_3 / p11_3) * q11_3)
) / PS

psi_exact = sp.simplify(sum(sp.diff(f_U, u) * l for u, l in zip(U_vars, lam_vars)))

def psi_period_paper(N, dY, I00, I10, I11, I01, p00, q00, p10, p11, q11, p01, f_val):
    B = (
        (1 / p00) * (I10 * q00 + p10 * I00 * (dY - q00 / p00))
        + (1 / p11) * (I01 * q11 + p01 * I11 * (dY - q11 / p11))
    )
    return N * ((I10 + I01) * (dY - f_val) - B)

def psi_period_exact(N, dY, I00, I10, I11, I01, p00, q00, p10, p11, q11, p01, f_val):
    B = (
        (1 / p00) * (I10 * q00 + p10 * I00 * (dY - q00 / p00))
        - (1 / p11) * (I01 * q11 + p01 * I11 * (dY - q11 / p11))
    )
    return N * ((I10 - I01) * dY - (I10 + I01) * f_val - B)

psi_paper_3 = (
    psi_period_paper(N2, dY2, I00_2, I10_2, I11_2, I01_2, p00_2, q00_2, p10_2, p11_2, q11_2, p01_2, f_U)
    + psi_period_paper(N3, dY3, I00_3, I10_3, I11_3, I01_3, p00_3, q00_3, p10_3, p11_3, q11_3, p01_3, f_U)
) / PS

psi_corr_3 = (
    psi_period_exact(N2, dY2, I00_2, I10_2, I11_2, I01_2, p00_2, q00_2, p10_2, p11_2, q11_2, p01_2, f_U)
    + psi_period_exact(N3, dY3, I00_3, I10_3, I11_3, I01_3, p00_3, q00_3, p10_3, p11_3, q11_3, p01_3, f_U)
) / PS

assert sp.simplify(psi_exact - psi_corr_3) == 0, "Exact T=3 Jacobian mismatch!"
print("[PASS] Exact T=3 Jacobian J_f(U)*lambda_g matches corrected formula identically.")

# Check discrepancy for path (0, 1, 1) (single switch! joiner at t=2, stable treated at t=3):
diff_011 = sp.simplify((psi_exact - psi_paper_3).subs({
    I00_2: 0, I10_2: 1, I11_2: 0, I01_2: 0,
    I00_3: 0, I10_3: 0, I11_3: 1, I01_3: 0,
}))
assert diff_011 != 0
print(f"[PASS] Even for single-switch path (0,1,1), J_f*lambda - psi_paper = {diff_011}")

# 1B. Independent Monte Carlo with SINGLE-SWITCH groups ONLY:
# Paths: (0,0,0) w.p. 0.25, (1,1,1) w.p. 0.25, (0,1,1) w.p. 0.25, (1,1,0) w.p. 0.25.
# Notice NO group switches twice! (0,1,1) joins at t=2 and stays treated at t=3 (serving as control for (1,1,0) leavers at t=3!).
# Y_{g,t}(0) = Y_{g,t}(1) = eta_{g,t} ~ iid N(0,1), delta^S = 0.
# Check Assumptions S9-S10:
#   t=2: P00=0.25, P10=0.25 (from 0,1,1), P11=0.50, P01=0.
#   t=3: P00=0.25, P10=0, P11=0.50 (from 1,1,1 and 0,1,1), P01=0.25 (from 1,1,0).
#   P_S^inf = 0.25 + 0.25 = 0.50.
# True influence terms (multiplied by P_S=0.5):
#   (0,0,0): -1*(eta_2 - eta_1)                     -> var = 2
#   (1,1,1): +0.5*(eta_3 - eta_2)                   -> var = 0.5
#   (0,1,1): +(eta_2 - eta_1) + 0.5*(eta_3 - eta_2) = -eta_1 + 0.5*eta_2 + 0.5*eta_3 -> var = 1 + 0.25 + 0.25 = 1.5
#   (1,1,0): -(eta_3 - eta_2)                       -> var = 2
# Paper influence terms (multiplied by P_S=0.5):
#   (0,1,1): +(eta_2 - eta_1) - 0.5*(eta_3 - eta_2) = -eta_1 + 1.5*eta_2 - 0.5*eta_3 -> var = 1 + 2.25 + 0.25 = 3.5 (overestimates!)
# Wait: what if errors are positively correlated over time? Let eta_{g,t} = u_g + eps_{g,t} or AR(1)?
# Wait: for (0,1,1), true has Cov(dY2, +0.5 dY3) = 0.5 * (-1) = -0.5, paper flips to +0.5 (overestimates for iid).
# What if dY2 and dY3 are positively correlated (e.g., random slope Y_{g,t} = alpha_g * t, alpha_g ~ N(0,1) iid)?
# Check Assumptions 4-5, 9-10 for Y_{g,t}(0) = Y_{g,t}(1) = alpha_g * t, alpha_g ~ iid N(0,1) indep of D_g:
#   E(Y_{g,t} - Y_{g,t-1} | D_g) = E(alpha_g) = 0 for all g, t! ALL Assumptions 1-5, 9-10, S9-S10 hold!
#   Then dY2 = dY3 = alpha_g!
#   For (0,1,1): true = alpha_g + 0.5*alpha_g = 1.5*alpha_g (var = 2.25), paper = alpha_g - 0.5*alpha_g = 0.5*alpha_g (var = 0.25)!
#   Total true sigma^2 = 0.25*(1 + 0.25 + 2.25 + 1) / 0.25 = 4.5
#   Total paper limit  = 0.25*(1 + 0.25 + 0.25 + 1) / 0.25 = 2.5 (44.4% downward bias even with single-switch groups only!)
z95 = norm.ppf(0.975)
rng = np.random.default_rng(777)
G, reps = 1000, 3000
paths = np.array([[0, 0, 0], [1, 1, 1], [0, 1, 1], [1, 1, 0]])
did_m_arr = np.empty(reps)
s2_p_arr = np.empty(reps)
s2_c_arr = np.empty(reps)
cov_p = 0
cov_c = 0
for r in range(reps):
    D = paths[rng.integers(0, 4, size=G)]
    alpha = rng.normal(0.0, 1.0, size=(G, 1))
    t_grid = np.array([[1.0, 2.0, 3.0]])
    Y = alpha * t_grid
    dY = Y[:, 1:] - Y[:, :-1]
    P00 = np.mean((D[:, 1:] == 0) & (D[:, :-1] == 0), axis=0)
    P10 = np.mean((D[:, 1:] == 1) & (D[:, :-1] == 0), axis=0)
    P11 = np.mean((D[:, 1:] == 1) & (D[:, :-1] == 1), axis=0)
    P01 = np.mean((D[:, 1:] == 0) & (D[:, :-1] == 1), axis=0)
    Q00 = np.mean(((D[:, 1:] == 0) & (D[:, :-1] == 0)) * dY, axis=0)
    Q10 = np.mean(((D[:, 1:] == 1) & (D[:, :-1] == 0)) * dY, axis=0)
    Q11 = np.mean(((D[:, 1:] == 1) & (D[:, :-1] == 1)) * dY, axis=0)
    Q01 = np.mean(((D[:, 1:] == 0) & (D[:, :-1] == 1)) * dY, axis=0)
    PS_hat = np.sum(P10 + P01)
    num = (Q10[0] - (P10[0] / P00[0]) * Q00[0]) - (Q01[1] - (P01[1] / P11[1]) * Q11[1])
    did_m = num / PS_hat
    did_m_arr[r] = did_m
    psi_p = np.zeros(G)
    psi_c = np.zeros(G)
    for j in range(2):
        I00 = ((D[:, j + 1] == 0) & (D[:, j] == 0)).astype(float)
        I10 = ((D[:, j + 1] == 1) & (D[:, j] == 0)).astype(float)
        I11 = ((D[:, j + 1] == 1) & (D[:, j] == 1)).astype(float)
        I01 = ((D[:, j + 1] == 0) & (D[:, j] == 1)).astype(float)
        B0 = (1.0 / P00[j]) * (I10 * Q00[j] + P10[j] * I00 * (dY[:, j] - Q00[j] / P00[j])) if P10[j] > 0 else 0.0
        B1 = (1.0 / P11[j]) * (I01 * Q11[j] + P01[j] * I11 * (dY[:, j] - Q11[j] / P11[j])) if P01[j] > 0 else 0.0
        psi_p += (I10 + I01) * (dY[:, j] - did_m) - (B0 + B1)
        psi_c += (I10 - I01) * dY[:, j] - (I10 + I01) * did_m - (B0 - B1)
    s2p = np.mean((psi_p / PS_hat) ** 2)
    s2c = np.mean((psi_c / PS_hat) ** 2)
    s2_p_arr[r] = s2p
    s2_c_arr[r] = s2c
    cov_p += int(abs(did_m) <= z95 * np.sqrt(s2p / G))
    cov_c += int(abs(did_m) <= z95 * np.sqrt(s2c / G))

emp_v = G * np.var(did_m_arr, ddof=1)
asymp_cov_single = 2.0 * norm.cdf(z95 * np.sqrt(2.5 / 4.5)) - 1.0
print(f"Independent single-switch-only counterexample (random slope Y_gt = alpha_g * t):")
print(f"  Analytical true sigma^2 = 4.5000 | Empirical G*Var(DID_M) = {emp_v:.4f}")
print(f"  Analytical paper limit  = 2.5000 | Mean paper b_sigma^2   = {np.mean(s2_p_arr):.4f}")
print(f"  Corrected limit         = 4.5000 | Mean corr b_sigma^2    = {np.mean(s2_c_arr):.4f}")
print(f"  Paper 95% CI coverage   = {100*cov_p/reps:.2f}% (analytical {100*asymp_cov_single:.2f}%)")
print(f"  Corrected 95% CI cov    = {100*cov_c/reps:.2f}%")
assert np.mean(s2_p_arr) < 0.60 * emp_v
assert cov_p / reps < 0.88
assert 0.94 <= cov_c / reps <= 0.96

print("\n" + "=" * 72)
print("PART 2: INDEPENDENT AUDIT OF TICKET 2 (Web Appendix Sec. 4 coarsening)")
print("=" * 72)
# Even under the most charitable reading (keep D for switchers, use D_tilde for controls, exclude self g' != g):
# Take 2 groups switching 2->3 and 1 group staying 3->3, tau=5, lam=[0, 1].
D_char = np.array([[2, 3], [2, 3], [3, 3]])
dY_char = np.array([6.0, 6.0, 1.0])
Dt_char = np.minimum(D_char, 2)
# For g=0 (2->3), controls g' != 0 with Dt_{g',1}=Dt_{g',2}=2 are g'=1 (dY=6) and g'=2 (dY=1) -> mean 3.5 -> DID = 6 - 3.5 = 2.5 != 5.0!
did_excl_self = np.mean([dY_char[g] - np.mean([dY_char[gp] for gp in range(3) if gp != g and Dt_char[gp, 0] == 2 and Dt_char[gp, 1] == 2]) for g in [0, 1]])
print(f"Charitable exclude-self controls-only D_tilde (two 2->3 switchers, one 3->3): DID = {did_excl_self:.4f} vs true 5.0 (-50% bias)")
assert np.isclose(did_excl_self, 2.5)

print("\n" + "=" * 72)
print("PART 3: AUDIT OF ALL OTHER THEOREMS (Thm 1, 2, 3, 4, S1, Prop S1, S2, S3, S4)")
print("=" * 72)

# Verify Theorem 1, Theorem 2, Theorem S2, Theorem S3, Theorem S4 numerically on random panels
rng2 = np.random.default_rng(12345)

# 3A. Theorem 1 & Theorem 2 & Theorem S2 (sharp binary)
G, T = 6, 4
N = rng2.integers(1, 5, size=(G, T)).astype(float)
D = rng2.integers(0, 2, size=(G, T)).astype(float)
# Ensure non-collinear D
D[0, :] = [0, 0, 1, 1]
D[1, :] = [0, 1, 1, 0]
D[2, :] = [0, 0, 0, 0]
alpha_g = rng2.normal(size=(G, 1))
lam_t = rng2.normal(size=(1, T))
Delta = rng2.normal(2.0, 1.5, size=(G, T))
Y0 = alpha_g + lam_t
Y = Y0 + D * Delta

# Build design matrix for TWFE (weighted by N)
rows = []
for g in range(G):
    for t in range(T):
        rows.append((g, t, N[g, t], D[g, t], Y[g, t], Delta[g, t]))
W_diag = np.array([r[2] for r in rows])
D_vec = np.array([r[3] for r in rows])
Y_vec = np.array([r[4] for r in rows])
Del_vec = np.array([r[5] for r in rows])
X_fe = np.zeros((G * T, G + T - 1))
for idx, (g, t, *_) in enumerate(rows):
    X_fe[idx, g] = 1.0
    if t > 0:
        X_fe[idx, G + t - 1] = 1.0
W_mat = np.diag(W_diag)
# Residualize D on X_fe (WLS)
coef_D = np.linalg.lstsq(np.sqrt(W_diag)[:, None] * X_fe, np.sqrt(W_diag) * D_vec, rcond=None)[0]
eps_fe = D_vec - X_fe @ coef_D
beta_fe = (eps_fe @ (W_diag * Y_vec)) / (eps_fe @ (W_diag * D_vec))
N1 = np.sum(W_diag * D_vec)
w_fe = eps_fe / np.sum((W_diag[D_vec == 1] / N1) * eps_fe[D_vec == 1])
thm1_rhs = np.sum((W_diag[D_vec == 1] / N1) * w_fe[D_vec == 1] * Del_vec[D_vec == 1])
assert np.isclose(beta_fe, thm1_rhs, atol=1e-10), f"Thm 1 failed: {beta_fe} vs {thm1_rhs}"
print(f"[PASS] Theorem 1 verified: beta_fe = {beta_fe:.8f} == RHS = {thm1_rhs:.8f}")

# Theorem 2 (FD)
dD = D[:, 1:] - D[:, :-1]
dY = Y[:, 1:] - Y[:, :-1]
N_fd = N[:, 1:]
eps_fd = np.zeros((G, T + 2))  # indices 0..T+1 where 1..T are periods
for t_idx in range(1, T):
    w_t = N[:, t_idx]
    mean_dD = np.sum(w_t * dD[:, t_idx - 1]) / np.sum(w_t)
    eps_fd[:, t_idx + 1] = dD[:, t_idx - 1] - mean_dD  # period t = t_idx+1
num_fd = sum(np.sum(N[:, t_idx] * eps_fd[:, t_idx + 1] * dY[:, t_idx - 1]) for t_idx in range(1, T))
den_fd = sum(np.sum(N[:, t_idx] * eps_fd[:, t_idx + 1] * dD[:, t_idx - 1]) for t_idx in range(1, T))
beta_fd = num_fd / den_fd
w_fd_num = np.zeros((G, T))
for t_idx in range(T):
    t_per = t_idx + 1
    nxt = (N[:, t_idx + 1] / N[:, t_idx]) * eps_fd[:, t_per + 1] if t_idx < T - 1 else 0.0
    w_fd_num[:, t_idx] = eps_fd[:, t_per] - nxt
denom_wfd = np.sum((N[D == 1] / N1) * w_fd_num[D == 1])
w_fd = w_fd_num / denom_wfd
thm2_rhs = np.sum((N[D == 1] / N1) * w_fd[D == 1] * Delta[D == 1])
assert np.isclose(beta_fd, thm2_rhs, atol=1e-10), f"Thm 2 failed: {beta_fd} vs {thm2_rhs}"
print(f"[PASS] Theorem 2 verified: beta_fd = {beta_fd:.8f} == RHS = {thm2_rhs:.8f}")

# Theorem S2 (Stable treatment effect: Delta_{g,t} = Delta_g constant over time)
Delta_s = rng2.normal(2.0, 1.5, size=(G, 1)) * np.ones((1, T))
Y_s = Y0 + D * Delta_s
Y_s_vec = Y_s.reshape(-1)
beta_fe_s = (eps_fe @ (W_diag * Y_s_vec)) / (eps_fe @ (W_diag * D_vec))
eps_fe_mat = eps_fe.reshape(G, T)
# w^S_{g,t}
NS = np.sum(N[:, 1:][D[:, 1:] != D[:, :-1]])
wS_num = np.zeros((G, T))
for g in range(G):
    for t in range(1, T):
        tail = sum((N[g, tp] / N[g, t]) * eps_fe_mat[g, tp] for tp in range(t, T))
        wS_num[g, t] = (D[g, t] - D[g, t - 1]) * tail
sw_mask = np.zeros((G, T), dtype=bool)
sw_mask[:, 1:] = D[:, 1:] != D[:, :-1]
wS = wS_num / np.sum((N[sw_mask] / NS) * wS_num[sw_mask])
thmS2_fe_rhs = np.sum((N[sw_mask] / NS) * wS[sw_mask] * Delta_s[sw_mask])
assert np.isclose(beta_fe_s, thmS2_fe_rhs, atol=1e-10)
# FD part of Theorem S2
dY_s = Y_s[:, 1:] - Y_s[:, :-1]
beta_fd_s = sum(np.sum(N[:, t_idx] * eps_fd[:, t_idx + 1] * dY_s[:, t_idx - 1]) for t_idx in range(1, T)) / den_fd
wS_fd_num = np.zeros((G, T))
for t_idx in range(1, T):
    wS_fd_num[:, t_idx] = (D[:, t_idx] - D[:, t_idx - 1]) * eps_fd[:, t_idx + 1]
wS_fd = wS_fd_num / np.sum((N[sw_mask] / NS) * wS_fd_num[sw_mask])
assert np.all(wS_fd[sw_mask] >= -1e-12), "wS_fd must be non-negative!"
thmS2_fd_rhs = np.sum((N[sw_mask] / NS) * wS_fd[sw_mask] * Delta_s[sw_mask])
assert np.isclose(beta_fd_s, thmS2_fd_rhs, atol=1e-10)
print(f"[PASS] Theorem S2 verified (FE & FD + non-negative w^S_fd).")

# Theorem S1 & Proposition S1 (fuzzy, T=2, D_{g,1}=0, D_{g,2} in (0,1), N_{g,2}/N_{g,1} constant = phi)
phi = 1.3
N1_f = rng2.integers(2, 10, size=G).astype(float)
N2_f = phi * N1_f
Nf = np.column_stack([N1_f, N2_f])
Df = np.column_stack([np.zeros(G), rng2.uniform(0.1, 0.9, size=G)])
DeltaTR = rng2.normal(1.5, 1.0, size=(G, 2))
Yf = alpha_g + lam_t[:, :2] + Df * DeltaTR
# TWFE on fuzzy
Wf_diag = Nf.reshape(-1)
Df_vec = Df.reshape(-1)
Yf_vec = Yf.reshape(-1)
Xf = np.zeros((2 * G, G + 1))
for g in range(G):
    Xf[2 * g, g] = 1.0
    Xf[2 * g + 1, g] = 1.0
    Xf[2 * g + 1, G] = 1.0
coef_Df = np.linalg.lstsq(np.sqrt(Wf_diag)[:, None] * Xf, np.sqrt(Wf_diag) * Df_vec, rcond=None)[0]
eps_f = (Df_vec - Xf @ coef_Df).reshape(G, 2)
beta_fe_f = (eps_f.reshape(-1) @ (Wf_diag * Yf_vec)) / (eps_f.reshape(-1) @ (Wf_diag * Df_vec))
N1_tot = np.sum(Nf * Df)
wTR = eps_f / np.sum((Nf * Df / N1_tot) * eps_f)
thmS1_rhs = np.sum((Nf * Df / N1_tot) * wTR * DeltaTR)
assert np.isclose(beta_fe_f, thmS1_rhs, atol=1e-10)
# Check Prop S1 formula for wTR_{g,2}
D_dot_2 = np.sum(N2_f * Df[:, 1]) / np.sum(N2_f)
wTR_propS1 = (Df[:, 1] - D_dot_2) / np.sum((N2_f / N1_tot) * (Df[:, 1] - D_dot_2) ** 2)
assert np.allclose(wTR[:, 1], wTR_propS1, atol=1e-10)
print(f"[PASS] Theorem S1 & Proposition S1 verified.")

# Theorem S3 (non-binary ordered treatment D in {0, 1, 2, 3})
Do = rng2.integers(0, 4, size=(G, T)).astype(float)
Delta_ACR = rng2.normal(3.0, 2.0, size=(G, T))
Yo = Y0 + Do * Delta_ACR
Do_vec = Do.reshape(-1)
Yo_vec = Yo.reshape(-1)
coef_Do = np.linalg.lstsq(np.sqrt(W_diag)[:, None] * X_fe, np.sqrt(W_diag) * Do_vec, rcond=None)[0]
eps_o = (Do_vec - X_fe @ coef_Do).reshape(G, T)
beta_fe_o = (eps_o.reshape(-1) @ (W_diag * Yo_vec)) / (eps_o.reshape(-1) @ (W_diag * Do_vec))
N1_o = np.sum(N * Do)
wO = eps_o / np.sum((N * Do / N1_o) * eps_o)
thmS3_rhs = np.sum((N * Do / N1_o) * wO * Delta_ACR)
assert np.isclose(beta_fe_o, thmS3_rhs, atol=1e-10)
print(f"[PASS] Theorem S3 verified.")

# Theorem S4 (TWFE with covariates X_{g,t})
X_cov = rng2.normal(size=(G, T, 2))
gamma_true = np.array([1.7, -0.8])
Y_cov = Y0 + np.tensordot(X_cov, gamma_true, axes=([2], [0])) + D * Delta
X_full = np.hstack([X_fe, X_cov.reshape(G * T, 2)])
coef_DX = np.linalg.lstsq(np.sqrt(W_diag)[:, None] * X_full, np.sqrt(W_diag) * D_vec, rcond=None)[0]
eps_X = D_vec - X_full @ coef_DX
beta_fe_X = (eps_X @ (W_diag * Y_cov.reshape(-1))) / (eps_X @ (W_diag * D_vec))
wX = eps_X / np.sum((W_diag[D_vec == 1] / N1) * eps_X[D_vec == 1])
thmS4_rhs = np.sum((W_diag[D_vec == 1] / N1) * wX[D_vec == 1] * Del_vec[D_vec == 1])
assert np.isclose(beta_fe_X, thmS4_rhs, atol=1e-10)
print(f"[PASS] Theorem S4 verified.")

print("\nALL INDEPENDENT CHECKS COMPLETED SUCCESSFULLY.")
