import math

# Ocean sink for 2011-2020, Section 3.7.3 of the paper:
#   GOBMs (process models):          2.5 +/- 0.6 GtC/yr
#   fCO2-based data products:        3.1 +/- 0.5 GtC/yr
# Best estimate in Table 6: (2.5 + 3.1) / 2 = 2.8 +/- 0.4 GtC/yr
# Appendix C3.1: the Watson et al. skin-temperature adjustment
# "leads to an upward correction of the ocean carbon sink, up to
#  0.9 GtC/yr, that, if correct, should be applied to all
#  fCO2-based flux estimates."
gobm = 2.5
gobm_sigma = 0.6
dp = 3.1
dp_sigma = 0.5
skin_correction = 0.9

best_reported = (gobm + dp) / 2
best_with_skin = (gobm + dp + skin_correction) / 2
shift = best_with_skin - best_reported

sigma_reported = math.sqrt((gobm_sigma**2 + dp_sigma**2) / 4)
dp_sigma_with_skin = math.sqrt(dp_sigma**2 + skin_correction**2)
sigma_with_skin = math.sqrt((gobm_sigma**2 + dp_sigma_with_skin**2) / 4)

print(f"reported best estimate = (2.5 + 3.1) / 2 = {best_reported:.2f} GtC/yr")
print(f"sigma from 0.6 and 0.5 as in paper = {sigma_reported:.2f} GtC/yr (reported as 0.4)")
print(f"best estimate with +0.9 skin correction on all data products = {best_with_skin:.2f} GtC/yr")
print(f"shift = {shift:.2f} GtC/yr; shift exceeds stated 0.4 GtC/yr uncertainty: {shift > 0.4}")
print(f"data-product sigma with 0.9 term in quadrature = {dp_sigma_with_skin:.2f} GtC/yr (paper uses 0.5)")
print(f"combined sigma with skin term = {sigma_with_skin:.2f} GtC/yr (paper reports 0.4)")
