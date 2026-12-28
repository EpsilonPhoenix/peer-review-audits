# Check Lemma 2 proof logic (arXiv:2008.07281):
# Paper claims |MSE(x1,x) - MSE(x2,x)| > ||x1-x2||_2^2 contradicts Lipschitz continuity.
# 1) Lipschitz continuity tests |f(x1)-f(x2)| <= beta * ||x1-x2||_2 for ALL finite beta > 0.
# 2) Showing |f(x1)-f(x2)| > 1 * ||x1-x2||_2^2 fails to disprove beta-Lipschitz for beta > 1
#    and compares against the squared norm instead of the L2 norm.

# Counterexample to the proof step: f(x) = 2x satisfies |f(x1)-f(x2)| > ||x1-x2||_2^2
# on (0, 2) yet IS globally 2-Lipschitz continuous.
x1, x2 = 0.0, 1.0
f = lambda t: 2.0 * t
lhs_f = abs(f(x1) - f(x2))
dist_sq = (x1 - x2) ** 2
dist_l2 = abs(x1 - x2)
print(f"f(x)=2x at ({x1},{x2}): |f(x1)-f(x2)|={lhs_f:.2f} > ||x1-x2||^2={dist_sq:.2f}, yet |f(x1)-f(x2)|/||x1-x2||={lhs_f/dist_l2:.2f} <= 2 (Lipschitz!)")

# Paper's actual setup x = 2*x2 with x1=0, x2=1:
x = 2.0 * x2
mse_diff = abs((x1 - x) ** 2 - (x2 - x) ** 2)
print(f"Paper's Lemma 2 setup (x1={x1}, x2={x2}, x=2*x2={x}): |MSE diff|={mse_diff:.2f}, ||x1-x2||^2={dist_sq:.2f}, ratio vs L2={mse_diff/dist_l2:.2f}")
print("Note: MSE IS genuinely non-Lipschitz on unbounded R^q, because setting x1=0, x2=t, x=2t gives ratio 3t -> inf as t -> inf.")
