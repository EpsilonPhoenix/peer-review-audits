import math

# Section 3.6.2 trends since 2010 (Gt C yr-1 per decade), hardcoded from paper:
gobm, gobm_sd = 0.16, 0.15
fco2, fco2_sd = 0.42, 0.18

ratio = fco2 / gobm
diff = fco2 - gobm
se_diff = math.sqrt(gobm_sd**2 + fco2_sd**2)
z = diff / se_diff
p = math.erfc(abs(z) / math.sqrt(2.0))
se_log_ratio = math.sqrt((gobm_sd / gobm) ** 2 + (fco2_sd / fco2) ** 2)
lo = math.exp(math.log(ratio) - 1.96 * se_log_ratio)
hi = math.exp(math.log(ratio) + 1.96 * se_log_ratio)

print(f"since 2010: ratio of point estimates = {ratio:.2f}")
print(f"difference = {diff:.2f} Gt C yr-1 per decade, SE(difference) = {se_diff:.3f}, z = {z:.2f}, two-sided p = {p:.3f}")
print(f"GOBM trend in units of its own uncertainty = {gobm / gobm_sd:.2f}")
print(f"approx. 95% CI for the ratio = [{lo:.2f}, {hi:.2f}]")
print(f"95% CI for the difference = [{diff - 1.96 * se_diff:.2f}, {diff + 1.96 * se_diff:.2f}]")

# Same calculation for the since-2002 trends quoted in the same paragraph:
gobm2, gobm2_sd = 0.24, 0.07
fco2_2, fco2_2_sd = 0.48, 0.11
diff2 = fco2_2 - gobm2
se2 = math.sqrt(gobm2_sd**2 + fco2_2_sd**2)
z2 = diff2 / se2
p2 = math.erfc(abs(z2) / math.sqrt(2.0))
print(f"since 2002: ratio = {fco2_2 / gobm2:.2f}, difference = {diff2:.2f}, SE = {se2:.3f}, z = {z2:.2f}, two-sided p = {p2:.3f}")
