# BJHP within-journal Mann-Whitney: n1=26 justifying, n2=27 non-justifying, U=237.
# The paper also reports the same within-journal test for BMJ and SHI (3 tests in total)
# and describes the BJHP result only as p<.05, with no correction for multiple tests.
import math
n1, n2, u = 26, 27, 237
mean_u = n1 * n2 / 2
sd_u = math.sqrt(n1 * n2 * (n1 + n2 + 1) / 12)
z = abs(u - mean_u) / sd_u
p_two_sided = math.erfc(z / math.sqrt(2))
print(f"Mean U = {mean_u:.1f}, SD(U) = {sd_u:.4f}, z = {z:.4f}")
print(f"Unadjusted two-sided normal p = {p_two_sided:.4f} (paper reports p<.05)")
print(f"Bonferroni correction for 3 within-journal tests: p_adj = 3*{p_two_sided:.4f} = {3*p_two_sided:.4f}")
print(f"Bonferroni threshold at familywise .05 for 3 tests = {0.05/3:.4f}; unadjusted p exceeds it")
