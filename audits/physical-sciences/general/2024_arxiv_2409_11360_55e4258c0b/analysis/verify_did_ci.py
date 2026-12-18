import math

# Reported difference-in-differences result for the within-culture increase:
# p = 0.30, 95% CI = [-0.018, 0.006] cosine-similarity units
lo, hi, p = -0.018, 0.006, 0.30
width = hi - lo
mid = (lo + hi) / 2
implied_se = width / (2 * 1.96)
print(f"CI midpoint={mid:.3f}, width={width:.3f}, implied SE={implied_se:.4f}, midpoint/SE={mid/implied_se:.2f} (consistent with p~0.30 for a test of zero difference)")
print(f"Differences between cohorts compatible with the reported CI range from {lo:.3f} to {hi:.3f} cosine units")
print(f"Largest compatible difference in magnitude: {max(abs(lo), abs(hi)):.3f} cosine units")
print(f"Scale check: 0.018 is {0.018/0.11:.2f} times the smallest reported SD in this section (0.11, cross-culture No AI)")
print("A test of zero difference with p=0.30 does not by itself prove the two increases are similar; that would need a pre-set similarity margin and an equivalence test, neither of which is reported with this result.")
