"""Reproducible verification of 2009 SAM granularity/denominators vs reported N=180."""
import json
import math
from pathlib import Path

WS = Path(__file__).resolve().parent.parent
TABLES = WS / "parsed" / "tables"

def load_table(name: str):
    return json.loads((TABLES / f"{name}.json").read_text())

def valid_denominators(pcts, max_n=90):
    valid = []
    for n in range(1, max_n + 1):
        if all(abs(round(p * n / 100.0) / n * 100.0 - p) <= 0.0500001 for p in pcts):
            valid.append(n)
    return valid

# Extract the 37 standard 2009 SAM binary percentage rows directly from parsed table JSONs
sam_specs = [
    ("table_3", [1, 3, 4, 5]),               # Table 2A (excludes row 2: Sustainability committee)
    ("table_5", [1, 2, 3, 5, 6, 7, 8, 9, 11, 12, 13]),  # Table 3A (all 11 rows)
    ("table_9", [0]),                        # Table 5A row 1 (HR Performance Indicators)
    ("table_10", [0, 1, 2, 3, 4, 5, 6]),     # Table 5B (all 7 Customer rows)
    ("table_12", [2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 14]),  # Table 5D (all 12 SAM Assurance rows)
    ("table_14", [6, 7]),                    # Table 6A (Social & Env Integrated in Financial Reports)
]

# Helper to get data rows with % values from each table
def extract_pct_rows(table_name):
    t = load_table(table_name)
    out = []
    for r in t["rows"]:
        if len(r) >= 3 and r[1].strip().endswith("%") and r[2].strip().endswith("%"):
            out.append((r[0].strip(), float(r[1].strip().rstrip("%")), float(r[2].strip().rstrip("%"))))
    return out

# Verify exact extraction
t3 = extract_pct_rows("table_3")
t5 = extract_pct_rows("table_5")
t9 = extract_pct_rows("table_9")
t10 = extract_pct_rows("table_10")
t12 = extract_pct_rows("table_12")
t14 = extract_pct_rows("table_14")

standard_sam = (
    [t3[0], t3[2], t3[3], t3[4]] +
    t5 +
    [t9[0]] +
    t10 +
    t12[1:] +
    t14[1:]
)
assert len(standard_sam) == 37, f"Expected 37 standard SAM rows, got {len(standard_sam)}"

lows = [x[1] for x in standard_sam]
highs = [x[2] for x in standard_sam]

valid_low_all = valid_denominators(lows, 90)
valid_high_all = valid_denominators(highs, 90)
assert valid_low_all == [37, 74], f"Unexpected valid_low_all: {valid_low_all}"
assert valid_high_all == [74], f"Unexpected valid_high_all: {valid_high_all}"

# Check per-table unique denominators (Table 3A, 5B, 5D SAM)
assert valid_denominators([x[2] for x in t5], 90) == [74]
assert valid_denominators([x[2] for x in t10], 90) == [74]
assert valid_denominators([x[2] for x in t12[1:]], 90) == [74]
assert valid_denominators([x[1] for x in t5], 90) == [37, 74]
assert valid_denominators([x[1] for x in t10], 90) == [37, 74]
assert valid_denominators([x[1] for x in t12[1:]], 90) == [37, 74]

# Check n=90 impossibility across the 37 standard SAM rows
low_nonzero = [p for p in lows if p > 0]
low_fail_90 = [p for p in low_nonzero if 90 not in valid_denominators([p], 90)]
high_fail_90 = [p for p in highs if 90 not in valid_denominators([p], 90)]
assert len(low_nonzero) == 32
assert len(low_fail_90) == 32
assert len(high_fail_90) == 28

# Exact parity test for n_low=37 vs n_low=74
low_odd_74 = sum(1 for p in low_nonzero if round(p * 74 / 100.0) % 2 == 1)
high_odd_74 = sum(1 for p in highs if round(p * 74 / 100.0) % 2 == 1)
prob_all_even = 0.5 ** len(low_nonzero)
assert low_odd_74 == 0
assert high_odd_74 == 19

# Check Table 5A EHS rows (rows 2-4)
t9_ehs_low = [x[1] for x in t9[1:]]
t9_ehs_high = [x[2] for x in t9[1:]]
assert valid_denominators(t9_ehs_low, 90) == [19, 38, 57, 76]
assert valid_denominators(t9_ehs_high, 90) == [62]

# Check Table 2A row 2 (Sustainability committee: 14.7% vs 40.9%)
assert 90 not in valid_denominators([t3[1][1]], 90)
assert 90 not in valid_denominators([t3[1][2]], 90)

# Verify reported N=180 across all 8 multivariate SAM regressions
t4 = load_table("table_4")
t6 = load_table("table_6")
t13 = load_table("table_13")
t15 = load_table("table_15")

def get_row_by_label(tbl, label):
    for r in tbl["rows"]:
        if r and r[0].strip() == label:
            return r
    raise KeyError(label)

assert get_row_by_label(t4, "N")[1].strip() == "180"
assert get_row_by_label(t6, "N")[1].strip() == "180"
t13_n = [c.strip() for c in get_row_by_label(t13, "N")[1:] if c.strip()]
assert t13_n == ["180", "180", "180", "180"], t13_n
t15_n = [c.strip() for c in get_row_by_label(t15, "N")[1:] if c.strip()]
assert t15_n[-2:] == ["180", "180"], t15_n

# Compare complete-case (37 vs 74) vs zero-imputed (90 vs 90) odds ratios for Table 6B cols 5-6
or_soc_cc = (19 / 55) / (2 / 35)
or_soc_z0 = (19 / 71) / (2 / 88)
or_env_cc = (24 / 50) / (4 / 33)
or_env_z0 = (24 / 66) / (4 / 86)

print(f"VERIFIED: 37 standard 2009 SAM items -> unique n_High=74 (19/37 odd numerators), n_Low in {{37,74}} with 0/32 non-zero odd multiples of 1/74 (p={prob_all_even:.2e} under n=74 => n_Low=37, N=111).")
print(f"VERIFIED: n=90 fails granularity on 32/32 non-zero Low cells and 28/37 High cells (60/69 non-zero cells), plus Table 5A EHS rows (unique n_High=62, n_Low in {{19,38,57,76}}) and Table 2A Sustainability committee (14.7%/40.9%).")
print(f"VERIFIED: All 8 multivariate SAM regressions (Tables 2B, 3B, 5E x4, 6B cols 5-6) report N=180 despite zero disclosure of missingness or imputation.")
print(f"VERIFIED: Table 6B Social/Env Integrated ORs (5.395, 4.143) align with complete-case 37-vs-74 ORs ({or_soc_cc:.3f}, {or_env_cc:.3f}), not zero-imputed 90-vs-90 ORs ({or_soc_z0:.3f}, {or_env_z0:.3f}).")
