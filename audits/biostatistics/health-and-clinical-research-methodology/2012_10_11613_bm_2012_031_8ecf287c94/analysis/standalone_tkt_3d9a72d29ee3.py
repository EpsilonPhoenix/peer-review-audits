"""p. 281 SE formula vs Fleiss-Cohen-Everitt (1969), independent raters."""
import sympy as sp

q, n = sp.symbols("q n", positive=True)
po = q**2 + (1 - q) ** 2
pe = po  # independence, so kappa = 0
var_mc = sp.simplify(po * (1 - po) / (n * (1 - pe) ** 2))
p = [q, 1 - q]
P = [[p[i] * p[j] for j in range(2)] for i in range(2)]
A = sum(P[i][i] * (1 - 2 * p[i]) ** 2 for i in range(2))
B = sum(
    P[i][j] * (p[i] + p[j]) ** 2
    for i in range(2) for j in range(2) if i != j)
C = pe**2
var_fce = sp.simplify((A + B - C) / (n * (1 - pe) ** 2))
print(f"Var prescribed (p.281) = {var_mc}")
print(f"Var Fleiss-Cohen-Everitt = {var_fce}")
print(f"Ratio = {sp.simplify(var_mc / var_fce)} -> inf as q -> 0 or 1")


def ses(qq, nn):
    po_v = qq**2 + (1 - qq) ** 2
    v_mc = po_v * (1 - po_v) / (nn * (1 - po_v) ** 2)
    return sp.sqrt(v_mc), 1 / sp.sqrt(nn)


for qq in (0.90, 0.95, 0.99):
    s_mc, s_fce = ses(qq, 200)
    ratio = float(s_mc / s_fce)
    print(f"q={qq:.2f}, n=200: SE prescribed={float(s_mc):.4f}, "
          f"SE correct={float(s_fce):.4f}, inflation={ratio:.2f}x")
assert sp.simplify(var_fce - 1 / n) == 0
s_mc, s_fce = ses(0.90, 200)
assert abs(float(s_mc) - 0.1509) < 5e-4
assert abs(float(s_mc / s_fce) - 2.13) < 0.01
