"""Figure 3/4 (pp. 280-282): worked kappa arithmetic and 95% CI."""
import math

# Figure 3 counts (p. 280): cells 147, 3, 10, 62; marginals 150/72, 157/65.
a, b, c, d = 147, 3, 10, 62
n = 222
po = (a + d) / n
t1 = 157 * 150 / n
t2 = 65 * 72 / n
pe = (t1 + t2) / n
kappa = (po - pe) / (1 - pe)
pe_printed = (108.08 + 21.08) / n
k_printed = (0.94 - 0.57) / (1 - 0.57)
print(f"Term1 (157*150)/222={t1:.6f} (Figure 4 prints 108.08)")
print(f"Exact Pr(e)={pe:.6f} -> 0.57; printed terms give {pe_printed:.6f} -> 0.58")
print(f"Exact kappa={kappa:.6f} -> 0.86 (paper prints 0.85)")
print(f"Printed (.94-.57)/(1-.57)={k_printed:.6f} -> 0.86 (paper prints .85)")
# Fleiss-Cohen-Everitt (1969) asymptotic SE from Figure 3 proportions.
P = [[a / n, b / n], [c / n, d / n]]
rp = [P[0][0] + P[0][1], P[1][0] + P[1][1]]
cp = [P[0][0] + P[1][0], P[0][1] + P[1][1]]
A = sum(P[i][i] * (1 - (rp[i] + cp[i]) * (1 - kappa)) ** 2 for i in range(2))
B = (1 - kappa) ** 2 * sum(
    P[i][j] * (cp[i] + rp[j]) ** 2
    for i in range(2) for j in range(2) if i != j)
C = (kappa - pe * (1 - kappa)) ** 2
se = math.sqrt((A + B - C) / (n * (1 - pe) ** 2))
lo, hi = kappa - 1.96 * se, kappa + 1.96 * se
print(f"Exact SE={se:.6f}; 95% CI=[{lo:.4f}, {hi:.4f}] -> 0.79 to 0.94")
print("Paper CI (p. 281): [0.77748, 0.92252] -> 0.78 to 0.92")
print(f"SE denom 222*(1-.57)^2={222 * (1 - .57) ** 2:.4f} (paper: 41.04)")
assert abs(t1 - 106.081081) < 1e-5 and abs(pe - 0.572803) < 1e-5
assert abs(k_printed - 0.860465) < 1e-5 and abs(kappa - 0.862924) < 1e-5
assert abs(se - 0.036749) < 1e-5
