import numpy as np
import sympy as sp

print("==========================================================")
print("WEB APPENDIX THEOREMS & PROOFS VERIFICATION")
print("==========================================================")

rng = np.random.default_rng(123)

def wls(y, X, w):
    W = np.diag(w)
    return np.linalg.lstsq(X.T @ W @ X, X.T @ W @ y, rcond=None)[0]

def fe_design(G, T):
    rows = []
    for g in range(G):
        for t in range(T):
            row = [1.0]
            for gg in range(1, G):
                row.append(1.0 if g == gg else 0.0)
            for tt in range(1, T):
                row.append(1.0 if t == tt else 0.0)
            rows.append(row)
    return np.array(rows)

print("\n--- 1. Theorem S1 & Proposition S1 (Fuzzy designs) ---")
# Check Proposition S1: T=2, D_{g,1}=0, D_{g,2}>0, N_{g,2}/N_{g,1} = phi constant across g
G, T = 7, 2
phi = 1.7
N1_g = rng.integers(5, 30, size=G).astype(float)
N = np.column_stack([N1_g, phi * N1_g])
D = np.column_stack([np.zeros(G), rng.uniform(0.1, 0.9, size=G)])
coef_d = wls(D.ravel(), fe_design(G, T), N.ravel())
eps = (D.ravel() - fe_design(G, T) @ coef_d).reshape(G, T)
N1_tot = np.sum(N * D)
w_TR = eps / np.sum((N * D / N1_tot) * eps)
D_dot2 = np.sum(N[:, 1] * D[:, 1]) / np.sum(N[:, 1])
w_propS1 = (D[:, 1] - D_dot2) / np.sum((N[:, 1] / N1_tot) * (D[:, 1] - D_dot2)**2)
print("Proposition S1 max_err:", np.max(np.abs(w_TR[:, 1] - w_propS1)))
assert np.allclose(w_TR[:, 1], w_propS1)
print("Proposition S1 PASS!")

print("\n--- 2. Theorem S2 (Stable treatment effects: w^S_{g,t} and w^S_{fd,g,t}) ---")
G, T = 6, 5
a_g = rng.integers(1, 10, size=G).astype(float)
b_t = rng.integers(1, 10, size=T).astype(float)
N = np.outer(a_g, b_t)
# General binary D (not necessarily staggered)
D = rng.integers(0, 2, size=(G, T)).astype(float)
# Construct Delta_{g,t} satisfying Assumption S2: Delta_{g,t} * D_{g,t-1} = Delta_{g,t-1} * D_{g,t-1}
# i.e. whenever D_{g,t-1} == 1, Delta_{g,t} = Delta_{g,t-1}
Delta = np.zeros((G, T))
for g in range(G):
    Delta[g, 0] = rng.normal(2.0, 1.0)
    for t in range(1, T):
        if D[g, t - 1] == 1:
            Delta[g, t] = Delta[g, t - 1]
        else:
            Delta[g, t] = rng.normal(2.0, 1.0)
alpha = rng.normal(size=G)
lam = rng.normal(size=T)
EY = alpha[:, None] + lam[None, :] + D * Delta

X_fe = fe_design(G, T)
beta_fe = wls(EY.ravel(), np.column_stack([X_fe, D.ravel()]), N.ravel())[-1]
eps = (D.ravel() - X_fe @ wls(D.ravel(), X_fe, N.ravel())).reshape(G, T)

NS = np.sum(N[:, 1:] * (D[:, 1:] != D[:, :-1]))
raw_wS = np.zeros((G, T))
for g in range(G):
    for t in range(1, T):
        raw_wS[g, t] = (D[g, t] - D[g, t - 1]) * np.sum((N[g, t:] / N[g, t]) * eps[g, t:])
denom_wS = np.sum((N[:, 1:] / NS) * raw_wS[:, 1:])
wS = raw_wS / denom_wS
beta_fe_S2 = np.sum((N[:, 1:] / NS) * wS[:, 1:] * Delta[:, 1:] * (D[:, 1:] != D[:, :-1]))
print(f"Theorem S2 (FE) check: beta_fe={beta_fe:.8f}, ThmS2={beta_fe_S2:.8f}, diff={abs(beta_fe - beta_fe_S2):.2e}")
assert np.allclose(beta_fe, beta_fe_S2)

# Check Theorem S2 (FD) with UNBALANCED N_{g,t}
N_unbal = rng.integers(1, 20, size=(G, T)).astype(float)
dY = (EY[:, 1:] - EY[:, :-1]).ravel()
dD = (D[:, 1:] - D[:, :-1]).ravel()
X_t = np.zeros((G * (T - 1), T - 1))
for g in range(G):
    for ti in range(T - 1):
        X_t[g * (T - 1) + ti, ti] = 1.0
beta_fd = wls(dY, np.column_stack([X_t, dD]), N_unbal[:, 1:].ravel())[-1]
eps_fd = (dD - X_t @ wls(dD, X_t, N_unbal[:, 1:].ravel())).reshape(G, T - 1)
NS_u = np.sum(N_unbal[:, 1:] * (D[:, 1:] != D[:, :-1]))
raw_wSfd = (D[:, 1:] - D[:, :-1]) * eps_fd
denom_wSfd = np.sum((N_unbal[:, 1:] / NS_u) * raw_wSfd)
wSfd = raw_wSfd / denom_wSfd
beta_fd_S2 = np.sum((N_unbal[:, 1:] / NS_u) * wSfd * Delta[:, 1:] * (D[:, 1:] != D[:, :-1]))
print(f"Theorem S2 (FD, unbalanced N) check: beta_fd={beta_fd:.8f}, ThmS2={beta_fd_S2:.8f}, min_wSfd={np.min(wSfd):.6f}")
assert np.allclose(beta_fd, beta_fd_S2)
assert np.min(wSfd) >= -1e-12

print("\n--- 3. Theorem S5 (Extending DID_M to non-binary treatments) ---")
# WAIT: Let's check Theorem S5 carefully!
# Look at Eq. on p. 11 of Web Appendix (lines 2468-2494):
# N_{d,d',t} = sum_{g: D_{g,t}=d, D_{g,t-1}=d'} N_{g,t}   [from Eq. (3) in main text!]
# vs in Web Appendix p. 11 (lines 2469-2493):
# DID_{d,d',t} = [1{d<d'} - 1{d'<d}] ( sum_{(g,t): D_{g,t}=d', D_{g,t-1}=d, t>=2} (N_{g,t}/N_{d,d',t}) [Y_{g,t}-Y_{g,t-1}] - sum_{(g,t): D_{g,t}=D_{g,t-1}=d, t>=2} (N_{g,t}/N_{d,d,t}) [Y_{g,t}-Y_{g,t-1}] )
# DID_M = sum_{t=2}^T sum_{(d,d'), d!=d'} (N_{d,d',t} / N_{D,S}) DID_{d,d',t}
# Let's check BOTH:
# (a) If we fix the obvious index typo (sum over g, not (g,t), and use N'_{d,d',t} = sum_{g: D_{g,t}=d', D_{g,t-1}=d} N_{g,t}), does E[DID_M] = delta^{SCR}?
# (b) If we use N_{d,d',t} literally as defined in Eq. (3), what happens?
G, T = 20, 4
N_nb = rng.integers(1, 10, size=(G, T)).astype(float)
# Treatment in {0, 1, 2}, ensure stable groups exist for all d in {0, 1, 2} at all t
D_nb = np.zeros((G, T), dtype=int)
# Groups 0,1,2 always stay at 0, 1, 2 respectively
D_nb[0, :] = 0
D_nb[1, :] = 1
D_nb[2, :] = 2
D_nb[3:, :] = rng.integers(0, 3, size=(G - 3, T))
# Potential outcomes Y_{g,t}(d) satisfying common trends for each d:
# E[Y_{g,t}(d)] = alpha_{g,d} + lambda_{t,d}
alpha_d = rng.normal(size=(G, 3))
lam_d = rng.normal(size=(T, 3))
EY_d = alpha_d[:, None, :] + lam_d[None, :, :]  # shape (G, T, 3)
EY_obs = np.array([[EY_d[g, t, D_nb[g, t]] for t in range(T)] for g in range(G)])

# Compute delta^{SCR} = (1 / N_{D,S}) sum_{g, t>=2, D_{g,t}!=D_{g,t-1}} N_{g,t} [Y_{g,t}(max) - Y_{g,t}(min)]
N_DS = np.sum(N_nb[:, 1:] * np.abs(D_nb[:, 1:] - D_nb[:, :-1]))
num_SCR = 0.0
for g in range(G):
    for t in range(1, T):
        if D_nb[g, t] != D_nb[g, t - 1]:
            d_hi = max(D_nb[g, t], D_nb[g, t - 1])
            d_lo = min(D_nb[g, t], D_nb[g, t - 1])
            num_SCR += N_nb[g, t] * (EY_d[g, t, d_hi] - EY_d[g, t, d_lo])
delta_SCR = num_SCR / N_DS

# Compute DID_M (with corrected index ordering N_{d',d,t} for D_{g,t}=d', D_{g,t-1}=d)
did_m_nb_fixed = 0.0
for t in range(1, T):
    for d in range(3):
        for dp in range(3):
            if d == dp:
                continue
            mask_sw = (D_nb[:, t] == dp) & (D_nb[:, t - 1] == d)
            mask_st = (D_nb[:, t] == d) & (D_nb[:, t - 1] == d)
            N_sw = np.sum(N_nb[mask_sw, t])
            N_st = np.sum(N_nb[mask_st, t])
            if N_sw > 0 and N_st > 0:
                sgn = 1.0 if d < dp else -1.0
                term1 = np.sum((N_nb[mask_sw, t] / N_sw) * (EY_obs[mask_sw, t] - EY_obs[mask_sw, t - 1]))
                term2 = np.sum((N_nb[mask_st, t] / N_st) * (EY_obs[mask_st, t] - EY_obs[mask_st, t - 1]))
                did_ddp = sgn * (term1 - term2)
                did_m_nb_fixed += (N_sw / N_DS) * did_ddp

print(f"Theorem S5 (fixed index): delta_SCR={delta_SCR:.8f}, E[DID_M]={did_m_nb_fixed:.8f}, diff={abs(delta_SCR - did_m_nb_fixed):.2e}")

# Now compute DID_M with literal Eq. (3) N_{d,d',t} = sum_{D_{g,t}=d, D_{g,t-1}=d'} N_{g,t}
did_m_nb_literal = 0.0
for t in range(1, T):
    for d in range(3):
        for dp in range(3):
            if d == dp:
                continue
            mask_sw = (D_nb[:, t] == dp) & (D_nb[:, t - 1] == d)
            mask_eq3 = (D_nb[:, t] == d) & (D_nb[:, t - 1] == dp)
            mask_st = (D_nb[:, t] == d) & (D_nb[:, t - 1] == d)
            N_eq3 = np.sum(N_nb[mask_eq3, t])
            N_st = np.sum(N_nb[mask_st, t])
            if N_eq3 > 0 and N_st > 0:
                sgn = 1.0 if d < dp else -1.0
                term1 = np.sum((N_nb[mask_sw, t] / N_eq3) * (EY_obs[mask_sw, t] - EY_obs[mask_sw, t - 1]))
                term2 = np.sum((N_nb[mask_st, t] / N_st) * (EY_obs[mask_st, t] - EY_obs[mask_st, t - 1]))
                did_ddp = sgn * (term1 - term2)
                did_m_nb_literal += (N_eq3 / N_DS) * did_ddp
print(f"Theorem S5 (literal Eq.3 N_{{d,d',t}}): delta_SCR={delta_SCR:.8f}, E[DID_M]={did_m_nb_literal:.8f}, diff={abs(delta_SCR - did_m_nb_literal):.6f}")

print("\n--- 4. Theorem S6 (Asymptotic Normality & Variance Estimator b_psi_g) ---")
# Let's compute the EXACT symbolic Jacobian J_f(U) * lambda_g using SymPy!
# Consider T = 2 (just one transition t=2, sufficient to see both joiners d=0 and leavers d=1 cleanly!)
p00, p10, p11, p01 = sp.symbols("P00 P10 P11 P01", positive=True)
q00, q10, q11, q01 = sp.symbols("Q00 Q10 Q11 Q01", real=True)
U_vars = [p00, q00, p10, q10, p11, q11, p01, q01]

# f(U) from Eq. (36), p. 28 of Web Appendix:
# f(p, q) = [ sum_{d=0}^1 (-1)^d ( q_{1-d,d} - (p_{1-d,d}/p_{d,d}) q_{d,d} ) ] / (p10 + p01)
# For d=0: + (q10 - (p10/p00) q00)
# For d=1: - (q01 - (p01/p11) q11) = -q01 + (p01/p11) q11
PS = p10 + p01
f_expr = ((q10 - (p10 / p00) * q00) - (q01 - (p01 / p11) * q11)) / PS

# Let lambda_g for a single group g at t=2 be:
# P_{d,d',t} = (1/G) sum_g N_{g,t} 1{D_{g,t}=d, D_{g,t-1}=d'}
# Q_{d,d',t} = (1/G) sum_g N_{g,t} 1{D_{g,t}=d, D_{g,t-1}=d'} (Y_{g,t} - Y_{g,t-1})
Ng, dY_g = sp.symbols("N_g dY_g", real=True)
I00, I10, I11, I01 = sp.symbols("I00 I10 I11 I01", real=True)
lam_g = [
    Ng * I00, Ng * I00 * dY_g,
    Ng * I10, Ng * I10 * dY_g,
    Ng * I11, Ng * I11 * dY_g,
    Ng * I01, Ng * I01 * dY_g,
]

# Exact J_f(U) * lambda_g:
exact_psi_g = sum(sp.diff(f_expr, u) * l for u, l in zip(U_vars, lam_g))
exact_psi_g = sp.simplify(exact_psi_g)

# Paper's formula for b_psi_g (Web Appendix Section 5, p. 12, lines 2520-2549 & Proof p. 31, lines 3858-3900):
# Note: G / N_S = 1 / P_S
# b_psi_g = (1/P_S) * N_g * [ (I10 + I01)*(dY_g - f_expr) - b_psi^B_g ]
# b_psi^B_g = (1/P00)*(I10 * Q00 + P10 * I00 * (dY_g - Q00/P00))
#           + (1/P11)*(I01 * Q11 + P01 * I11 * (dY_g - Q11/P11))
paper_psi_B = (
    (1 / p00) * (I10 * q00 + p10 * I00 * (dY_g - q00 / p00))
    + (1 / p11) * (I01 * q11 + p01 * I11 * (dY_g - q11 / p11))
)
paper_psi_g = (1 / PS) * Ng * ((I10 + I01) * (dY_g - f_expr) - paper_psi_B)

print("\nComparing EXACT J_f(U)*lambda_g vs PAPER's psi_g for each of the 4 mutually exclusive cell types:")
cases = [
    ("Stable untreated (0->0): I00=1", {I00: 1, I10: 0, I11: 0, I01: 0}),
    ("Joiner           (0->1): I10=1", {I00: 0, I10: 1, I11: 0, I01: 0}),
    ("Stable treated   (1->1): I11=1", {I00: 0, I10: 0, I11: 1, I01: 0}),
    ("Leaver           (1->0): I01=1", {I00: 0, I10: 0, I11: 0, I01: 1}),
]
for label, subs_dict in cases:
    ex_val = sp.simplify(exact_psi_g.subs(subs_dict))
    pa_val = sp.simplify(paper_psi_g.subs(subs_dict))
    diff_val = sp.simplify(ex_val - pa_val)
    print(f"\n  [{label}]")
    print(f"    EXACT: {ex_val}")
    print(f"    PAPER: {pa_val}")
    print(f"    DIFF : {diff_val}")

# Check mean of paper_psi_g vs exact_psi_g over sample!
# Note: f(U) is homogeneous of degree 0 in U! By Euler's theorem, J_f(U) * U = 0, so (1/G) sum_g exact_psi_g == 0 IDENTICALLY!
# What is (1/G) sum_g paper_psi_g?!
sample_avg_exact = sp.simplify(
    exact_psi_g.subs({Ng*I00*dY_g: q00, Ng*I10*dY_g: q10, Ng*I11*dY_g: q11, Ng*I01*dY_g: q01})
)
# Wait, substitute directly by expanding linear combination of (Ng*I_ddp) -> p_ddp and (Ng*I_ddp*dY_g) -> q_ddp
def avg_over_sample(expr):
    e = sp.expand(expr)
    # replace Ng*I_ddp*dY_g first, then Ng*I_ddp
    for I_sym, p_sym, q_sym in [(I00, p00, q00), (I10, p10, q10), (I11, p11, q11), (I01, p01, q01)]:
        e = e.subs(Ng * I_sym * dY_g, q_sym)
    for I_sym, p_sym, q_sym in [(I00, p00, q00), (I10, p10, q10), (I11, p11, q11), (I01, p01, q01)]:
        e = e.subs(Ng * I_sym, p_sym)
    return sp.simplify(e)

print("\nSample mean (1/G) sum_g psi_g:")
print("  EXACT mean:", avg_over_sample(exact_psi_g))
print("  PAPER mean:", avg_over_sample(paper_psi_g))
