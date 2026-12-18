# Standalone verification: Table 1 outcome-regression (OR) row vs stated designs.
# Paper numbers hardcoded from Table 1 (panel data, n=1000, 10000 replications):
# OR average bias / RMSE by design:
#   DGP1 -0.001 / 0.100   DGP2 -0.001 / 0.100
#   DGP3 -1.384 / 1.868   DGP4 -5.204 / 5.364
# Method: exact Gauss-Hermite integration over the stated distribution
# X ~ N(0, I4). The panel OR estimator fits the change in outcome on the
# observed covariates by OLS among comparison units and averages the
# residual change over treated units. Its probability limit is computed
# here from the stated DGPs: population OLS coefficients among controls
# (weighted by 1-p), then E[D*(f_reg(Wreg) - mu0(Z))]/E[D].
# No files are read.
import math
import numpy as np

paper = {1: (-0.001, 0.100), 2: (-0.001, 0.100), 3: (-1.384, 1.868), 4: (-5.204, 5.364)}

k = 16
nodes, weights = np.polynomial.hermite.hermgauss(k)
xs = np.sqrt(2.0) * nodes
ws = weights / np.sqrt(np.pi)
grids = np.meshgrid(xs, xs, xs, xs, indexing="ij")
X = np.stack([g.ravel() for g in grids], axis=1)
Wt = np.einsum("i,j,k,l->ijkl", ws, ws, ws, ws).ravel()

T = np.column_stack([
    np.exp(0.5 * X[:, 0]),
    10.0 + X[:, 1] / (1.0 + np.exp(X[:, 0])),
    (0.6 + X[:, 0] * X[:, 2] / 25.0) ** 3,
    (20.0 + X[:, 1] + X[:, 3]) ** 2,
])
mu_t = np.sum(Wt[:, None] * T, axis=0)
sd_t = np.sqrt(np.sum(Wt[:, None] * T ** 2, axis=0) - mu_t ** 2)
Z = (T - mu_t) / sd_t
Xobs = np.column_stack([np.ones(len(X)), Z])

def freg(W):
    return 210.0 + 27.4 * W[:, 0] + 13.7 * (W[:, 1] + W[:, 2] + W[:, 3])

def fps(W):
    return 0.75 * (-W[:, 0] + 0.5 * W[:, 1] - 0.25 * W[:, 2] - 0.1 * W[:, 3])

for dgp in (1, 2, 3, 4):
    Wreg = Z if dgp in (1, 2) else X
    Wps = Z if dgp in (1, 3) else X
    p = 1.0 / (1.0 + np.exp(-fps(Wps)))
    f = freg(Wreg)
    wc = (1.0 - p) * Wt
    XtWX = (Xobs * wc[:, None]).T @ Xobs
    XtWy = (Xobs * wc[:, None]).T @ f
    beta = np.linalg.solve(XtWX, XtWy)
    mu0 = Xobs @ beta
    Ep = np.sum(Wt * p)
    plim = np.sum(Wt * p * (f - mu0)) / Ep
    bias_p, rmse_p = paper[dgp]
    mcse = math.sqrt(max(rmse_p ** 2 - bias_p ** 2, 0.0)) / math.sqrt(10000)
    print(f"DGP{dgp}: OR probability limit under stated DGP = {plim:.3f} | "
          f"Table 1 bias = {bias_p:.3f} | difference = {bias_p - plim:.3f} "
          f"({(bias_p - plim) / mcse:.1f} Monte Carlo SEs)")
