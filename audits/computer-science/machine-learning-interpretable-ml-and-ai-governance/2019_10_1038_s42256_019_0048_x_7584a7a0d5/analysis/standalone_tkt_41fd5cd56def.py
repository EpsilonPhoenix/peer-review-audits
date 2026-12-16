# Rudin (2019) p.12, Challenge #2: displayed RiskSLIM objective.
# As written it has no labels y_i; Figure 4 needs b_0=-1 (p.12).
import math
import numpy as np
import sympy as sp

bk, rest = sp.symbols("bk rest", real=True)
xp = sp.Symbol("xp", positive=True)
loss = sp.log(1 + sp.exp(-(rest + bk * xp)))
deriv = sp.simplify(sp.diff(loss, bk))
target = -xp / (sp.exp(bk * xp + rest) + 1)
assert deriv.equals(target) and deriv.is_negative is True
print(f"derivative = {deriv} (<0 for x>0)")

rng = np.random.default_rng(0)
n = 500
priors = rng.integers(0, 8, size=n)
age = rng.integers(18, 60, size=n)
X = np.column_stack([
    (priors >= 2).astype(float),
    (priors >= 5).astype(float),
    rng.integers(0, 2, size=n).astype(float),
    ((age >= 18) & (age <= 24)).astype(float),
    (age >= 40).astype(float),
])


def obj(b, lam=0.01):
    b = np.asarray(b, dtype=float)
    return float(np.mean(np.log1p(np.exp(-(X @ b)))) + lam * np.sum(b != 0))


v_fig4 = obj([1, 1, 1, 1, -1])
v_drop = obj([1, 1, 1, 1, 0])
v_ten = obj([10, 10, 10, 10, 10])
assert v_drop < v_fig4 and v_ten < v_drop
print(f"obj Fig4 b5=-1: {v_fig4:.6f} > b5=0: {v_drop:.6f}")
print(f"obj all b=10: {v_ten:.6f} (label-free objective falls as b rises)")
reported = {-1: 11.9, 0: 26.9, 1: 50.0, 2: 73.1, 3: 88.1, 4: 95.3}
err0 = max(abs(100 / (1 + math.exp(-(s - 1))) - p) for s, p in reported.items())
err_no = max(abs(100 / (1 + math.exp(-s)) - p) for s, p in reported.items())
assert err0 < 0.05 and err_no > 20
print(f"Figure 4 risk: max err with b0=-1 {err0:.4f} pp; without {err_no:.2f} pp")
print("Written objective cannot yield b5=-1; Figure 4 requires b0=-1.")
