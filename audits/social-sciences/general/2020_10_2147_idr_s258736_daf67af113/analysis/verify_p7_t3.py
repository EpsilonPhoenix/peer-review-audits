# Self-contained verification of Table 6 Occupation Others COR & Age AOR CI
# Source: Akalu et al. (2020), Infect Drug Resist 13:1839-1848, Table 6
import math
occ_yes = [19, 24, 35, 70, 37, 4]
occ_no = [78, 59, 38, 11, 21, 8]
print(f"Occupation sums: Yes={sum(occ_yes)} (header 191), No={sum(occ_no)} (header 213)")
for label, a, b in [("Reported (4,8)", 4, 8), ("Corrected (6,6)", 6, 6)]:
    c, d = 24, 59  # Gov employee ref
    or_val = (a * d) / (b * c)
    se = math.sqrt(1/a + 1/b + 1/c + 1/d)
    lo, hi = math.exp(math.log(or_val) - 1.959964*se), math.exp(math.log(or_val) + 1.959964*se)
    print(f"{label:16s}: COR={or_val:.2f} ({lo:.2f}-{hi:.2f}) | reported=2.5 (0.72-8.38)")
aor, lo_a, hi_a = 0.9, 0.96, 1.01
print(f"Age AOR={aor} inside 95% CI ({lo_a}, {hi_a})? {lo_a <= aor <= hi_a} (geom mean={(lo_a*hi_a)**0.5:.4f})")
assert sum(occ_yes) == 189 and sum(occ_no) == 215 and not (lo_a <= aor <= hi_a)
print("CONFIRMED: Table 6 Others counts (4,8) yield COR 1.23 != 2.5; Age AOR 0.9 outside CI (0.96-1.01).")
