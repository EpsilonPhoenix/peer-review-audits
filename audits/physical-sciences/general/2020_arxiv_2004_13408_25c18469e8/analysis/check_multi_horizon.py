"""Standalone checks for the multi-horizon claims (no local file reads).

Claim checked: iterative (recursive) forecasts can accumulate error over
longer horizons; direct forecasts are produced without recursively feeding
predictions/samples. For a linear Gaussian AR(1) with coefficient phi and
innovation variance sigma^2, the tau-step forecast-error variance is
sigma^2 * sum_{i=0}^{tau-1} phi^(2i). This grows without bound only for
|phi| >= 1, converges for |phi| < 1. The paper's wording is the hedged
"can potentially lead to large error accumulations".
Also checks the Monte Carlo mean formula sum_j y_j / J and the equivalence
of the optimal iterated mean (phi^tau * y_t) and optimal direct mean.
"""
import numpy as np

sigma2 = 1.0
taus = [1, 5, 10, 20, 50]
for phi in [0.5, 0.9, 1.0, 1.05]:
    vals = []
    for tau in taus:
        var = sigma2 * sum(phi ** (2 * i) for i in range(tau))
        vals.append(round(var, 4))
    print(f"phi={phi}: forecast-error variance at tau={taus} -> {vals}")

# Monte Carlo mean: E[sample mean] = predictive mean mu; var = sigma^2/J
rng = np.random.default_rng(0)
mu, sd, J = 2.0, 3.0, 10000
samples = rng.normal(mu, sd, size=J)
mc_mean = samples.sum() / J
print(f"Monte Carlo: J={J}, formula sum/J = {mc_mean:.4f} "
      f"(true mean {mu}, theoretical SE = {sd/np.sqrt(J):.4f})")

# Optimal iterated mean vs optimal direct mean for AR(1), y_t = 1.7
y_t, phi, tau = 1.7, 0.9, 10
iterated = y_t
for _ in range(tau):
    iterated *= phi
direct = (phi ** tau) * y_t
print(f"AR(1) phi={phi}, tau={tau}, y_t={y_t}: iterated mean={iterated:.6f}, direct mean={direct:.6f}, equal={abs(iterated-direct)<1e-12}")

# Fixed-vector / horizon accounting from the paper's equation:
# tau in {1,...,tau_max}; a fixed-length output vector has exactly tau_max entries.
for tau_max in [6, 12, 24]:
    vec = list(range(1, tau_max + 1))
    print(f"tau_max={tau_max}: fixed vector length={len(vec)}, horizons={vec[0]}..{vec[-1]}")
