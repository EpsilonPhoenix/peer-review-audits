# Section 2, p. 1248: 'within 5%' claim at n >= 100, SE = 1.
# Model (Sec. 2): n * RMSE^2 ~ chi^2_n for i.i.d. N(0, 1) errors.
import numpy as np
from scipy.integrate import quad
from scipy.stats import chi2


def cov(n, tol):
    lo, hi = n * (1 - tol) ** 2, n * (1 + tol) ** 2
    return chi2.cdf(hi, n) - chi2.cdf(lo, n)


n = 100
p_exact = cov(n, 0.05)
p_round = chi2.cdf(n * 1.055**2, n) - chi2.cdf(n * 0.945**2, n)
lo = np.sqrt(chi2.ppf(0.025, n) / n)
hi = np.sqrt(chi2.ppf(0.975, n) / n)
f = lambda x: abs(np.sqrt(x / n) - 1) * chi2.pdf(x, n)  # noqa: E731
e_abs = quad(f, 0, np.inf)[0]
p_gt10 = 1 - cov(n, 0.10)
n90 = next(m for m in range(n, 5000) if cov(m, 0.05) >= 0.90)
n95 = next(m for m in range(n, 5000) if cov(m, 0.05) >= 0.95)
print(f"n=100: P(|RMSE-1|<=0.05)={p_exact:.4f} (fail {1 - p_exact:.1%})")
print(f"rounded [0.945,1.055) coverage={p_round:.4f}")
print(f"95% interval=[{lo:.4f}, {hi:.4f}]; E|RMSE-1|={e_abs:.4f}")
print(f"P(|RMSE-1|>0.10)={p_gt10:.4f}")
print(f"n for 90% within 5%: {n90}; for 95%: {n95}")
print(f"all 5 Table 1 seeds within 5% by chance: {p_exact**5:.4f}")
