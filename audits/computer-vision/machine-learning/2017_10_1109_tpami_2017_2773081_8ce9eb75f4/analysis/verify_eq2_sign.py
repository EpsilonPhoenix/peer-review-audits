"""Verify sign contradiction between Equation (2) and Equation (3) using SymPy."""
import sympy as sp

p1, p2, q1, q2 = sp.symbols("p1 p2 q1 q2", positive=True)
# Standard cross-entropy: H(p, q) = -sum_i p_i log q_i >= 0
H_pq = -(p1 * sp.log(q1) + p2 * sp.log(q2))

eq2_literal = -H_pq                                # Eq. (2): L_old = -H(y'_o, y_hat'_o)
eq3_literal = -(p1 * sp.log(q1) + p2 * sp.log(q2)) # Eq. (3): -sum y'_o^(i) log y_hat'_o^(i)

assert sp.simplify(eq2_literal + eq3_literal) == 0, "Eq. (2) is the exact negation of Eq. (3)"

# Verify Eq. (3) is minimized at q = p while Eq. (2) is maximized at q = p
q = sp.Symbol("q", positive=True)
p_val = sp.Rational(7, 10)
L3 = -(p_val * sp.log(q) + (1 - p_val) * sp.log(1 - q))
L2 = -L3

q_star = sp.solve(sp.diff(L3, q), q)[0]
d2_L3 = float(sp.diff(L3, q, 2).subs(q, q_star))
d2_L2 = float(sp.diff(L2, q, 2).subs(q, q_star))

# Also verify Eq. (4) temperature scaling algebra matches softmax(z/T)
z1, z2, z3, T = sp.symbols("z1 z2 z3 T", real=True, positive=True)
Z = sp.exp(z1) + sp.exp(z2) + sp.exp(z3)
y1, y2, y3 = sp.exp(z1) / Z, sp.exp(z2) / Z, sp.exp(z3) / Z
eq4_y1 = (y1 ** (1 / T)) / (y1 ** (1 / T) + y2 ** (1 / T) + y3 ** (1 / T))
softmax_T = sp.exp(z1 / T) / (sp.exp(z1 / T) + sp.exp(z2 / T) + sp.exp(z3 / T))
assert sp.simplify(eq4_y1 - softmax_T) == 0

print(f"Eq. (2) literal (-H): {eq2_literal}")
print(f"Eq. (3) literal:      {eq3_literal}")
print(f"At q* = p = {q_star}: d2(Eq.3)/dq2 = {d2_L3:.4f} > 0 (minimum); d2(Eq.2)/dq2 = {d2_L2:.4f} < 0 (maximum)")
print("Eq. (4) temperature scaling == softmax(z/T): verified symbolically (diff == 0).")
assert d2_L3 > 0 and d2_L2 < 0
