# Standalone R3 scenario check: hardcoded numbers extracted from the paper.
# Section 3.7.3: GOBMs 2.5 GtC/yr, fCO2 data products 3.1 GtC/yr (2011-2020);
# atmospheric inversions 2.6 to 3.1 GtC/yr.
# Appendix C3.1: skin-temperature correction up to 0.9 GtC/yr, if correct
# applicable to all fCO2-based flux estimates.
# Section 3.8.2: reported BIM -0.3 GtC/yr on average over 2011-2020,
# BIM uncertainty 1.1 GtC/yr; the "nearly 4" scenario is explicitly for
# SOCEAN based on data products alone.
gobm = 2.5
dp = 3.1
skin_max = 0.9
reported_best = (gobm + dp) / 2
reported_sigma = 0.4
inv_low = 2.6
inv_high = 3.1
bim_reported = -0.3
bim_uncertainty = 1.1

# Scenario A (ticket's estimator): averaged best estimate + endpoint correction on DP half
avg_endpoint = (gobm + dp + skin_max) / 2
bim_avg = bim_reported - (avg_endpoint - reported_best)
# Scenario B (paper's "nearly 4" clause): data products alone + correction
dp_alone_endpoint = dp + skin_max
bim_dp_alone = bim_reported - (dp_alone_endpoint - reported_best)

print(f"reported best estimate = (2.5 + 3.1) / 2 = {reported_best:.2f} GtC/yr")
print(f"A averaged endpoint = (2.5 + 3.1 + 0.9) / 2 = {avg_endpoint:.2f} GtC/yr")
print(f"A excess over inversion top 3.1 = {avg_endpoint - inv_high:.2f} GtC/yr")
print(f"A excess over reported +1sigma bound 3.2 = {avg_endpoint - (reported_best + reported_sigma):.2f} GtC/yr")
print(f"A implied BIM = -0.3 - ({avg_endpoint:.2f} - {reported_best:.2f}) = {bim_avg:.2f} GtC/yr; |BIM| < 1.1 uncertainty: {abs(bim_avg) < bim_uncertainty}")
print(f"B data-products-alone endpoint = 3.1 + 0.9 = {dp_alone_endpoint:.2f} GtC/yr")
print(f"B excess over inversion top 3.1 = {dp_alone_endpoint - inv_high:.2f} GtC/yr")
print(f"B implied BIM = -0.3 - ({dp_alone_endpoint:.2f} - {reported_best:.2f}) = {bim_dp_alone:.2f} GtC/yr; |BIM| > 1.0: {abs(bim_dp_alone) > 1.0}")
