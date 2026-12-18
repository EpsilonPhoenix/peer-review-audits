# Section 3.4 ranges. Hardcoded values are the paper's own Table A1 numbers.
# Shukla et al. [7] depersonalisation partition: high 20.0 + average 16.56 + low 63.43.
dp_total = 20.0 + 16.56 + 63.43
print(f"Shukla [7] depersonalisation high+average+low = {dp_total:.2f} (a partition of 100%)")
print("=> 63.43% is the LOW depersonalisation category, yet Section 3.4 calls it the highest pre-2020 burnout prevalence")
print("Shukla [7] 2.81% used as the overall minimum: Table A1 wording is average burnout on all 3 sub-scales (high on all 3 = 11.88%)")
# Pohl et al. [48] severity partition: mild 26.0 + moderate 70.9 + severe 3.1.
pohl_total = 26.0 + 70.9 + 3.1
print(f"Pohl [48] mild+moderate+severe = {pohl_total:.1f} (a partition of 100%)")
print("=> Section 3.4 post-2020 minimum 3.1% (severe share) and maximum 70.9% (moderate share) are two shares of this single study, not the range across studies")
