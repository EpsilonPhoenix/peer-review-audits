import math
# Table 11 (printed), vasculitis row: reported OR 1.3 (95% CI 0.7 to 1.3).
or_value, lo, hi = 1.3, 0.7, 1.3
centre = math.sqrt(lo * hi)
print(f"reported OR = {or_value}, CI = {lo} to {hi}")
print(f"geometric centre of CI = sqrt({lo}*{hi}) = {centre:.3f}")
print(f"OR / geometric centre = {or_value/centre:.3f}")
# Allow for rounding to one decimal place:
# true OR in [1.25, 1.35), true lo in [0.65, 0.75), true hi in [1.25, 1.35)
centre_lo = math.sqrt(0.65 * 1.25)
centre_hi = math.sqrt(0.75 * 1.35)
print(f"possible geometric centre allowing one-decimal rounding = {centre_lo:.3f} to {centre_hi:.3f}")
print(f"possible OR allowing one-decimal rounding = 1.25 to 1.35")
print(f"rounding intervals overlap? {centre_lo < 1.35 and 1.25 < centre_hi}")
# Control: another row in the same table, immunodeficiency 2.0 (1.0 to 4.0)
print(f"control immunodeficiency: sqrt(1.0*4.0) = {math.sqrt(1.0*4.0):.3f} vs reported OR 2.0")
