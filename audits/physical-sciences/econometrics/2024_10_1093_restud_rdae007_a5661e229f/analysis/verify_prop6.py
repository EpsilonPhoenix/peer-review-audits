import numpy as np

# Paper's own footnote-20 example: Table 1 extended to t=4 (A treated at t=2, B at t=3).
# Untreated observations are A1, B1, B2. Their expectations in parameters
# [alpha_A, alpha_B, beta_1, beta_2, beta_3, beta_4] are the rows of U.
U = np.array([
    [1, 0, 1, 0, 0, 0],  # A1: alpha_A + beta_1
    [0, 1, 1, 0, 0, 0],  # B1: alpha_B + beta_1
    [0, 1, 0, 1, 0, 0],  # B2: alpha_B + beta_2
], dtype=float)

# A linear estimator c1*A1 + c2*B1 + c3*B2 is unbiased for a target parameter
# combination tgt only if c @ U == tgt exactly. Check the best possible fit.
targets = {
    "E[Y_A4(0)] = alpha_A + beta_4": np.array([1, 0, 0, 0, 0, 1], dtype=float),
    "E[Y_B4(0)] = alpha_B + beta_4": np.array([0, 1, 0, 0, 0, 1], dtype=float),
    "difference part alpha_A - alpha_B": np.array([1, -1, 0, 0, 0, 0], dtype=float),
}
for name, tgt in targets.items():
    c, *_ = np.linalg.lstsq(U.T, tgt, rcond=None)
    resid = float(np.max(np.abs(U.T @ c - tgt)))
    print(f"{name}: smallest possible max coefficient mismatch = {resid:.4f} -> "
          f"{'exists' if resid < 1e-9 else 'NO unbiased linear estimator from untreated observations'}")

# But the difference tau_A4 - tau_B4 IS identified by (YA4-YB4) - (YA1-YB1).
# Numeric check with alpha_A=2, alpha_B=5, beta=(0,3,7,11), tau_A4=13, tau_B4=6 (diff=7):
YA4 = 2 + 11 + 13
YB4 = 5 + 11 + 6
YA1 = 2 + 0
YB1 = 5 + 0
est = (YA4 - YB4) - (YA1 - YB1)
print(f"Difference estimator (YA4-YB4)-(YA1-YB1) = {est} vs true tau_A4-tau_B4 = 7")
print("Conclusion: aggregate difference is identified and unbiased, but no individually")
print("unbiased imputation of E[Y_A4(0)] or E[Y_B4(0)] from untreated data exists,")
print("so Proposition 6 Step 1 cannot be carried out as stated for this estimand.")
