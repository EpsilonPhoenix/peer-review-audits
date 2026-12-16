"""Verify Ticket 2: Exact chi-square sampling distribution of RMSE at n=100 vs 'within 5%' claim."""

import math
import numpy as np
import scipy.stats as stats

n = 100
# For e_1, ..., e_n ~ i.i.d. N(0, 1), n * RMSE^2 ~ chi2(df=n)
p_within_5pct = float(stats.chi2.cdf(n * 1.05**2, df=n) - stats.chi2.cdf(n * 0.95**2, df=n))
p_within_5pct_rounded = float(stats.chi2.cdf(n * 1.055**2, df=n) - stats.chi2.cdf(n * 0.945**2, df=n))
ci95_lo = math.sqrt(float(stats.chi2.ppf(0.025, df=n)) / n)
ci95_hi = math.sqrt(float(stats.chi2.ppf(0.975, df=n)) / n)
p_gt_10pct = float(1.0 - (stats.chi2.cdf(n * 1.10**2, df=n) - stats.chi2.cdf(n * 0.90**2, df=n)))

# Exact E[|RMSE - 1|] at n=100 by numerical integration
grid = np.linspace(0.5, 1.5, 100001)
pdf = stats.chi2.pdf(n * grid**2, df=n) * 2 * n * grid
e_abs_err = float(np.sum(np.abs(grid - 1.0) * pdf) * (grid[1] - grid[0]))

# Minimum n for 90% and 95% probability that |RMSE - 1| <= 0.05
n_90 = next(k for k in range(100, 2000) if stats.chi2.cdf(k * 1.05**2, df=k) - stats.chi2.cdf(k * 0.95**2, df=k) >= 0.90)
n_95 = next(k for k in range(100, 2000) if stats.chi2.cdf(k * 1.05**2, df=k) - stats.chi2.cdf(k * 0.95**2, df=k) >= 0.95)

print(
    f"At n={n}: P(|RMSE-1|<=0.05)={p_within_5pct:.4f} (fail={1 - p_within_5pct:.4f}); "
    f"rounded P(RMSE in [0.945,1.055))={p_within_5pct_rounded:.4f}; "
    f"95% CI=[{ci95_lo:.4f}, {ci95_hi:.4f}]; E[|RMSE-1|]={e_abs_err:.4f}; "
    f"P(|RMSE-1|>0.10)={p_gt_10pct:.4f}."
)
print(
    f"Probability all 5 seeds at n=100 fall in [0.95, 1.05]: exact={p_within_5pct**5:.4f}, "
    f"rounded={p_within_5pct_rounded**5:.4f}."
)
print(f"Minimum n for P(|RMSE-1|<=0.05) >= 0.90: n={n_90}; >= 0.95: n={n_95}.")
