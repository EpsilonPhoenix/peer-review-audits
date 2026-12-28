import numpy as np

# Table 4 (OLS) vs Table 5 (2SLS) main CSR contracting coefficients & SEs (pp. 39-40)
cols = ["LT-idx", "TobinQ", "KLD", "KLD_env", "KLD_emp", "logTRI", "Green", "Poll", "Renew"]
b_ols = np.array([0.012, 0.062, 0.208, 0.130, 0.079, -0.087, 0.028, 0.018, 0.010])
b_2sls = np.array([0.012, 0.062, 0.211, 0.129, 0.082, -0.087, 0.028, 0.018, 0.010])
se_ols = np.array([0.004, 0.031, 0.109, 0.061, 0.079, 0.024, 0.012, 0.010, 0.016])
se_2sls = np.array([0.005, 0.034, 0.122, 0.065, 0.090, 0.042, 0.013, 0.011, 0.024])
r2_ols = np.array([0.53, 0.87, 0.84, 0.79, 0.79, 0.93, 0.84, 0.81, 0.60])
r2_2sls = np.array([0.53, 0.87, 0.84, 0.79, 0.79, 0.93, 0.84, 0.81, 0.60])

# Control SE anomaly: ROA SE in Tobin's Q (col 2), Size SE in Green patents (col 7)
roa_se_ols, roa_se_2sls = 1.375, 0.609
size_se_ols, size_se_2sls = 0.032, 0.016

# Table 7 (OLS vs 2SLS share of CSR comp, p. 42)
t7_ols = np.array([0.173, 1.090, 4.115, 3.537, 0.578, -0.920, 0.733, 0.488, 0.244])
t7_2sls = np.array([0.175, 1.084, 4.188, 3.526, 0.662, -0.920, 0.736, 0.491, 0.245])

print(f"T4 vs T5 coef corr: {np.corrcoef(b_ols, b_2sls)[0,1]:.6f}")
print(f"T4 vs T5 max abs diff: {np.max(np.abs(b_ols - b_2sls)):.4f}")
print(f"T4 vs T5 exact matches (3 dp): {int(np.sum(b_ols == b_2sls))}/9")
print(f"T4 vs T5 R2 exact matches (2 dp): {int(np.sum(r2_ols == r2_2sls))}/9")
print(f"T4 vs T5 SE_2SLS/SE_OLS min={np.min(se_2sls/se_ols):.2f} median={np.median(se_2sls/se_ols):.2f} max={np.max(se_2sls/se_ols):.2f}")
print(f"ROA SE ratio (col 2, 2SLS/OLS): {roa_se_2sls/roa_se_ols:.2f} (1.375 -> 0.609)")
print(f"Size SE ratio (col 7, 2SLS/OLS): {size_se_2sls/size_se_ols:.2f} (0.032 -> 0.016)")
print(f"T7 coef corr: {np.corrcoef(t7_ols, t7_2sls)[0,1]:.6f}, max rel diff: {np.max(np.abs(t7_ols-t7_2sls)/np.maximum(np.abs(t7_ols),1e-9)):.3f}")
