# Standalone verification of Table 3 OLS fit statistics (N = 187)
N = 187
models = [
    ("Model 1", 4, 0.148, 0.115, 4.720),  # text reports F = 4.750
    ("Model 2", 8, 0.164, 0.131, 5.007),
    ("Model 3", 8, 0.168, 0.135, 5.146),
    ("Model 4", 8, 0.164, 0.131, 5.000),
    ("Model 5", 8, 0.163, 0.130, 4.972),
    ("Model 6", 8, 0.165, 0.132, 5.008),
]

print("Table 3 OLS fit-statistic audit (N = 187):")
for name, k_tab, r2, adj_rep, f_rep in models:
    adj_k = 1.0 - (1.0 - r2) * (N - 1) / (N - k_tab - 1)
    f_k = (r2 / k_tab) / ((1.0 - r2) / (N - k_tab - 1))
    k_adj = N - 1 - (1.0 - r2) * (N - 1) / (1.0 - adj_rep)
    k_f = r2 * (N - 1) / (f_rep * (1.0 - r2) + r2)
    print(f"{name} (k={k_tab}): R2={r2:.3f}, AdjR2 rep={adj_rep:.3f} vs calc={adj_k:.3f} (imp_k={k_adj:.2f}) | F rep={f_rep:.3f} vs calc={f_k:.3f} (imp_k={k_f:.2f})")

# Minimum partial R2 required for a single predictor with p < 0.01 (|t| >= 2.604, df = 178)
df = N - 8 - 1
t_crit_01 = 2.604
min_dr2 = (t_crit_01**2) * (1.0 - 0.168) / (df + t_crit_01**2)
print(f"\nMin partial R2 for p < 0.01 (df={df}, |t|>={t_crit_01}): {min_dr2:.4f}")
print(f"Reported R2 change M2->M3 (add FCM*HSK=0.261**, drop AC=0.041 n.s.): {0.168 - 0.164:+.3f}")
print(f"Reported R2 change M2->M5 (add ICM*HSK=0.322**, drop AC=0.041 n.s.): {0.163 - 0.164:+.3f}")
print(f"Model 1 F discrepancy: text = 4.750 vs Table 3 = 4.720 vs OLS(k=4) = {(0.148/4)/((1-0.148)/(N-5)):.3f} vs OLS(k=7) = {(0.148/7)/((1-0.148)/(N-8)):.3f}")
