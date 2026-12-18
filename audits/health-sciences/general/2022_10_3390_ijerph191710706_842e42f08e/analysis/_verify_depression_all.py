# Section 3.6 ranges. Hardcoded values are the paper's own Section 3.6 / Table A2 numbers.
# Pohl et al. [48] depression partition: none 37.1 + mild 58.9 + moderate 3.5 + severe 0.6.
pohl_total = 37.1 + 58.9 + 3.5 + 0.6
any_dep = 58.9 + 3.5 + 0.6
print(f"Pohl [48] none+mild+moderate+severe = {round(pohl_total, 1)} (a partition of 100%)")
print(f"Pohl [48] any depression (mild+moderate+severe) = {round(any_dep, 1)}%")
print("=> 0.6% used as the overall and post-2020 minimum is the severe-only category, while about 63% of that sample had some depression")
# Desouky et al. [28]: mild 19.7 + moderate 2.8 + severe 0.7 equals the 23.2% overall depression rate.
print(f"Desouky [28]: 19.7 + 2.8 + 0.7 = {19.7 + 2.8 + 0.7:.1f} (overall depression rate in Table A2: 23.2%)")
print("=> 0.7% used as the pre-2020 minimum is the severe-only category")
print("Bianchi et al. [60] 85% pre-2020 maximum: figure is within teachers identified as burned out, not the whole sample")
print("Capone et al. [59] 85.7% post-2020 maximum: severe rating within the 'languishing' subgroup only (a 'flourishing' group is also reported)")
