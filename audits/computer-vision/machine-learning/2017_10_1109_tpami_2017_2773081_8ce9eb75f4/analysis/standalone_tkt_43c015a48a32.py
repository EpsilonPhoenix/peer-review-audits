"""Equations (2)-(3), Section 3, p.4: sign of the distillation loss."""
import sympy as sp

q = sp.symbols("q", positive=True)
p1 = sp.Rational(7, 10)  # example p=(0.7, 0.3), q=(q, 1-q)
# H(p,q) = -sum p_i log q_i >= 0; Eq.(2) L_old = -H (p.4)
eq2 = p1 * sp.log(q) + (1 - p1) * sp.log(1 - q)  # = -H = +sum p log q
eq3 = -p1 * sp.log(q) - (1 - p1) * sp.log(1 - q)  # Eq.(3) as printed
print(f"Eq2 + Eq3 simplifies to: {sp.simplify(eq2 + eq3)}")
d2_eq2 = sp.diff(eq2, q, 2).subs(q, p1)
d2_eq3 = sp.diff(eq3, q, 2).subs(q, p1)
print(f"At q=p=0.7: Eq2'' = {float(d2_eq2):.4f} (maximum)")
print(f"At q=p=0.7: Eq3'' = {float(d2_eq3):.4f} (minimum)")
print("Eq.(2) should read L_old = H(y'_o, y_hat'_o), without the minus.")
print("Minimizing Eq.(2) literally maximizes cross-entropy (Fig.3, p.5).")
