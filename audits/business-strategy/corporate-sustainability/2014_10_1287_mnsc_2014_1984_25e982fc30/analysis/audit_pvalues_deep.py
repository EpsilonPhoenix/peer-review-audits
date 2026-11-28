import math
import numpy as np
from scipy import stats

# All rows with numeric p-values from Tables 2A, 5A, 5B, 5C, 5D, 6A
rows = [
    ("2A", "Comp: Social",         21.6, 35.1, 0.022),
    ("2A", "Comp: Env",             8.1, 17.6, 0.011),
    ("2A", "Comp: Ext Percep",     10.8, 32.4, 0.004),
    ("5A", "KPI Perf Track",       89.5, 95.2, 0.871),
    ("5B", "Customer Lifestyle",    2.7,  5.4, 0.461),
    ("5B", "Geo Segmentation",     10.8, 18.9, 0.101),
    ("5B", "Potential LTV",         2.7,  8.1, 0.164),
    ("5B", "Cust Gen Rev",          8.1, 18.9, 0.041),
    ("5B", "Hist Sales Trends",     8.1, 16.2, 0.100),
    ("5B", "Products Bought",       8.1, 14.9, 0.194),
    ("5B", "Cost Of Service",       2.7,  6.8, 0.279),
    ("5D", "Info Coll Review",      5.4, 14.9, 0.058),
    ("5D", "Rel Mgmt Interviews",   5.4, 12.2, 0.089),
    ("5D", "Mapping vs Stds",       2.7, 16.2, 0.031),
    ("5D", "Auditor Comp Disc",     2.7,  5.4, 0.589),
    ("5D", "Sample Site Visits",    2.7, 12.2, 0.058),
    ("5D", "Stakeholder Consult",   0.0,  5.4, 0.131),
    ("5D", "External Audits",       8.1, 12.2, 0.221),
    ("5D", "Std Ext Audits",        5.4, 12.2, 0.058),
    ("5D", "Internal Audits",       5.4, 13.5, 0.046),
    ("6A", "Social Integrated",     5.4, 25.7, 0.008),
    ("6A", "Env Integrated",       10.8, 32.4, 0.011),
]

print("=== IDENTICAL (Low%, High%) PAIRS WITH DIFFERENT REPORTED P-VALUES ===")
from collections import defaultdict
by_pair = defaultdict(list)
for r in rows:
    by_pair[(r[2], r[3])].append(r)
# Also add 5C Natl Std Comp (8.1, 14.9, 0.057)
by_pair[(8.1, 14.9)].append(("5C", "Natl Std Comp", 8.1, 14.9, 0.057))
for k, v in by_pair.items():
    if len(v) > 1:
        print(f"  Pair {k[0]}% vs {k[1]}%:")
        for item in v:
            print(f"    Table {item[0]} | {item[1]:24s} | p = {item[4]:.3f}")

print("\n=== TEST: IF LOW WAS OUT OF 90 (missing=0) vs HIGH OUT OF 90 (missing=0) ===")
for tbl, name, pl, ph, prep in rows:
    if tbl == "5A": continue
    kl = round(pl * 37 / 100)
    kh = round(ph * 74 / 100)
    # 37 vs 74
    p_pool_37 = (kl+kh)/(37+74)
    z_37 = (kh/74 - kl/37)/math.sqrt(p_pool_37*(1-p_pool_37)*(1/37+1/74))
    p_37 = 2*stats.norm.sf(abs(z_37))
    # 90 vs 90 (with kl, kh)
    p_pool_90 = (kl+kh)/180
    z_90 = (kh/90 - kl/90)/math.sqrt(p_pool_90*(1-p_pool_90)*(2/90))
    p_90 = 2*stats.norm.sf(abs(z_90))
    # 74 vs 74 (with 2*kl, kh)
    p_pool_74 = (2*kl+kh)/148
    z_74 = (kh/74 - 2*kl/74)/math.sqrt(p_pool_74*(1-p_pool_74)*(2/74))
    p_74 = 2*stats.norm.sf(abs(z_74))
    # 90 vs 90 (exact reported proportions)
    p_pool_r = (pl+ph)/200
    z_r = (ph-pl)/100 / math.sqrt(p_pool_r*(1-p_pool_r)*(2/90))
    p_r = 2*stats.norm.sf(abs(z_r))
    print(f"  {tbl} {name:22s} ({kl}/37 vs {kh}/74) rep={prep:.3f} | 37/74:{p_37:.3f} | 74/74:{p_74:.3f} | 90/90(rep%):{p_r:.3f} | 90/90(imp0):{p_90:.3f}")
