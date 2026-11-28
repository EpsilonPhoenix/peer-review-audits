"""Deep statistical checks on Table 1 rounding feasibility, n=100 coverage, Footnote 1, and Uniform vs Laplace MLE."""

import math
import numpy as np
import scipy.stats as stats
import sympy as sp

table1 = {
    4: ([0.92, 0.65, 1.48, 1.02, 0.79], [0.70, 0.57, 1.33, 1.16, 0.76]),
    10: ([0.81, 1.10, 0.83, 0.95, 1.01], [0.65, 0.89, 0.72, 0.84, 0.78]),
    100: ([1.05, 1.03, 1.03, 1.00, 1.04], [0.82, 0.81, 0.79, 0.78, 0.78]),
    1000: ([1.04, 0.98, 1.01, 1.00, 1.00], [0.82, 0.78, 0.80, 0.80, 0.81]),
    10000: ([1.00, 0.98, 1.01, 1.00, 1.00], [0.79, 0.79, 0.79, 0.81, 0.80]),
    100000: ([1.00, 1.00, 1.00, 1.00, 1.00], [0.80, 0.80, 0.80, 0.80, 0.80]),
    1000000: ([1.00, 1.00, 1.00, 1.00, 1.00], [0.80, 0.80, 0.80, 0.80, 0.80]),
}

print("=" * 72)
print("A. EXACT CHECK OF ALL TABLE 1 PAIRS ACCOUNTING FOR 2-DECIMAL ROUNDING")
print("=" * 72)
# For each pair (r_rep, m_rep), true RMSE in [r_rep - 0.005, r_rep + 0.005],
# true MAE in [m_rep - 0.005, m_rep + 0.005].
# Feasible iff:
#   1) min possible RMSE <= max possible RMSE and there exists (r, m) in box with m <= r <= sqrt(n)*m
#      Equivalently: (r_rep + 0.005) >= (m_rep - 0.005)  [lower bound]
#                and (r_rep - 0.005) <= sqrt(n) * (m_rep + 0.005)  [upper bound]
for n, (rmses, maes) in table1.items():
    for s_idx, (r, m) in enumerate(zip(rmses, maes), 1):
        r_lo, r_hi = r - 0.005, r + 0.005
        m_lo, m_hi = m - 0.005, m + 0.005
        feasible_lower = r_hi >= m_lo
        feasible_upper = r_lo <= math.sqrt(n) * m_hi
        if not feasible_lower or not feasible_upper:
            print(
                f"IMPOSSIBLE PAIR: n={n}, seed={s_idx}: RMSE={r:.2f} (max {r_hi:.3f}), "
                f"MAE={m:.2f} (min {m_lo:.3f}) -> min gap (MAE - RMSE) = {m_lo - r_hi:.3f}"
            )

print("\n" + "=" * 72)
print("B. JOINT DISTRIBUTION CONSISTENCY FOR n=10,000 ACCOUNTING FOR ROUNDING")
print("=" * 72)
# At n=10000, bivariate normal approx for (RMSE, MAE):
# E[RMSE] ~= 1, Var[RMSE] ~= 1/(2n)
# E[MAE] = sqrt(2/pi), Var[MAE] = (1 - 2/pi)/n
# Cov(RMSE, MAE) via delta method:
#   RMSE = sqrt(mean(X^2)) ~= 1 + (mean(X^2) - 1)/2
#   Cov(X^2, |X|) = E[|X|^3] - E[X^2]E[|X|] = 2*sqrt(2/pi) - sqrt(2/pi) = sqrt(2/pi)
#   So Cov(RMSE, MAE) ~= (1/2) * sqrt(2/pi) / n = 1 / (sqrt(2*pi) * n)
n = 10000
mu = np.array([1.0, math.sqrt(2 / math.pi)])
var_r = 1.0 / (2 * n)
var_m = (1.0 - 2.0 / math.pi) / n
cov_rm = 1.0 / (math.sqrt(2 * math.pi) * n)
cov = np.array([[var_r, cov_rm], [cov_rm, var_m]])
corr_rm = cov_rm / math.sqrt(var_r * var_m)
print(f"Analytical corr(RMSE, MAE) for N(0,1): {corr_rm:.6f}")

# For each seed at n=10000, find the closest point inside the rounding box [r-0.005, r+0.005] x [m-0.005, m+0.005]
# in Mahalanobis distance (chi2 with 2 df), and compute probability of landing in that rounding box!
inv_cov = np.linalg.inv(cov)
rv = stats.multivariate_normal(mean=mu, cov=cov)
for s_idx, (r, m) in enumerate(zip(*table1[10000]), 1):
    # Compute exact box probability via 2D normal CDF using grid integration (very accurate on 0.01x0.01)
    xs = np.linspace(r - 0.005, r + 0.005, 51)
    ys = np.linspace(m - 0.005, m + 0.005, 51)
    X, Y = np.meshgrid(xs, ys)
    pos = np.dstack((X, Y))
    dx = (xs[-1] - xs[0]) / (len(xs) - 1)
    dy = (ys[-1] - ys[0]) / (len(ys) - 1)
    p_box = float(np.sum(rv.pdf(pos)) * dx * dy)
    # Min Mahalanobis distance in box
    diff = pos - mu
    maha2 = np.einsum("ijk,kl,ijl->ij", diff, inv_cov, diff)
    min_maha = float(np.sqrt(np.min(maha2)))
    p_tail = float(1.0 - stats.chi2.cdf(np.min(maha2), df=2))
    print(f"  n=10000 seed {s_idx} ({r:.2f}, {m:.2f}): min Mahalanobis={min_maha:.2f}, tail p={p_tail:.4f}, box prob={p_box:.5f}")

print("\n" + "=" * 72)
print("C. EXACT COVERAGE ANALYSIS FOR n=100 'WITHIN 5%' CLAIM")
print("=" * 72)
for n in [100, 200, 300, 500, 541, 768, 1000]:
    p_exact = stats.chi2.cdf(n * 1.05**2, df=n) - stats.chi2.cdf(n * 0.95**2, df=n)
    p_round = stats.chi2.cdf(n * 1.055**2, df=n) - stats.chi2.cdf(n * 0.945**2, df=n)
    ci95 = (math.sqrt(stats.chi2.ppf(0.025, df=n) / n), math.sqrt(stats.chi2.ppf(0.975, df=n) / n))
    print(
        f"  n={n:>4d}: P(|RMSE-1|<=0.05)={p_exact:.4f}, "
        f"P(rounded in [0.95,1.05])={p_round:.4f}, "
        f"95% CI=[{ci95[0]:.4f}, {ci95[1]:.4f}]"
    )

# Also compute E[|RMSE - 1|] at n=100 via numerical integration of chi_100 / 10
def chi_rmse_pdf(r, n=100):
    # Y = n * r^2 ~ chi2_n, dy/dr = 2*n*r
    return stats.chi2.pdf(n * r**2, df=n) * 2 * n * r

grid = np.linspace(0.5, 1.5, 100001)
dr = grid[1] - grid[0]
e_abs_err_100 = float(np.sum(np.abs(grid - 1.0) * chi_rmse_pdf(grid, 100)) * dr)
p_gt_10pct_100 = float(1.0 - (stats.chi2.cdf(100 * 1.10**2, df=100) - stats.chi2.cdf(100 * 0.90**2, df=100)))
print(f"  At n=100: E[|RMSE - 1|] = {e_abs_err_100:.4f} ({100*e_abs_err_100:.2f}%), P(|RMSE-1|>0.10) = {p_gt_10pct_100:.4f}")

print("\n" + "=" * 72)
print("D. FOOTNOTE 1 FORMULA CHECK: SAMPLE SD vs STANDARD ERROR OF MEAN")
print("=" * 72)
# For e_i ~ N(0, sigma^2), sigma = 1:
# Sample SD: s = sqrt(1/(n-1) * sum((e_i - e_bar)^2)) -> converges to sigma = 1
# SE of mean: SEM = s / sqrt(n) = sqrt(1/(n*(n-1)) * sum((e_i - e_bar)^2)) -> converges to 0 as 1/sqrt(n)
rng = np.random.default_rng(123)
for n in [4, 10, 100, 1000]:
    e = rng.standard_normal(n)
    rmse = math.sqrt(np.mean(e**2))
    sample_sd = math.sqrt(np.sum((e - np.mean(e))**2) / (n - 1))
    sem = sample_sd / math.sqrt(n)
    print(f"  n={n:>4d}: RMSE={rmse:.4f}, Footnote1_formula(sample_sd)={sample_sd:.4f}, true_SEM={sem:.4f}, ratio={sample_sd/sem:.2f} (=sqrt({n}))")
