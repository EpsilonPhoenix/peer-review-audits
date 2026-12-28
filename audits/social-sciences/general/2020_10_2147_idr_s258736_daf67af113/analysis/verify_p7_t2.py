# Self-contained verification of Table 3 Sex COR inversion & Income scaling
# Source: Akalu et al. (2020), Infect Drug Resist 13:1839-1848, Table 3 & Results
import math
a, b, c, d = 50, 108, 87, 159  # Female (Yes, No), Male (Yes, No)
or_val = (a * d) / (b * c)
se = math.sqrt(1/a + 1/b + 1/c + 1/d)
lo, hi = math.exp(math.log(or_val) - 1.959964*se), math.exp(math.log(or_val) + 1.959964*se)
inv_or = 1.0 / or_val
inv_lo, inv_hi = 1.0 / hi, 1.0 / lo
print(f"Female vs Male COR: calc={or_val:.2f} ({lo:.2f}-{hi:.2f}) | reported=1.2 (0.78-1.80)")
print(f"Male vs Female (inv): calc={inv_or:.2f} ({inv_lo:.2f}-{inv_hi:.2f})")
print(f"Income AOR=0.8 per 1 ETB -> per 100 ETB = {0.8**100:.2e}, per 1000 ETB = {0.8**1000:.2e}")
assert abs(or_val - 0.85) < 0.01 and abs(inv_or - 1.18) < 0.01
print("CONFIRMED: Sex COR is inverted (Male vs Female), and income AOR=0.8 cannot be per 1 ETB.")
