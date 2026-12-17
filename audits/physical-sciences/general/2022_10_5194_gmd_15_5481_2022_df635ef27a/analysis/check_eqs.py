# Standalone checks of Eqs. (8)-(14) as printed, against Eqs. (10) and (13).
import math

# --- Normal case: Eq. (8) as printed vs Eq. (10) ---
# Eq. (8) printed: 1/sqrt(2*pi*sigma^2) * prod_i exp(-e_i^2/(2 sigma^2))
# Eq. (10) printed: log L = -n log sigma - (n/2) log(2 pi) - sum e_i^2/(2 sigma^2)
e = [1.0, -1.0, 2.0]
n = len(e)
sigma = 2.0
sse = sum(x * x for x in e)
log_eq8_literal = -0.5 * math.log(2 * math.pi * sigma**2) - sse / (2 * sigma**2)
log_eq10 = -n * math.log(sigma) - (n / 2) * math.log(2 * math.pi) - sse / (2 * sigma**2)
print("Normal: log L from Eq. (8) as printed =", log_eq8_literal)
print("Normal: log L from Eq. (10) =", log_eq10)
print("Normal: Eq. (10) minus Eq. (8) =", log_eq10 - log_eq8_literal)
print("Normal: (n-1)/2 * log(2*pi*sigma^2) =", ((n - 1) / 2) * math.log(2 * math.pi * sigma**2))

# --- Laplace case: Eq. (12) as printed vs Eq. (13) ---
# Eq. (12) printed: (1/(2b)) * exp(-|y - f(theta, x_i)|/b)  [single term, no product]
# Eq. (13) printed: log L = -n log(2b) - (1/b) sum_i |y_i - f(theta, x_i)|
b = 1.5
log_eq12_literal = -math.log(2 * b) - abs(e[0]) / b
log_eq13 = -n * math.log(2 * b) - sum(abs(x) for x in e) / b
print("Laplace: log L from Eq. (12) as printed (first term only) =", log_eq12_literal)
print("Laplace: log L from Eq. (13) =", log_eq13)
print("Laplace: Eq. (13) minus Eq. (12) literal =", log_eq13 - log_eq12_literal)

# --- L2 norm naming in Eq. (11) ---
# Eq. (11) is sum_i e_i^2. The L2 norm is sqrt(sum_i e_i^2).
e2 = [3.0, 4.0]
n2 = len(e2)
sum_sq = sum(x * x for x in e2)
l2_norm = math.sqrt(sum_sq)
mse = sum_sq / n2
print("L2 check: sum of squared errors =", sum_sq)
print("L2 check: L2 norm = sqrt(sum of squares) =", l2_norm)
print("L2 check: (L2 norm)/n =", l2_norm / n2)
print("L2 check: MSE = (sum of squares)/n =", mse)
print("L2 check: MSE equals (L2 norm)/n:", mse == l2_norm / n2)
