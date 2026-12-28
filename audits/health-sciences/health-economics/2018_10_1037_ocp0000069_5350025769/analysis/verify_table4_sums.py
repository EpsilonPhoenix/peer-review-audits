# Verify Table 4 (Table 4: Marks received on quality assessment criteria)
# Compare raw sums vs reported totals vs undocumented prorated round(raw*20/18)
rows = [
    ("1", [1,1,0,2,1,1,2,2,2,1], 13, "Average", False),
    ("2", [2,2,0,2,2,1,2,0,1,2], 16, "Good", True),
    ("3", [2,1,2,2,2,2,2,2,2,0], 17, "Good", False),
    ("4", [2,2,2,2,1,1,2,2,2,2], 18, "Good", False),
    ("5", [1,2,2,2,2,1,2,2,2,2], 18, "Good", False),
    ("6", [1,2,2,2,0,0,0,0,1,2], 11, "Average", True),
    ("7", [2,1,0,2,0,1,1,1,0,1], 9, "Average", False),
    ("8", [1,2,2,2,1,1,2,0,2,2], 17, "Good", True),
    ("9", [0,2,0,2,2,2,2,0,2,2], 16, "Good", True),
    ("10", [0,2,2,0,2,2,2,0,1,2], 14, "Average", True),
    ("11", [0,2,0,1,2,2,2,2,1,2], 14, "Average", False),
    ("12", [0,2,2,2,0,1,2,0,0,2], 12, "Average", True),
    ("13", [0,0,0,0,0,0,2,0,0,0], 2, "Poor", True),
    ("14", [0,1,0,1,1,0,2,0,0,2], 8, "Average", True),
    ("15", [0,0,0,0,0,0,2,0,2,0], 4, "Poor", True),
]
def band(s):
    return "Good" if s >= 16 else ("Average" if s >= 8 else "Poor")

print("ID | raw | rep | diff | NA | round(20/18) | raw_band -> rep_band")
mismatches = band_flips = prorated_matches = 0
for sid, vals, rep, rband, is_na in rows:
    s = sum(vals)
    pr = round(s * 20 / 18) if is_na else s
    if s != rep: mismatches += 1
    if band(s) != rband: band_flips += 1
    if is_na and pr == rep: prorated_matches += 1
    print(f"{sid:>2} | {s:>3} | {rep:>3} | {rep-s:>+4} | {str(is_na):<5} | {pr:>12} | {band(s)} -> {rband}")
print(f"Raw-sum mismatches: {mismatches}/15, Band flips: {band_flips}/15, NA prorated matches: {prorated_matches}/9")
