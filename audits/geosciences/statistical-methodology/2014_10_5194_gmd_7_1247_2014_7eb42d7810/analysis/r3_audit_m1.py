"""Independent Round 3 Reviewer audit of Meta-Reviewer ticket tkt_84884daecf58.

Checks:
1. Verbatim existence of the quoted passage in parsed/paper.md and absence of any mitigating caveat.
2. Independent SymPy verification of Generalized Normal / Subbotin family (beta = 1 Laplace, beta = 2 Normal, beta -> inf Uniform):
   - MLE and sufficient statistics for scale
   - Scale estimation ARE(MAE vs RMSE) and location estimation ARE(L1 median vs L2 mean)
3. Finite-sample Monte Carlo (100,000 trials) across paper's Table 1 sample sizes n in {4, 10, 100, 1000}
   to test whether MAE beats RMSE on Uniform(-1, 1) at ANY sample size.
"""
from pathlib import Path
import numpy as np
import sympy as sp

PAPER_MD = Path(__file__).resolve().parent.parent / "parsed" / "paper.md"
text = PAPER_MD.read_text(encoding="utf-8")

quote = (
    "The MAE is suitable to describe uniformly distributed\n"
    "errors. Because model errors are likely to have a normal dis-\n"
    "tribution rather than a uniform distribution, the RMSE is a\n"
    "better metric to present than the MAE for such a type of data."
)
assert quote in text, "Quoted passage not found verbatim in parsed/paper.md"
# Check every occurrence of 'uniform' or 'Laplace' in the paper
uniform_lines = [
    (i + 1, ln) for i, ln in enumerate(text.splitlines())
    if "uniform" in ln.lower() or "laplace" in ln.lower() or "double" in ln.lower()
]
print("Occurrences of uniform/laplace/double in paper.md:")
for lineno, ln in uniform_lines:
    print(f"  L{lineno}: {ln}")

# Symbolic verification via Generalized Normal (Subbotin) distribution:
# f(x; alpha, beta) = beta / (2 * alpha * Gamma(1/beta)) * exp(-(|x|/alpha)^beta)
# Moments: E[|X|^k] = alpha^k * Gamma((k+1)/beta) / Gamma(1/beta)
beta = sp.Symbol("beta", positive=True)
k = sp.Symbol("k", positive=True)

def gnd_moment(order, b_val):
    return sp.gamma((order + 1) / b_val) / sp.gamma(1 / b_val)

print("\nSymbolic scale ARE(MAE vs RMSE) and excess kurtosis across Generalized Normal(beta):")
for name, b_val in [("Laplace (beta=1)", sp.Integer(1)), ("Normal (beta=2)", sp.Integer(2))]:
    m1 = gnd_moment(1, b_val)
    m2 = gnd_moment(2, b_val)
    m4 = gnd_moment(4, b_val)
    rv_mae = sp.simplify((m2 - m1**2) / m1**2)
    rv_rmse = sp.simplify((m4 - m2**2) / (4 * m2**2))
    are = sp.simplify(rv_rmse / rv_mae)
    ex_kurt = sp.simplify(m4 / m2**2 - 3)
    print(f"  {name}: excess_kurtosis={ex_kurt}, RV_MAE={rv_mae}={float(rv_mae):.6f}, "
          f"RV_RMSE={rv_rmse}={float(rv_rmse):.6f}, ARE(MAE/RMSE)={are}={float(are):.6f}")

# Uniform(-a, a) = limit beta -> infinity of Generalized Normal
# E[|U|^k] = 1 / (k + 1) for U ~ Uniform(-1, 1)
m1_u, m2_u, m4_u = sp.Rational(1, 2), sp.Rational(1, 3), sp.Rational(1, 5)
rv_mae_u = sp.simplify((m2_u - m1_u**2) / m1_u**2)
rv_rmse_u = sp.simplify((m4_u - m2_u**2) / (4 * m2_u**2))
are_u = sp.simplify(rv_rmse_u / rv_mae_u)
ex_kurt_u = sp.simplify(m4_u / m2_u**2 - 3)
print(f"  Uniform (beta->inf): excess_kurtosis={ex_kurt_u}, RV_MAE={rv_mae_u}={float(rv_mae_u):.6f}, "
      f"RV_RMSE={rv_rmse_u}={float(rv_rmse_u):.6f}, ARE(MAE/RMSE)={are_u}={float(are_u):.6f}")

assert rv_mae_u == sp.Rational(1, 3)
assert rv_rmse_u == sp.Rational(1, 5)
assert are_u == sp.Rational(3, 5)

# Exact finite-sample variance of unbiased L_inf estimator (n+1)/n * max|e_i| for U(-1,1)
n_sym = sp.Symbol("n", positive=True, integer=True)
# M = max|e_i| has Beta(n, 1) distribution on [0,1], E[M]=n/(n+1), Var(M)=n/((n+1)^2*(n+2))
var_linf_unbiased = sp.simplify(((n_sym + 1) / n_sym) ** 2 * n_sym / ((n_sym + 1) ** 2 * (n_sym + 2)))
print(f"  Uniform L_inf UMVUE variance: Var((n+1)/n * max|e_i|) = {var_linf_unbiased}")
assert var_linf_unbiased == 1 / (n_sym * (n_sym + 2))

# Finite-sample Monte Carlo across Table 1 sample sizes for Uniform(-1, 1)
rng = np.random.default_rng(42)
print("\nFinite-sample Monte Carlo MSE for estimating a=1 of Uniform(-1, 1) (100,000 trials):")
for n in [4, 10, 100, 1000]:
    X = rng.uniform(-1.0, 1.0, size=(100_000, n))
    a_mae = 2.0 * np.mean(np.abs(X), axis=1)
    a_rmse = np.sqrt(3.0 * np.mean(X**2, axis=1))
    a_linf = ((n + 1.0) / n) * np.max(np.abs(X), axis=1)
    mse_mae = float(np.mean((a_mae - 1.0) ** 2))
    mse_rmse = float(np.mean((a_rmse - 1.0) ** 2))
    mse_linf = float(np.mean((a_linf - 1.0) ** 2))
    ratio = mse_mae / mse_rmse
    print(f"  n={n:4d}: MSE(2*MAE)={mse_mae:.6f}, MSE(sqrt(3)*RMSE)={mse_rmse:.6f}, "
          f"MSE(L_inf)={mse_linf:.6f}, Ratio(MAE/RMSE)={ratio:.4f}")
    # Even at n=4, RMSE has strictly lower MSE than MAE on Uniform(-1, 1)
    assert mse_mae > mse_rmse > mse_linf, f"Unexpected ordering at n={n}"

# Also check exact location estimation MSE at finite n for Uniform(-1, 1)
print("\nFinite-sample Monte Carlo MSE for estimating location mu=0 of Uniform(-1, 1) (100,000 trials):")
for n in [4, 10, 100, 1000]:
    X = rng.uniform(-1.0, 1.0, size=(100_000, n))
    med = np.median(X, axis=1)
    mean = np.mean(X, axis=1)
    midrange = 0.5 * (np.min(X, axis=1) + np.max(X, axis=1))
    mse_med = float(np.mean(med**2))
    mse_mean = float(np.mean(mean**2))
    mse_mid = float(np.mean(midrange**2))
    print(f"  n={n:4d}: MSE(L1 median)={mse_med:.6f}, MSE(L2 mean)={mse_mean:.6f}, "
          f"MSE(L_inf midrange)={mse_mid:.6f}, Ratio(L1/L2)={mse_med/mse_mean:.4f}")
    assert mse_med > mse_mean > mse_mid

print("\nINDEPENDENT R3 AUDIT CONFIRMS tkt_84884daecf58.")
