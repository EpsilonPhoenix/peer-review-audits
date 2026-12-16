"""Independent mathematical, statistical, and Monte Carlo audit of Chai & Draxler (2014)."""

import math
import numpy as np
import scipy.stats as stats
import sympy as sp

print("=" * 72)
print("1. TABLE 1 PAIRWISE INEQUALITY CHECK (RMSE >= MAE) AND CORRELATION")
print("=" * 72)

table1 = {
    4: (
        [0.92, 0.65, 1.48, 1.02, 0.79],
        [0.70, 0.57, 1.33, 1.16, 0.76],
    ),
    10: (
        [0.81, 1.10, 0.83, 0.95, 1.01],
        [0.65, 0.89, 0.72, 0.84, 0.78],
    ),
    100: (
        [1.05, 1.03, 1.03, 1.00, 1.04],
        [0.82, 0.81, 0.79, 0.78, 0.78],
    ),
    1000: (
        [1.04, 0.98, 1.01, 1.00, 1.00],
        [0.82, 0.78, 0.80, 0.80, 0.81],
    ),
    10000: (
        [1.00, 0.98, 1.01, 1.00, 1.00],
        [0.79, 0.79, 0.79, 0.81, 0.80],
    ),
    100000: (
        [1.00, 1.00, 1.00, 1.00, 1.00],
        [0.80, 0.80, 0.80, 0.80, 0.80],
    ),
    1000000: (
        [1.00, 1.00, 1.00, 1.00, 1.00],
        [0.80, 0.80, 0.80, 0.80, 0.80],
    ),
}

violations = []
for n, (rmses, maes) in table1.items():
    ratios = [r / m for r, m in zip(rmses, maes)]
    # Check bounds: 1 <= RMSE/MAE <= sqrt(n) (with 2-decimal rounding allowance)
    for idx, (r, m) in enumerate(zip(rmses, maes), 1):
        # Even accounting for worst-case rounding to 2 decimals:
        # true RMSE <= r + 0.005, true MAE >= m - 0.005
        # Impossible if r + 0.005 < m - 0.005 => r < m - 0.01
        if r < m:
            violations.append((n, idx, r, m, r - m))
        if r > math.sqrt(n) * m + 0.01 * (1 + math.sqrt(n)):
            print(f"  UPPER BOUND VIOLATION: n={n}, seed={idx}, RMSE={r}, MAE={m}")
    # Correlation between RMSE and MAE for rows with non-zero variance
    if np.std(rmses) > 0 and np.std(maes) > 0:
        r_corr, p_corr = stats.pearsonr(rmses, maes)
        rho_corr, p_rho = stats.spearmanr(rmses, maes)
    else:
        r_corr, p_corr, rho_corr, p_rho = np.nan, np.nan, np.nan, np.nan
    print(f"n={n:>7d}: ratios={[round(x, 3) for x in ratios]} | pearson r={r_corr:.3f} (p={p_corr:.4f}) | spearman={rho_corr:.3f}")

print("\nViolations of RMSE >= MAE:")
for v in violations:
    print(f"  n={v[0]}, seed={v[1]}: RMSE={v[2]:.2f} < MAE={v[3]:.2f} (diff={v[4]:+.2f})")

# Check correlation for n=4 EXCLUDING seed 4, and for n=4, 10, 100, 1000 pooled
r_n4_no4, p_n4_no4 = stats.pearsonr([0.92, 0.65, 1.48, 0.79], [0.70, 0.57, 1.33, 0.76])
print(f"\nn=4 excluding seed 4: pearson r={r_n4_no4:.4f} (p={p_n4_no4:.4f})")

# Test joint independence across n=4, 10, 100, 1000 using Fisher's method on 1-sided positive correlation p-values
# and permutation test for pairing!
rng = np.random.default_rng(42)
obs_corrs = []
perm_pvals = []
for n in [4, 10, 100, 1000, 10000]:
    r_arr = np.array(table1[n][0])
    m_arr = np.array(table1[n][1])
    obs_r = np.corrcoef(r_arr, m_arr)[0, 1]
    from itertools import permutations
    all_perms = list(permutations(m_arr))
    ge = sum(np.corrcoef(r_arr, np.array(p))[0, 1] >= obs_r - 1e-12 for p in all_perms)
    p_perm = ge / len(all_perms)
    obs_corrs.append((n, obs_r, p_perm))
    print(f"  Exact 1-sided permutation p-value for pairing at n={n:>5d}: r={obs_r:+.4f}, p={p_perm:.4f}")

# Combined Fisher p-value across n=4, 10, 100, 1000 (the 4 rows where rounding doesn't wipe out variation)
pvals_4 = [p for n, _, p in obs_corrs if n in (4, 10, 100, 1000)]
chi2_stat = -2 * sum(math.log(p) for p in pvals_4)
p_fisher = 1 - stats.chi2.cdf(chi2_stat, df=2 * len(pvals_4))
print(f"  Fisher combined p-value across n in {{4, 10, 100, 1000}}: chi2={chi2_stat:.3f}, p={p_fisher:.6f}")

# Even excluding n=4:
pvals_3 = [p for n, _, p in obs_corrs if n in (10, 100, 1000)]
chi2_stat3 = -2 * sum(math.log(p) for p in pvals_3)
p_fisher3 = 1 - stats.chi2.cdf(chi2_stat3, df=2 * len(pvals_3))
print(f"  Fisher combined p-value across n in {{10, 100, 1000}}:    chi2={chi2_stat3:.3f}, p={p_fisher3:.6f}")

print("\n" + "=" * 72)
print("2. EXACT SAMPLING DISTRIBUTION OF RMSE AND MAE FOR N(0, 1)")
print("=" * 72)
# For X_1, ..., X_n ~ i.i.d. N(0, 1):
# n * RMSE^2 ~ chi2(df=n)
# So P(0.95 <= RMSE <= 1.05) = P(n * 0.95^2 <= chi2_n <= n * 1.05^2)
# Also compute E[RMSE], SD[RMSE], E[MAE], SD[MAE], and theoretical corr(RMSE, MAE)

for n in [4, 10, 100, 1000, 10000, 100000, 1000000]:
    # Exact probability RMSE is within 5% of 1.0 (i.e., in [0.95, 1.05])
    p_within_5pct = stats.chi2.cdf(n * 1.05**2, df=n) - stats.chi2.cdf(n * 0.95**2, df=n)
    # Also accounting for rounding to 2 decimals: [0.945, 1.055)
    p_within_5pct_rounded = stats.chi2.cdf(n * 1.055**2, df=n) - stats.chi2.cdf(n * 0.945**2, df=n)
    # Exact mean and SD of RMSE = sqrt(chi2_n / n)
    if n <= 1000:
        # E[sqrt(chi2_n)] = sqrt(2) * Gamma((n+1)/2) / Gamma(n/2)
        log_e_rmse = 0.5 * math.log(2 / n) + math.lgamma((n + 1) / 2) - math.lgamma(n / 2)
        e_rmse = math.exp(log_e_rmse)
        sd_rmse = math.sqrt(1.0 - e_rmse**2)
    else:
        e_rmse = 1.0 - 1.0 / (4.0 * n)
        sd_rmse = 1.0 / math.sqrt(2.0 * n)
    e_mae = math.sqrt(2.0 / math.pi)
    sd_mae = math.sqrt((1.0 - 2.0 / math.pi) / n)
    # 95% CI for RMSE
    ci_lo = math.sqrt(stats.chi2.ppf(0.025, df=n) / n)
    ci_hi = math.sqrt(stats.chi2.ppf(0.975, df=n) / n)
    print(
        f"n={n:>7d}: E[RMSE]={e_rmse:.5f}, SD[RMSE]={sd_rmse:.5f}, "
        f"95%CI=[{ci_lo:.3f}, {ci_hi:.3f}], "
        f"P(|RMSE-1|<=0.05)={p_within_5pct:.4f} (all 5: {p_within_5pct**5:.4f})"
    )

# Also check how many samples are actually needed for 95% probability of RMSE within 5% of truth:
for n_test in range(100, 1000):
    p = stats.chi2.cdf(n_test * 1.05**2, df=n_test) - stats.chi2.cdf(n_test * 0.95**2, df=n_test)
    if p >= 0.95:
        print(f"\nMinimum n for P(|RMSE - 1| <= 0.05) >= 0.95: n = {n_test} (p = {p:.5f})")
        break

# Check Table 1 n=100 observed RMSEs: [1.05, 1.03, 1.03, 1.00, 1.04]
# Notice all 5 are >= 1.00 and <= 1.05!
p_ge1_n100 = 1 - stats.chi2.cdf(100 * 0.995**2, df=100)
p_in_100_105 = stats.chi2.cdf(100 * 1.055**2, df=100) - stats.chi2.cdf(100 * 0.995**2, df=100)
print(f"For n=100: P(RMSE rounds to [1.00, 1.05]) = {p_in_100_105:.4f}, for 5 draws: {p_in_100_105**5:.5f}")

# Check Table 1 n=10000: RMSEs = [1.00, 0.98, 1.01, 1.00, 1.00], MAEs = [0.79, 0.79, 0.79, 0.81, 0.80]
# Wait: for n=10000, SD[RMSE] = 0.00707, SD[MAE] = 0.00603!
# Let's check the z-scores of Table 1 values for n=10000 and n=1000!
print("\nZ-scores of Table 1 values (vs exact N(0,1) sampling distribution):")
for n in [100, 1000, 10000]:
    rmses, maes = table1[n]
    sd_r = 1.0 / math.sqrt(2 * n)
    sd_m = math.sqrt((1.0 - 2.0 / math.pi) / n)
    zr = [(r - 1.0) / sd_r for r in rmses]
    zm = [(m - math.sqrt(2.0 / math.pi)) / sd_m for m in maes]
    print(f"  n={n:>5d}: SD_RMSE={sd_r:.5f}, z_RMSE={[round(z, 2) for z in zr]}")
    print(f"  n={n:>5d}: SD_MAE ={sd_m:.5f}, z_MAE ={[round(z, 2) for z in zm]}")
    # Also check RMSE/MAE ratio vs theoretical sqrt(pi/2) = 1.253314
    ratios = [r / m for r, m in zip(rmses, maes)]
    # Asymptotic SD of RMSE/MAE for N(0,1) via Monte Carlo
    sims = rng.standard_normal((50000, n)) if n <= 1000 else rng.standard_normal((5000, n))
    sim_r = np.sqrt(np.mean(sims**2, axis=1))
    sim_m = np.mean(np.abs(sims), axis=1)
    sim_rat = sim_r / sim_m
    print(f"  n={n:>5d}: theoretical ratio={math.sqrt(math.pi/2):.4f}, sim SD(ratio)={np.std(sim_rat):.4f}, corr(R,M)={np.corrcoef(sim_r, sim_m)[0,1]:.4f}")
    # Check max/min z-score of observed ratios (accounting for 2-decimal rounding)
    obs_z_rat = [(rat - np.mean(sim_rat)) / np.std(sim_rat) for rat in ratios]
    print(f"  n={n:>5d}: obs ratios={[round(x, 4) for x in ratios]}, z_ratio={[round(z, 2) for z in obs_z_rat]}")

print("\n" + "=" * 72)
print("3. SYMBOLIC VERIFICATION OF EQUATIONS (1)-(7) AND FOOTNOTE 1")
print("=" * 72)
# Verify half-normal expectation symbolically
x, sigma = sp.symbols("x sigma", positive=True)
pdf_half_normal = sp.sqrt(2 / sp.pi) / sigma * sp.exp(-x**2 / (2 * sigma**2))
e_abs = sp.integrate(x * pdf_half_normal, (x, 0, sp.oo))
print(f"Symbolic E[|X|] for X ~ N(0, sigma^2): {e_abs} = {float(e_abs.subs(sigma, 1)):.8f}")
print(f"Ratio sigma / E[|X|] = {sp.simplify(sigma / e_abs)} = {float((sigma / e_abs).subs(sigma, 1)):.8f}")

# Verify Cauchy-Schwarz / L1-L2 bounds for n=4, MAE=2.0
n_sym = sp.Integer(4)
mae_val = sp.Integer(2)
print(f"For n=4, MAE=2.0: lower bound RMSE = {mae_val}, upper bound RMSE = {sp.sqrt(n_sym) * mae_val}")

# Verify triangle inequality Eqs. (5)-(7) numerically on 10,000 random triples in R^n
max_violation_eq6 = 0.0
max_violation_eq7 = 0.0
for n in [1, 4, 10, 100]:
    X = rng.standard_normal((1000, n))
    Y = rng.standard_normal((1000, n))
    Z = rng.standard_normal((1000, n))
    lhs6 = np.sqrt(np.sum((X - Y)**2, axis=1))
    rhs6 = np.sqrt(np.sum((X - Z)**2, axis=1)) + np.sqrt(np.sum((Y - Z)**2, axis=1))
    max_violation_eq6 = max(max_violation_eq6, float(np.max(lhs6 - rhs6)))
    lhs7 = np.sqrt(np.mean((X - Y)**2, axis=1))
    rhs7 = np.sqrt(np.mean((X - Z)**2, axis=1)) + np.sqrt(np.mean((Y - Z)**2, axis=1))
    max_violation_eq7 = max(max_violation_eq7, float(np.max(lhs7 - rhs7)))
print(f"Max triangle inequality violation Eq(6): {max_violation_eq6:.2e}, Eq(7): {max_violation_eq7:.2e}")

# Verify MSE fails triangle inequality for d(a,c)=4, d(a,b)=2, d(b,c)=3
print(f"Willmott counterexample: 4 <= 2+3 is {4 <= 2+3}; 4^2 <= 2^2+3^2 ({16} <= {4+9}) is {4**2 <= 2**2 + 3**2}")

# Check relative efficiency of MAE vs RMSE for Uniform(-a, a), Gaussian(0, sigma^2), Laplace(0, b)
print("\n" + "=" * 72)
print("4. ASYMPTOTIC RELATIVE EFFICIENCY OF MAE vs RMSE FOR SCALE ESTIMATION")
print("=" * 72)
# For scale parameter theta:
# Estimator from MAE: theta_hat_MAE = MAE / E[|Z|], asymptotic var of log(theta_hat_MAE) = Var(|Z|) / (n * E[|Z|]^2)
# Estimator from RMSE: theta_hat_RMSE = RMSE / sqrt(E[Z^2]), by delta method:
#   Var(RMSE) ~= Var(Z^2) / (4 * n * E[Z^2])
#   So asymptotic var of log(theta_hat_RMSE) = Var(Z^2) / (4 * n * E[Z^2]^2)
for name, ez2, ez4, eabs in [
    ("Gaussian N(0,1)", 1.0, 3.0, math.sqrt(2 / math.pi)),
    ("Uniform U(-1,1)", 1.0 / 3.0, 1.0 / 5.0, 0.5),
    ("Laplace(0,1)", 2.0, 24.0, 1.0),
]:
    var_abs = ez2 - eabs**2
    var_z2 = ez4 - ez2**2
    rel_var_mae = var_abs / (eabs**2)
    rel_var_rmse = var_z2 / (4.0 * ez2**2)
    print(f"{name:16s}: n*RelVar(MAE)={rel_var_mae:.4f}, n*RelVar(RMSE)={rel_var_rmse:.4f}, ARE(RMSE/MAE)={rel_var_mae/rel_var_rmse:.4f}")
