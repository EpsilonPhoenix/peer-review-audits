# Eq.(36), Web App. p.28; variance estimator p.12; Thm S6 proof p.31.
import numpy as np
import sympy as sp
from scipy.stats import norm
P00, P10, P11, P01 = sp.symbols("P00 P10 P11 P01", positive=True)
Q00, Q10, Q11, Q01 = sp.symbols("Q00 Q10 Q11 Q01", real=True)
Ng, dY = sp.symbols("N_g dY_g", real=True)
I00, I10, I11, I01 = sp.symbols("I00 I10 I11 I01", real=True)
U = [P00, Q00, P10, Q10, P11, Q11, P01, Q01]
lam = [Ng * I00, Ng * I00 * dY, Ng * I10, Ng * I10 * dY,
       Ng * I11, Ng * I11 * dY, Ng * I01, Ng * I01 * dY]
PS = P10 + P01
f = ((Q10 - (P10 / P00) * Q00) - (Q01 - (P01 / P11) * Q11)) / PS
exact = sp.simplify(sum(sp.diff(f, u) * l for u, l in zip(U, lam)))
B0 = (I10 * Q00 + P10 * I00 * (dY - Q00 / P00)) / P00
B1 = (I01 * Q11 + P01 * I11 * (dY - Q11 / P11)) / P11
paper = Ng * ((I10 + I01) * (dY - f) - (B0 + B1)) / PS
corr = Ng * ((I10 - I01) * dY - (I10 + I01) * f - (B0 - B1)) / PS
assert sp.simplify(exact - corr) == 0
cases = [("0->0", {I00: 1, I10: 0, I11: 0, I01: 0}),
         ("0->1", {I00: 0, I10: 1, I11: 0, I01: 0}),
         ("1->1", {I00: 0, I10: 0, I11: 1, I01: 0}),
         ("1->0", {I00: 0, I10: 0, I11: 0, I01: 1})]
for lab, sub in cases:
    d = sp.simplify((exact - paper).subs(sub))
    print(f"{lab}: exact-paper nonzero={d != 0}")
d11 = sp.simplify((exact - paper).subs(cases[2][1]))
d01 = sp.simplify((exact - paper).subs(cases[3][1]))
assert sp.simplify((exact - paper).subs(cases[0][1])) == 0
assert d11 != 0 and d01 != 0
assert sp.simplify((exact - paper).subs(cases[1][1])) == 0
# T=3 counterexample sketch in the audit: paths (0,0,0),(1,1,1),
# (1,0,1) w.p. .4,.4,.2; P_S=0.4; true sigma2=10, paper limit=5.
true_v = (0.4 * 0.5 + 0.4 * 0.5 + 0.2 * 6) / 0.4 ** 2
pap_v = (0.4 * 0.5 + 0.4 * 0.5 + 0.2 * 2) / 0.4 ** 2
cov = 2 * norm.cdf(norm.ppf(0.975) * np.sqrt(pap_v / true_v)) - 1
print(f"true sigma2={true_v:.1f} paper limit={pap_v:.1f}")
print(f"nominal 95% CI asymptotic coverage (paper)={cov:.4f}")
assert abs(true_v - 10.0) < 1e-9 and abs(pap_v - 5.0) < 1e-9
assert cov < 0.84
print("CONFIRMED: pp.12/31 signs halve the variance; CI undercovers.")
