# Check Abstract percentage reporting vs exact counts (Mallett et al., BMC Medicine 2010)
items = [
    ("Prospective cohort or RCT (Abstract)", 33, 15, 47),
    ("EPV < 10 (Abstract)",                  30, 14, 47),
    ("EPV could not be calculated (Abstract)", 40, 19, 47),
    ("Coding reported (Abstract)",           68, 32, 47),
    ("Univariable pre-screening (Abstract)", 48, 21, 43),
]
for label, rep_pct, count, denom in items:
    exact = 100.0 * count / denom
    diff = rep_pct - exact
    flag = " <-- IMPOSSIBLE ROUNDING" if abs(diff) >= 1.0 else ""
    print(f"{label:40s}: rep={rep_pct:2d}% ({count}/{denom}), exact={exact:.2f}%, diff={diff:+.2f}%{flag}")
