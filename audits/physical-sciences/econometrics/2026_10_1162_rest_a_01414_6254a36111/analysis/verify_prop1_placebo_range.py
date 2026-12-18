import numpy as np

# Proposition 1 example (hardcoded): G=3 groups, T=7 periods, common first
# treated period F=4, intensities I = (0, 1, 3).
I = np.array([0.0, 1.0, 3.0])
F = 4
T = 7
G = 3
# Expected outcomes Y_{g,t} = 10*g + (t-1) + I_g for t >= F, and
# Y_{g,t} = 10*g + (t-1) for t < F. Thus delta_{g,l}/I_g = 1 for treated
# groups and every post-treatment coefficient should equal 1.
Y = np.array([
    [0, 1, 2, 3, 4, 5, 6],
    [10, 11, 12, 14, 15, 16, 17],
    [20, 21, 22, 26, 27, 28, 29],
], dtype=float)

# Regression 1 regressors are I_g * 1{t = F-1+l} for l != 0.
lvals = [l for l in range(-F + 2, T - F + 2) if l != 0]
rows = []
yy = []
for g in range(G):
    for t in range(T):
        x = np.zeros(G + (T - 1) + len(lvals))
        x[g] = 1.0
        if t > 0:
            x[G + t - 1] = 1.0
        for j, l in enumerate(lvals):
            if t + 1 == F - 1 + l:
                x[G + (T - 1) + j] = I[g]
        rows.append(x)
        yy.append(Y[g, t])
coef, *_ = np.linalg.lstsq(np.array(rows), np.array(yy), rcond=None)
beta = dict(zip(lvals, coef[G + (T - 1):]))

print(f"F={F} positive_range_in_interpretation=1_to_{F-2}")
print(f"beta_fe_1={beta[1]:.10f}")
print(f"beta_fe_2={beta[2]:.10f}")
print(f"beta_fe_minus1={beta[-1]:.10f}")
print(f"beta_fe_minus2={beta[-2]:.10f}")
