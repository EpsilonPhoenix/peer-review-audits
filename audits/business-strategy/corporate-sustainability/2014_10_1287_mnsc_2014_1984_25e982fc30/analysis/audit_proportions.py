import math
import numpy as np
from scipy import stats

# Let's test Table 5B, 5D, 2A, 5A, 5C, 6A for ALL standard tests at n=74, n=37, n=90, and all possible (n_low, n_high)
rows_to_check = [
    # (table, item, p_low, p_high, p_rep)
    ("2A", "Formal Board Resp", 21.6, 52.7, "<0.001"),
    ("2A", "Sustainability comm", 14.7, 40.9, "<0.001"),
    ("2A", "Comp: Social", 21.6, 35.1, 0.022),
    ("2A", "Comp: Env", 8.1, 17.6, 0.011),
    ("2A", "Comp: Ext Percep", 10.8, 32.4, 0.004),
    ("5A", "HR Perf Ind", 16.2, 54.1, "<0.001"),
    ("5A", "KPI Fatalities", 26.3, 77.4, "<0.001"),
    ("5A", "KPI Near Miss", 26.3, 64.5, "<0.001"),
    ("5A", "KPI Perf Track", 89.5, 95.2, 0.871),
    ("5B", "Customer Lifestyle", 2.7, 5.4, 0.461),
    ("5B", "Geo Segmentation", 10.8, 18.9, 0.101),
    ("5B", "Potential LTV", 2.7, 8.1, 0.164),
    ("5B", "Cust Gen Rev", 8.1, 18.9, 0.041),
    ("5B", "Hist Sales Trends", 8.1, 16.2, 0.100),
    ("5B", "Products Bought", 8.1, 14.9, 0.194),
    ("5B", "Cost Of Service", 2.7, 6.8, 0.279),
    ("5C", "Env Data Avail", 0.0, 12.3, 0.018),
    ("5C", "Product LCA", 0.0, 6.6, 0.052),
    ("5C", "Grievance Process", 0.0, 8.1, 0.039),
    ("5C", "Labor Standards", 8.1, 18.6, 0.020),
    ("5C", "Natl Std Comp", 8.1, 14.9, 0.057),
    ("5D", "Sust report ext audit", 1.4, 11.1, 0.017),
    ("5D", "Info Coll Review", 5.4, 14.9, 0.058),
    ("5D", "Rel Mgmt Interviews", 5.4, 12.2, 0.089),
    ("5D", "Mapping vs Stds", 2.7, 16.2, 0.031),
    ("5D", "Auditor Comp Disc", 2.7, 5.4, 0.589),
    ("5D", "Sample Site Visits", 2.7, 12.2, 0.058),
    ("5D", "Stakeholder Consult", 0.0, 5.4, 0.131),
    ("5D", "External Audits", 8.1, 12.2, 0.221),
    ("5D", "Std Ext Audits", 5.4, 12.2, 0.058),
    ("5D", "Internal Audits", 5.4, 13.5, 0.046),
    ("6A", "Social Integrated", 5.4, 25.7, 0.008),
    ("6A", "Env Integrated", 10.8, 32.4, 0.011),
]

def two_prop_tests(k1, n1, k2, n2):
    p1 = k1 / n1
    p2 = k2 / n2
    # 1. Two-sample z-test (pooled)
    p_pool = (k1 + k2) / (n1 + n2)
    se_pool = math.sqrt(p_pool * (1 - p_pool) * (1/n1 + 1/n2)) if 0 < p_pool < 1 else 1e-9
    z_pool = (p2 - p1) / se_pool
    pz_pool = 2 * stats.norm.sf(abs(z_pool))
    # 2. Student t-test on 0/1
    s1 = math.sqrt(n1/(n1-1) * p1 * (1 - p1)) if n1 > 1 else 0
    s2 = math.sqrt(n2/(n2-1) * p2 * (1 - p2)) if n2 > 1 else 0
    _, pt_eq = stats.ttest_ind_from_stats(p1, s1, n1, p2, s2, n2, equal_var=True)
    _, pt_w = stats.ttest_ind_from_stats(p1, s1, n1, p2, s2, n2, equal_var=False)
    # 3. Fisher exact
    _, p_fish = stats.fisher_exact([[k1, n1 - k1], [k2, n2 - k2]])
    # 4. Chi2 with Yates
    _, p_yates, _, _ = stats.chi2_contingency([[k1, n1 - k1], [k2, n2 - k2]], correction=True)
    return {
        "z_pool": pz_pool,
        "t_eq": pt_eq,
        "t_welch": pt_w,
        "fisher": p_fish,
        "chi2_yates": p_yates,
    }

print("=== CHECKING n1=74, n2=74 (and n1=37, n2=74) ===")
for tbl, item, pl, ph, prep in rows_to_check:
    if isinstance(prep, str):
        continue
    # Try n1=74, n2=74
    k1_74 = round(pl * 74 / 100)
    k2_74 = round(ph * 74 / 100)
    res74 = two_prop_tests(k1_74, 74, k2_74, 74)
    # Try n1=37, n2=74
    k1_37 = round(pl * 37 / 100)
    res37_74 = two_prop_tests(k1_37, 37, k2_74, 74)
    # Try n1=90, n2=90
    k1_90 = round(pl * 90 / 100)
    k2_90 = round(ph * 90 / 100)
    res90 = two_prop_tests(k1_90, 90, k2_90, 90)
    print(f"{tbl:2s} {item:22s} ({pl:4.1f}% vs {ph:4.1f}%) rep={prep:.3f} | "
          f"74/74 z={res74['z_pool']:.3f} t={res74['t_eq']:.3f} f={res74['fisher']:.3f} | "
          f"37/74 z={res37_74['z_pool']:.3f} t={res37_74['t_eq']:.3f} | "
          f"90/90 z={res90['z_pool']:.3f}")

print("\n=== CHECKING PAIRED TESTS FOR n=74 (ALL POSSIBLE CONCORDANT PAIRS c) ===")
for tbl, item, pl, ph, prep in rows_to_check:
    if isinstance(prep, str):
        continue
    k1 = round(pl * 74 / 100)
    k2 = round(ph * 74 / 100)
    if abs(100*k1/74 - pl) > 0.06 or abs(100*k2/74 - ph) > 0.06:
        continue
    # For matched pairs n=74: c = count of (1,1) pairs, from max(0, k1+k2-74) to min(k1, k2)
    matches = []
    for c in range(max(0, k1 + k2 - 74), min(k1, k2) + 1):
        n10 = k1 - c  # Low=1, High=0
        n01 = k2 - c  # Low=0, High=1
        # Paired t-test on d_i in {-1, 0, +1}
        d = np.array([1]*n01 + [-1]*n10 + [0]*(74 - n01 - n10))
        _, pt = stats.ttest_1samp(d, 0.0)
        # McNemar chi2 (no continuity)
        if n01 + n10 > 0:
            chi2_mc = (n01 - n10)**2 / (n01 + n10)
            p_mc = stats.chi2.sf(chi2_mc, 1)
            # McNemar exact
            p_mc_ex = stats.binomtest(min(n01, n10), n01 + n10, 0.5).pvalue
            # Wilcoxon signed rank (normal approx)
            # Note: for {-1, 0, 1}, Wilcoxon signed rank z is identical to McNemar z!
        else:
            p_mc = 1.0
            p_mc_ex = 1.0
        if min(abs(pt - prep), abs(p_mc - prep), abs(p_mc_ex - prep)) < 0.015:
            matches.append(f"c={c}(n10={n10},n01={n01}): pt={pt:.3f}, mc={p_mc:.3f}, ex={p_mc_ex:.3f}")
    print(f"{tbl:2s} {item:22s} ({k1}/74 vs {k2}/74) rep={prep:.3f} -> {matches}")
