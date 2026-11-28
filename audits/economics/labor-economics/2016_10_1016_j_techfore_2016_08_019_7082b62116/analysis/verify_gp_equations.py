"""Verify the mathematical derivation error in Section 4.2, Equations (5)-(7)."""
import json
import os
import re
import sympy as sp

TABLES_DIR = os.path.join("..", "parsed", "tables")

# 1. Symbolic check: posterior p(f | y=1, K) with logistic likelihood is non-Gaussian
f, k = sp.symbols("f k", real=True, positive=True)
log_post = -f**2 / (2 * k) - sp.log(1 + sp.exp(-f))
d3_log_post = sp.simplify(sp.diff(log_post, f, 3))
d3_at_1 = float(sp.N(d3_log_post.subs(f, 1)))
assert abs(d3_at_1) > 0.05, "Expected nonzero 3rd derivative (non-Gaussian posterior)"

# 2. Symbolic check: Eqs. (6)-(7) at any training point x_* = x_1 in X
k11, k12, k22 = sp.symbols("k11 k12 k22", real=True)
y1, y2 = sp.symbols("y1 y2")
K2 = sp.Matrix([[k11, k12], [k12, k22]])
y_vec = sp.Matrix([y1, y2])
k_star = sp.Matrix([[k11, k12]])

m_at_x1 = sp.simplify((k_star * K2.inv() * y_vec)[0])
V_at_x1 = sp.simplify((sp.Matrix([[k11]]) - k_star * K2.inv() * k_star.T)[0])
assert m_at_x1 == y1 and V_at_x1 == 0

sigma = lambda x: 1 / (1 + sp.exp(-x))
p_y0 = float(sp.N(sigma(0)))
p_y1 = float(sp.N(sigma(1)))

# 3. Cross-check against the 70 hand-labelled training occupations in Appendix Tables 4-20
labelled = []
for i in range(4, 21):
    with open(os.path.join(TABLES_DIR, f"table_{i}.json")) as fh:
        t = json.load(fh)
    for r_idx, r in enumerate(t["rows"]):
        if r_idx == 0 and r[0] == "Rank":
            continue
        rank_s = r[0].strip()
        if not re.match(r"^\d+\.$", rank_s):
            continue
        parts = r[1].strip().split()
        if len(parts) == 2:
            labelled.append((int(rank_s[:-1]), float(parts[0]), int(parts[1]), r[2].strip(), r[3].strip()))

assert len(labelled) == 70
y0_probs = [p for _, p, y, _, _ in labelled if y == 0]
y1_probs = [p for _, p, y, _, _ in labelled if y == 1]

print(f"d^3/df^3 log p(f|y=1,K) = {d3_log_post} (at f=1: {d3_at_1:.6f} != 0 => strictly non-Gaussian)")
print(f"Eqs. (6)-(7) at training point x_1: m = {m_at_x1}, V = {V_at_x1}")
print(f"Implied P(y_*=1|x_i,D) under Eqs. (3),(5)-(7): y_i=0 -> {p_y0:.4f}; y_i=1 -> {p_y1:.4f}")
print(f"Appendix 70 hand-labelled occupations: N={len(labelled)} (y=0: {len(y0_probs)}, y=1: {len(y1_probs)})")
print(f"  Actual reported probs for y=0 span [{min(y0_probs)}, {max(y0_probs)}] (Waiters & Waitresses: 0.94)")
print(f"  Actual reported probs for y=1 span [{min(y1_probs)}, {max(y1_probs)}]")
