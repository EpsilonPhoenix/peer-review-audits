import numpy as np

# Proposition 3 counterexample with K=0 and a non-binary treatment (hardcoded).
# D_{g,1}=0 for every group, so this isolates the binary-dose assumption.
D = np.array([
    [0, 1, 1, 1, 1],
    [0, 0, 2, 2, 2],
    [0, 0, 0, 1, 2],
    [0, 0, 0, 0, 0],
], dtype=float)
# Y_{g,t} = 10*g + t + phi(D_{g,t}), with phi(d) = d**2, g = 0..3, t = 1..5.
# phi(0)=0 and phi(1)=1, so for binary dose vectors phi(d)=d and the linear
# model in Proposition 3 holds with gamma=1. But phi(2)=4, not 2*1.
Y = np.array([
    [1, 3, 4, 5, 6],
    [11, 12, 17, 18, 19],
    [21, 22, 23, 25, 29],
    [31, 32, 33, 34, 35],
], dtype=float)
gamma = 1.0  # implied by dose 0 versus 1; Proposition 3 then predicts beta = 1

G, T = D.shape
rows = []
yy = []
for g in range(G):
    for t in range(T):
        x = np.zeros(G + (T - 1) + 1)
        x[g] = 1.0
        if t > 0:
            x[G + t - 1] = 1.0
        x[-1] = D[g, t]
        rows.append(x)
        yy.append(Y[g, t])
coef, *_ = np.linalg.lstsq(np.array(rows), np.array(yy), rcond=None)
beta_dl_0 = coef[-1]

print("baseline_treatments_D_g1=0,0,0,0")
print("phi_0=0 phi_1=1 phi_2=4 linear_prediction_at_dose_2=2")
print(f"beta_dl_0={beta_dl_0:.10f}")
print(f"proposition3_prediction_constant_gamma={gamma:.10f}")
print(f"difference_beta_minus_prediction={beta_dl_0 - gamma:.10f}")
