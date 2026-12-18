# PsycTests caliper ratios reported in the paper (Results: Caliper tests).
ratios = {".69 vs .70": 1.60, ".79 vs .80": 1.19, ".89 vs .90": 0.98}

for label, r in ratios.items():
    print(f"{label}: ratio = {r:.2f}, deviation from 0 = {r - 0:.2f}, deviation from 1 = {r - 1:+.2f}")

print("A ratio of two positive counts with equal neighbouring counts equals 1, not 0.")
print("PsycTests .89 vs .90 ratio 0.98 is far from 0 yet shows essentially no excess (deviation from 1 = -0.02).")
