"""pp. 281-282: percent agreement is an estimate needing a CI."""
import math

from scipy.stats import beta


def cp_ci(k, n):
    lo = beta.ppf(0.025, k, n - k + 1) if k > 0 else 0.0
    hi = beta.ppf(0.975, k + 1, n - k) if k < n else 1.0
    return lo, hi


# Cases: Table 1 (p. 278) 8/10; p. 281 minimum n=30 at 80%; Figure 3 209/222.
for label, k, n in [("Table 1", 8, 10), ("Minimum n=30", 24, 30),
                    ("Figure 3", 209, 222)]:
    p = k / n
    se = math.sqrt(p * (1 - p) / n)
    lo, hi = cp_ci(k, n)
    print(f"{label}: {k}/{n}={100 * p:.1f}%, SE={se:.4f}, "
          f"95% exact CI=[{100 * lo:.1f}%, {100 * hi:.1f}%]")
# p. 281's own SE_kappa variance is Var(p_hat)/(1-p_e)^2 (p=.94, p_e=.57).
p, pe, n = 0.94, 0.57, 222
var_p = p * (1 - p) / n
var_k = p * (1 - p) / (n * (1 - pe) ** 2)
print(f"Var(p_hat)={var_p:.8f}; Var(p_hat)/(1-p_e)^2={var_p / (1 - pe) ** 2:.8f}")
print(f"Prescribed Var(SE_kappa^2)={var_k:.8f}; identical: "
      f"{abs(var_k - var_p / (1 - pe) ** 2) < 1e-15}")
lo10, hi10 = cp_ci(8, 10)
lo30, hi30 = cp_ci(24, 30)
lo222, hi222 = cp_ci(209, 222)
assert abs(lo10 - 0.4439) < 5e-4 and abs(hi10 - 0.9748) < 5e-4
assert abs(lo30 - 0.6143) < 5e-4 and abs(hi30 - 0.9229) < 5e-4
assert abs(lo222 - 0.9019) < 5e-4 and abs(hi222 - 0.9685) < 5e-4
