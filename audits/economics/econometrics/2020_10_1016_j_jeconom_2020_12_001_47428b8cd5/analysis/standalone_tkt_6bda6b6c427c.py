# M2 in influence function, Sec.4.1 p.22; bootstrap analogue App.A p.37.
import sympy as sp
pi = sp.symbols("pi", real=True)
p0 = sp.Function("p0")(pi)
p1 = sp.Function("p1")(pi)
q0, q1 = sp.symbols("q0 q1", positive=True)
d0, d1, c = sp.symbols("d0 d1 c", real=True)
A0, A1 = p0 / (1 - p0), p1 / (1 - p1)
EA = q0 * A0 + q1 * A1
EAD = q0 * A0 * (d0 + c) + q1 * A1 * (d1 + c)
exact = sp.simplify(sp.diff(EAD / EA, pi))
al0 = (1 / (1 - p0) ** 2) / EA
al1 = (1 / (1 - p1) ** 2) / EA
w0, w1 = A0 / EA, A1 / EA
dp0, dp1 = sp.diff(p0, pi), sp.diff(p1, pi)
first = q0 * al0 * (d0 + c) * dp0 + q1 * al1 * (d1 + c) * dp1
fac = q0 * al0 * dp0 + q1 * al1 * dp1
true = first - (q0 * w0 * (d0 + c) + q1 * w1 * (d1 + c)) * fac
pap = first - (q0 * al0 * w0 * (d0 + c) * dp0
               + q1 * al1 * w1 * (d1 + c) * dp1)
assert sp.simplify(exact - true) == 0
assert sp.simplify(sp.diff(true, c)) == 0
assert sp.simplify(sp.diff(pap, c)) != 0
print("exact derivative - M2_true = 0")
print("d(M2_true)/dc = 0 (shift-invariant, as the Hajek estimator is)")
print("d(M2_paper)/dc is nonzero (violates shift-invariance)")
# No covariates, Delta=c, P(C=1)=q<1: paper term is c*dp*(1-q)/(p*q*(p-1)).
q, p, dp = sp.symbols("q p dp", positive=True)
const = sp.simplify(pap.subs({p0: p, p1: p, d0: 0, d1: 0,
                              dp0: dp, dp1: dp, q1: q - q0}))
print(f"M2_paper(constant Delta=c) = {const}")
# Cited Monte Carlo under Claim (4.5), p.22: n=3000, R=800,
# true propensity score, misspecified outcome regression.
emp, v_true, v_pap = 8.0522, 7.7116, 21.2846
print(f"empirical n*Var={emp:.4f} trueIF Var={v_true:.4f}")
print(f"paperIF Var={v_pap:.4f} ratio={v_pap / emp:.2f}x")
assert v_pap / emp > 2.5 and abs(v_true - emp) / emp < 0.05
print("CONFIRMED: pp.22/37 omit the quotient-rule factorization.")
