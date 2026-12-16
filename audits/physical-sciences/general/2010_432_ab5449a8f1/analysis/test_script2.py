import math
from scipy import stats
# Table 3, Section 6.3: mean accuracy +/- SD across the 5 merged folds.
# No pre-training: NReLU 0.7925 +/- 0.0173, Binary 0.7768 +/- 0.0070.
# Pre-trained:     NReLU 0.8073 +/- 0.0134, Binary 0.7777 +/- 0.0109.
rows = [("No", 0.7925, 0.0173, 0.7768, 0.0070), ("Yes", 0.8073, 0.0134, 0.7777, 0.0109)]
n = 5
for label, mn, sn, mb, sb in rows:
    diff = mn - mb
    se = math.sqrt(sn**2 / n + sb**2 / n)
    df = (sn**2 / n + sb**2 / n) ** 2 / ((sn**2 / n) ** 2 / (n - 1) + (sb**2 / n) ** 2 / (n - 1))
    t = diff / se
    p = 2 * stats.t.sf(abs(t), df)
    crit = stats.t.ppf(0.975, df)
    print(f"{label}: diff={diff:.4f} Welch_t={t:.3f} df={df:.2f} p={p:.4f} 95%_CI=({diff - crit * se:.4f}, {diff + crit * se:.4f})")
    ts = []
    for rho in (-1.0, 1.0):
        sd_diff = math.sqrt(sn**2 + sb**2 - 2 * rho * sn * sb)
        ts.append(diff / (sd_diff / math.sqrt(n)))
    print(f"{label}: paired_t_range_rho[-1,1]=({min(ts):.3f}, {max(ts):.3f})")
