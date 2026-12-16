import json
import math
import glob
from pathlib import Path
from scipy import stats
import numpy as np

WS = Path("/home/epsilon/Desktop/auto-peer-review/data/papers/10_1287_mnsc_2014_1984_25e982fc30")

print("=" * 80)
print("1. TABLE 1 PANEL A (table_1): Sector distribution & counts")
print("=" * 80)
t1 = json.loads((WS / "parsed/tables/table_1.json").read_text())
pcts = []
for row in t1["rows"]:
    if row[0] == "Total":
        print(f"Reported Total: {row[1]}")
        continue
    val = float(row[1].rstrip("%"))
    pcts.append((row[0], val))

total_pct = sum(v for _, v in pcts)
print(f"Number of sectors: {len(pcts)}")
print(f"Sum of reported %: {total_pct:.2f}%")
# Check if each pct matches k/90 * 100
k_sum = 0
mismatches = []
for name, v in pcts:
    k = round(v / 100 * 90)
    expected = round(k / 90 * 100, 1)
    k_sum += k
    if abs(expected - v) > 1e-9:
        mismatches.append((name, v, k, expected))
print(f"Implied pairs sum (k/90): {k_sum} (expected 90), mismatches: {mismatches}")

print("\n" + "=" * 80)
print("2. TABLE 1 PANEL B (table_2): Balance t-tests (N=90 vs N=90)")
print("=" * 80)
vars_1b = [
    ("Total assets", 8182, 28213, 8591, 22230, 0.914),
    ("ROA", 7.54, 8.02, 7.86, 7.54, 0.781),
    ("ROE", 10.89, 20.61, 11.17, 16.15, 0.919),
    ("Leverage", 0.57, 0.19, 0.56, 0.18, 0.726),
    ("Turnover", 1.05, 0.62, 1.02, 0.57, 0.703),
    ("MTB", 3.41, 2.18, 3.44, 1.88, 0.927),
]
for name, m1, s1, m2, s2, p_rep in vars_1b:
    # Equal variance t-test
    t_eq, p_eq = stats.ttest_ind_from_stats(m1, s1, 90, m2, s2, 90, equal_var=True)
    # Welch t-test
    t_w, p_w = stats.ttest_ind_from_stats(m1, s1, 90, m2, s2, 90, equal_var=False)
    # Check rounding tolerance (e.g. m1 +/- 0.005, s1 +/- 0.005 for 2dp)
    print(f"{name:14s}: rep p={p_rep:.3f} | equal_var p={p_eq:.4f} (t={t_eq:.4f}) | welch p={p_w:.4f} | diff={abs(p_rep-p_eq):.4f}")

print("\n" + "=" * 80)
print("3. GRANULARITY / DENOMINATOR ANALYSIS FOR ALL PERCENTAGE TABLES")
print("=" * 80)

def find_valid_denominators(pct_list, max_n=90):
    """Find all integer denominators n in [1, max_n] such that every p in pct_list
    can be obtained by round(k/n * 100, 1) for some integer 0 <= k <= n."""
    valid = []
    for n in range(1, max_n + 1):
        ok = True
        for p in pct_list:
            # Check if there exists integer k such that round(100*k/n, 1) == p
            # Allow half-up and round-half-to-even: abs(100*k/n - p) <= 0.05 + 1e-9
            k = round(p * n / 100)
            if abs(100.0 * k / n - p) > 0.0500001:
                ok = False
                break
        if ok:
            valid.append(n)
    return valid

pct_tables = {
    "Table 2A (Governance)": [
        ("Formal Board Resp", 21.6, 52.7, "<0.001"),
        ("Sustainability comm", 14.7, 40.9, "<0.001"),
        ("Comp: Social", 21.6, 35.1, "0.022"),
        ("Comp: Env", 8.1, 17.6, "0.011"),
        ("Comp: Ext Percep", 10.8, 32.4, "0.004"),
    ],
    "Table 3A (Stakeholder Eng)": [
        ("Opp Risks Exam", 2.7, 31.1, "<0.001"),
        ("Stakeholder ID", 10.8, 45.9, "<0.001"),
        ("Training", 0.0, 14.9, "<0.001"),
        ("Concerns", 2.7, 32.4, "<0.001"),
        ("Grievance Mech", 2.7, 18.9, "<0.001"),
        ("Common Und", 13.5, 36.5, "<0.001"),
        ("Scope Agreement", 8.1, 36.5, "<0.001"),
        ("Targets", 0.0, 16.2, "<0.001"),
        ("Board Feedback", 5.4, 32.4, "<0.001"),
        ("Result Reporting", 0.0, 31.1, "<0.001"),
        ("Public Reports", 0.0, 20.3, "<0.001"),
    ],
    "Table 5A (Employees)": [
        ("HR Perf Ind", 16.2, 54.1, "<0.001"),
        ("KPI Fatalities", 26.3, 77.4, "<0.001"),
        ("KPI Near Miss", 26.3, 64.5, "<0.001"),
        ("KPI Perf Track", 89.5, 95.2, "0.871"),
    ],
    "Table 5B (Customers)": [
        ("Customer Lifestyle", 2.7, 5.4, "0.461"),
        ("Geo Segmentation", 10.8, 18.9, "0.101"),
        ("Potential LTV", 2.7, 8.1, "0.164"),
        ("Cust Gen Rev", 8.1, 18.9, "0.041"),
        ("Hist Sales Trends", 8.1, 16.2, "0.100"),
        ("Products Bought", 8.1, 14.9, "0.194"),
        ("Cost Of Service", 2.7, 6.8, "0.279"),
    ],
    "Table 5C (Suppliers)": [
        ("EMS", 18.2, 50.0, "<0.001"),
        ("Env Prod Std", 25.7, 45.6, "<0.001"),
        ("Env Data Avail", 0.0, 12.3, "0.018"),
        ("Env Policy", 0.0, 17.4, "<0.001"),
        ("Product LCA", 0.0, 6.6, "0.052"),
        ("Human Rights Std", 5.7, 17.4, "<0.001"),
        ("OHS Standards", 25.7, 62.9, "<0.001"),
        ("Grievance Process", 0.0, 8.1, "0.039"),
        ("Labor Standards", 8.1, 18.6, "0.020"),
        ("Intl Std Comp", 0.0, 12.3, "<0.001"),
        ("Natl Std Comp", 8.1, 14.9, "0.057"),
    ],
    "Table 5D (Assurance)": [
        ("Sust report ext audit", 1.4, 11.1, "0.017"),
        ("Info Coll Review", 5.4, 14.9, "0.058"),
        ("Data Agg Review", 5.4, 14.9, "0.058"),
        ("Document Review", 5.4, 14.9, "0.058"),
        ("Rel Mgmt Interviews", 5.4, 12.2, "0.089"),
        ("Mapping vs Stds", 2.7, 16.2, "0.031"),
        ("Auditor Comp Disc", 2.7, 5.4, "0.589"),
        ("Rel Mgmt Disc", 5.4, 14.9, "0.058"),
        ("Sample Site Visits", 2.7, 12.2, "0.058"),
        ("Stakeholder Consult", 0.0, 5.4, "0.131"),
        ("External Audits", 8.1, 12.2, "0.221"),
        ("Std Ext Audits", 5.4, 12.2, "0.058"),
        ("Internal Audits", 5.4, 13.5, "0.046"),
    ],
    "Table 6A (Disclosure % items)": [
        ("Global sust report", 8.3, 41.4, "<0.001"),
        ("Social Integrated", 5.4, 25.7, "0.008"),
        ("Env Integrated", 10.8, 32.4, "0.011"),
    ],
}

for tname, rows in pct_tables.items():
    lows = [r[1] for r in rows]
    highs = [r[2] for r in rows]
    print(f"\n--- {tname} ---")
    print(f"  Valid n (<=90) for ALL Low rows:  {find_valid_denominators(lows, 90)}")
    print(f"  Valid n (<=90) for ALL High rows: {find_valid_denominators(highs, 90)}")
    for item, lo, hi, prep in rows:
        vl = find_valid_denominators([lo], 90)
        vh = find_valid_denominators([hi], 90)
        in_90_l = 90 in vl
        in_90_h = 90 in vh
        in_74_l = 74 in vl
        in_74_h = 74 in vh
        print(f"  {item:22s}: Lo={lo:5.1f}% (90:{str(in_90_l):5s}, 74:{str(in_74_l):5s}) | Hi={hi:5.1f}% (90:{str(in_90_h):5s}, 74:{str(in_74_h):5s}) | rep p={prep}")
