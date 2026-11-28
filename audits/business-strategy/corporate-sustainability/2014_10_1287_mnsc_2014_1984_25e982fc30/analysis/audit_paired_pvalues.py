import math
import numpy as np
from scipy import stats

# Test ALL possible paired tests on M <= 37 matched pairs (since n_Low = 37, at most 37 pairs have both firms in SAM!)
# For a binary pair test on M pairs with n01 (Low=0, High=1) and n10 (Low=1, High=0):
# Constraints: n10 <= k_low, n01 <= k_high, n01 + n10 <= M, c = k_low - n10 >= 0, c + n01 <= k_high (wait: if M < 37, even fewer)
# Wait: for M pairs, how many possible paired t-test / McNemar p-values exist for (k_low=1, k_high=4) -> 2.7% vs 5.4%?
print("=== Paired test check for 2.7% vs 5.4% (k_low=1 out of 37, k_high=4 out of 74) ===")
print("Reported p-values: 0.461 (Table 5B Customer Lifestyle) and 0.589 (Table 5D Auditor Comp Disc)")
hits_461 = []
hits_589 = []
for M in range(10, 38):
    for n10 in range(0, 2): # at most 1 Low=1 firm!
        for n01 in range(0, 5): # at most 4 High=1 firms!
            if n01 + n10 == 0 or n01 + n10 > M:
                continue
            d = np.array([1]*n01 + [-1]*n10 + [0]*(M - n01 - n10))
            if np.std(d) == 0:
                continue
            _, pt = stats.ttest_1samp(d, 0.0)
            p_mc = stats.chi2.sf((n01 - n10)**2 / (n01 + n10), 1)
            p_ex = stats.binomtest(min(n01, n10), n01 + n10, 0.5).pvalue
            if abs(pt - 0.461) < 0.02 or abs(p_mc - 0.461) < 0.02:
                hits_461.append((M, n10, n01, round(pt,3), round(p_mc,3), round(p_ex,3)))
            if abs(pt - 0.589) < 0.02 or abs(p_mc - 0.589) < 0.02:
                hits_589.append((M, n10, n01, round(pt,3), round(p_mc,3), round(p_ex,3)))
print(f"  Matches near 0.461 (n10<=1, n01<=4, M<=37): {hits_461[:8]} (total {len(hits_461)})")
print(f"  Matches near 0.589 (n10<=1, n01<=4, M<=37): {hits_589[:8]} (total {len(hits_589)})")

# Print ALL achievable paired t-test p-values for (n10 in {0,1}, n01 in {0,1,2,3,4}) at M=37:
print("\nAll achievable paired t-test / McNemar p-values at M=37 for k_low<=1, k_high<=4:")
for n10 in range(0, 2):
    for n01 in range(0, 5):
        if n01 + n10 == 0: continue
        d = np.array([1]*n01 + [-1]*n10 + [0]*(37 - n01 - n10))
        _, pt = stats.ttest_1samp(d, 0.0)
        p_mc = stats.chi2.sf((n01 - n10)**2 / (n01 + n10), 1)
        p_ex = stats.binomtest(min(n01, n10), n01 + n10, 0.5).pvalue
        print(f"  n10={n10}, n01={n01}: paired_t={pt:.4f}, mcnemar={p_mc:.4f}, exact={p_ex:.4f}")

# Check ALL achievable paired t-test p-values at M=37 for 5D Info Coll Review (k_low=2, k_high=11 -> rep 0.058)
# and 5D Rel Mgmt Interviews (k_low=2, k_high=9 -> rep 0.089) and 5D Std Ext Audits (k_low=2, k_high=9 -> rep 0.058):
print("\n=== Paired test check at M=37 for n10<=2, n01<=11 (near 0.058 or 0.089) ===")
for n10 in range(0, 3):
    for n01 in range(0, 12):
        if n01 + n10 == 0: continue
        d = np.array([1]*n01 + [-1]*n10 + [0]*(37 - n01 - n10))
        _, pt = stats.ttest_1samp(d, 0.0)
        p_mc = stats.chi2.sf((n01 - n10)**2 / (n01 + n10), 1)
        if abs(pt - 0.058) < 0.005 or abs(pt - 0.089) < 0.005 or abs(p_mc - 0.058) < 0.005 or abs(p_mc - 0.089) < 0.005:
            print(f"  n10={n10}, n01={n01}: paired_t={pt:.4f}, mcnemar={p_mc:.4f}")
