# Standalone verification: Table 1 TWFE row vs the stated Simulation 1 designs.
# Paper numbers hardcoded from Table 1 (panel data, n=1000, 10000 replications):
# TWFE average bias / RMSE / Asy.V by design:
#   DGP1 -20.952 / 21.123 / 6392.2    DGP2 -19.286 / 19.468 / 6640.3
#   DGP3 -13.170 / 13.364 / 12687.9   DGP4 -16.385 / 16.538 / 13160.7
# Method: exact Gauss-Hermite integration over the stated distribution
# X ~ N(0, I4). In a balanced two-period panel the TWFE coefficient (with or
# without time-invariant covariates in levels) is algebraically the treated
# minus comparison difference in mean changes. The change has conditional
# mean f_reg(Wreg) (the time-invariant term cancels, true ATT = 0), so its
# probability limit is E[f_reg(Wreg)|D=1] - E[f_reg(Wreg)|D=0], computed here
# directly from the stated DGPs. No files are read.
import math
import numpy as np

paper = {1: (-20.952, 21.123, 6392.2), 2: (-19.286, 19.468, 6640.3),
         3: (-13.170, 13.364, 12687.9), 4: (-16.385, 16.538, 13160.7)}

k = 16
nodes, weights = np.polynomial.hermite.hermgauss(k)
xs = np.sqrt(2.0) * nodes
ws = weights / np.sqrt(np.pi)
grids = np.meshgrid(xs, xs, xs, xs, indexing="ij")
X = np.stack([g.ravel() for g in grids], axis=1)
Wt = np.einsum("i,j,k,l->ijkl", ws, ws, ws, ws).ravel()

# Transformed covariates as stated, standardized by their population
# mean and standard deviation (computed from the same integration nodes).
T = np.column_stack([
    np.exp(0.5 * X[:, 0]),
    10.0 + X[:, 1] / (1.0 + np.exp(X[:, 0])),
    (0.6 + X[:, 0] * X[:, 2] / 25.0) ** 3,
    (20.0 + X[:, 1] + X[:, 3]) ** 2,
])
mu_t = np.sum(Wt[:, None] * T, axis=0)
sd_t = np.sqrt(np.sum(Wt[:, None] * T ** 2, axis=0) - mu_t ** 2)
Z = (T - mu_t) / sd_t

def freg(W):
    return 210.0 + 27.4 * W[:, 0] + 13.7 * (W[:, 1] + W[:, 2] + W[:, 3])

def fps(W):
    return 0.75 * (-W[:, 0] + 0.5 * W[:, 1] - 0.25 * W[:, 2] - 0.1 * W[:, 3])

for dgp in (1, 2, 3, 4):
    Wreg = Z if dgp in (1, 2) else X
    Wps = Z if dgp in (1, 3) else X
    p = 1.0 / (1.0 + np.exp(-fps(Wps)))
    f = freg(Wreg)
    Ep = np.sum(Wt * p)
    mu1 = np.sum(Wt * f * p) / Ep
    mu0 = np.sum(Wt * f * (1.0 - p)) / (1.0 - Ep)
    plim = mu1 - mu0
    # True asymptotic variance (x n) of the difference in mean changes:
    # Var(change|D=1)/P(D=1) + Var(change|D=0)/P(D=0); change noise var = 2.
    var1 = np.sum(Wt * p * (f - mu1) ** 2) / Ep + 2.0
    var0 = np.sum(Wt * (1.0 - p) * (f - mu0) ** 2) / (1.0 - Ep) + 2.0
    true_asyv = var1 / Ep + var0 / (1.0 - Ep)
    bias_p, rmse_p, asyv_p = paper[dgp]
    emp_var_n = (rmse_p ** 2 - bias_p ** 2) * 1000.0
    mcse = math.sqrt(max(rmse_p ** 2 - bias_p ** 2, 0.0)) / math.sqrt(10000)
    print(f"DGP{dgp}: TWFE plim under stated DGP = {plim:.3f} | Table 1 bias = {bias_p:.3f} "
          f"| difference = {bias_p - plim:.3f} ({(bias_p - plim) / mcse:.1f} Monte Carlo SEs) | "
          f"true Asy.V = {true_asyv:.1f} | Table 1 Asy.V = {asyv_p:.1f} | "
          f"Table 1 Asy.V / empirical Var*n from Table 1 = {asyv_p / emp_var_n:.3f}")
