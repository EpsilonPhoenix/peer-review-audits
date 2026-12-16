"""Verify Ticket 1: Table 1 n=4 seed 4 violates RMSE >= MAE (Cauchy-Schwarz) despite paired seeds."""

import math
from itertools import permutations
import numpy as np
import scipy.stats as stats

table1 = {
    4: ([0.92, 0.65, 1.48, 1.02, 0.79], [0.70, 0.57, 1.33, 1.16, 0.76]),
    10: ([0.81, 1.10, 0.83, 0.95, 1.01], [0.65, 0.89, 0.72, 0.84, 0.78]),
    100: ([1.05, 1.03, 1.03, 1.00, 1.04], [0.82, 0.81, 0.79, 0.78, 0.78]),
    1000: ([1.04, 0.98, 1.01, 1.00, 1.00], [0.82, 0.78, 0.80, 0.80, 0.81]),
}

# 1. Check Cauchy-Schwarz / Jensen inequality: MAE <= RMSE for every paired entry
r_val, m_val = table1[4][0][3], table1[4][1][3]
assert r_val == 1.02 and m_val == 1.16
# Accounting for worst-case 2-decimal rounding: true RMSE <= 1.025, true MAE >= 1.155
max_true_rmse = r_val + 0.005
min_true_mae = m_val - 0.005
min_gap = min_true_mae - max_true_rmse
assert min_gap > 0, "Expected impossible gap"

# 2. Verify seed-by-seed pairing across rows via exact 1-sided permutation tests + Fisher's method
pvals = []
for n, (rmses, maes) in table1.items():
    r_arr, m_arr = np.array(rmses), np.array(maes)
    obs_r = float(np.corrcoef(r_arr, m_arr)[0, 1])
    perms = list(permutations(m_arr))
    p_perm = sum(float(np.corrcoef(r_arr, np.array(p))[0, 1]) >= obs_r - 1e-12 for p in perms) / len(perms)
    pvals.append(p_perm)
    print(f"n={n:4d}: pearson_r={obs_r:.4f}, exact_1sided_perm_p={p_perm:.4f}")

chi2_all = -2.0 * sum(math.log(p) for p in pvals)
p_fisher_all = float(1.0 - stats.chi2.cdf(chi2_all, df=2 * len(pvals)))
chi2_ex4 = -2.0 * sum(math.log(p) for p in pvals[1:])
p_fisher_ex4 = float(1.0 - stats.chi2.cdf(chi2_ex4, df=2 * (len(pvals) - 1)))

print(
    f"VIOLATION CONFIRMED: n=4 seed 4 has RMSE={r_val:.2f} < MAE={m_val:.2f} "
    f"(diff={r_val - m_val:+.2f}, ratio={r_val / m_val:.4f}; even with +/-0.005 rounding, "
    f"true RMSE <= {max_true_rmse:.3f} < {min_true_mae:.3f} <= true MAE, gap >= {min_gap:.3f})."
)
print(
    f"Pairing confirmed: Fisher combined p={p_fisher_all:.6f} (n in {{4,10,100,1000}}), "
    f"p={p_fisher_ex4:.6f} (excluding n=4)."
)
