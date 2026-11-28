"""Independent Meta-Reviewer (Round 2) mathematical verification script."""
import itertools
import math
import numpy as np
from scipy import stats
import sympy as sp

print("=" * 70)
print("1. INDEPENDENT AUDIT OF TICKET 1 (Table 1, n=4, impossible RMSE < MAE)")
print("=" * 70)

table1 = {
    4: ([0.92, 0.65, 1.48, 1.02, 0.79], [0.70, 0.57, 1.33, 1.16, 0.76]),
    10: ([0.81, 1.10, 0.83, 0.95, 1.01], [0.65, 0.89, 0.72, 0.84, 0.78]),
    100: ([1.05, 1.03, 1.03, 1.00, 1.04], [0.82, 0.81, 0.79, 0.78, 0.78]),
    1000: ([1.04, 0.98, 1.01, 1.00, 1.00], [0.82, 0.78, 0.80, 0.80, 0.81]),
    10000: ([1.00, 0.98, 1.01, 1.00, 1.00], [0.79, 0.79, 0.79, 0.81, 0.80]),
    100000: ([1.00, 1.00, 1.00, 1.00, 1.00], [0.80, 0.80, 0.80, 0.80, 0.80]),
    1000000: ([1.00, 1.00, 1.00, 1.00, 1.00], [0.80, 0.80, 0.80, 0.80, 0.80]),
}

for n, (rmses, maes) in table1.items():
    # Check paired inequalities: MAE <= RMSE <= sqrt(n) * MAE
    for idx, (r, m) in enumerate(zip(rmses, maes), 1):
        if r < m:
            print(f"  VIOLATION (paired): n={n}, pos={idx}: RMSE={r} < MAE={m} (diff={r-m:.2f}, ratio={r/m:.4f})")
            print(f"    Rounding worst-case: max true RMSE = {r+0.005:.3f} < min true MAE = {m-0.005:.3f} (gap={(m-0.005)-(r+0.005):.3f})")
        if r > math.sqrt(n) * m + 0.005 * (1 + math.sqrt(n)):
            print(f"  UPPER BOUND VIOLATION: n={n}, pos={idx}: RMSE={r} > sqrt({n})*MAE={math.sqrt(n)*m:.4f}")
    # Check ALL 5! = 120 permutations for valid pairing (RMSE >= MAE with rounding tolerance)
    valid_perms_exact = 0
    valid_perms_rounded = 0
    for perm in itertools.permutations(maes):
        if all(r >= m for r, m in zip(rmses, perm)):
            valid_perms_exact += 1
        if all(r + 0.005 >= m - 0.005 for r, m in zip(rmses, perm)):
            valid_perms_rounded += 1
    if valid_perms_exact == 0 or valid_perms_rounded == 0:
        print(f"  HALL/PERMUTATION IMPOSSIBILITY at n={n}: valid_exact={valid_perms_exact}/120, valid_rounded={valid_perms_rounded}/120")
        print(f"    Sorted RMSEs: {sorted(rmses)}")
        print(f"    Sorted MAEs:  {sorted(maes)}")

# Exact permutation test of pairing correlation for all non-constant rows
print("\n  Exact 1-sided permutation correlation test per row:")
pvals_all = []
pvals_no4 = []
pvals_incl_10k = []
for n in [4, 10, 100, 1000, 10000]:
    rmses, maes = table1[n]
    obs_r = np.corrcoef(rmses, maes)[0, 1]
    all_rs = [np.corrcoef(rmses, p)[0, 1] for p in itertools.permutations(maes)]
    p_one = sum(1 for x in all_rs if x >= obs_r - 1e-12) / len(all_rs)
    print(f"    n={n:5d}: r={obs_r:+.4f}, exact 1-sided perm p={p_one:.4f}")
    pvals_incl_10k.append(p_one)
    if n in [4, 10, 100, 1000]:
        pvals_all.append(p_one)
    if n in [10, 100, 1000]:
        pvals_no4.append(p_one)

_, fisher_4 = stats.combine_pvalues(pvals_all, method="fisher")
_, fisher_no4 = stats.combine_pvalues(pvals_no4, method="fisher")
_, fisher_5 = stats.combine_pvalues(pvals_incl_10k, method="fisher")
print(f"    Fisher p (n=4,10,100,1000): {fisher_4:.6f}")
print(f"    Fisher p (n=10,100,1000):   {fisher_no4:.6f}")
print(f"    Fisher p (n=4..10000):      {fisher_5:.6f}")

# Also check n=10,000 individual and joint plausibility under N(0,1)
print("\n  Checking n=10,000 exact bivariate distribution of (RMSE, MAE) under N(0,1):")
n10k = 10000
sd_rmse = 1.0 / math.sqrt(2 * n10k)
mu_mae = math.sqrt(2 / math.pi)
sd_mae = math.sqrt((1 - 2 / math.pi) / n10k)
rho = math.sqrt(2 / math.pi) / (math.sqrt(2) * math.sqrt(1 - 2 / math.pi))
print(f"    mu_RMSE=1.0000, sd_RMSE={sd_rmse:.5f}")
print(f"    mu_MAE={mu_mae:.5f}, sd_MAE={sd_mae:.5f}, corr={rho:.5f}")
cov = np.array([[sd_rmse**2, rho * sd_rmse * sd_mae],
                [rho * sd_rmse * sd_mae, sd_mae**2]])
mvn = stats.multivariate_normal(mean=[1.0, mu_mae], cov=cov)
for idx, (r, m) in enumerate(zip(*table1[10000]), 1):
    # Probability of landing in the rounding cell [r-0.005, r+0.005] x [m-0.005, m+0.005]
    p_cell = (mvn.cdf([r + 0.005, m + 0.005])
              - mvn.cdf([r - 0.005, m + 0.005])
              - mvn.cdf([r + 0.005, m - 0.005])
              + mvn.cdf([r - 0.005, m - 0.005]))
    # Conditional SD of MAE given RMSE
    cond_sd = sd_mae * math.sqrt(1 - rho**2)
    z_r = (r - 1.0) / sd_rmse
    z_m = (m - mu_mae) / sd_mae
    print(f"    seed {idx}: RMSE={r:.2f} (z={z_r:+.2f}), MAE={m:.2f} (z={z_m:+.2f}), cell_prob={p_cell:.6f}")

print("\n" + "=" * 70)
print("2. INDEPENDENT AUDIT OF TICKET 2 (n>=100 'within 5%' chi-square coverage)")
print("=" * 70)

n = 100
p_exact = stats.chi2.cdf(n * 1.05**2, df=n) - stats.chi2.cdf(n * 0.95**2, df=n)
p_rounded = stats.chi2.cdf(n * 1.055**2, df=n) - stats.chi2.cdf(n * 0.945**2, df=n)
ci95_lo = math.sqrt(stats.chi2.ppf(0.025, df=n) / n)
ci95_hi = math.sqrt(stats.chi2.ppf(0.975, df=n) / n)
p_gt_10 = stats.chi2.cdf(n * 0.90**2, df=n) + (1 - stats.chi2.cdf(n * 1.10**2, df=n))

# Exact E[|RMSE - 1|] via numerical integration over chi-distribution
# RMSE = Y / sqrt(n) where Y ~ chi(df=n)
from scipy import integrate
def integrand(x):
    return abs(x - 1.0) * stats.chi.pdf(x * math.sqrt(n), df=n) * math.sqrt(n)
e_abs_err, _ = integrate.quad(integrand, 0, np.inf)

# Exact E[RMSE] for n=4, 10, 100
for k in [4, 10, 100]:
    e_rmse = math.sqrt(2 / k) * math.exp(math.lgamma((k + 1) / 2) - math.lgamma(k / 2))
    print(f"  E[RMSE] at n={k:3d}: {e_rmse:.6f} (bias = {e_rmse-1:+.6f})")

# Min n for 90% and 95% coverage within 5%
n_90 = next(k for k in range(1, 5000) if stats.chi2.cdf(k * 1.05**2, df=k) - stats.chi2.cdf(k * 0.95**2, df=k) >= 0.90)
n_95 = next(k for k in range(1, 5000) if stats.chi2.cdf(k * 1.05**2, df=k) - stats.chi2.cdf(k * 0.95**2, df=k) >= 0.95)
n_95_rounded = next(k for k in range(1, 5000) if stats.chi2.cdf(k * 1.055**2, df=k) - stats.chi2.cdf(k * 0.945**2, df=k) >= 0.95)

print(f"  At n=100: exact P(|RMSE-1|<=0.05) = {p_exact:.6f} (fail = {1-p_exact:.6f})")
print(f"  At n=100: rounded P(0.945<=RMSE<=1.055) = {p_rounded:.6f}")
print(f"  At n=100: 95% CI = [{ci95_lo:.6f}, {ci95_hi:.6f}]")
print(f"  At n=100: E[|RMSE-1|] = {e_abs_err:.6f}")
print(f"  At n=100: P(|RMSE-1|>0.10) = {p_gt_10:.6f}")
print(f"  Min n for >=90% within 5% (exact): {n_90}")
print(f"  Min n for >=95% within 5% (exact): {n_95} (rounded: {n_95_rounded})")
print(f"  P(all 5 seeds at n=100 within 5%): exact={p_exact**5:.6f}, rounded={p_rounded**5:.6f}")

print("\n" + "=" * 70)
print("3. INDEPENDENT AUDIT OF TICKET 3 (Footnote 1 SEM vs sample SD)")
print("=" * 70)

n_sym = sp.Symbol("n", integer=True, positive=True)
s_sym = sp.Symbol("s", positive=True)
sem_sym = s_sym / sp.sqrt(n_sym)
ratio_sym = sp.simplify(s_sym / sem_sym)
print(f"  Footnote 1 formula = s = sqrt((1/(n-1)) sum (e_i - e_bar)^2)")
print(f"  True SEM = s / sqrt(n)")
print(f"  Ratio (Footnote 1 / True SEM) = {ratio_sym}")
# Also check unbiased mean -> population mean 0 vs sample mean 0
print("  Note: If population mean is known to be 0 (unbiased), MLE/unbiased variance estimator is (1/n) sum e_i^2 = RMSE^2, NOT (1/(n-1)) sum (e_i - 0)^2.")

print("\n" + "=" * 70)
print("4. CANDIDATE MISSED FLAW: 'MAE is suitable to describe uniformly distributed errors'")
print("=" * 70)

a, sigma, b = sp.symbols("a sigma b", positive=True)
x = sp.Symbol("x", real=True)

# Case A: Uniform(-a, a)
f_unif = sp.Rational(1, 2) / a
E_abs_u = sp.integrate(sp.Abs(x) * f_unif, (x, -a, a))
E_x2_u = sp.integrate(x**2 * f_unif, (x, -a, a))
E_x4_u = sp.integrate(x**4 * f_unif, (x, -a, a))
Var_abs_u = sp.simplify(E_x2_u - E_abs_u**2)
Var_x2_u = sp.simplify(E_x4_u - E_x2_u**2)

# Scale estimator a_hat_MAE = (a / E_abs_u) * MAE = 2 * MAE
# Asymptotic n * Var(a_hat_MAE / a)
rel_var_mae_u = sp.simplify(Var_abs_u / E_abs_u**2)
# Scale estimator a_hat_RMSE = (a / sqrt(E_x2_u)) * RMSE = sqrt(3) * RMSE
# Delta method: Var(sqrt(Xbar)) ~ Var(X) / (4 * E[X] * n)
# So n * Var(a_hat_RMSE / a) = Var(X^2) / (4 * (E[X^2])^2)
rel_var_rmse_u = sp.simplify(Var_x2_u / (4 * E_x2_u**2))
are_mae_vs_rmse_u = sp.simplify(rel_var_rmse_u / rel_var_mae_u)

print("  Uniform(-a, a):")
print(f"    E[|X|] = {E_abs_u}, Var(|X|) = {Var_abs_u}")
print(f"    E[X^2] = {E_x2_u}, Var(X^2) = {Var_x2_u}")
print(f"    n * Var(a_hat_MAE / a)  = {rel_var_mae_u} = {float(rel_var_mae_u):.6f}")
print(f"    n * Var(a_hat_RMSE / a) = {rel_var_rmse_u} = {float(rel_var_rmse_u):.6f}")
print(f"    Asymptotic Relative Efficiency ARE(MAE vs RMSE) = {are_mae_vs_rmse_u} = {float(are_mae_vs_rmse_u):.6f}")
print(f"    Variance ratio Var(MAE)/Var(RMSE) = {sp.simplify(1/are_mae_vs_rmse_u)} = {float(1/are_mae_vs_rmse_u):.6f}")
print(f"    (True MLE is max_i |X_i| (L_inf norm), with Var(a_hat_MLE / a) = O(1/n^2)!)")

# Case B: Normal(0, sigma^2)
f_norm = sp.exp(-x**2 / (2 * sigma**2)) / (sigma * sp.sqrt(2 * sp.pi))
E_abs_n = sp.simplify(sp.integrate(sp.Abs(x) * f_norm, (x, -sp.oo, sp.oo)))
E_x2_n = sp.simplify(sp.integrate(x**2 * f_norm, (x, -sp.oo, sp.oo)))
E_x4_n = sp.simplify(sp.integrate(x**4 * f_norm, (x, -sp.oo, sp.oo)))
Var_abs_n = sp.simplify(E_x2_n - E_abs_n**2)
Var_x2_n = sp.simplify(E_x4_n - E_x2_n**2)
rel_var_mae_n = sp.simplify(Var_abs_n / E_abs_n**2)
rel_var_rmse_n = sp.simplify(Var_x2_n / (4 * E_x2_n**2))
are_mae_vs_rmse_n = sp.simplify(rel_var_rmse_n / rel_var_mae_n)

print("\n  Normal(0, sigma^2):")
print(f"    n * Var(sigma_hat_MAE / sigma)  = {rel_var_mae_n} = {float(rel_var_mae_n):.6f}")
print(f"    n * Var(sigma_hat_RMSE / sigma) = {rel_var_rmse_n} = {float(rel_var_rmse_n):.6f}")
print(f"    Asymptotic Relative Efficiency ARE(MAE vs RMSE) = {float(are_mae_vs_rmse_n):.6f}")
print(f"    Variance ratio Var(MAE)/Var(RMSE) = {float(1/are_mae_vs_rmse_n):.6f}")

# Case C: Laplace(0, b)
f_lap = sp.exp(-sp.Abs(x) / b) / (2 * b)
E_abs_l = sp.simplify(sp.integrate(sp.Abs(x) * f_lap, (x, -sp.oo, sp.oo)))
E_x2_l = sp.simplify(sp.integrate(x**2 * f_lap, (x, -sp.oo, sp.oo)))
E_x4_l = sp.simplify(sp.integrate(x**4 * f_lap, (x, -sp.oo, sp.oo)))
Var_abs_l = sp.simplify(E_x2_l - E_abs_l**2)
Var_x2_l = sp.simplify(E_x4_l - E_x2_l**2)
rel_var_mae_l = sp.simplify(Var_abs_l / E_abs_l**2)
rel_var_rmse_l = sp.simplify(Var_x2_l / (4 * E_x2_l**2))
are_mae_vs_rmse_l = sp.simplify(rel_var_rmse_l / rel_var_mae_l)

print("\n  Laplace(0, b):")
print(f"    n * Var(b_hat_MAE / b)  = {rel_var_mae_l} = {float(rel_var_mae_l):.6f}")
print(f"    n * Var(b_hat_RMSE / b) = {rel_var_rmse_l} = {float(rel_var_rmse_l):.6f}")
print(f"    Asymptotic Relative Efficiency ARE(MAE vs RMSE) = {are_mae_vs_rmse_l} = {float(are_mae_vs_rmse_l):.6f}")

# Monte Carlo finite-sample check (n=100, 100,000 trials) for Uniform(-1, 1)
rng = np.random.default_rng(42)
X_u = rng.uniform(-1.0, 1.0, size=(100000, 100))
a_mae = 2.0 * np.mean(np.abs(X_u), axis=1)
a_rmse = np.sqrt(3.0 * np.mean(X_u**2, axis=1))
a_mle = np.max(np.abs(X_u), axis=1) * (101.0 / 100.0)
print("\n  Monte Carlo check at n=100 for Uniform(-1, 1) (100,000 trials):")
print(f"    MSE(a_hat_MAE)  = {np.mean((a_mae - 1)**2):.6f} (theory 1/300 = {1/300:.6f})")
print(f"    MSE(a_hat_RMSE) = {np.mean((a_rmse - 1)**2):.6f} (theory 1/500 = {1/500:.6f})")
print(f"    MSE(a_hat_MLE)  = {np.mean((a_mle - 1)**2):.6f}")
print(f"    Empirical MSE ratio MAE/RMSE = {np.mean((a_mae - 1)**2)/np.mean((a_rmse - 1)**2):.4f}")
