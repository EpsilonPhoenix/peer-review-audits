# Hardcoded numbers quoted from Section X.D of the paper:
# 646 checks, reported as 82% correct / 1% error / 17% rejects.
# Section X (bank's viability threshold): 50% read with less than 1% error.
n = 646
error_counts_rounding_to_1pct = [k for k in range(n + 1) if 0.5 <= 100 * k / n < 1.5]
print(f"n={n}")
print(f"integer error counts that round to 1%: {error_counts_rounding_to_1pct}")
print(f"corresponding error rates (%): {[round(100 * k / n, 2) for k in error_counts_rounding_to_1pct]}")
print(f"counts below the 1% threshold: {[k for k in error_counts_rounding_to_1pct if 100 * k / n < 1]}")
print(f"counts at or above the 1% threshold: {[k for k in error_counts_rounding_to_1pct if 100 * k / n >= 1]}")
