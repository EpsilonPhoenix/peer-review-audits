import math

# Inputs hardcoded from the paper's survival illustration (Section 5.2, Step 2):
# Ensor et al. development data: n = 1200 participants, E = 161 events, T = 2483 person-years.
n = 1200
E = 161
T = 2483

lam_hat = E / T

# Equation (13) as printed in Section 3.1 uses a plus sign:
#   ln Lnull = E ln(lambda) + lambda*T = E ln(E/T) + E   at lambda = E/T
lnLnull_printed = E * math.log(lam_hat) + E

# Exponential (equivalently Poisson with exposure) log-likelihood, with any
# event-time constant removed consistently from both models, is:
#   ln L(lambda) = E ln(lambda) - lambda*T
# maximised at lambda = E/T, giving E ln(E/T) - E.
lnLnull_correct = E * math.log(lam_hat) - E

# Derivative check at lambda_hat: correct form has derivative 0 (a maximum);
# printed form has derivative E/lambda + T > 0 for every lambda > 0.
deriv_correct = E / lam_hat - T
deriv_printed = E / lam_hat + T

# Equation (23): max(R2_CS_app) = 1 - exp(2 lnLnull / n)
max_printed = 1 - math.exp(2 * lnLnull_printed / n)
max_correct = 1 - math.exp(2 * lnLnull_correct / n)

# Equation (26): required shrinkage >= R2_CS_adj / (R2_CS_adj + delta*max), delta = 0.05
def required_shrinkage(r2_adj, max_r2):
    return r2_adj / (r2_adj + 0.05 * max_r2)

# Two cases: the paper's survival-example adjusted value 0.051, and an
# illustrative larger anticipated value 0.20 to show threshold crossing at 0.90.
for r2_adj in (0.051, 0.20):
    print(f"R2_adj={r2_adj:.3f} required_SVH_printed={required_shrinkage(r2_adj, max_printed):.4f} "
          f"required_SVH_correct={required_shrinkage(r2_adj, max_correct):.4f}")

print(f"lambda_hat={lam_hat:.6f}")
print(f"lnLnull_printed={lnLnull_printed:.4f}")
print(f"lnLnull_correct={lnLnull_correct:.4f}")
print(f"deriv_correct_at_lambda_hat={deriv_correct:.4f}")
print(f"deriv_printed_at_lambda_hat={deriv_printed:.4f}")
print(f"maxR2_printed={max_printed:.6f}")
print(f"maxR2_correct={max_correct:.6f}")
