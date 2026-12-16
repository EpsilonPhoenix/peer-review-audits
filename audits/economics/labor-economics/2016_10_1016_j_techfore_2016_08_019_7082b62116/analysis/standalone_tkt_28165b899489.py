"""Eqs. (5)-(7), Section 4.2 p.36: GP regression, not classification."""
import math

import numpy as np
import sympy as sp

f, k = sp.symbols("f k", positive=True)
# Eq. (4) prior + Eq. (3) logistic likelihood, y=1 (p.35)
logp = -f**2 / (2 * k) - sp.log(1 + sp.exp(-f))
d3 = sp.simplify(sp.diff(logp, f, 3))
print(f"d3 log p(f|y=1)/df3 at f=1: {float(d3.subs(f, 1)):.6f}")
print("Nonzero => posterior is not Gaussian, contra Eq. (5) p.36.")

# Eqs. (6)-(7) at a training point: m = e_i'K K^-1 y, V as in Eq. (7)
K = np.array([[1.0, 0.5, 0.2], [0.5, 1.0, 0.3], [0.2, 0.3, 1.0]])
y = np.array([0.0, 1.0, 0.0])
Kinv = np.linalg.inv(K)
for i in range(3):
    m = K[i] @ Kinv @ y
    v = K[i, i] - K[i] @ Kinv @ K[:, i]
    p1 = 1.0 / (1.0 + math.exp(-m))
    print(f"train i={i} y={y[i]:.0f}: m={m:.4f} V={v:.2e} P(y=1)={p1:.4f}")

# Appendix cited probabilities (p.62, p.75; trace p. below) contradict 0.5000/0.7311
print("Appendix y=0: Physicians 0.0042, Waiters 0.94 (not 0.5000)")
print("Appendix y=1: Insurance Underwriters 0.99 (not 0.7311)")
print("Conclusion: Eqs. (6)-(7) collapse to m=y_i, V=0 at training points.")
