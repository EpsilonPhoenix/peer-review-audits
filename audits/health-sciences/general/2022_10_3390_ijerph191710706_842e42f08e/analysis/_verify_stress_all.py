# Section 3.3 ranges. Hardcoded values are the paper's own Section 3.3 / Table A1 numbers.
# Othman et al. [42]: 25.3% mild-to-moderate plus 7.0% severe-to-extremely-severe equals the 32.3% overall stress rate.
print(f"Othman [42]: 25.3 + 7.0 = {25.3 + 7.0:.1f} (overall stress rate given in Section 3.3: 32.3%)")
print("=> the 7.0% used as the pre-2020 minimum is the severe subset of that 32.3% overall rate, not a separate study's overall prevalence")
# Ratanasiripong et al. [40]: Section 3.3 describes the 6.0% minimum itself as severe-to-highly-severe stress.
# Genoud et al. [41]: the 66.0% used as the 2020-2022 maximum is a Table A1 'below average' share.
print("Ratanasiripong [40] 6.0% minimum: described in Section 3.3 as severe-to-highly-severe stress only")
print("Genoud [41] 66.0% maximum: Table A1 value is 66% below average for stress, depression and anxiety")
print("Desouky [28] 100% maximum: Table A1 occupational-stress rate at any level")
print("=> the range compares severe-only subsets and a below-average share against any-level overall rates")
