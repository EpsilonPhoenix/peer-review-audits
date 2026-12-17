import numpy as np

# Table 1 example (Section 3.3): unit A treated at t=2, unit B at t=3, periods 1..3, beta_1 = 0.
# Specific numbers satisfying Table 1: alpha_A=2, alpha_B=5, beta=(0,3,7),
# tau_A2=4, tau_A3=9, tau_B3=6. Expected outcomes are therefore:
alpha = {"A": 2.0, "B": 5.0}
beta = {1: 0.0, 2: 3.0, 3: 7.0}
tau = {("A", 2): 4.0, ("A", 3): 9.0, ("B", 3): 6.0}
Y = {}
for i in ["A", "B"]:
    for t in [1, 2, 3]:
        Y[(i, t)] = alpha[i] + beta[t] + tau.get((i, t), 0.0)
print("Expected outcomes from Table 1:", Y)

# OLS static regression Y_it = alpha_i + beta_t + tau_static * D_it (fit directly).
obs = [("A", 1), ("A", 2), ("A", 3), ("B", 1), ("B", 2), ("B", 3)]
rows = []
y = []
for i, t in obs:
    d = 1.0 if (i, t) in tau else 0.0
    # columns: alpha_A, alpha_B, beta_2, beta_3 (beta_1 normalized to 0), D
    rows.append([1.0 if i == "A" else 0.0, 1.0 if i == "B" else 0.0,
                 1.0 if t == 2 else 0.0, 1.0 if t == 3 else 0.0, d])
    y.append(Y[(i, t)])
coef, *_ = np.linalg.lstsq(np.array(rows), np.array(y), rcond=None)
ols_static = coef[-1]
prop3_estimand = tau[("A", 2)] + 0.5 * tau[("B", 3)] - 0.5 * tau[("A", 3)]
printed = (Y[("B", 2)] - Y[("A", 2)]) - 0.5 * (Y[("B", 1)] - Y[("A", 1)]) - 0.5 * (Y[("B", 3)] - Y[("A", 3)])
print(f"OLS static coefficient: {ols_static:.4f}")
print(f"Proposition 3 estimand tau_A2 + 0.5*tau_B3 - 0.5*tau_A3: {prop3_estimand:.4f}")
print(f"Formula printed in text (YB2-YA2) - 0.5*(YB1-YA1) - 0.5*(YB3-YA3): {printed:.4f}")
print(f"Printed formula equals negative of OLS: {abs(printed + ols_static) < 1e-9}")

# Homogeneous-effects check: every treated effect equals 10, alpha=beta=0.
Yh = {("A", 1): 0.0, ("A", 2): 10.0, ("A", 3): 10.0, ("B", 1): 0.0, ("B", 2): 0.0, ("B", 3): 10.0}
printed_h = (Yh[("B", 2)] - Yh[("A", 2)]) - 0.5 * (Yh[("B", 1)] - Yh[("A", 1)]) - 0.5 * (Yh[("B", 3)] - Yh[("A", 3)])
print(f"Homogeneous tau=10 case, printed formula: {printed_h:.4f} (correct static OLS value is 10.0000)")
