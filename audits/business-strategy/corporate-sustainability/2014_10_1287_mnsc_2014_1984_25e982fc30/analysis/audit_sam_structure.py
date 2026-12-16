import json, math
from pathlib import Path
from scipy import stats
import numpy as np

WS = Path("/home/epsilon/Desktop/auto-peer-review/data/papers/10_1287_mnsc_2014_1984_25e982fc30")

# 1. Check ALL SAM rows for 1/37 vs 1/74 granularity
sam_rows = [
    ("2A", "Formal Board Resp", 21.6, 52.7, "<0.001"),
    ("2A", "Comp: Social", 21.6, 35.1, 0.022),
    ("2A", "Comp: Env", 8.1, 17.6, 0.011),
    ("2A", "Comp: Ext Percep", 10.8, 32.4, 0.004),
    ("3A", "Opp Risks Exam", 2.7, 31.1, "<0.001"),
    ("3A", "Stakeholder ID", 10.8, 45.9, "<0.001"),
    ("3A", "Training", 0.0, 14.9, "<0.001"),
    ("3A", "Concerns", 2.7, 32.4, "<0.001"),
    ("3A", "Grievance Mech", 2.7, 18.9, "<0.001"),
    ("3A", "Common Und", 13.5, 36.5, "<0.001"),
    ("3A", "Scope Agreement", 8.1, 36.5, "<0.001"),
    ("3A", "Targets", 0.0, 16.2, "<0.001"),
    ("3A", "Board Feedback", 5.4, 32.4, "<0.001"),
    ("3A", "Result Reporting", 0.0, 31.1, "<0.001"),
    ("3A", "Public Reports", 0.0, 20.3, "<0.001"),
    ("5A", "HR Perf Ind", 16.2, 54.1, "<0.001"),
    ("5B", "Customer Lifestyle", 2.7, 5.4, 0.461),
    ("5B", "Geo Segmentation", 10.8, 18.9, 0.101),
    ("5B", "Potential LTV", 2.7, 8.1, 0.164),
    ("5B", "Cust Gen Rev", 8.1, 18.9, 0.041),
    ("5B", "Hist Sales Trends", 8.1, 16.2, 0.100),
    ("5B", "Products Bought", 8.1, 14.9, 0.194),
    ("5B", "Cost Of Service", 2.7, 6.8, 0.279),
    ("5D", "Info Coll Review", 5.4, 14.9, 0.058),
    ("5D", "Data Agg Review", 5.4, 14.9, 0.058),
    ("5D", "Document Review", 5.4, 14.9, 0.058),
    ("5D", "Rel Mgmt Interviews", 5.4, 12.2, 0.089),
    ("5D", "Mapping vs Stds", 2.7, 16.2, 0.031),
    ("5D", "Auditor Comp Disc", 2.7, 5.4, 0.589),
    ("5D", "Rel Mgmt Disc", 5.4, 14.9, 0.058),
    ("5D", "Sample Site Visits", 2.7, 12.2, 0.058),
    ("5D", "Stakeholder Consult", 0.0, 5.4, 0.131),
    ("5D", "External Audits", 8.1, 12.2, 0.221),
    ("5D", "Std Ext Audits", 5.4, 12.2, 0.058),
    ("5D", "Internal Audits", 5.4, 13.5, 0.046),
    ("6A", "Social Integrated", 5.4, 25.7, 0.008),
    ("6A", "Env Integrated", 10.8, 32.4, 0.011),
]

low_nonzero = [r for r in sam_rows if r[2] > 0]
low_odd_74 = [r for r in low_nonzero if round(r[2]*74/100) % 2 == 1]
high_odd_74 = [r for r in sam_rows if round(r[3]*74/100) % 2 == 1]
print(f"SAM rows total: {len(sam_rows)}")
print(f"Low non-zero rows: {len(low_nonzero)}, odd multiples of 1/74: {len(low_odd_74)} (prob if n=74: {0.5**len(low_nonzero):.2e})")
print(f"High rows: {len(sam_rows)}, odd multiples of 1/74: {len(high_odd_74)}")

# Check exact fit to n_low=37 and n_high=74
max_err_low = max(abs(round(r[2]*37/100)/37*100 - r[2]) for r in sam_rows)
max_err_high = max(abs(round(r[3]*74/100)/74*100 - r[3]) for r in sam_rows)
print(f"Max rounding error for n_low=37: {max_err_low:.5f}% (threshold 0.05%)")
print(f"Max rounding error for n_high=74: {max_err_high:.5f}% (threshold 0.05%)")

# Check Table 5A rows 2-4 and Table 5C
print("\n=== Non-74/37 rows in Table 2A, 5A, 5C, 5D, 6A ===")
other_rows = [
    ("2A", "Sustainability comm", 14.7, 40.9),
    ("5A", "KPI Fatalities", 26.3, 77.4),
    ("5A", "KPI Near Miss", 26.3, 64.5),
    ("5A", "KPI Perf Track", 89.5, 95.2),
    ("5C", "EMS", 18.2, 50.0),
    ("5C", "Env Prod Std", 25.7, 45.6),
    ("5C", "Env Data Avail", 0.0, 12.3),
    ("5C", "Env Policy", 0.0, 17.4),
    ("5C", "Product LCA", 0.0, 6.6),
    ("5C", "Human Rights Std", 5.7, 17.4),
    ("5C", "OHS Standards", 25.7, 62.9),
    ("5C", "Grievance Process", 0.0, 8.1),
    ("5C", "Labor Standards", 8.1, 18.6),
    ("5C", "Intl Std Comp", 0.0, 12.3),
    ("5C", "Natl Std Comp", 8.1, 14.9),
    ("5D", "Sust report ext audit", 1.4, 11.1),
]
for tbl, item, pl, ph in other_rows:
    vl = [n for n in range(1, 91) if abs(round(pl*n/100)/n*100 - pl) <= 0.05001]
    vh = [n for n in range(1, 91) if abs(round(ph*n/100)/n*100 - ph) <= 0.05001]
    print(f"{tbl} {item:22s}: Low={pl:5.1f}% valid n={vl[:10]} | High={ph:5.1f}% valid n={vh[:10]}")

# Check Table 5A rows 2-4 common denominators:
l_5a = [26.3, 26.3, 89.5]
h_5a = [77.4, 64.5, 95.2]
vl_5a = [n for n in range(1, 91) if all(abs(round(p*n/100)/n*100 - p) <= 0.05001 for p in l_5a)]
vh_5a = [n for n in range(1, 91) if all(abs(round(p*n/100)/n*100 - p) <= 0.05001 for p in h_5a)]
print(f"\nTable 5A rows 2-4 valid n_low: {vl_5a}, valid n_high: {vh_5a}")

# For Table 5A row 4 (89.5% vs 95.2%, rep p = 0.871):
print("\n=== Table 5A Row 4 (89.5% vs 95.2%, rep p=0.871) across ALL valid (n_low, n_high) ===")
for n1 in vl_5a:
    for n2 in vh_5a:
        k1 = round(89.5 * n1 / 100)
        k2 = round(95.2 * n2 / 100)
        p1, p2 = k1/n1, k2/n2
        p_pool = (k1+k2)/(n1+n2)
        z = (p2-p1)/math.sqrt(p_pool*(1-p_pool)*(1/n1+1/n2))
        pz = 2*stats.norm.sf(abs(z))
        _, pf = stats.fisher_exact([[k1, n1-k1], [k2, n2-k2]])
        _, py, _, _ = stats.chi2_contingency([[k1, n1-k1], [k2, n2-k2]], correction=True)
        print(f"  n1={n1:2d} ({k1}/{n1}={100*p1:.1f}%), n2={n2:2d} ({k2}/{n2}={100*p2:.1f}%): z_p={pz:.3f}, fisher_p={pf:.3f}, yates_p={py:.3f}")

# Check ALL possible (n1, n2) in [1..90] for 5A row 4!
min_p_z, max_p_z = 1.0, 0.0
for n1 in range(1, 91):
    k1 = round(89.5*n1/100)
    if abs(100*k1/n1 - 89.5) > 0.05001: continue
    for n2 in range(1, 91):
        k2 = round(95.2*n2/100)
        if abs(100*k2/n2 - 95.2) > 0.05001: continue
        p1, p2 = k1/n1, k2/n2
        p_pool = (k1+k2)/(n1+n2)
        z = (p2-p1)/math.sqrt(p_pool*(1-p_pool)*(1/n1+1/n2))
        pz = 2*stats.norm.sf(abs(z))
        _, pf = stats.fisher_exact([[k1, n1-k1], [k2, n2-k2]])
        _, py, _, _ = stats.chi2_contingency([[k1, n1-k1], [k2, n2-k2]], correction=True)
        if py > 0.7 or pf > 0.7 or pz > 0.7:
            print(f"  HIGH P MATCH: n1={n1}({k1}/{n1}), n2={n2}({k2}/{n2}): pz={pz:.3f}, pf={pf:.3f}, py={py:.3f}")
        min_p_z = min(min_p_z, pz)
        max_p_z = max(max_p_z, pz)
print(f"Across ALL valid (n1, n2 <= 90) for 89.5% vs 95.2%: z-test p in [{min_p_z:.4f}, {max_p_z:.4f}]")
