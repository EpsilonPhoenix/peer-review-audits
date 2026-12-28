from scipy import stats

# Table 3(b) east and central Amazonia raw recruitment: t = 1.91, p = 0.07, d.f. = 6
p_df6 = 2 * stats.t.sf(1.91, 6)
p_df16 = 2 * stats.t.sf(1.91, 16)
print(f"E&C raw recruitment: t=1.91, df=6 -> p={p_df6:.4f} (reported p=0.07; diff={p_df6-0.07:.4f})")
print(f"If typo df=16 (likely Welch df with n1=10, n2=14): p={p_df16:.4f}")
# Verify Wilcoxon false positives (Z denotes signed-rank W statistic)
for label, W, n, p_rep in [("poorer mort", 365, 31, 0.023), ("seasonal mort", 763, 45, 0.006)]:
    mu = n * (n + 1) / 4
    sd = (n * (n + 1) * (2 * n + 1) / 24) ** 0.5
    p_w = 2 * stats.norm.sf(abs((W - mu) / sd))
    print(f"Wilcoxon {label}: W={W}, n={n}, approx p={p_w:.4f} (reported {p_rep})")
