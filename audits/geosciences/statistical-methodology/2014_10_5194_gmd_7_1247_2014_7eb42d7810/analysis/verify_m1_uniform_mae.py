"""Verification for Meta-Reviewer Ticket M1: MAE vs RMSE on Uniform, Normal, and Laplace error distributions."""
import numpy as np
import sympy as sp

a, sigma, b = sp.symbols("a sigma b", positive=True)
x = sp.Symbol("x", real=True)


def scale_efficiency(pdf, param, lo, hi, name):
    e_abs = sp.simplify(sp.integrate(sp.Abs(x) * pdf, (x, lo, hi)))
    e_x2 = sp.simplify(sp.integrate(x**2 * pdf, (x, lo, hi)))
    e_x4 = sp.simplify(sp.integrate(x**4 * pdf, (x, lo, hi)))
    var_abs = sp.simplify(e_x2 - e_abs**2)
    var_x2 = sp.simplify(e_x4 - e_x2**2)
    # Relative asymptotic variance n * Var(theta_hat / theta)
    rv_mae = sp.simplify(var_abs / e_abs**2)
    rv_rmse = sp.simplify(var_x2 / (4 * e_x2**2))
    are_mae_vs_rmse = sp.simplify(rv_rmse / rv_mae)
    print(f"{name}:")
    print(f"  n*Var(hat_scale_MAE / scale)  = {rv_mae} = {float(rv_mae):.6f}")
    print(f"  n*Var(hat_scale_RMSE / scale) = {rv_rmse} = {float(rv_rmse):.6f}")
    print(f"  ARE(MAE vs RMSE) = {are_mae_vs_rmse} = {float(are_mae_vs_rmse):.6f} (Var ratio MAE/RMSE = {float(1/are_mae_vs_rmse):.6f})")
    return rv_mae, rv_rmse, are_mae_vs_rmse


rv_mae_u, rv_rmse_u, are_u = scale_efficiency(sp.Rational(1, 2) / a, a, -a, a, "Uniform(-a, a)")
rv_mae_n, rv_rmse_n, are_n = scale_efficiency(
    sp.exp(-x**2 / (2 * sigma**2)) / (sigma * sp.sqrt(2 * sp.pi)), sigma, -sp.oo, sp.oo, "Normal(0, sigma^2)"
)
rv_mae_l, rv_rmse_l, are_l = scale_efficiency(
    sp.exp(-sp.Abs(x) / b) / (2 * b), b, -sp.oo, sp.oo, "Laplace(0, b)"
)

# Location estimation ARE (sample median = L1/MAE minimizer vs sample mean = L2/RMSE minimizer)
# Asymptotic variance of median = 1 / (4 * n * f(0)^2)
var_mean_u = a**2 / 3
var_med_u = sp.simplify(1 / (4 * (sp.Rational(1, 2) / a) ** 2))
are_loc_u = sp.simplify(var_mean_u / var_med_u)

var_mean_n = sigma**2
var_med_n = sp.simplify(1 / (4 * (1 / (sigma * sp.sqrt(2 * sp.pi))) ** 2))
are_loc_n = sp.simplify(var_mean_n / var_med_n)

var_mean_l = 2 * b**2
var_med_l = sp.simplify(1 / (4 * (1 / (2 * b)) ** 2))
are_loc_l = sp.simplify(var_mean_l / var_med_l)

print("\nLocation estimation ARE (L1/MAE median vs L2/RMSE mean):")
print(f"  Uniform(-a, a): ARE = {are_loc_u} = {float(are_loc_u):.6f} (median has {float(1/are_loc_u):.2f}x larger variance than mean)")
print(f"  Normal(0, s^2): ARE = {are_loc_n} = {float(are_loc_n):.6f} (median has {float(1/are_loc_n):.4f}x larger variance than mean)")
print(f"  Laplace(0, b):  ARE = {are_loc_l} = {float(are_loc_l):.6f} (median is {float(are_loc_l):.2f}x more efficient than mean)")

# Verify key inequalities symbolically
assert are_u == sp.Rational(3, 5)
assert are_u < are_n < 1 < are_l
assert are_loc_u == sp.Rational(1, 3)
assert are_loc_u < are_loc_n < 1 < are_loc_l

# Finite-sample Monte Carlo verification at n = 100 for Uniform(-1, 1)
rng = np.random.default_rng(2014)
X = rng.uniform(-1.0, 1.0, size=(200_000, 100))
a_mae = 2.0 * np.mean(np.abs(X), axis=1)
a_rmse = np.sqrt(3.0 * np.mean(X**2, axis=1))
a_linf = np.max(np.abs(X), axis=1) * (101.0 / 100.0)
mse_mae = float(np.mean((a_mae - 1.0) ** 2))
mse_rmse = float(np.mean((a_rmse - 1.0) ** 2))
mse_linf = float(np.mean((a_linf - 1.0) ** 2))
print(f"\nMonte Carlo Uniform(-1, 1), n=100 (200k trials):")
print(f"  MSE(2*MAE)         = {mse_mae:.6f}")
print(f"  MSE(sqrt(3)*RMSE)  = {mse_rmse:.6f}")
print(f"  MSE(L_inf MLE)     = {mse_linf:.6f}")
print(f"  Ratio MSE(MAE)/MSE(RMSE) = {mse_mae / mse_rmse:.4f} (theory 1.6667)")
assert mse_mae > 1.6 * mse_rmse > 10 * mse_linf
print("\nALL CHECKS PASSED: Uniform(-a, a) favors L_inf (MLE) and even RMSE over MAE; Laplace(0, b) is the distribution where MAE is optimal.")
