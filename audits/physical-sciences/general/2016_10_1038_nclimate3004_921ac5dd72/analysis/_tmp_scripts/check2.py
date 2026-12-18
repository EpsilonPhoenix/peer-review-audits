# Standalone check of chance significant area under pixelwise Mann-Kendall tests.
# Hardcoded numbers from Zhu et al.:
#  - Figure 1 legend / Methods: Mann-Kendall test, p<0.05 (95% significance), pixel level.
#  - Main text: significant greening GLASS over 50%, GLOBMAP 43%, GIMMS LAI3g 25%;
#    browning over less than 4% of global vegetated land; grid is 0.5 x 0.5 degrees.
# Assumption stated explicitly: the conventional two-sided 5% test implied by
# reporting significant trends in both directions. Under no true trend the two
# tails are symmetric, so each tail is alpha/2. (A one-sided-per-direction
# reading would put the chance level at 5% per direction, making the browning
# comparison even closer to chance; the two-sided case is the favourable one.)
import math

alpha = 0.05
expected_each_tail_pct = 100.0 * alpha / 2.0
glass = 50.0    # lower bound for "over 50%"
globmap = 43.0
gimms = 25.0
browning_upper = 4.0  # reported as "less than 4%"

print(f"alpha (two-sided): {alpha:.2f}")
print(f"expected chance significant area per tail (%): {expected_each_tail_pct:.1f}")
for name, val in [("GLASS greening (lower bound)", glass), ("GLOBMAP greening", globmap), ("GIMMS greening", gimms)]:
    print(f"{name}: {val:.1f}%  excess over chance = {val-expected_each_tail_pct:.1f} pp  ratio to chance = {val/expected_each_tail_pct:.1f}")
print(f"browning upper bound: {browning_upper:.1f}%  excess over chance < {browning_upper-expected_each_tail_pct:.1f} pp  ratio to chance < {browning_upper/expected_each_tail_pct:.1f}")
# Family-wise chance of at least one false positive among m independent tests
for m in [100, 1000]:
    print(f"P(at least one false positive among {m} independent tests) = {1-(1-alpha)**m:.4f}")
# Total cells in a global 0.5-degree grid (upper-bound grid size, not a vegetated count)
total_cells = int(360/0.5) * int(180/0.5)
print(f"total cells in global 0.5-degree grid: {total_cells}")
print(f"expected false-positive cells per tail if all grid cells tested: {total_cells*alpha/2:.1f}")
