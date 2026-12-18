import math
def p_from_ci(estimate, lower, upper):
    se = (upper - lower) / (2 * 1.959964)
    z = estimate / se
    p = math.erfc(abs(z) / math.sqrt(2))
    return se, z, p
rows = [
    ("Abstract/Text, rounded", -82.0, -195.0, 31.0, 0.20),
    ("Table 3", -81.9, -195.1, 31.3, 0.15),
]
for label, est, lo, hi, reported in rows:
    se, z, p = p_from_ci(est, lo, hi)
    print(f"{label}: estimate={est}, 95% CI ({lo}, {hi}), SE={se:.3f}, z={z:.3f}, recalculated p={p:.3f}, reported p={reported}")
print("Both reported CIs imply p approximately 0.16, matching Table 3 (0.15) but not the text/abstract (0.20).")
