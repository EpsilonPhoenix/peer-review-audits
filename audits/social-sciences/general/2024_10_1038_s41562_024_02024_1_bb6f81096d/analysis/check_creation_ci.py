# Standalone check using only numbers reported in Results section 2.2.
# Decision-task strong synergy: g = -0.27, 95% CI -0.44 to -0.10.
# Creation-task strong synergy: g = 0.19, 95% CI -0.09 to 0.48, n = 34.
# Reported task-type moderation (creation minus decision): p = 0.0061.
import math

def se_from_ci(lo, hi):
    return (hi - lo) / (2 * 1.959964)

def two_sided_normal_p(z):
    return math.erfc(abs(z) / math.sqrt(2.0))

g_decision, lo_decision, hi_decision = -0.27, -0.44, -0.10
g_creation, lo_creation, hi_creation = 0.19, -0.09, 0.48

se_creation = se_from_ci(lo_creation, hi_creation)
z_creation = g_creation / se_creation
p_creation = two_sided_normal_p(z_creation)

se_decision = se_from_ci(lo_decision, hi_decision)
difference = g_creation - g_decision
se_difference = math.hypot(se_creation, se_decision)
z_difference = difference / se_difference
p_difference = two_sided_normal_p(z_difference)

print(f"Creation 95% CI includes 0: {lo_creation <= 0 <= hi_creation}")
print(f"Creation vs zero (normal approximation from CI): z = {z_creation:.2f}, p = {p_creation:.4g}")
print(f"Decision 95% CI includes 0: {lo_decision <= 0 <= hi_decision}")
print(f"Creation-minus-decision difference: {difference:.2f}, normal-approx p = {p_difference:.4g} (paper reports p = 0.0061)")
print("The significant contrast is creation versus decision, not creation versus zero.")
